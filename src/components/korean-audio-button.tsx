"use client";

import { AudioLines, Volume2 } from "lucide-react";
import { useEffect, useState } from "react";
import { cn } from "@/lib/utils";

type Props = {
  text: string;
  label?: string;
  size?: "small" | "normal";
  speed?: 0.75 | 1;
  className?: string;
};

function preferredKoreanVoice(voices: SpeechSynthesisVoice[]) {
  const koreanVoices = voices.filter((voice) => voice.lang.toLowerCase().startsWith("ko"));
  return (
    koreanVoices.find((voice) => /natural|enhanced|premium|yuna|seoyeon|heami|sora/i.test(voice.name)) ??
    koreanVoices.find((voice) => voice.lang.toLowerCase() === "ko-kr") ??
    koreanVoices[0] ??
    null
  );
}

export function KoreanAudioButton({ text, label, size = "normal", speed = 1, className }: Props) {
  const [supported, setSupported] = useState(false);
  const [voice, setVoice] = useState<SpeechSynthesisVoice | null>(null);
  const [speaking, setSpeaking] = useState(false);

  useEffect(() => {
    if (!("speechSynthesis" in window)) return;
    // eslint-disable-next-line react-hooks/set-state-in-effect -- feature-detect the browser speech API after client hydration.
    setSupported(true);
    const updateVoices = () => setVoice(preferredKoreanVoice(window.speechSynthesis.getVoices()));
    updateVoices();
    window.speechSynthesis.addEventListener?.("voiceschanged", updateVoices);
    window.speechSynthesis.onvoiceschanged = updateVoices;
    return () => {
      window.speechSynthesis.removeEventListener?.("voiceschanged", updateVoices);
      if (window.speechSynthesis.onvoiceschanged === updateVoices) window.speechSynthesis.onvoiceschanged = null;
    };
  }, []);

  const speak = () => {
    if (!supported || !text.trim()) return;
    const synth = window.speechSynthesis;
    // A single shared queue keeps rapid taps from stacking multiple utterances.
    synth.cancel();
    const utterance = new SpeechSynthesisUtterance(text);
    utterance.lang = "ko-KR";
    utterance.rate = speed;
    utterance.pitch = 1;
    if (voice) utterance.voice = voice;
    utterance.onstart = () => setSpeaking(true);
    utterance.onend = () => setSpeaking(false);
    utterance.onerror = () => setSpeaking(false);
    synth.speak(utterance);
  };

  const title = !supported
    ? "Browser-generated Korean speech is unavailable in this browser; original textbook audio is not included"
    : voice
      ? `Browser-generated Korean speech using ${voice.name}; this is not original textbook audio`
      : "Browser-generated Korean speech using a ko-KR voice if available; this is not original textbook audio";

  return (
    <button
      type="button"
      onClick={speak}
      disabled={!supported || !text.trim()}
      className={cn("clay-icon-button audio-button", size === "small" && "audio-button-small", speaking && "is-speaking", className)}
      aria-label={`Play browser-generated Korean speech (not textbook audio): ${label ?? text}`}
      title={title}
    >
      {speaking ? <AudioLines size={size === "small" ? 15 : 18} className="audio-wave-icon" /> : <Volume2 size={size === "small" ? 15 : 18} />}
      <span className="sr-only" aria-live="polite">{speaking ? "Speaking Korean" : ""}</span>
    </button>
  );
}
