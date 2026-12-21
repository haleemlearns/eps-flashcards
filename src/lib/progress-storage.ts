import { LEGACY_STORAGE_KEYS, STORAGE_KEYS } from "./storage-keys";

export const PROGRESS_STORAGE_KEY = STORAGE_KEYS.progress;
export const PROGRESS_BACKUP_FORMAT = STORAGE_KEYS.progressBackupFormat;

export type ReviewRating = "again" | "hard" | "good" | "easy";

export interface ReviewScheduleEntry {
  intervalDays: number;
  repetitions: number;
  easeFactor: number;
  lapses: number;
  dueAt: string;
  lastReviewedAt: string;
}

export interface ExamAttempt {
  id: string;
  chapter: number;
  score: number;
  total: number;
  completedAt: string;
  source: "supplementary";
}

export interface LearningProgress {
  learnedIds: string[];
  difficultIds: string[];
  favoriteIds: string[];
  seenIds: string[];
  todayLearnedIds: string[];
  dailyGoal: number;
  reviewSchedule: Record<string, ReviewScheduleEntry>;
  examAttempts: ExamAttempt[];
}

export interface ProgressBackup {
  format: typeof PROGRESS_BACKUP_FORMAT;
  version: 1;
  exportedAt: string;
  storageKey: typeof PROGRESS_STORAGE_KEY;
  progress: LearningProgress & { day: string };
}

export const EMPTY_PROGRESS: LearningProgress = {
  learnedIds: [],
  difficultIds: [],
  favoriteIds: [],
  seenIds: [],
  todayLearnedIds: [],
  dailyGoal: 10,
  reviewSchedule: {},
  examAttempts: [],
};

export function localDayKey(date = new Date()) {
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");
  return `${date.getFullYear()}-${month}-${day}`;
}

function unique(values: string[]) {
  return Array.from(new Set(values));
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return Boolean(value && typeof value === "object" && !Array.isArray(value));
}

function safeStringArray(value: unknown) {
  return Array.isArray(value) ? unique(value.filter((item): item is string => typeof item === "string" && item.length > 0)) : [];
}

function normalizeReviewSchedule(value: unknown): Record<string, ReviewScheduleEntry> {
  if (!isRecord(value)) return {};
  const entries = Object.create(null) as Record<string, ReviewScheduleEntry>;
  for (const [id, raw] of Object.entries(value)) {
    if (!id || !isRecord(raw)) continue;
    const dueAt = typeof raw.dueAt === "string" ? raw.dueAt : "";
    const lastReviewedAt = typeof raw.lastReviewedAt === "string" ? raw.lastReviewedAt : "";
    if (!Number.isFinite(Date.parse(dueAt)) || !Number.isFinite(Date.parse(lastReviewedAt))) continue;
    const numberOr = (candidate: unknown, fallback: number) => typeof candidate === "number" && Number.isFinite(candidate) ? candidate : fallback;
    entries[id] = {
      intervalDays: Math.max(0, Math.min(3650, numberOr(raw.intervalDays, 0))),
      repetitions: Math.max(0, Math.floor(numberOr(raw.repetitions, 0))),
      easeFactor: Math.max(1.3, Math.min(2.8, numberOr(raw.easeFactor, 2.5))),
      lapses: Math.max(0, Math.floor(numberOr(raw.lapses, 0))),
      dueAt,
      lastReviewedAt,
    };
  }
  return entries;
}

function normalizeExamAttempts(value: unknown): ExamAttempt[] {
  if (!Array.isArray(value)) return [];
  return value.flatMap((candidate) => {
    if (!isRecord(candidate)) return [];
    const { id, chapter, score, total, completedAt, source } = candidate;
    if (
      source !== "supplementary" ||
      typeof id !== "string" || !id.trim() ||
      typeof chapter !== "number" || !Number.isInteger(chapter) || chapter < 1 || chapter > 60 ||
      typeof score !== "number" || !Number.isInteger(score) || typeof total !== "number" || !Number.isInteger(total) || total < 1 || score < 0 || score > total ||
      typeof completedAt !== "string" || !Number.isFinite(Date.parse(completedAt))
    ) return [];
    return [{ id, chapter, score, total, completedAt, source: "supplementary" as const }];
  }).slice(-50);
}

