"use client";

import { AudioLines, Pause, Play, ListMusic } from "lucide-react";
import { useKoreanSpeech } from "@/components/korean-speech-provider";
import { cn } from "@/lib/utils";
import type { KoreanSpeechItem } from "@/lib/korean-speech";

export function KoreanListenAllButton({ items, sessionId, label = "Listen to all Korean text", className }: { items: KoreanSpeechItem[]; sessionId: string; label?: string; className?: string }) {
  const speech = useKoreanSpeech();
  const speakableItems = items.filter((item) => item.text.trim());
  const isSession = speech.snapshot.sessionId === sessionId;
  const status = isSession ? speech.snapshot.status : "idle";
  const atEnd = isSession && speech.snapshot.queueIndex >= speech.snapshot.queueLength;

  const handleClick = () => {
    if (status === "speaking") {
      speech.pause();
      return;
    }
    if (status === "paused") {
      speech.resume();
      return;
    }
    if (isSession && speech.snapshot.queueMode && !atEnd) {
      speech.next();
      return;
    }
    speech.playQueue(speakableItems, { sessionId });
  };

  const action = status === "speaking" ? "Pause" : status === "paused" ? "Resume" : "Listen to all";
  return (
    <button
      type="button"
      className={cn("listen-all-button clay-button clay-button-soft", status === "speaking" && "is-speaking", className)}
      onClick={handleClick}
      disabled={!speech.supported || !speakableItems.length}
      aria-label={`${action}: ${label}`}
      aria-pressed={status === "speaking"}
      title={speech.voiceFallbackMessage ?? "Browser-generated Korean speech; not original textbook audio."}
    >
      {status === "speaking" ? <Pause size={15} /> : status === "paused" ? <Play size={15} /> : isSession && speech.snapshot.queueMode ? <AudioLines size={15} /> : <ListMusic size={15} />}
      <span>{status === "speaking" ? "Pause" : status === "paused" ? "Resume" : isSession && speech.snapshot.queueMode && !atEnd ? "Continue listening" : "Listen to all"}</span>
      {isSession && speech.snapshot.queueLength > 1 && <small>{speech.snapshot.queueIndex} / {speech.snapshot.queueLength}</small>}
    </button>
  );
}
