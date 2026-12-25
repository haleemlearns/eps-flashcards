"use client";

import Link from "next/link";
import { useMemo } from "react";
import { ArrowRight, CalendarDays, Target, Timer } from "lucide-react";
import { useStudyTimer } from "@/components/study-timer-provider";
import {
  bucketLabel,
  dayKeysBefore,
  formatDuration,
  isChapterBucket,
} from "@/lib/study-time";
import { localDayKey } from "@/lib/progress-storage";
import { cn } from "@/lib/utils";

function weekdayNarrow(dayKey: string) {
  const [year, month, day] = dayKey.split("-").map(Number);
  return new Date(year, month - 1, day).toLocaleDateString(undefined, { weekday: "narrow" });
}

function dayNumber(dayKey: string) {
  return String(Number(dayKey.split("-")[2]));
}

export function StudyTimeStats() {
  const timer = useStudyTimer();
  const { log, settings } = timer;

  const todayKey = localDayKey();
  const lastSevenDays = useMemo(() => dayKeysBefore(todayKey, 7), [todayKey]);

  const weekSeconds = lastSevenDays.reduce((sum, dayKey) => sum + (log.days[dayKey]?.totalSeconds ?? 0), 0);
  const chartMax = Math.max(60, ...lastSevenDays.map((dayKey) => log.days[dayKey]?.totalSeconds ?? 0));
  const goalMinutes = settings.dailyGoalMinutes;
  const goalPercent = goalMinutes > 0 ? Math.min(100, (timer.todaySeconds / 60 / goalMinutes) * 100) : 0;

  const bucketTotals = useMemo(() => {
    const totals = new Map<string, number>();
    for (const record of Object.values(log.days)) {
      for (const [bucket, seconds] of Object.entries(record.buckets)) {
        totals.set(bucket, (totals.get(bucket) ?? 0) + seconds);
      }
    }
    return [...totals.entries()]
      .filter(([, seconds]) => seconds > 0)
      .sort((a, b) => b[1] - a[1]);
  }, [log]);
  const maxBucketSeconds = bucketTotals[0]?.[1] ?? 0;
  const visibleBuckets = bucketTotals.slice(0, 12);
  const allTimeSeconds = Object.values(log.days).reduce((sum, record) => sum + record.totalSeconds, 0);
  const hasData = allTimeSeconds > 0 || Object.values(log.days).some((record) => record.pomodoros > 0);
  const goalReached = goalMinutes > 0 && timer.todaySeconds >= goalMinutes * 60;

  return (
    <section className="progress-section-card clay-card" aria-label="Study time">
      <div className="progress-section-heading">
        <div>
          <div className="eyebrow"><Timer size={13} /> STUDY TIME</div>
          <h2>Focus time, day by day</h2>
          <p>Time is counted only while the focus timer runs, on the page you are studying. Breaks are not counted.</p>
        </div>
        <span className="progress-section-count">{hasData ? `${formatDuration(allTimeSeconds)} all time` : "0m all time"}</span>
      </div>

      {!timer.hydrated ? (
        <p className="progress-empty-copy">Loading study time…</p>
      ) : !hasData ? (
        <p className="progress-empty-copy">
          No study time yet. Start the focus timer (the pill at the bottom-right, on any page) and study — your minutes
          will appear here automatically, day by day and chapter by chapter.
        </p>
      ) : (
        <>
          <div className="study-time-stats-grid">
            <div className="study-time-stat">
              <span><Timer size={15} /> Today</span>
              <strong>{formatDuration(timer.todaySeconds)}</strong>
              <small>{timer.todayPomodoros} focus {timer.todayPomodoros === 1 ? "session" : "sessions"} completed</small>
            </div>
            <div className="study-time-stat">
              <span><CalendarDays size={15} /> Last 7 days</span>
              <strong>{formatDuration(weekSeconds)}</strong>
              <small>{formatDuration(Math.round(weekSeconds / 7))} average per day</small>
            </div>
            <div className="study-time-stat">
              <span><Target size={15} /> Daily goal</span>
              <strong>{goalMinutes > 0 ? `${formatDuration(timer.todaySeconds)} / ${goalMinutes}m` : "No goal set"}</strong>
              {goalMinutes > 0 ? (
                <>
                  <div className="tiny-progress"><span style={{ width: `${goalPercent}%` }} /></div>
                  <small>{goalReached ? "Goal reached — great work!" : `${formatDuration(Math.max(0, goalMinutes * 60 - timer.todaySeconds))} to go`}</small>
                </>
              ) : (
                <small>Set one in the timer settings (bottom-right).</small>
              )}
            </div>
          </div>

          <div className="study-time-chart" role="img" aria-label={`Study minutes for the last 7 days: ${lastSevenDays.map((dayKey) => `${formatDuration(log.days[dayKey]?.totalSeconds ?? 0)}`).join(", ")}`}>
            {lastSevenDays.map((dayKey) => {
              const seconds = log.days[dayKey]?.totalSeconds ?? 0;
              const height = seconds > 0 ? Math.max(4, Math.round((seconds / chartMax) * 100)) : 0;
              const isToday = dayKey === todayKey;
              return (
                <div className="study-time-bar-wrap" key={dayKey} title={`${dayKey}: ${formatDuration(seconds)}`}>
                  {seconds > 0 && <span className="study-time-bar-value">{formatDuration(seconds)}</span>}
                  <div className="study-time-bar-track">
                    <div className={cn("study-time-bar", isToday && "is-today")} style={{ height: `${height}%` }} />
                  </div>
                  <span className={cn("study-time-bar-day", isToday && "is-today")}>{weekdayNarrow(dayKey)}</span>
                  <span className="study-time-bar-date">{dayNumber(dayKey)}</span>
                </div>
              );
            })}
          </div>

          {visibleBuckets.length > 0 && (
            <div className="study-time-buckets">
              <h3>Time by chapter and activity</h3>
              {visibleBuckets.map(([bucket, seconds]) => {
                const chapter = isChapterBucket(bucket);
                const label = bucketLabel(bucket);
                return (
                  <div className="study-bucket-row" key={bucket}>
                    {chapter !== null ? (
                      <Link href={`/chapters/${chapter}`} className="study-bucket-label study-bucket-link">
                        {label}<ArrowRight size={12} />
                      </Link>
                    ) : (
                      <span className="study-bucket-label">{label}</span>
                    )}
                    <span className="study-bucket-meter" aria-hidden="true">
                      <span style={{ width: `${maxBucketSeconds > 0 ? Math.round((seconds / maxBucketSeconds) * 100) : 0}%` }} />
                    </span>
                    <strong>{formatDuration(seconds)}</strong>
                  </div>
                );
              })}
              {bucketTotals.length > visibleBuckets.length && (
                <p className="study-time-more">…and {bucketTotals.length - visibleBuckets.length} more</p>
              )}
            </div>
          )}
        </>
      )}
    </section>
  );
}