function unwrapProgress(value: unknown): unknown {
  if (!isRecord(value)) return value;
  if (value.format === PROGRESS_BACKUP_FORMAT || value.format === LEGACY_STORAGE_KEYS.progressBackupFormat) {
    if (value.version !== 1) throw new Error("This backup version is not supported by this app.");
    return value.progress;
  }
  return value.progress && isRecord(value.progress) ? value.progress : value;
}

export function normalizeProgress(value: unknown, now = new Date()): LearningProgress {
  const raw = unwrapProgress(value);
  if (!isRecord(raw)) return { ...EMPTY_PROGRESS, reviewSchedule: {}, examAttempts: [] };
  const sameDay = raw.day === localDayKey(now);
  const rawGoal = typeof raw.dailyGoal === "number" && Number.isFinite(raw.dailyGoal) ? raw.dailyGoal : 10;
  return {
    learnedIds: safeStringArray(raw.learnedIds),
    difficultIds: safeStringArray(raw.difficultIds),
    favoriteIds: safeStringArray(raw.favoriteIds),
    seenIds: safeStringArray(raw.seenIds),
    todayLearnedIds: sameDay ? safeStringArray(raw.todayLearnedIds) : [],
    dailyGoal: Math.max(5, Math.min(30, rawGoal)),
    reviewSchedule: normalizeReviewSchedule(raw.reviewSchedule),
    examAttempts: normalizeExamAttempts(raw.examAttempts),
  };
}

/** Load current progress, falling back to the previous key for a one-time migration. */
export function loadProgressFromStorage(storage: Pick<Storage, "getItem">, now = new Date()): LearningProgress {
  for (const key of [PROGRESS_STORAGE_KEY, LEGACY_STORAGE_KEYS.progress]) {
    try {
      const stored = storage.getItem(key);
      if (stored) return normalizeProgress(JSON.parse(stored), now);
    } catch {
      // A corrupt current value should not prevent recovery from the previous key.
    }
  }
  return normalizeProgress(EMPTY_PROGRESS, now);
}

export function scheduleReview(previous: ReviewScheduleEntry | undefined, rating: ReviewRating, now = new Date()): ReviewScheduleEntry {
  const old = previous ?? {
    intervalDays: 0,
    repetitions: 0,
    easeFactor: 2.5,
    lapses: 0,
    dueAt: now.toISOString(),
    lastReviewedAt: now.toISOString(),
  };
  let intervalDays = old.intervalDays;
  let repetitions = old.repetitions;
  let easeFactor = old.easeFactor;
  let lapses = old.lapses;

  if (rating === "again") {
    intervalDays = 10 / (24 * 60);
    repetitions = 0;
    easeFactor = Math.max(1.3, easeFactor - 0.2);
    lapses += 1;
  } else if (rating === "hard") {
    intervalDays = repetitions === 0 ? 1 : Math.max(1, intervalDays * 1.2);
    repetitions += 1;
    easeFactor = Math.max(1.3, easeFactor - 0.15);
  } else if (rating === "good") {
    intervalDays = repetitions === 0 ? 1 : repetitions === 1 ? 3 : Math.max(1, intervalDays * easeFactor);
    repetitions += 1;
  } else {
    intervalDays = repetitions === 0 ? 4 : Math.max(4, intervalDays * (easeFactor + 0.15));
    repetitions += 1;
    easeFactor = Math.min(2.8, easeFactor + 0.15);
  }

  const dueAt = new Date(now.getTime() + intervalDays * 24 * 60 * 60 * 1000);
  return { intervalDays, repetitions, easeFactor, lapses, dueAt: dueAt.toISOString(), lastReviewedAt: now.toISOString() };
}

