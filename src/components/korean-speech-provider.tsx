"use client";

import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import {
  chooseKoreanVoice,
  getKoreanVoices,
  KOREAN_SPEECH_PREFERENCES_KEY,
  KoreanSpeechController,
  type KoreanSpeechItem,
  type KoreanSpeechQueueOptions,
  type KoreanSpeechSnapshot,
  type KoreanSpeechSpeed,
} from "@/lib/korean-speech";
import { LEGACY_STORAGE_KEYS } from "@/lib/storage-keys";

interface SpeechPreferences {
  voiceURI: string | null;
  defaultSpeed: KoreanSpeechSpeed;
  autoPlayNext: boolean;
}

interface KoreanSpeechContextValue {
  supported: boolean;
  koreanVoices: SpeechSynthesisVoice[];
  selectedVoice: SpeechSynthesisVoice | null;
  defaultSpeed: KoreanSpeechSpeed;
  autoPlayNext: boolean;
  snapshot: KoreanSpeechSnapshot;
  voiceFallbackMessage: string | null;
  setSelectedVoiceURI: (voiceURI: string) => void;
  setDefaultSpeed: (speed: KoreanSpeechSpeed) => void;
  setAutoPlayNext: (enabled: boolean) => void;
  speak: (text: string, options?: { id?: string; label?: string; speed?: KoreanSpeechSpeed }) => void;
  playQueue: (items: KoreanSpeechItem[], options?: KoreanSpeechQueueOptions) => void;
  pause: () => void;
  resume: () => void;
  replay: () => void;
  next: () => void;
  previous: () => void;
  stop: () => void;
  isCurrent: (id: string) => boolean;
}

const IDLE_SNAPSHOT: KoreanSpeechSnapshot = {
  status: "idle",
  activeId: null,
  activeLabel: null,
  activeText: null,
  sessionId: null,
  queueIndex: 0,
  queueLength: 0,
  queueMode: false,
  error: null,
};

const DEFAULT_PREFERENCES: SpeechPreferences = { voiceURI: null, defaultSpeed: 1, autoPlayNext: true };
const KoreanSpeechContext = createContext<KoreanSpeechContextValue | null>(null);

function isSpeechSpeed(value: unknown): value is KoreanSpeechSpeed {
  return value === 0.5 || value === 0.75 || value === 1 || value === 1.25;
}

function readPreferences(value: unknown): SpeechPreferences {
  if (!value || typeof value !== "object" || Array.isArray(value)) return DEFAULT_PREFERENCES;
  const raw = value as Partial<SpeechPreferences>;
  return {
    voiceURI: typeof raw.voiceURI === "string" && raw.voiceURI ? raw.voiceURI : null,
    defaultSpeed: isSpeechSpeed(raw.defaultSpeed) ? raw.defaultSpeed : 1,
    autoPlayNext: typeof raw.autoPlayNext === "boolean" ? raw.autoPlayNext : true,
  };
}

function createIdFromText(text: string) {
  return `korean-text:${text}`;
}

