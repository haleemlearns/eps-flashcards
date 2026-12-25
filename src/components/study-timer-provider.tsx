"use client";

import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState, type ReactNode } from "react";
import { usePathname } from "next/navigation";
import {
  bucketForPathname,
  DEFAULT_TIMER_SETTINGS,
  EMPTY_STUDY_LOG,
  loadStudyLog,
  loadTimerSettings,
  loadTimerSnapshot,
  normalizeTimerSettings,
  phaseAfterCompletion,
  phaseAfterSkip,
  phaseDurationMs,
  recordPomodoro,
  recordStudySeconds,
  saveStudyLog,
  saveTimerSettings,
  saveTimerSnapshot,
  type StudyLog,
  type TimerPhase,
  type TimerSettings,
  type TimerSnapshot,
  type TimerStatus,
} from "@/lib/study-time";
import { localDayKey } from "@/lib/progress-storage";

export interface StudyTimerContextValue {
  hydrated: boolean;
  settings: TimerSettings;
  updateSettings: (patch: Partial<TimerSettings>) => void;
  phase: TimerPhase;
  status: TimerStatus;
  remainingMs: number;
  totalMs: number;
  cycleCompleted: number;
  currentBucket: string;
  todaySeconds: number;
  todayPomodoros: number;
  log: StudyLog;
  start: () => void;
  pause: () => void;
  reset: () => void;
  skip: () => void;
}

const StudyTimerContext = createContext<StudyTimerContextValue | null>(null);

function initialSnapshot(settings: TimerSettings): TimerSnapshot {
  const totalMs = phaseDurationMs(settings, "study");
  return { phase: "study", status: "idle", endsAt: null, remainingMs: totalMs, totalMs, cycleCompleted: 0 };
}

function tone(context: AudioContext, frequency: number, delaySeconds: number) {
  const startAt = context.currentTime + delaySeconds;
  const oscillator = context.createOscillator();
  const gain = context.createGain();
  oscillator.type = "sine";
  oscillator.frequency.value = frequency;
  gain.gain.setValueAtTime(0.0001, startAt);
  gain.gain.exponentialRampToValueAtTime(0.16, startAt + 0.02);
  gain.gain.exponentialRampToValueAtTime(0.0001, startAt + 0.22);
  oscillator.connect(gain);
  gain.connect(context.destination);
  oscillator.start(startAt);
  oscillator.stop(startAt + 0.3);
}

