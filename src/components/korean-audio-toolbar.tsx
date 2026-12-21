"use client";

import { AudioLines, ChevronDown, CircleAlert, FastForward, Pause, Play, Rewind, RotateCcw, Settings2, Volume2, VolumeX } from "lucide-react";
import { KOREAN_SPEECH_SPEEDS, type KoreanSpeechSpeed } from "@/lib/korean-speech";
import { useKoreanSpeech } from "@/components/korean-speech-provider";

function formatSpeed(speed: KoreanSpeechSpeed) {
  return `${speed.toFixed(speed % 1 ? 2 : 1).replace(/0+$/u, "").replace(/\.$/u, "")}×`;
}

export function KoreanAudioToolbar() {
  const speech = useKoreanSpeech();
  const { snapshot } = speech;
  const hasQueue = snapshot.queueLength > 0;
  const statusText = !speech.supported
    ? "Browser speech synthesis is not supported."
    : snapshot.status === "speaking"
      ? `Speaking Korean${snapshot.queueLength > 1 ? ` · sentence ${snapshot.queueIndex} of ${snapshot.queueLength}` : ""}`
      : snapshot.status === "paused"
        ? `Paused${snapshot.queueLength > 1 ? ` · sentence ${snapshot.queueIndex} of ${snapshot.queueLength}` : " · Korean speech"}`
        : snapshot.error ?? "Ready for Korean speech";

  return (
    <details className="korean-audio-toolbar">
      <summary aria-label="Open Korean speech settings" title="Korean voice and playback settings">
        <Volume2 size={16} /><span>Audio</span><ChevronDown size={13} />
      </summary>
      <div className="korean-audio-toolbar-panel" role="region" aria-label="Korean speech controls">
        <div className="speech-toolbar-heading"><span className="speech-toolbar-icon"><Settings2 size={16} /></span><div><strong>Korean voice</strong><small>Browser-generated TTS · not textbook audio</small></div></div>
        <div className="speech-current-status" role="status" aria-live="polite">
          {snapshot.status === "speaking" ? <AudioLines size={14} /> : speech.voiceFallbackMessage ? <CircleAlert size={14} /> : <Volume2 size={14} />}
          <span>{statusText}</span>
        </div>
        {hasQueue && snapshot.activeText && <p className="speech-current-sentence" lang="ko">{snapshot.activeText}</p>}
        {snapshot.error && <p className="speech-error" role="alert">{snapshot.error}</p>}
        {!speech.supported ? <p className="speech-fallback-message"><VolumeX size={14} /> Browser speech synthesis is unavailable. Original textbook audio is not included in the supplied Chapter 1 PDF.</p> : (
          <>
            <label className="speech-setting-row"><span>Voice</span>
              <select value={speech.selectedVoice?.voiceURI ?? ""} onChange={(event) => speech.setSelectedVoiceURI(event.target.value)} disabled={!speech.koreanVoices.length} aria-label="Choose an available Korean voice">
                {speech.koreanVoices.length ? speech.koreanVoices.map((voice) => <option value={voice.voiceURI} key={voice.voiceURI}>{voice.name} · {voice.lang}</option>) : <option value="">No Korean voice available</option>}
              </select>
            </label>
            <label className="speech-setting-row"><span>Default speed</span>
              <select value={speech.defaultSpeed} onChange={(event) => speech.setDefaultSpeed(Number(event.target.value) as KoreanSpeechSpeed)} aria-label="Choose default Korean speech speed">
                {KOREAN_SPEECH_SPEEDS.map((speed) => <option value={speed} key={speed}>{formatSpeed(speed)}{speed === 1 ? " · Normal" : ""}</option>)}
              </select>
            </label>
            <label className="speech-autoplay-setting"><input type="checkbox" checked={speech.autoPlayNext} onChange={(event) => speech.setAutoPlayNext(event.target.checked)} /><span>Auto-play each next Korean sentence</span></label>
          </>
        )}
        {speech.voiceFallbackMessage && speech.supported && <p className="speech-fallback-message"><CircleAlert size={14} /> {speech.voiceFallbackMessage}</p>}
        <div className="speech-toolbar-controls" aria-label="Current speech playback">
          <button type="button" onClick={speech.previous} disabled={!hasQueue} aria-label="Previous sentence" title="Previous sentence"><Rewind size={15} /></button>
          <button type="button" onClick={snapshot.status === "paused" ? speech.resume : speech.pause} disabled={!hasQueue || snapshot.status === "idle"} aria-label={snapshot.status === "paused" ? "Resume speech" : "Pause speech"} title={snapshot.status === "paused" ? "Resume" : "Pause"}>{snapshot.status === "paused" ? <Play size={15} /> : <Pause size={15} />}</button>
          <button type="button" onClick={speech.replay} disabled={!hasQueue} aria-label="Replay current sentence" title="Replay current sentence"><RotateCcw size={15} /></button>
          <button type="button" onClick={speech.next} disabled={!hasQueue || !snapshot.queueMode || snapshot.queueIndex >= snapshot.queueLength} aria-label="Next sentence" title="Next sentence"><FastForward size={15} /></button>
          <button type="button" onClick={speech.stop} disabled={!hasQueue} aria-label="Stop speech" title="Stop speech"><VolumeX size={15} /></button>
        </div>
        <p className="speech-source-note">All playback here is computer-generated Korean speech. It does not replace unavailable original textbook recordings.</p>
      </div>
    </details>
  );
}
