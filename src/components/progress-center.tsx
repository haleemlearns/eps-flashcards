"use client";

import Link from "next/link";
import { useMemo, useRef, useState } from "react";
import { ArrowDownToLine, ArrowRight, ArrowUpFromLine, BookOpen, CalendarClock, Check, CircleAlert, Heart, RotateCcw, Sparkles, Target } from "lucide-react";
import { useLearningProgress } from "@/components/progress-provider";
import { createProgressBackup, isReviewDue, readProgressBackup, type LearningProgress } from "@/lib/progress-storage";
import { formatChapter } from "@/lib/utils";
import { ClayBadge, ClayCard } from "@/components/ui-kit";
import type { ChapterSummary, VocabularyItem } from "@/types/vocabulary";

type RestoreMode = "merge" | "replace";

export function ProgressCenter({ chapters, vocabulary }: { chapters: ChapterSummary[]; vocabulary: VocabularyItem[] }) {
  const progress = useLearningProgress();
  const fileInput = useRef<HTMLInputElement>(null);
  const [backupPayload, setBackupPayload] = useState<unknown>(null);
  const [backupPreview, setBackupPreview] = useState<LearningProgress | null>(null);
  const [backupName, setBackupName] = useState("");
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const learnedCount = vocabulary.filter((item) => progress.learnedIds.includes(item.id)).length;
  const todayCount = vocabulary.filter((item) => progress.todayLearnedIds.includes(item.id)).length;
  const dueCount = vocabulary.filter((item) => {
    const schedule = progress.reviewSchedule[item.id];
    return schedule ? isReviewDue(schedule) : progress.difficultIds.includes(item.id) || progress.favoriteIds.includes(item.id);
  }).length;
  const chapterProgress = useMemo(() => chapters.filter((chapter) => chapter.available).map((chapter) => {
    const chapterItems = vocabulary.filter((item) => item.chapter === chapter.chapter);
    const learned = chapterItems.filter((item) => progress.learnedIds.includes(item.id)).length;
    return { ...chapter, learned, progress: chapterItems.length ? Math.round(learned / chapterItems.length * 100) : 0 };
  }), [chapters, vocabulary, progress.learnedIds]);
  const lastAttempts = progress.examAttempts.slice().sort((a, b) => Date.parse(b.completedAt) - Date.parse(a.completedAt)).slice(0, 5);

  const exportBackup = () => {
    try {
      const backup = createProgressBackup(progress);
      const blob = new Blob([JSON.stringify(backup, null, 2)], { type: "application/json" });
      const url = URL.createObjectURL(blob);
      const link = document.createElement("a");
      link.href = url;
      link.download = `malar-progress-${new Date().toISOString().slice(0, 10)}.json`;
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.setTimeout(() => URL.revokeObjectURL(url), 1000);
      setMessage("Progress backup downloaded. It stays on your device unless you choose to move it.");
      setError("");
    } catch {
      setError("The backup could not be created in this browser.");
    }
  };

  const chooseBackup = async (file?: File) => {
    setMessage("");
    setError("");
    setBackupPayload(null);
    setBackupPreview(null);
    setBackupName("");
    if (!file) return;
    if (file.size > 2_000_000) {
      setError("This file is larger than the 2 MB progress-backup limit.");
      return;
    }
    try {
      const value: unknown = JSON.parse(await file.text());
      const preview = readProgressBackup(value);
      setBackupPayload(value);
      setBackupPreview(preview);
      setBackupName(file.name);
      setMessage("Backup checked. Choose merge to keep both sets of progress, or replace to restore only this backup.");
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "This file could not be read as a Malar progress backup.");
    }
  };

  const restore = (mode: RestoreMode) => {
    if (!backupPayload) return;
    if (mode === "replace" && !window.confirm("Replace progress currently saved on this device with the selected backup? This cannot be undone.")) return;
    try {
      progress.restoreProgress(backupPayload, mode);
      setMessage(mode === "merge" ? "Backup progress merged with this device. Existing progress was kept." : "Progress restored from the selected backup.");
      setError("");
      setBackupPayload(null);
      setBackupPreview(null);
      setBackupName("");
      if (fileInput.current) fileInput.current.value = "";
    } catch (reason) {
      setError(reason instanceof Error ? reason.message : "Progress could not be restored.");
    }
  };

  return (
    <div className="progress-page page-stack">
      <section className="page-heading-row">
        <div><div className="eyebrow"><Target size={14} /> YOUR LEARNING, ON THIS DEVICE</div><h1>Progress</h1><p>Review your vocabulary, chapter check-ins, scheduled cards, and exam attempts.</p></div>
        <ClayBadge tone="blue">No account · no sync</ClayBadge>
      </section>

      <section className="progress-summary-grid" aria-label="Learning progress summary">
        <ClayCard className="progress-stat-card"><span><BookOpen size={17} /> Learned words</span><strong>{learnedCount}<small> / {vocabulary.length}</small></strong><div className="tiny-progress"><span style={{ width: `${vocabulary.length ? learnedCount / vocabulary.length * 100 : 0}%` }} /></div></ClayCard>
        <ClayCard className="progress-stat-card"><span><Target size={17} /> Today’s goal</span><strong>{todayCount}<small> / {progress.dailyGoal}</small></strong><div className="tiny-progress"><span style={{ width: `${Math.min(100, todayCount / progress.dailyGoal * 100)}%` }} /></div></ClayCard>
        <ClayCard className="progress-stat-card"><span><CalendarClock size={17} /> Reviews due</span><strong>{dueCount}<small> cards</small></strong><Link href="/practice" className="text-link">Practice due cards <ArrowRight size={14} /></Link></ClayCard>
        <ClayCard className="progress-stat-card"><span><Heart size={17} /> Saved words</span><strong>{progress.favoriteIds.length + progress.difficultIds.length}<small> favorites + focus</small></strong><Link href="/revision" className="text-link">Open revision <ArrowRight size={14} /></Link></ClayCard>
      </section>

      <section className="progress-section-card clay-card">
        <div className="progress-section-heading"><div><div className="eyebrow"><BookOpen size={13} /> CHAPTER MASTERY</div><h2>Your available chapters</h2><p>Progress counts learned vocabulary words; it does not mark source content as complete.</p></div><span className="progress-section-count">{chapterProgress.length} chapters</span></div>
        {chapterProgress.length ? <div className="progress-chapter-list">{chapterProgress.map((chapter) => <Link href={`/chapters/${chapter.chapter}`} className="progress-chapter-row" key={chapter.chapter}>
          <span className="progress-chapter-number">{formatChapter(chapter.chapter)}</span>
          <span className="progress-chapter-copy"><strong>{chapter.englishTitle ?? `Chapter ${formatChapter(chapter.chapter)}`}</strong><small>{chapter.learned} / {chapter.vocabularyCount} vocabulary words learned{chapter.bookAvailable ? ` · ${chapter.bookPageCount} Book pages` : ""}</small></span>
          <span className="progress-chapter-meter"><span style={{ width: `${chapter.progress}%` }} /></span><b>{chapter.progress}%</b><ArrowRight size={15} />
        </Link>)}</div> : <p className="progress-no-chapters">Chapter vocabulary appears here when source-based chapter data is added.</p>}
      </section>

      <section className="progress-lower-grid">
        <div className="progress-section-card clay-card">
          <div className="progress-section-heading"><div><div className="eyebrow"><Check size={13} /> SELF-ASSESSMENT</div><h2>Chapter check-ins</h2><p>Ticked statements are self-reported learner progress.</p></div><span className="progress-section-count">{progress.selfAssessmentIds.length} checked</span></div>
          {progress.selfAssessmentIds.length ? <ul className="progress-check-list">{progress.selfAssessmentIds.map((id) => <li key={id}><Check size={14} /><span>{id.replace(/^ch\d+-self-/, "").replaceAll("-", " ")}</span></li>)}</ul> : <p className="progress-empty-copy">No self-assessment boxes are checked yet. Open a chapter’s Book Mode when you’re ready to reflect.</p>}
        </div>

        <div className="progress-section-card clay-card">
          <div className="progress-section-heading"><div><div className="eyebrow"><Sparkles size={13} /> SUPPLEMENTARY EXAMS</div><h2>Recent attempts</h2><p>Scores apply only to Malar’s separate supplementary quiz sets.</p></div><span className="progress-section-count">{progress.examAttempts.length} saved</span></div>
          {lastAttempts.length ? <ul className="progress-attempt-list">{lastAttempts.map((attempt) => <li key={attempt.id}><span>Chapter {formatChapter(attempt.chapter)}</span><strong>{attempt.score}/{attempt.total}</strong><small>{new Date(attempt.completedAt).toLocaleDateString()}</small></li>)}</ul> : <p className="progress-empty-copy">No exam attempts yet. Start a clearly labeled supplementary set in Exam Mode.</p>}
        </div>
      </section>

      <section className="backup-card clay-card">
        <div className="backup-heading"><div className="backup-icon"><ArrowDownToLine size={20} /></div><div><div className="eyebrow">PORTABLE LOCAL BACKUP</div><h2>Keep a copy of your progress.</h2><p>Export or restore a JSON file. Your data stays in this browser unless you move the file yourself.</p></div></div>
        <div className="backup-actions">
          <button type="button" className="clay-button clay-button-primary" onClick={exportBackup} disabled={!progress.hydrated}><ArrowDownToLine size={16} /> Download backup</button>
          <button type="button" className="clay-button clay-button-soft" onClick={() => fileInput.current?.click()} disabled={!progress.hydrated}><ArrowUpFromLine size={16} /> Choose backup</button>
          <input ref={fileInput} className="sr-only" type="file" accept=".json,application/json" onChange={(event) => { const file = event.currentTarget.files?.[0]; void chooseBackup(file); event.currentTarget.value = ""; }} />
        </div>
        {backupName && backupPreview && <div className="backup-preview"><strong>{backupName}</strong><span>{backupPreview.learnedIds.length} learned · {backupPreview.favoriteIds.length} favorites · {Object.keys(backupPreview.reviewSchedule).length} review schedules</span><div><button type="button" className="clay-button clay-button-soft" onClick={() => restore("merge")}><ArrowUpFromLine size={15} /> Merge safely</button><button type="button" className="clay-button clay-button-outline" onClick={() => restore("replace")}><RotateCcw size={15} /> Replace local progress</button></div></div>}
        {message && <p className="backup-status" role="status"><Check size={14} /> {message}</p>}
        {error && <p className="backup-error" role="alert"><CircleAlert size={14} /> {error}</p>}
        <p className="backup-compat-note">The app continues using the existing <code>malar-eps-progress-v1</code> browser-storage key. Existing learned, difficult, favorite, seen, daily-goal, and today-learned data are retained.</p>
      </section>
    </div>
  );
}
