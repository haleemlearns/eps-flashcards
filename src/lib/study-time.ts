import { STORAGE_KEYS } from "./storage-keys";
import { localDayKey } from "./progress-storage";

export type TimerPhase = "study" | "break" | "longBreak";
export type TimerStatus = "idle" | "running" | "paused";

export interface TimerSettings {
  studyMinutes: number;
  breakMinutes: number;
  longBreakMinutes: number;
  sessionsBeforeLongBreak: number;
  dailyGoalMinutes: number;
  autoStartBreak: boolean;
  autoStartStudy: boolean;
  soundOn: boolean;
}

export interface StudyDayRecord {
  totalSeconds: number;
  pomodoros: number;
  buckets: Record<string, number>;
}

export interface StudyLog {
  days: Record<string, StudyDayRecord>;
}

export interface TimerSnapshot {
  phase: TimerPhase;
  status: TimerStatus;
  endsAt: number | null;
  remainingMs: number;
  totalMs: number;
  cycleCompleted: number;
}

export interface PhaseTransition {
  nextPhase: TimerPhase;
  nextCycleCompleted: number;
  completedStudy: boolean;
}

export const DEFAULT_TIMER_SETTINGS: TimerSettings = {
  studyMinutes: 25,
  breakMinutes: 5,
  longBreakMinutes: 15,
  sessionsBeforeLongBreak: 4,
  dailyGoalMinutes: 60,
  autoStartBreak: true,
  autoStartStudy: false,
  soundOn: true,
};

export const EMPTY_STUDY_LOG: StudyLog = { days: {} };

const DAY_KEY_PATTERN = /^\d{4}-\d{2}-\d{2}$/;
const CHAPTER_BUCKET_PATTERN = /^chapter-(\d{1,2})$/;
const KNOWN_BUCKETS = new Set(["general", "practice", "exam", "revision", "vocabulary"]);
const MAX_DAY_SECONDS = 2 * 86_400;

function isRecord(value: unknown): value is Record<string, unknown> {
  return Boolean(value && typeof value === "object" && !Array.isArray(value));
}

function clampInt(value: unknown, min: number, max: number, fallback: number) {
  return typeof value === "number" && Number.isFinite(value)
    ? Math.max(min, Math.min(max, Math.round(value)))
    : fallback;
}

function clampSeconds(value: unknown, max: number) {
  return typeof value === "number" && Number.isFinite(value)
    ? Math.max(0, Math.min(max, Math.floor(value)))
    : 0;
}

export function isValidDayKey(value: unknown): value is string {
  if (typeof value !== "string" || !DAY_KEY_PATTERN.test(value)) return false;
  const [year, month, day] = value.split("-").map(Number);
  return month >= 1 && month <= 12 && day >= 1 && day <= 31 && year >= 1970 && year <= 2100;
}

export function isChapterBucket(bucket: string): number | null {
  const match = CHAPTER_BUCKET_PATTERN.exec(bucket);
  if (!match) return null;
  const chapter = Number(match[1]);
  return chapter >= 1 && chapter <= 60 ? chapter : null;
}

export function isValidBucket(bucket: unknown): bucket is string {
  return typeof bucket === "string" && (KNOWN_BUCKETS.has(bucket) || isChapterBucket(bucket) !== null);
}

/** Which study bucket the current page belongs to (automatic chapter tracking). */
export function bucketForPathname(pathname: string | null | undefined): string {
  if (!pathname) return "general";
  const chapterMatch = /^\/chapters\/(\d+)(?:\/|$)/.exec(pathname);
  if (chapterMatch) {
    const chapter = Number(chapterMatch[1]);
    if (chapter >= 1 && chapter <= 60) return `chapter-${chapter}`;
  }
  if (pathname.startsWith("/practice")) return "practice";
  if (pathname.startsWith("/exam")) return "exam";
  if (pathname.startsWith("/revision")) return "revision";
  if (pathname.startsWith("/vocabulary")) return "vocabulary";
  return "general";
}

export function bucketLabel(bucket: string): string {
  const chapter = isChapterBucket(bucket);
  if (chapter !== null) return `Chapter ${String(chapter).padStart(2, "0")}`;
  switch (bucket) {
    case "practice": return "Practice";
    case "exam": return "Exam mode";
    case "revision": return "Revision";
    case "vocabulary": return "Vocabulary library";
    default: return "General study";
  }
}

/** Day keys for the last `count` days ending at `todayKey`, oldest first. */
export function dayKeysBefore(todayKey: string, count: number): string[] {
  if (!isValidDayKey(todayKey) || count < 1) return [];
  const [year, month, day] = todayKey.split("-").map(Number);
  return Array.from({ length: count }, (_, index) => localDayKey(new Date(year, month - 1, day - (count - 1 - index))));
}

export function phaseDurationMs(settings: TimerSettings, phase: TimerPhase) {
  const minutes = phase === "study" ? settings.studyMinutes : phase === "longBreak" ? settings.longBreakMinutes : settings.breakMinutes;
  return Math.max(1, Math.round(minutes)) * 60_000;
}

