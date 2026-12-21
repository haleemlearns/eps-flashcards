"use client";

import Link from "next/link";
import { ArrowRight, BookOpen, CheckCircle2, ChevronRight, Clock3, LockKeyhole, Search, Sparkles } from "lucide-react";
import { useMemo, useState } from "react";
import { useLearningProgress } from "@/components/progress-provider";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { ClayCard, ClaySearchBar } from "@/components/ui-kit";
import { formatChapter } from "@/lib/utils";
import type { ChapterSummary } from "@/types/vocabulary";

const filterOptions = ["All chapters", "Ready to study", "Awaiting source"] as const;
type Filter = (typeof filterOptions)[number];

export function ChaptersList({ chapters }: { chapters: ChapterSummary[] }) {
  const [query, setQuery] = useState("");
  const [filter, setFilter] = useState<Filter>("All chapters");
  const progress = useLearningProgress();
  const ready = chapters.filter((chapter) => chapter.available).length;
  const chapterOne = chapters.find((chapter) => chapter.chapter === 1);
  const otherReady = chapters.filter((chapter) => chapter.available && chapter.chapter !== 1);
  const otherReadySummary = otherReady.length
    ? `Also available: ${otherReady.map((chapter) => `${chapter.englishTitle ?? `Chapter ${formatChapter(chapter.chapter)}`} (${chapter.bookAvailable ? `${chapter.bookPageCount} Book pages` : "vocabulary only"})`).join(", ")}.`
    : "More chapters will appear when their source vocabulary is reviewed.";
  const filtered = useMemo(() => {
    return chapters.filter((chapter) => {
      const matchesFilter = filter === "All chapters" || (filter === "Ready to study" ? chapter.available : !chapter.available);
      const label = `chapter ${formatChapter(chapter.chapter)} ${chapter.englishTitle ?? ""} ${chapter.title ?? ""}`.toLowerCase();
      return matchesFilter && label.includes(query.trim().toLowerCase());
    });
  }, [chapters, filter, query]);

  return (
    <div className="chapters-page page-stack">
      <section className="page-heading-row">
        <div><div className="eyebrow"><Sparkles size={14} /> A PATH OF 60 CHAPTERS</div><h1>The chapter path</h1><p>Build your Korean foundation, one chapter at a time.</p></div>
        <div className="chapter-page-badge"><span className="chapter-page-badge-number">{String(ready).padStart(2, "0")}</span><span><strong>ready to learn</strong><small>out of 60 chapters</small></span></div>
      </section>

      <ClayCard className="chapters-intro-card">
        <div className="chapters-intro-icon"><BookOpen size={23} /></div>
        <div className="chapters-intro-copy"><strong>Start with Chapter 01: Self Introduction</strong><p>Chapter 01 has {chapterOne?.vocabularyCount ?? 0} vocabulary cards and {chapterOne?.bookPageCount ?? 0} reviewed source pages in Book Mode. {otherReadySummary}</p></div>
        <div className="chapters-intro-progress"><span>{ready} / 60</span><small>chapters published</small><div className="tiny-progress"><span style={{ width: `${(ready / 60) * 100}%` }} /></div></div>
      </ClayCard>

      <section className="chapter-filter-panel">
        <ClaySearchBar value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Find a chapter…" aria-label="Find a chapter" />
        <div className="filter-pills" role="group" aria-label="Filter chapters">
          {filterOptions.map((option) => <button type="button" key={option} onClick={() => setFilter(option)} className={`filter-pill ${filter === option ? "is-selected" : ""}`}>{option}</button>)}
        </div>
        <span className="chapter-result-count">{filtered.length} of 60</span>
      </section>

      <section className="chapter-grid" aria-label="Chapters">
        {filtered.map((chapter) => {
          const prefix = `ch${String(chapter.chapter).padStart(2, "0")}-`;
          const learned = progress.learnedIds.filter((id) => id.startsWith(prefix)).length;
          const completion = chapter.vocabularyCount ? Math.round((learned / chapter.vocabularyCount) * 100) : 0;
          return (
            <div key={chapter.chapter} className={`chapter-card-link ${chapter.available ? "chapter-card-available" : "chapter-card-pending"}`}>
              <ClayCard className="chapter-tile">
                <Link href={`/chapters/${chapter.chapter}${chapter.bookAvailable ? "?mode=book" : ""}`} className="chapter-tile-overlay-link" aria-label={`Open Chapter ${formatChapter(chapter.chapter)} · ${chapter.englishTitle ?? "waiting for source"}`} />
                <div className={`chapter-tile-top chapter-tile-tone-${chapter.chapter % 5}`}>
                  <span className="chapter-tile-number">{formatChapter(chapter.chapter)}</span>
                  {chapter.available ? <span className="chapter-status available"><CheckCircle2 size={13} /> READY</span> : <span className="chapter-status pending"><LockKeyhole size={13} /> SOURCE NEEDED</span>}
                </div>
                <div className="chapter-tile-body">
                  <div className="chapter-tile-title"><span>Chapter {formatChapter(chapter.chapter)}</span><ChevronRight size={16} /></div>
                  <h3>{chapter.englishTitle ?? "Waiting for source"}</h3>
                  <p>{chapter.available ? <><span lang="ko">{chapter.title}</span>{chapter.title && <KoreanAudioButton text={chapter.title} label={`Listen to the Chapter ${formatChapter(chapter.chapter)} Korean title`} size="small" className="chapter-tile-title-audio" />} · {chapter.vocabularyCount} vocabulary cards{chapter.bookAvailable ? ` · ${chapter.bookPageCount} source pages in Book Mode` : ""}</> : "Add this chapter’s source PDF to open its vocabulary."}</p>
                  {chapter.available ? <div className="chapter-tile-progress"><span><span style={{ width: `${completion}%` }} /></span><small>{completion}% learned</small></div> : <div className="pending-foot"><Clock3 size={14} /> Content not added yet</div>}
                </div>
                <div className="chapter-tile-bottom">{chapter.available ? <><span>{chapter.bookAvailable ? "Open Book Mode" : "Open study space"}</span><ArrowRight size={15} /></> : <><span>View source status</span><ArrowRight size={15} /></>}</div>
              </ClayCard>
            </div>
          );
        })}
      </section>
      {filtered.length === 0 && <div className="empty-state"><div className="empty-state-icon"><Search size={23} /></div><h3>No chapters match that search.</h3><p>Try a chapter number, or clear the search to see the full path.</p><button className="text-link" onClick={() => { setQuery(""); setFilter("All chapters"); }}>Clear filters <ArrowRight size={15} /></button></div>}
      <p className="chapter-source-footnote"><span className="source-star">✦</span> Chapter titles and vocabulary appear only after source material is supplied and reviewed.</p>
    </div>
  );
}
