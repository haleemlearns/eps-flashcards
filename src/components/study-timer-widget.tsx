"use client";

import { useEffect, useRef, useState } from "react";
import { BookOpen, Coffee, Pause, Play, RotateCcw, SkipForward, X } from "lucide-react";
import { useStudyTimer } from "@/components/study-timer-provider";
import {
  bucketLabel,
  formatClock,
  formatDuration,
  type TimerPhase,
  type TimerSettings,
} from "@/lib/study-time";
import { cn } from "@/lib/utils";

function phaseLabel(phase: TimerPhase) {
  return phase === "study" ? "Focus time" : phase === "longBreak" ? "Long break" : "Break time";
}

function NumberStepper({
  label,
  value,
  min,
  max,
  step = 1,
  suffix,
  onChange,
}: {
  label: string;
  value: number;
  min: number;
  max: number;
  step?: number;
  suffix?: string;
  onChange: (next: number) => void;
}) {
  const clamp = (candidate: number) => Math.max(min, Math.min(max, candidate));
  const handleInput = (raw: string) => {
    const parsed = Number.parseInt(raw, 10);
    if (Number.isFinite(parsed)) onChange(clamp(parsed));
  };
  return (
    <div className="study-timer-setting-row">
      <span className="study-timer-setting-label">{label}</span>
      <div className="study-timer-stepper">
        <button type="button" className="timer-step-button" aria-label={`Decrease ${label}`} disabled={value <= min} onClick={() => onChange(clamp(value - step))}>−</button>
        <input
          type="number"
          inputMode="numeric"
          className="timer-number-input"
          aria-label={label}
          value={value}
          min={min}
          max={max}
          onChange={(event) => handleInput(event.currentTarget.value)}
        />
        {suffix && <span className="study-timer-setting-suffix">{suffix}</span>}
        <button type="button" className="timer-step-button" aria-label={`Increase ${label}`} disabled={value >= max} onClick={() => onChange(clamp(value + step))}>+</button>
      </div>
    </div>
  );
}

function ToggleRow({
  label,
  hint,
  checked,
  onChange,
}: {
  label: string;
  hint: string;
  checked: boolean;
  onChange: (next: boolean) => void;
}) {
  return (
    <div className="study-timer-setting-row">
      <span className="study-timer-setting-label">{label}<small>{hint}</small></span>
      <button
        type="button"
        role="switch"
        aria-checked={checked}
        aria-label={label}
        className={cn("study-timer-toggle", checked && "is-on")}
        onClick={() => onChange(!checked)}
      >
        <span className="study-timer-toggle-knob" />
      </button>
    </div>
  );
}