export function isReviewDue(entry: ReviewScheduleEntry | undefined, now = new Date()) {
  return Boolean(entry && Date.parse(entry.dueAt) <= now.getTime());
}

export function createProgressBackup(progress: LearningProgress, now = new Date()): ProgressBackup {
  const snapshot: LearningProgress = {
    learnedIds: [...progress.learnedIds],
    difficultIds: [...progress.difficultIds],
    favoriteIds: [...progress.favoriteIds],
    seenIds: [...progress.seenIds],
    todayLearnedIds: [...progress.todayLearnedIds],
    dailyGoal: progress.dailyGoal,
    reviewSchedule: { ...progress.reviewSchedule },
    examAttempts: progress.examAttempts.map((attempt) => ({ ...attempt })),
  };
  return {
    format: PROGRESS_BACKUP_FORMAT,
    version: 1,
    exportedAt: now.toISOString(),
    storageKey: PROGRESS_STORAGE_KEY,
    progress: { ...snapshot, day: localDayKey(now) },
  };
}

export function readProgressBackup(value: unknown, now = new Date()): LearningProgress {
  if (isRecord(value) && Object.hasOwn(value, "format")) {
    const recognizedFormats: readonly unknown[] = [PROGRESS_BACKUP_FORMAT, LEGACY_STORAGE_KEYS.progressBackupFormat];
    if (!recognizedFormats.includes(value.format)) throw new Error("This JSON file was created by a different app.");
    if (value.version !== 1) throw new Error("This backup version is not supported by this app.");
    const recognizedStorageKeys: readonly unknown[] = [PROGRESS_STORAGE_KEY, LEGACY_STORAGE_KEYS.progress];
    if (value.storageKey !== undefined && !recognizedStorageKeys.includes(value.storageKey)) {
      throw new Error("This backup uses an unexpected EPS TOPIK in Tamil progress-storage version.");
    }
  }
  const raw = unwrapProgress(value);
  if (!isRecord(raw)) throw new Error("This file is not an EPS TOPIK in Tamil progress backup.");
  const recognizedKeys = ["learnedIds", "difficultIds", "favoriteIds", "seenIds", "todayLearnedIds", "dailyGoal", "reviewSchedule", "examAttempts"];
  if (!recognizedKeys.some((key) => Object.hasOwn(raw, key))) throw new Error("The file does not contain recognizable progress data.");
  return normalizeProgress(raw, now);
}

export function restoreProgress(current: LearningProgress, backupValue: unknown, mode: "merge" | "replace", now = new Date()): LearningProgress {
  const restored = readProgressBackup(backupValue, now);
  if (mode === "replace") return restored;

  const reviewSchedule = Object.assign(Object.create(null), current.reviewSchedule) as Record<string, ReviewScheduleEntry>;
  for (const [id, incoming] of Object.entries(restored.reviewSchedule)) {
    const existing = reviewSchedule[id];
    if (!existing || Date.parse(incoming.lastReviewedAt) > Date.parse(existing.lastReviewedAt)) reviewSchedule[id] = incoming;
  }
  const examAttempts = new Map([...current.examAttempts, ...restored.examAttempts].map((attempt) => [attempt.id, attempt]));
  return {
    learnedIds: unique([...current.learnedIds, ...restored.learnedIds]),
    difficultIds: unique([...current.difficultIds, ...restored.difficultIds]),
    favoriteIds: unique([...current.favoriteIds, ...restored.favoriteIds]),
    seenIds: unique([...current.seenIds, ...restored.seenIds]),
    todayLearnedIds: unique([...current.todayLearnedIds, ...restored.todayLearnedIds]),
    dailyGoal: current.dailyGoal,
    reviewSchedule,
    examAttempts: Array.from(examAttempts.values()).sort((a, b) => Date.parse(a.completedAt) - Date.parse(b.completedAt)).slice(-50),
  };
}
