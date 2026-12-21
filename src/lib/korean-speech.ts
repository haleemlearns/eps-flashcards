import { STORAGE_KEYS } from "./storage-keys";

export const KOREAN_SPEECH_PREFERENCES_KEY = STORAGE_KEYS.speechPreferences;
export const KOREAN_SPEECH_SPEEDS = [0.5, 0.75, 1, 1.25] as const;
export type KoreanSpeechSpeed = (typeof KOREAN_SPEECH_SPEEDS)[number];
export type KoreanSpeechStatus = "idle" | "speaking" | "paused";

export interface KoreanSpeechItem {
  id: string;
  text: string;
  label?: string;
  speed?: KoreanSpeechSpeed;
  /** Source text id keeps multi-sentence speech highlighted in rendered text. */
  sourceId?: string;
}

export interface KoreanSpeechSnapshot {
  status: KoreanSpeechStatus;
  activeId: string | null;
  activeLabel: string | null;
  activeText: string | null;
  sessionId: string | null;
  queueIndex: number;
  queueLength: number;
  queueMode: boolean;
  error: string | null;
}

export function getKoreanVoices(voices: SpeechSynthesisVoice[]) {
  return voices.filter((voice) => voice.lang.toLowerCase().startsWith("ko"));
}

export function chooseKoreanVoice(voices: SpeechSynthesisVoice[], preferredURI?: string | null) {
  const koreanVoices = getKoreanVoices(voices);
  if (preferredURI) {
    const preferred = koreanVoices.find((voice) => voice.voiceURI === preferredURI);
    if (preferred) return preferred;
  }
  return (
    koreanVoices.find((voice) => /natural|enhanced|premium|neural/i.test(voice.name)) ??
    koreanVoices.find((voice) => voice.lang.toLowerCase() === "ko-kr") ??
    koreanVoices.find((voice) => voice.default) ??
    koreanVoices[0] ??
    null
  );
}

function splitOverlongSentence(sentence: string, maxLength: number) {
  if (sentence.length <= maxLength) return [sentence];
  const words = sentence.split(/\s+/u);
  const chunks: string[] = [];
  let current = "";
  for (const word of words) {
    if (word.length > maxLength) {
      if (current) chunks.push(current);
      for (let offset = 0; offset < word.length; offset += maxLength) chunks.push(word.slice(offset, offset + maxLength));
      current = "";
      continue;
    }
    const candidate = current ? `${current} ${word}` : word;
    if (candidate.length > maxLength && current) {
      chunks.push(current);
      current = word;
    } else {
      current = candidate;
    }
  }
  if (current) chunks.push(current);
  return chunks;
}

/** Split long paragraphs into sentence-like, word-boundary-safe utterances. */
export function splitKoreanSpeech(text: string, maxLength = 180) {
  const paragraphs = text.split(/\n+/u).map((paragraph) => paragraph.trim()).filter(Boolean);
  const output: string[] = [];
  for (const paragraph of paragraphs) {
    const sentences = paragraph.match(/[^.!?。？！]+[.!?。？！]?/gu) ?? [paragraph];
    for (const rawSentence of sentences) {
      const sentence = rawSentence.trim();
      if (!sentence) continue;
      output.push(...splitOverlongSentence(sentence, maxLength));
    }
  }
  return output;
}

export interface KoreanSpeechQueueOptions {
  sessionId?: string;
  autoPlayNext?: boolean;
  defaultSpeed?: KoreanSpeechSpeed;
  voice?: SpeechSynthesisVoice | null;
}

type SnapshotListener = (snapshot: KoreanSpeechSnapshot) => void;

/** One shared SpeechSynthesis queue prevents overlapping utterances throughout the app. */
export class KoreanSpeechController {
  private readonly listeners = new Set<SnapshotListener>();
  private generation = 0;
  private items: KoreanSpeechItem[] = [];
  private currentIndex = 0;
  private chunkIndex = 0;
  private sessionId: string | null = null;
  private queueMode = false;
  private autoPlayNext = true;
  private defaultSpeed: KoreanSpeechSpeed = 1;
  private voice: SpeechSynthesisVoice | null = null;
  private status: KoreanSpeechStatus = "idle";
  private error: string | null = null;

  constructor(
    private readonly synthesis: SpeechSynthesis,
    private readonly createUtterance: (text: string) => SpeechSynthesisUtterance = (text) => new SpeechSynthesisUtterance(text),
  ) {}

  subscribe(listener: SnapshotListener) {
    this.listeners.add(listener);
    listener(this.snapshot);
    return () => this.listeners.delete(listener);
  }

  get snapshot(): KoreanSpeechSnapshot {
    const item = this.items[this.currentIndex];
    return {
      status: this.status,
      activeId: item?.sourceId ?? item?.id ?? null,
      activeLabel: item?.label ?? null,
      activeText: item?.text ?? null,
      sessionId: this.sessionId,
      queueIndex: this.items.length ? this.currentIndex + 1 : 0,
      queueLength: this.items.length,
      queueMode: this.queueMode,
      error: this.error,
    };
  }

