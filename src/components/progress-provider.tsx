"use client";

import { createContext, useCallback, useContext, useEffect, useMemo, useState } from "react";
import {
  EMPTY_PROGRESS,
  PROGRESS_STORAGE_KEY,
  localDayKey,
  normalizeProgress,
  restoreProgress as restoreSavedProgress,
  scheduleReview,
  type ExamAttempt,
  type LearningProgress,
  type ReviewRating,
} from "@/lib/progress-storage";

export type { ExamAttempt, LearningProgress, ReviewRating, ReviewScheduleEntry } from "@/lib/progress-storage";

type ProgressContextValue = LearningProgress & {
  hydrated: boolean;
  toggleLearned: (id: string) => void;
  toggleDifficult: (id: string) => void;
  toggleFavorite: (id: string) => void;
  markSeen: (id: string) => void;
  setDailyGoal: (goal: number) => void;
  rateReview: (id: string, rating: ReviewRating) => void;
  toggleSelfAssessment: (id: string) => void;
  recordExamAttempt: (attempt: ExamAttempt) => void;
  restoreProgress: (value: unknown, mode: "merge" | "replace") => void;
};

const ProgressContext = createContext<ProgressContextValue | null>(null);

function unique(values: string[]) {
  return Array.from(new Set(values));
}

export function ProgressProvider({ children }: { children: React.ReactNode }) {
  const [progress, setProgress] = useState<LearningProgress>(EMPTY_PROGRESS);
  const [hydrated, setHydrated] = useState(false);

  useEffect(() => {
    try {
      const saved = window.localStorage.getItem(PROGRESS_STORAGE_KEY);
      // eslint-disable-next-line react-hooks/set-state-in-effect -- this client-only state is unavailable during SSR.
      if (saved) setProgress(normalizeProgress(JSON.parse(saved)));
    } catch {
      // Learning should remain usable when storage is disabled or contains stale data.
    }
    setHydrated(true);
  }, []);

  useEffect(() => {
    if (!hydrated) return;
    try {
      window.localStorage.setItem(PROGRESS_STORAGE_KEY, JSON.stringify({ ...progress, day: localDayKey() }));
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

  const rateReview = useCallback((id: string, rating: ReviewRating) => {
    setProgress((current) => ({
      ...current,
      seenIds: unique([...current.seenIds, id]),
      reviewSchedule: { ...current.reviewSchedule, [id]: scheduleReview(current.reviewSchedule[id], rating) },
    }));
  }, []);

  const toggleSelfAssessment = useCallback((id: string) => {
    setProgress((current) => ({
      ...current,
      selfAssessmentIds: current.selfAssessmentIds.includes(id)
        ? current.selfAssessmentIds.filter((value) => value !== id)
        : [...current.selfAssessmentIds, id],
    }));
  }, []);

  const recordExamAttempt = useCallback((attempt: ExamAttempt) => {
    setProgress((current) => ({
      ...current,
      examAttempts: [...current.examAttempts.filter((item) => item.id !== attempt.id), attempt].slice(-50),
    }));
  }, []);

  const restoreProgress = useCallback((value: unknown, mode: "merge" | "replace") => {
    setProgress((current) => restoreSavedProgress(current, value, mode));
  }, []);

  const value = useMemo(() => ({
    ...progress,
    hydrated,
    toggleLearned,
    toggleDifficult,
    toggleFavorite,
    markSeen,
    setDailyGoal,
    rateReview,
    toggleSelfAssessment,
    recordExamAttempt,
    restoreProgress,
  }), [progress, hydrated, toggleLearned, toggleDifficult, toggleFavorite, markSeen, setDailyGoal, rateReview, toggleSelfAssessment, recordExamAttempt, restoreProgress]);

  return <ProgressContext.Provider value={value}>{children}</ProgressContext.Provider>;
}

export function useLearningProgress() {
  const context = useContext(ProgressContext);
  if (!context) throw new Error("useLearningProgress must be used inside ProgressProvider.");
  return context;
}