export function StudyTimerWidget() {
  const timer = useStudyTimer();
  const [open, setOpen] = useState(false);
  const rootRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!open) return;
    const handleKey = (event: KeyboardEvent) => {
      if (event.key === "Escape") setOpen(false);
    };
    const handlePointer = (event: PointerEvent) => {
      if (rootRef.current && !rootRef.current.contains(event.target as Node)) setOpen(false);
    };
    document.addEventListener("keydown", handleKey);
    document.addEventListener("pointerdown", handlePointer);
    return () => {
      document.removeEventListener("keydown", handleKey);
      document.removeEventListener("pointerdown", handlePointer);
    };
  }, [open]);

  const { settings, phase, status } = timer;
  const clock = formatClock(timer.remainingMs);
  const progress = timer.totalMs > 0 ? Math.max(0, Math.min(1, 1 - timer.remainingMs / timer.totalMs)) : 0;
  const PhaseIcon = phase === "study" ? BookOpen : Coffee;
  const isBreak = phase !== "study";
  const sessionsTotal = Math.max(1, settings.sessionsBeforeLongBreak);
  const update = (patch: Partial<TimerSettings>) => timer.updateSettings(patch);

  return (
    <div className="study-timer-widget" ref={rootRef}>
      {open && (
        <section className="study-timer-panel" aria-label="Study timer controls">
          <div className="study-timer-panel-head">
            <span className={cn("study-timer-phase-badge", isBreak && "is-break")}>
              <PhaseIcon size={14} /> {phaseLabel(phase)}
            </span>
            <button type="button" className="clay-icon-button study-timer-close" onClick={() => setOpen(false)} aria-label="Close study timer">
              <X size={16} />
            </button>
          </div>

          <div className="study-timer-clock" aria-hidden="true">{clock}</div>
          <p className="sr-only" role="status">
            {phaseLabel(phase)}, {clock} remaining{status === "paused" ? ", paused" : status === "running" ? ", running" : ""}.
          </p>
          <div className={cn("study-timer-progress", isBreak && "is-break")} aria-hidden="true">
            <span style={{ width: `${progress * 100}%` }} />
          </div>

          <div className="study-timer-meta">
            <span className="study-timer-dots" aria-hidden="true">
              {Array.from({ length: sessionsTotal }, (_, index) => (
                <span key={index} className={cn(index < timer.cycleCompleted && "is-filled")} />
              ))}
            </span>
            <span>
              {phase === "longBreak"
                ? "Long break — cycle complete!"
                : `${timer.cycleCompleted} of ${sessionsTotal} focus sessions in this cycle`}
            </span>
          </div>

          {phase === "study" ? (
            <p className="study-timer-counting">
              {status === "running" && <span className="study-timer-live-dot" aria-hidden="true" />}
              Counting now: <strong>{bucketLabel(timer.currentBucket)}</strong>
            </p>
          ) : (
            <p className="study-timer-counting">Break time is not counted as study time.</p>
          )}
          <p className="study-timer-today">
            Today so far: <strong>{formatDuration(timer.todaySeconds)}</strong> · {timer.todayPomodoros} {timer.todayPomodoros === 1 ? "session" : "sessions"} done
          </p>

          <div className="study-timer-controls">
            {status === "running" ? (
              <button type="button" className="clay-button clay-button-primary study-timer-main-button" onClick={timer.pause}>
                <Pause size={16} /> Pause
              </button>
            ) : (
              <button type="button" className="clay-button clay-button-primary study-timer-main-button" onClick={timer.start}>
                <Play size={16} /> {status === "paused" ? "Resume" : phase === "study" ? "Start focus" : "Start break"}
              </button>
            )}
            <button type="button" className="clay-button clay-button-outline study-timer-control-button" onClick={timer.skip} disabled={status === "idle"} aria-label="Skip to next phase">
              <SkipForward size={15} /> Skip
            </button>
            <button
              type="button"
              className="clay-button clay-button-outline study-timer-control-button"
              onClick={timer.reset}
              disabled={status === "idle" && timer.remainingMs >= timer.totalMs}
              aria-label="Reset this phase"
            >
              <RotateCcw size={15} /> Reset
            </button>
          </div>

          <div className="study-timer-settings">
            <div className="study-timer-settings-title">Timer lengths</div>
            <NumberStepper label="Focus" suffix="min" value={settings.studyMinutes} min={1} max={240} onChange={(value) => update({ studyMinutes: value })} />
            <NumberStepper label="Break" suffix="min" value={settings.breakMinutes} min={1} max={60} onChange={(value) => update({ breakMinutes: value })} />
            <NumberStepper label="Long break" suffix="min" value={settings.longBreakMinutes} min={1} max={90} onChange={(value) => update({ longBreakMinutes: value })} />
            <NumberStepper label="Sessions before long break" value={settings.sessionsBeforeLongBreak} min={1} max={12} onChange={(value) => update({ sessionsBeforeLongBreak: value })} />
            <NumberStepper label="Daily goal" suffix={settings.dailyGoalMinutes === 0 ? "off" : "min"} value={settings.dailyGoalMinutes} min={0} max={1440} step={5} onChange={(value) => update({ dailyGoalMinutes: value })} />
            <ToggleRow label="Sound" hint="Beep when a phase ends" checked={settings.soundOn} onChange={(value) => update({ soundOn: value })} />
            <ToggleRow label="Auto-start breaks" hint="Break begins right after focus" checked={settings.autoStartBreak} onChange={(value) => update({ autoStartBreak: value })} />
            <ToggleRow label="Auto-start focus" hint="Focus begins right after a break" checked={settings.autoStartStudy} onChange={(value) => update({ autoStartStudy: value })} />
            {status === "running" && <p className="study-timer-settings-note">Length changes apply from the next phase.</p>}
          </div>
        </section>
      )}

      <button
        type="button"
        className={cn("study-timer-pill", isBreak && "is-break", status === "running" && "is-running")}
        onClick={() => setOpen((value) => !value)}
        aria-expanded={open}
        aria-label={`Study timer: ${phaseLabel(phase)}, ${clock} remaining${status === "paused" ? ", paused" : ""}. Activate to open controls.`}
      >
        <PhaseIcon size={16} />
        <span className="study-timer-pill-label">{phase === "study" ? "Focus" : "Break"}</span>
        <span className="study-timer-pill-time">{clock}</span>
        {status === "running" && <span className="study-timer-live-dot" aria-hidden="true" />}
        {status === "paused" && <span className="study-timer-pill-state">Paused</span>}
      </button>
    </div>
  );
}