export function StudyTimerProvider({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [settings, setSettings] = useState<TimerSettings>(DEFAULT_TIMER_SETTINGS);
  const [log, setLog] = useState<StudyLog>(EMPTY_STUDY_LOG);
  const [snapshot, setSnapshot] = useState<TimerSnapshot>(() => initialSnapshot(DEFAULT_TIMER_SETTINGS));
  const [displayMs, setDisplayMs] = useState(() => phaseDurationMs(DEFAULT_TIMER_SETTINGS, "study"));
  const [hydrated, setHydrated] = useState(false);

  const settingsRef = useRef(settings);
  const snapshotRef = useRef(snapshot);
  const pathnameRef = useRef<string | null>(pathname);
  const pendingSecondsRef = useRef(0);
  const lastTickRef = useRef(0);
  const transitionLockRef = useRef(false);
  const audioContextRef = useRef<AudioContext | null>(null);
  const originalTitleRef = useRef<string | null>(null);

  useEffect(() => {
    settingsRef.current = settings;
  }, [settings]);

  useEffect(() => {
    snapshotRef.current = snapshot;
    transitionLockRef.current = false;
  }, [snapshot]);

  useEffect(() => {
    pathnameRef.current = pathname;
  }, [pathname]);

  // Hydrate from browser storage after first paint (server renders safe defaults).
  /* eslint-disable react-hooks/set-state-in-effect -- this client-only timer state is unavailable during SSR. */
  useEffect(() => {
    const loadedSettings = loadTimerSettings();
    setSettings(loadedSettings);
    settingsRef.current = loadedSettings;
    setLog(loadStudyLog());
    const loadedSnapshot = loadTimerSnapshot(loadedSettings);
    if (loadedSnapshot) {
      setSnapshot(loadedSnapshot);
      snapshotRef.current = loadedSnapshot;
      setDisplayMs(loadedSnapshot.status === "running" ? Math.max(0, loadedSnapshot.remainingMs) : loadedSnapshot.remainingMs);
    } else {
      const fresh = initialSnapshot(loadedSettings);
      setDisplayMs(fresh.remainingMs);
    }
    setHydrated(true);
  }, []);
  /* eslint-enable react-hooks/set-state-in-effect */

  useEffect(() => {
    if (hydrated) saveTimerSettings(settings);
  }, [hydrated, settings]);

  useEffect(() => {
    if (hydrated) saveStudyLog(log);
  }, [hydrated, log]);

  useEffect(() => {
    if (hydrated) saveTimerSnapshot(snapshot);
  }, [hydrated, snapshot]);

  const addStudySeconds = useCallback((seconds: number) => {
    const bucket = bucketForPathname(pathnameRef.current);
    const dayKey = localDayKey();
    setLog((previous) => recordStudySeconds(previous, dayKey, bucket, seconds));
  }, []);

  const flushPending = useCallback(() => {
    const whole = Math.floor(pendingSecondsRef.current);
    pendingSecondsRef.current = 0;
    if (whole > 0) addStudySeconds(whole);
  }, [addStudySeconds]);

  const ensureAudio = useCallback(() => {
    try {
      if (!audioContextRef.current) {
        const AudioConstructor = window.AudioContext
          ?? (window as unknown as { webkitAudioContext?: typeof AudioContext }).webkitAudioContext;
        if (AudioConstructor) audioContextRef.current = new AudioConstructor();
      }
      void audioContextRef.current?.resume();
    } catch {
      // Sound is a nice-to-have; timing keeps working without it.
    }
  }, []);

  const setAlertTitle = useCallback((text: string) => {
    if (originalTitleRef.current === null) originalTitleRef.current = document.title;
    document.title = text;
  }, []);

  const clearAlertTitle = useCallback(() => {
    if (originalTitleRef.current !== null) document.title = originalTitleRef.current;
  }, []);

  const announcePhaseEnd = useCallback((nextPhase: TimerPhase) => {
    if (settingsRef.current.soundOn) {
      ensureAudio();
      const context = audioContextRef.current;
      if (context) {
        if (nextPhase === "study") {
          tone(context, 659, 0);
          tone(context, 880, 0.18);
        } else {
          tone(context, 880, 0);
          tone(context, 659, 0.18);
        }
      }
    }
    try {
      navigator.vibrate?.(nextPhase === "study" ? [120, 70, 120] : 220);
    } catch {
      // Vibration is only available on some mobile browsers.
    }
    setAlertTitle(nextPhase === "study" ? "📚 Back to study · EPS TOPIK in Tamil" : "☕ Break time · EPS TOPIK in Tamil");
  }, [ensureAudio, setAlertTitle]);

  const finishPhase = useCallback((skipped: boolean) => {
    if (transitionLockRef.current) return;
    transitionLockRef.current = true;
    const current = snapshotRef.current;
    const currentSettings = settingsRef.current;
    const now = Date.now();
    const transition = skipped
      ? phaseAfterSkip(currentSettings, current.phase, current.cycleCompleted)
      : phaseAfterCompletion(currentSettings, current.phase, current.cycleCompleted);
    if (!skipped && transition.completedStudy) {
      const dayKey = localDayKey(new Date(now));
      setLog((previous) => recordPomodoro(previous, dayKey));
    }
    pendingSecondsRef.current = 0;
    const totalMs = phaseDurationMs(currentSettings, transition.nextPhase);
    const autoStart = transition.nextPhase === "study" ? currentSettings.autoStartStudy : currentSettings.autoStartBreak;
    const nextSnapshot: TimerSnapshot = {
      phase: transition.nextPhase,
      status: autoStart ? "running" : "idle",
      endsAt: autoStart ? now + totalMs : null,
      remainingMs: totalMs,
      totalMs,
      cycleCompleted: transition.nextCycleCompleted,
    };
    snapshotRef.current = nextSnapshot;
    setSnapshot(nextSnapshot);
    setDisplayMs(totalMs);
    lastTickRef.current = now;
    if (!skipped) announcePhaseEnd(transition.nextPhase);
  }, [announcePhaseEnd]);

  const runTick = useCallback(() => {
    const current = snapshotRef.current;
    if (current.status !== "running" || current.endsAt === null || transitionLockRef.current) return;
    const now = Date.now();
    const remaining = current.endsAt - now;
    const deltaMs = Math.max(0, now - lastTickRef.current);
    lastTickRef.current = now;
    if (current.phase === "study" && deltaMs > 0) {
      // Never credit time beyond the moment the phase actually ended.
      const creditMs = Math.max(0, deltaMs - Math.max(0, -remaining));
      if (creditMs > 0) {
        pendingSecondsRef.current += creditMs / 1000;
        const whole = Math.floor(pendingSecondsRef.current);
        if (whole > 0) {
          pendingSecondsRef.current -= whole;
          addStudySeconds(whole);
        }
      }
    }
    if (remaining <= 0) finishPhase(false);
    else setDisplayMs(remaining);
  }, [addStudySeconds, finishPhase]);

  useEffect(() => {
    if (!hydrated || snapshot.status !== "running" || snapshot.endsAt === null) return;
    lastTickRef.current = Date.now();
    const intervalId = window.setInterval(runTick, 200);
    const handleVisibility = () => {
      if (document.visibilityState === "visible") runTick();
    };
    document.addEventListener("visibilitychange", handleVisibility);
    return () => {
      window.clearInterval(intervalId);
      document.removeEventListener("visibilitychange", handleVisibility);
    };
  }, [hydrated, snapshot.status, snapshot.endsAt, snapshot.phase, runTick]);

  const start = useCallback(() => {
    clearAlertTitle();
    ensureAudio();
    setSnapshot((previous) => {
      if (previous.status === "running") return previous;
      const remaining = previous.status === "paused" ? previous.remainingMs : previous.totalMs;
      const nextSnapshot: TimerSnapshot = { ...previous, status: "running", endsAt: Date.now() + remaining, remainingMs: remaining };
      snapshotRef.current = nextSnapshot;
      lastTickRef.current = Date.now();
      return nextSnapshot;
    });
  }, [clearAlertTitle, ensureAudio]);

  const pause = useCallback(() => {
    clearAlertTitle();
    const current = snapshotRef.current;
    if (current.status !== "running" || current.endsAt === null) return;
    const remaining = current.endsAt - Date.now();
    if (remaining <= 0) {
      finishPhase(false);
      return;
    }
    flushPending();
    const nextSnapshot: TimerSnapshot = { ...current, status: "paused", endsAt: null, remainingMs: remaining };
    snapshotRef.current = nextSnapshot;
    setSnapshot(nextSnapshot);
    setDisplayMs(remaining);
  }, [clearAlertTitle, finishPhase, flushPending]);

  const reset = useCallback(() => {
    clearAlertTitle();
    const current = snapshotRef.current;
    if (current.phase === "study" && current.status === "running") flushPending();
    const totalMs = phaseDurationMs(settingsRef.current, current.phase);
    const nextSnapshot: TimerSnapshot = { ...current, status: "idle", endsAt: null, remainingMs: totalMs, totalMs };
    snapshotRef.current = nextSnapshot;
    setSnapshot(nextSnapshot);
    setDisplayMs(totalMs);
  }, [clearAlertTitle, flushPending]);

  const skip = useCallback(() => {
    clearAlertTitle();
    const current = snapshotRef.current;
    if (current.status === "idle") return;
    if (current.phase === "study" && current.status === "running") flushPending();
    finishPhase(true);
  }, [clearAlertTitle, finishPhase, flushPending]);

  const updateSettings = useCallback((patch: Partial<TimerSettings>) => {
    const nextSettings = normalizeTimerSettings({ ...settingsRef.current, ...patch });
    settingsRef.current = nextSettings;
    setSettings(nextSettings);
    const current = snapshotRef.current;
    if (current.status === "idle") {
      const totalMs = phaseDurationMs(nextSettings, current.phase);
      const nextSnapshot = { ...current, totalMs, remainingMs: totalMs };
      snapshotRef.current = nextSnapshot;
      setSnapshot(nextSnapshot);
      setDisplayMs(totalMs);
    } else if (current.status === "paused") {
      const totalMs = phaseDurationMs(nextSettings, current.phase);
      const remainingMs = Math.min(current.remainingMs, totalMs);
      const nextSnapshot = { ...current, totalMs, remainingMs };
      snapshotRef.current = nextSnapshot;
      setSnapshot(nextSnapshot);
      setDisplayMs(remainingMs);
    }
    // While running, changed lengths apply from the next phase.
  }, []);

  const todayKey = localDayKey();
  const todayRecord = log.days[todayKey];
  const value = useMemo<StudyTimerContextValue>(() => ({
    hydrated,
    settings,
    updateSettings,
    phase: snapshot.phase,
    status: snapshot.status,
    remainingMs: snapshot.status === "running" ? displayMs : snapshot.remainingMs,
    totalMs: snapshot.totalMs,
    cycleCompleted: snapshot.cycleCompleted,
    currentBucket: bucketForPathname(pathname),
    todaySeconds: todayRecord?.totalSeconds ?? 0,
    todayPomodoros: todayRecord?.pomodoros ?? 0,
    log,
    start,
    pause,
    reset,
    skip,
  }), [hydrated, settings, updateSettings, snapshot, displayMs, pathname, todayRecord, log, start, pause, reset, skip]);

  return <StudyTimerContext.Provider value={value}>{children}</StudyTimerContext.Provider>;
}

export function useStudyTimer() {
  const context = useContext(StudyTimerContext);
  if (!context) throw new Error("useStudyTimer must be used within StudyTimerProvider.");
  return context;
}