export function phaseAfterCompletion(settings: TimerSettings, phase: TimerPhase, cycleCompleted: number): PhaseTransition {
  if (phase === "study") {
    const done = cycleCompleted + 1;
    return {
      nextPhase: done % Math.max(1, settings.sessionsBeforeLongBreak) === 0 ? "longBreak" : "break",
      nextCycleCompleted: done,
      completedStudy: true,
    };
  }
  if (phase === "longBreak") return { nextPhase: "study", nextCycleCompleted: 0, completedStudy: false };
  return { nextPhase: "study", nextCycleCompleted: cycleCompleted, completedStudy: false };
}

/** Skipping a phase never counts a focus session as completed. */
export function phaseAfterSkip(settings: TimerSettings, phase: TimerPhase, cycleCompleted: number): PhaseTransition {
  void settings;
  if (phase === "study") return { nextPhase: "break", nextCycleCompleted: cycleCompleted, completedStudy: false };
  if (phase === "longBreak") return { nextPhase: "study", nextCycleCompleted: 0, completedStudy: false };
  return { nextPhase: "study", nextCycleCompleted: cycleCompleted, completedStudy: false };
}

export function normalizeTimerSettings(value: unknown): TimerSettings {
  const raw = isRecord(value) ? value : {};
  const boolOr = (candidate: unknown, fallback: boolean) => (typeof candidate === "boolean" ? candidate : fallback);
  return {
    studyMinutes: clampInt(raw.studyMinutes, 1, 240, DEFAULT_TIMER_SETTINGS.studyMinutes),
    breakMinutes: clampInt(raw.breakMinutes, 1, 60, DEFAULT_TIMER_SETTINGS.breakMinutes),
    longBreakMinutes: clampInt(raw.longBreakMinutes, 1, 90, DEFAULT_TIMER_SETTINGS.longBreakMinutes),
    sessionsBeforeLongBreak: clampInt(raw.sessionsBeforeLongBreak, 1, 12, DEFAULT_TIMER_SETTINGS.sessionsBeforeLongBreak),
    dailyGoalMinutes: clampInt(raw.dailyGoalMinutes, 0, 1440, DEFAULT_TIMER_SETTINGS.dailyGoalMinutes),
    autoStartBreak: boolOr(raw.autoStartBreak, DEFAULT_TIMER_SETTINGS.autoStartBreak),
    autoStartStudy: boolOr(raw.autoStartStudy, DEFAULT_TIMER_SETTINGS.autoStartStudy),
    soundOn: boolOr(raw.soundOn, DEFAULT_TIMER_SETTINGS.soundOn),
  };
}

export function normalizeStudyLog(value: unknown): StudyLog {
  if (!isRecord(value) || !isRecord(value.days)) return { days: {} };
  const days: Record<string, StudyDayRecord> = {};
  for (const [dayKey, rawRecord] of Object.entries(value.days)) {
    if (!isValidDayKey(dayKey) || !isRecord(rawRecord)) continue;
    const buckets: Record<string, number> = {};
    if (isRecord(rawRecord.buckets)) {
      for (const [bucket, seconds] of Object.entries(rawRecord.buckets)) {
        if (!isValidBucket(bucket)) continue;
        const valueSeconds = clampSeconds(seconds, MAX_DAY_SECONDS);
        if (valueSeconds > 0) buckets[bucket] = valueSeconds;
      }
    }
    const bucketTotal = Object.values(buckets).reduce((sum, seconds) => sum + seconds, 0);
    const totalSeconds = Math.min(MAX_DAY_SECONDS, Math.max(clampSeconds(rawRecord.totalSeconds, MAX_DAY_SECONDS), bucketTotal));
    const pomodoros = clampInt(rawRecord.pomodoros, 0, 200, 0);
    if (totalSeconds > 0 || pomodoros > 0) days[dayKey] = { totalSeconds, pomodoros, buckets };
  }
  return { days };
}

export function recordStudySeconds(log: StudyLog, dayKey: string, bucket: string, seconds: number): StudyLog {
  const wholeSeconds = Math.floor(seconds);
  if (!Number.isFinite(wholeSeconds) || wholeSeconds <= 0 || !isValidDayKey(dayKey) || !isValidBucket(bucket)) return log;
  const previous = log.days[dayKey] ?? { totalSeconds: 0, pomodoros: 0, buckets: {} };
  const next: StudyDayRecord = {
    totalSeconds: previous.totalSeconds + wholeSeconds,
    pomodoros: previous.pomodoros,
    buckets: { ...previous.buckets, [bucket]: (previous.buckets[bucket] ?? 0) + wholeSeconds },
  };
  return { days: { ...log.days, [dayKey]: next } };
}

export function recordPomodoro(log: StudyLog, dayKey: string): StudyLog {
  if (!isValidDayKey(dayKey)) return log;
  const previous = log.days[dayKey] ?? { totalSeconds: 0, pomodoros: 0, buckets: {} };
  const next: StudyDayRecord = { ...previous, pomodoros: previous.pomodoros + 1 };
  return { days: { ...log.days, [dayKey]: next } };
}

