"use client";

import { useKoreanSpeech } from "@/components/korean-speech-provider";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { cn } from "@/lib/utils";

export function KoreanText({ text, id, label, className, audioSize = "small", showAudioButton = true }: { text: string; id: string; label?: string; className?: string; audioSize?: "small" | "normal"; showAudioButton?: boolean }) {
  const speech = useKoreanSpeech();
  if (!text.trim()) return null;
  const isCurrent = speech.isCurrent(id);
  const status = isCurrent ? speech.snapshot.status : "idle";
  const accessibleLabel = label ?? text;
  const speakText = () => {
    if (!speech.supported) return;
    if (status === "speaking") speech.pause();
    else if (status === "paused") speech.resume();
    else speech.speak(text, { id, label: accessibleLabel });
  };
  const activateFromKeyboard = (event: React.KeyboardEvent<HTMLSpanElement>) => {
    if (event.key !== "Enter" && event.key !== " ") return;
    event.preventDefault();
    event.stopPropagation();
    speakText();
  };

  return (
    <span className={cn("korean-audio-line", isCurrent && "is-speech-current")} data-speech-active={isCurrent ? "true" : undefined}>
      <span
        className={cn("korean-audio-text", className)}
        lang="ko"
        role="button"
        tabIndex={speech.supported ? 0 : -1}
        aria-disabled={!speech.supported}
        aria-pressed={status === "speaking"}
        aria-label={`${status === "speaking" ? "Pause" : status === "paused" ? "Resume" : "Play"} browser-generated Korean speech (not textbook audio): ${accessibleLabel}`}
        title={speech.voiceFallbackMessage ?? "Tap to hear browser-generated Korean speech; not original textbook audio."}
        onClick={(event) => { event.preventDefault(); event.stopPropagation(); speakText(); }}
        onKeyDown={activateFromKeyboard}
      >
        {text}
      </span>
      {showAudioButton && <KoreanAudioButton text={text} playbackId={id} label={accessibleLabel} size={audioSize} />}
    </span>
  );
}