  setAutoPlayNext(value: boolean) {
    this.autoPlayNext = value;
  }

  setDefaultSpeed(speed: KoreanSpeechSpeed) {
    this.defaultSpeed = speed;
  }

  setVoice(voice: SpeechSynthesisVoice | null) {
    this.voice = voice;
  }

  speak(item: KoreanSpeechItem, options: Omit<KoreanSpeechQueueOptions, "sessionId"> = {}) {
    this.playQueue([item], { ...options, sessionId: item.id, autoPlayNext: options.autoPlayNext ?? true });
  }

  playQueue(items: KoreanSpeechItem[], options: KoreanSpeechQueueOptions = {}) {
    const normalized = items
      .filter((item) => item.text.trim())
      .flatMap((item, itemIndex) => {
        const sourceId = item.id || `korean-text-${itemIndex + 1}`;
        const sentences = splitKoreanSpeech(item.text);
        return sentences.map((text, sentenceIndex) => ({
          ...item,
          id: `${sourceId}:sentence:${sentenceIndex + 1}`,
          sourceId,
          text,
          label: sentences.length > 1 ? `${item.label ?? "Korean text"} · ${sentenceIndex + 1} of ${sentences.length}` : item.label,
        }));
      });
    this.generation += 1;
    this.synthesis.cancel();
    this.items = normalized;
    this.currentIndex = 0;
    this.chunkIndex = 0;
    this.sessionId = options.sessionId ?? normalized[0]?.id ?? null;
    this.queueMode = normalized.length > 1;
    this.autoPlayNext = options.autoPlayNext ?? true;
    this.defaultSpeed = options.defaultSpeed ?? 1;
    this.voice = options.voice ?? null;
    this.error = null;
    this.status = "idle";
    if (normalized.length) this.startCurrent(this.generation);
    else this.emit();
  }

  pause() {
    if (this.status !== "speaking") return;
    this.synthesis.pause();
    this.status = "paused";
    this.emit();
  }

  resume() {
    if (this.status !== "paused") return;
    this.synthesis.resume();
    this.status = "speaking";
    this.emit();
  }

  stop() {
    this.generation += 1;
    this.synthesis.cancel();
    this.items = [];
    this.currentIndex = 0;
    this.chunkIndex = 0;
    this.sessionId = null;
    this.queueMode = false;
    this.status = "idle";
    this.error = null;
    this.emit();
  }

  replay() {
    if (!this.items.length) return;
    this.generation += 1;
    this.synthesis.cancel();
    this.chunkIndex = 0;
    this.error = null;
    this.startCurrent(this.generation);
  }

  next() {
    if (!this.queueMode || this.currentIndex >= this.items.length - 1) return;
    this.moveTo(this.currentIndex + 1);
  }

  previous() {
    if (!this.queueMode) {
      this.replay();
      return;
    }
    this.moveTo(Math.max(0, this.currentIndex - 1));
  }

  dispose() {
    this.generation += 1;
    this.synthesis.cancel();
    this.listeners.clear();
  }

  private moveTo(index: number) {
    this.generation += 1;
    this.synthesis.cancel();
    this.currentIndex = index;
    this.chunkIndex = 0;
    this.error = null;
    this.startCurrent(this.generation);
  }

  private startCurrent(token: number) {
    const item = this.items[this.currentIndex];
    if (!item || token !== this.generation) return;
    const chunks = splitKoreanSpeech(item.text);
    if (!chunks.length) {
      this.status = "idle";
      this.emit();
      return;
    }
    if (this.chunkIndex >= chunks.length) this.chunkIndex = 0;
    const utterance = this.createUtterance(chunks[this.chunkIndex]);
    utterance.lang = "ko-KR";
    utterance.rate = item.speed ?? this.defaultSpeed;
    utterance.pitch = 1;
    utterance.voice = this.voice;
    utterance.onstart = () => {
      if (token !== this.generation) return;
      this.status = "speaking";
      this.error = null;
      this.emit();
    };
    utterance.onend = () => {
      if (token !== this.generation) return;
      const nextChunk = this.chunkIndex + 1;
      if (nextChunk < chunks.length) {
        this.chunkIndex = nextChunk;
        this.startCurrent(token);
        return;
      }
      if (this.queueMode && this.autoPlayNext && this.currentIndex < this.items.length - 1) {
        this.currentIndex += 1;
        this.chunkIndex = 0;
        this.startCurrent(token);
        return;
      }
      this.status = "idle";
      this.emit();
    };
    utterance.onerror = (event) => {
      if (token !== this.generation) return;
      const code = (event as SpeechSynthesisErrorEvent).error;
      if (code === "canceled" || code === "interrupted") return;
      this.status = "idle";
      this.error = "Speech playback stopped unexpectedly. Try again or check your browser’s Korean voice settings.";
      this.emit();
    };
    this.status = "idle";
    this.emit();
    this.synthesis.speak(utterance);
  }

  private emit() {
    const current = this.snapshot;
    for (const listener of this.listeners) listener(current);
  }
}