export function normalizeTimerSnapshot(value: unknown, settings: TimerSettings, now = Date.now()): TimerSnapshot | null {
  if (!isRecord(value)) return null;
  const phase: TimerPhase = value.phase === "break" || value.phase === "longBreak" ? value.phase : "study";
  const status: TimerStatus = value.status === "running" || value.status === "paused" ? value.status : "idle";
  const duration = phaseDurationMs(settings, phase);
  const storedTotal = typeof value.totalMs === "number" && Number.isFinite(value.totalMs) && value.totalMs > 0
    ? Math.min(value.totalMs, 24 * 60 * 60_000)
    : duration;
  const cycleCompleted = clampInt(value.cycleCompleted, 0, 12, 0);
  if (status === "running") {
    const endsAt = typeof value.endsAt === "number" && Number.isFinite(value.endsAt) ? value.endsAt : null;
    if (endsAt === null) {
      return { phase, status: "idle", endsAt: null, remainingMs: duration, totalMs: duration, cycleCompleted };
    }
    return { phase, status, endsAt, remainingMs: Math.max(0, endsAt - now), totalMs: Math.max(storedTotal, endsAt - now), cycleCompleted };
  }
  if (status === "paused") {
    const remainingMs = typeof value.remainingMs === "number" && Number.isFinite(value.remainingMs)
      ? Math.max(0, Math.min(duration, value.remainingMs))
      : duration;
    return { phase, status, endsAt: null, remainingMs, totalMs: Math.max(storedTotal, remainingMs), cycleCompleted };
  }
  return { phase, status: "idle", endsAt: null, remainingMs: duration, totalMs: duration, cycleCompleted };
}

/** Countdown display: "24:59" under an hour, "1:25:00" above it. */
export function formatClock(milliseconds: number) {
  const totalSeconds = Math.max(0, Math.floor(milliseconds / 1000));
  const hours = Math.floor(totalSeconds / 3600);
  const minutes = Math.floor((totalSeconds % 3600) / 60);
  const seconds = totalSeconds % 60;
  const mm = String(minutes).padStart(2, "0");
  const ss = String(seconds).padStart(2, "0");
  return hours > 0 ? `${hours}:${mm}:${ss}` : `${mm}:${ss}`;
}

/** Human duration for stats: "45s", "25m", "1h 05m", "2h". */
export function formatDuration(seconds: number) {
  const whole = Math.max(0, Math.floor(seconds));
  if (whole < 60) return `${whole}s`;
  const minutes = Math.floor(whole / 60);
  if (minutes < 60) return `${minutes}m`;
  const hours = Math.floor(minutes / 60);
  const restMinutes = minutes % 60;
  return restMinutes > 0 ? `${hours}h ${String(restMinutes).padStart(2, "0")}m` : `${hours}h`;
}

export interface StudyStorageLike {
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
}

function defaultStorage(): StudyStorageLike | null {
  try {
    return typeof window === "undefined" ? null : window.localStorage;
  } catch {
    return null;
  }
}

function readJson(storage: StudyStorageLike | null, key: string): unknown {
  if (!storage) return null;
  try {
    const raw = storage.getItem(key);
    return raw ? (JSON.parse(raw) as unknown) : null;
  } catch {
    return null;
  }
}

function writeJson(storage: StudyStorageLike | null, key: string, value: unknown) {
  if (!storage) return;
  try {
    storage.setItem(key, JSON.stringify(value));
  } catch {
    // Storage can be unavailable (private mode, quota); the in-memory state still works.
  }
}

export function loadTimerSettings(storage: StudyStorageLike | null = defaultStorage()): TimerSettings {
  return normalizeTimerSettings(readJson(storage, STORAGE_KEYS.timerSettings));
}

export function saveTimerSettings(settings: TimerSettings, storage: StudyStorageLike | null = defaultStorage()) {
  writeJson(storage, STORAGE_KEYS.timerSettings, normalizeTimerSettings(settings));
}

export function loadStudyLog(storage: StudyStorageLike | null = defaultStorage()): StudyLog {
  return normalizeStudyLog(readJson(storage, STORAGE_KEYS.studyLog));
}

export function saveStudyLog(log: StudyLog, storage: StudyStorageLike | null = defaultStorage()) {
  writeJson(storage, STORAGE_KEYS.studyLog, normalizeStudyLog(log));
}

export function loadTimerSnapshot(
  settings: TimerSettings,
  storage: StudyStorageLike | null = defaultStorage(),
  now = Date.now(),
): TimerSnapshot | null {
  return normalizeTimerSnapshot(readJson(storage, STORAGE_KEYS.timerState), settings, now);
}

export function saveTimerSnapshot(snapshot: TimerSnapshot, storage: StudyStorageLike | null = defaultStorage()) {
  writeJson(storage, STORAGE_KEYS.timerState, snapshot);
}
