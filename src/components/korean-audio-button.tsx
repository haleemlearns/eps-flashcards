"use client";

import { AudioLines, Pause, Play, Volume2 } from "lucide-react";
import { useKoreanSpeech } from "@/components/korean-speech-provider";
import { cn } from "@/lib/utils";

type Props = {
  text: string;
  label?: string;
  playbackId?: string;
  size?: "small" | "normal";
  speed?: 0.5 | 0.75 | 1 | 1.25;
  className?: string;
};

export function KoreanAudioButton({ text, label, playbackId, size = "normal", speed, className }: Props) {
  const speech = useKoreanSpeech();
  const id = playbackId ?? `korean-text:${text}`;
  const isCurrent = speech.isCurrent(id);
  const status = isCurrent ? speech.snapshot.status : "idle";
  const title = !speech.supported
    ? "Browser speech synthesis is not supported. Original textbook audio is not included."
    : speech.voiceFallbackMessage
      ? `${speech.voiceFallbackMessage} Original textbook audio is not included.`
      : `Browser-generated Korean speech using ${speech.selectedVoice?.name ?? "the selected Korean voice"}; not original textbook audio.`;
  const actionLabel = status === "speaking" ? "Pause" : status === "paused" ? "Resume" : isCurrent && speech.snapshot.queueMode ? "Replay" : "Play";

  const handleClick = () => {
    if (status === "speaking") speech.pause();
    else if (status === "paused") speech.resume();
    else if (isCurrent && speech.snapshot.queueMode) speech.replay();
    else speech.speak(text, { id, label: label ?? text, speed });
  };

  return (
    <button
      type="button"
      onClick={handleClick}
      disabled={!speech.supported || !text.trim()}
      className={cn("clay-icon-button audio-button", size === "small" && "audio-button-small", status === "speaking" && "is-speaking", status === "paused" && "is-paused", className)}
      aria-label={`${actionLabel} browser-generated Korean speech (not textbook audio): ${label ?? text}`}
      aria-pressed={status === "speaking"}
      title={title}
    >
      {status === "speaking" ? <Pause size={size === "small" ? 14 : 17} /> : status === "paused" ? <Play size={size === "small" ? 14 : 17} /> : status === "idle" && speech.snapshot.activeId === id && speech.snapshot.queueMode ? <AudioLines size={size === "small" ? 15 : 18} /> : <Volume2 size={size === "small" ? 15 : 18} />}
      <span className="sr-only" aria-live="polite">{status === "speaking" ? "Speaking Korean" : status === "paused" ? "Korean speech paused" : ""}</span>
    </button>
  );
}
