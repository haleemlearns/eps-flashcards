"use client";

import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";

const STORAGE_KEY = "malar-eps-progress-v1";

type LearningProgress = {
  learnedIds: string[];
  difficultIds: string[];
  favoriteIds: string[];
  seenIds: string[];
  todayLearnedIds: string[];
  dailyGoal: number;
};

type ProgressContextValue = LearningProgress & {
  hydrated: boolean;
  toggleLearned: (id: string) => void;
  toggleDifficult: (id: string) => void;
  toggleFavorite: (id: string) => void;
  markSeen: (id: string) => void;
  setDailyGoal: (goal: number) => void;
};

const EMPTY_PROGRESS: LearningProgress = {
  learnedIds: [],
  difficultIds: [],
  favoriteIds: [],
  seenIds: [],
  todayLearnedIds: [],
  dailyGoal: 10,
};

const ProgressContext = createContext<ProgressContextValue | null>(null);

function todayKey() {
  const now = new Date();
  const month = String(now.getMonth() + 1).padStart(2, "0");
  const day = String(now.getDate()).padStart(2, "0");
  return `${now.getFullYear()}-${month}-${day}`;
}

function unique(values: string[]) {
  return Array.from(new Set(values));
}

function normalize(value: unknown): LearningProgress {
  if (!value || typeof value !== "object") return EMPTY_PROGRESS;
  const raw = value as Partial<LearningProgress> & { day?: string };
  const arrayValue = (items: unknown) => (Array.isArray(items) ? items.filter((item): item is string => typeof item === "string") : []);
  const sameDay = raw.day === todayKey();
  return {
    learnedIds: unique(arrayValue(raw.learnedIds)),
    difficultIds: unique(arrayValue(raw.difficultIds)),
    favoriteIds: unique(arrayValue(raw.favoriteIds)),
    seenIds: unique(arrayValue(raw.seenIds)),
    todayLearnedIds: sameDay ? unique(arrayValue(raw.todayLearnedIds)) : [],
    dailyGoal: typeof raw.dailyGoal === "number" ? Math.max(5, Math.min(30, raw.dailyGoal)) : 10,
  };
}

export function ProgressProvider({ children }: { children: React.ReactNode }) {
  const [progress, setProgress] = useState<LearningProgress>(EMPTY_PROGRESS);
  const [hydrated, setHydrated] = useState(false);

  useEffect(() => {
    try {
      const saved = window.localStorage.getItem(STORAGE_KEY);
      // eslint-disable-next-line react-hooks/set-state-in-effect -- this is client-only persisted learning state, unavailable during SSR.
      if (saved) setProgress(normalize(JSON.parse(saved)));
    } catch {
      // Learning should remain usable when storage is disabled or contains stale data.
    }
    setHydrated(true);
  }, []);

  useEffect(() => {
    if (!hydrated) return;
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify({ ...progress, day: todayKey() }));
    } catch {
      // Private browsing can deny writes; the in-memory session still works.
    }
  }, [progress, hydrated]);

  const toggleLearned = useCallback((id: string) => {
    setProgress((current) => {
      const hasLearned = current.learnedIds.includes(id);
      return {
        ...current,
        learnedIds: hasLearned ? current.learnedIds.filter((value) => value !== id) : [...current.learnedIds, id],
        todayLearnedIds: hasLearned
          ? current.todayLearnedIds.filter((value) => value !== id)
          : unique([...current.todayLearnedIds, id]),
      };
    });
  }, []);

  const toggleDifficult = useCallback((id: string) => {
    setProgress((current) => ({
      ...current,
      difficultIds: current.difficultIds.includes(id)
        ? current.difficultIds.filter((value) => value !== id)
        : [...current.difficultIds, id],
    }));
  }, []);

  const toggleFavorite = useCallback((id: string) => {
    setProgress((current) => ({
      ...current,
      favoriteIds: current.favoriteIds.includes(id)
        ? current.favoriteIds.filter((value) => value !== id)
        : [...current.favoriteIds, id],
    }));
  }, []);

  const markSeen = useCallback((id: string) => {
    setProgress((current) => ({ ...current, seenIds: unique([...current.seenIds, id]) }));
  }, []);

  const setDailyGoal = useCallback((goal: number) => {
    setProgress((current) => ({ ...current, dailyGoal: Math.max(5, Math.min(30, goal)) }));
  }, []);

  const value = useMemo(() => ({ ...progress, hydrated, toggleLearned, toggleDifficult, toggleFavorite, markSeen, setDailyGoal }), [
    progress,
    hydrated,
    toggleLearned,
    toggleDifficult,
    toggleFavorite,
    markSeen,
    setDailyGoal,
  ]);

  return <ProgressContext.Provider value={value}>{children}</ProgressContext.Provider>;
}

export function useLearningProgress() {
  const context = useContext(ProgressContext);
  if (!context) throw new Error("useLearningProgress must be used inside ProgressProvider.");
  return context;
}