export function KoreanSpeechProvider({ children }: { children: React.ReactNode }) {
  const [controller, setController] = useState<KoreanSpeechController | null>(null);
  const [supported, setSupported] = useState(false);
  const [koreanVoices, setKoreanVoices] = useState<SpeechSynthesisVoice[]>([]);
  const [snapshot, setSnapshot] = useState<KoreanSpeechSnapshot>(IDLE_SNAPSHOT);
  const [voiceURI, setVoiceURI] = useState<string | null>(DEFAULT_PREFERENCES.voiceURI);
  const [defaultSpeed, setDefaultSpeedState] = useState<KoreanSpeechSpeed>(DEFAULT_PREFERENCES.defaultSpeed);
  const [autoPlayNext, setAutoPlayNextState] = useState(DEFAULT_PREFERENCES.autoPlayNext);
  const [preferencesHydrated, setPreferencesHydrated] = useState(false);

  useEffect(() => {
    try {
      const stored = window.localStorage.getItem(KOREAN_SPEECH_PREFERENCES_KEY)
        || window.localStorage.getItem(LEGACY_STORAGE_KEYS.speechPreferences);
      if (stored) {
        const preferences = readPreferences(JSON.parse(stored));
        // eslint-disable-next-line react-hooks/set-state-in-effect -- preferences exist only in browser storage.
        setVoiceURI(preferences.voiceURI);
        setDefaultSpeedState(preferences.defaultSpeed);
        setAutoPlayNextState(preferences.autoPlayNext);
      }
    } catch {
      // Browser speech settings are optional; keep usable defaults if storage is unavailable.
    }
    setPreferencesHydrated(true);
  }, []);

  useEffect(() => {
    if (!preferencesHydrated) return;
    try {
      const preferences: SpeechPreferences = { voiceURI, defaultSpeed, autoPlayNext };
      window.localStorage.setItem(KOREAN_SPEECH_PREFERENCES_KEY, JSON.stringify(preferences));
    } catch {
      // Speech remains available for the current session when preferences cannot be saved.
    }
  }, [voiceURI, defaultSpeed, autoPlayNext, preferencesHydrated]);

  useEffect(() => {
    if (!("speechSynthesis" in window) || typeof SpeechSynthesisUtterance === "undefined") return;
    const synthesis = window.speechSynthesis;
    const updateVoices = () => setKoreanVoices(getKoreanVoices(synthesis.getVoices()));
    updateVoices();
    synthesis.addEventListener?.("voiceschanged", updateVoices);
    if (!synthesis.addEventListener) synthesis.onvoiceschanged = updateVoices;
    const speechController = new KoreanSpeechController(synthesis);
    const unsubscribe = speechController.subscribe((nextSnapshot) => setSnapshot(nextSnapshot));
    // eslint-disable-next-line react-hooks/set-state-in-effect -- create the shared browser-only speech controller after hydration.
    setController(speechController);
    setSupported(true);
    return () => {
      synthesis.removeEventListener?.("voiceschanged", updateVoices);
      if (!synthesis.addEventListener && synthesis.onvoiceschanged === updateVoices) synthesis.onvoiceschanged = null;
      unsubscribe();
      speechController.dispose();
    };
  }, []);

  const selectedVoice = useMemo(() => chooseKoreanVoice(koreanVoices, voiceURI), [koreanVoices, voiceURI]);
  const voiceFallbackMessage = !supported
    ? "Speech synthesis is not supported in this browser."
    : koreanVoices.length === 0
      ? "No Korean voice is installed or available. Browser speech may fall back to a non-Korean voice."
      : null;

  const setDefaultSpeed = useCallback((speed: KoreanSpeechSpeed) => {
    setDefaultSpeedState(speed);
    controller?.setDefaultSpeed(speed);
  }, [controller]);
  const setAutoPlayNext = useCallback((enabled: boolean) => {
    setAutoPlayNextState(enabled);
    controller?.setAutoPlayNext(enabled);
  }, [controller]);
  const setSelectedVoiceURI = useCallback((uri: string) => {
    setVoiceURI(uri || null);
    controller?.setVoice(koreanVoices.find((voice) => voice.voiceURI === uri) ?? null);
  }, [controller, koreanVoices]);

  const speak = useCallback((text: string, options: { id?: string; label?: string; speed?: KoreanSpeechSpeed } = {}) => {
    if (!controller || !supported || !text.trim()) return;
    const item: KoreanSpeechItem = { id: options.id ?? createIdFromText(text), text, label: options.label, speed: options.speed };
    controller.speak(item, { defaultSpeed, voice: selectedVoice, autoPlayNext });
  }, [controller, supported, defaultSpeed, selectedVoice, autoPlayNext]);

  const playQueue = useCallback((items: KoreanSpeechItem[], options: KoreanSpeechQueueOptions = {}) => {
    if (!controller || !supported) return;
    controller.playQueue(items, {
      ...options,
      defaultSpeed: options.defaultSpeed ?? defaultSpeed,
      autoPlayNext: options.autoPlayNext ?? autoPlayNext,
      voice: options.voice ?? selectedVoice,
    });
  }, [controller, supported, defaultSpeed, autoPlayNext, selectedVoice]);

  const pause = useCallback(() => controller?.pause(), [controller]);
  const resume = useCallback(() => controller?.resume(), [controller]);
  const replay = useCallback(() => controller?.replay(), [controller]);
  const next = useCallback(() => controller?.next(), [controller]);
  const previous = useCallback(() => controller?.previous(), [controller]);
  const stop = useCallback(() => controller?.stop(), [controller]);
  const isCurrent = useCallback((id: string) => snapshot.activeId === id && (snapshot.status !== "idle" || snapshot.queueMode), [snapshot.activeId, snapshot.status, snapshot.queueMode]);

  const value = useMemo<KoreanSpeechContextValue>(() => ({
    supported,
    koreanVoices,
    selectedVoice,
    defaultSpeed,
    autoPlayNext,
    snapshot,
    voiceFallbackMessage,
    setSelectedVoiceURI,
    setDefaultSpeed,
    setAutoPlayNext,
    speak,
    playQueue,
    pause,
    resume,
    replay,
    next,
    previous,
    stop,
    isCurrent,
  }), [supported, koreanVoices, selectedVoice, defaultSpeed, autoPlayNext, snapshot, voiceFallbackMessage, setSelectedVoiceURI, setDefaultSpeed, setAutoPlayNext, speak, playQueue, pause, resume, replay, next, previous, stop, isCurrent]);

  return <KoreanSpeechContext.Provider value={value}>{children}</KoreanSpeechContext.Provider>;
}

export function useKoreanSpeech() {
  const context = useContext(KoreanSpeechContext);
  if (!context) throw new Error("useKoreanSpeech must be used inside KoreanSpeechProvider.");
  return context;
}
