"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ALargeSmall, ArrowRight, ChevronRight, Filter, LayoutGrid, Lightbulb, List, Search } from "lucide-react";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { ClayBadge, ClayModal, ClaySearchBar } from "@/components/ui-kit";
import { formatChapter } from "@/lib/utils";
import { STORAGE_KEYS } from "@/lib/storage-keys";
import type { GrammarLesson } from "@/types/vocabulary";

export interface GrammarLibraryEntry {
  number: number;
  chapter: number;
  chapterEnglishTitle: string | null;
  lesson: GrammarLesson;
}

export function GrammarLibrary({ entries }: { entries: GrammarLibraryEntry[] }) {
  const [query, setQuery] = useState("");
  const [chapter, setChapter] = useState("all");
  const [selected, setSelected] = useState<GrammarLibraryEntry | null>(null);
  const [view, setView] = useState<"list" | "cards">("cards");
  useEffect(() => {
    try {
      const stored = window.localStorage.getItem(STORAGE_KEYS.grammarView);
      if (stored === "list" || stored === "cards") {
        // eslint-disable-next-line react-hooks/set-state-in-effect -- restore the last-used library view from browser storage after hydration.
        setView(stored);
      }
    } catch {
      // Browser storage is optional; the default Cards view stays.
    }
  }, []);

  const changeView = (nextView: "list" | "cards") => {
    setView(nextView);
    try {
      window.localStorage.setItem(STORAGE_KEYS.grammarView, nextView);
    } catch {
      // The preference just will not persist in this browser session.
    }
  };

  const chapterOptions = useMemo(
    () => Array.from(new Map(entries.map((entry) => [entry.chapter, entry.chapterEnglishTitle])).entries()),
    [entries],
  );

  // Position of each lesson inside its own chapter (பாடம் 01 / 02), shown beside the global number.
  const lessonNumberById = useMemo(() => {
    const counts = new Map<number, number>();
    const positions = new Map<string, number>();
    for (const entry of entries) {
      const next = (counts.get(entry.chapter) ?? 0) + 1;
      counts.set(entry.chapter, next);
      positions.set(entry.lesson.id, next);
    }
    return positions;
  }, [entries]);

  const filtered = useMemo(() => {
    const normalizedQuery = query.trim().toLocaleLowerCase();
    return entries.filter((entry) => {
      if (chapter !== "all" && entry.chapter !== Number(chapter)) return false;
      if (!normalizedQuery) return true;
      const { lesson } = entry;
      const haystacks = [
        lesson.koreanPattern,
        lesson.tamilTitle,
        lesson.beginnerSummaryTamil,
        entry.chapterEnglishTitle ?? "",
        ...lesson.rules.flatMap((rule) => [rule.titleTamil, rule.formula, rule.explanationTamil]),
        ...lesson.examples.flatMap((example) => [example.korean, example.romanization, example.tamilMeaning]),
      ];
      return haystacks.some((value) => value.toLocaleLowerCase().includes(normalizedQuery));
    });
  }, [entries, query, chapter]);

  const clearFilters = () => {
    setQuery("");
    setChapter("all");
  };

  return (
    <div className="grammar-library-page page-stack">
      <section className="page-heading-row explorer-heading-row">
        <div>
          <div className="eyebrow"><ALargeSmall size={14} /> ALL GRAMMAR PATTERNS</div>
          <h1>Grammar library</h1>
          <p>Every grammar pattern from all 60 chapters, numbered. Search by Korean pattern, Tamil explanation, or example.</p>
        </div>
        <div className="explorer-total">
          <strong>{entries.length}</strong><span>grammar patterns</span>
          <div className="explorer-tiny-line"><span style={{ width: "100%" }} /></div>
          <small>{chapterOptions.length} chapters</small>
        </div>
      </section>

      <section className="explorer-search-panel">
        <ClaySearchBar
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Try -더라도, 바람에, or a Tamil word…"
          aria-label="Search grammar patterns in Korean, Tamil, or romanization"
        />
      </section>

      <section className="explorer-filter-row" aria-label="Grammar filters">
        <span className="filter-row-label"><Filter size={14} /> FILTER BY</span>
        <label className="select-filter">
          <span>Chapter</span>
          <select value={chapter} onChange={(event) => setChapter(event.target.value)}>
            <option value="all">All chapters</option>
            {chapterOptions.map(([chapterNumber, title]) => (
              <option key={chapterNumber} value={chapterNumber}>Chapter {formatChapter(chapterNumber)}{title ? ` · ${title}` : ""}</option>
            ))}
          </select>
        </label>
        <div className="explorer-filter-spacer" />
        <div className="vocabulary-view-toggle" role="group" aria-label="Grammar display">
          <button type="button" className={view === "cards" ? "is-selected" : ""} aria-pressed={view === "cards"} onClick={() => changeView("cards")}><LayoutGrid size={14} /> Cards</button>
          <button type="button" className={view === "list" ? "is-selected" : ""} aria-pressed={view === "list"} onClick={() => changeView("list")}><List size={14} /> Numbered list</button>
        </div>
        <span className="filtered-count"><strong>{filtered.length}</strong> {filtered.length === 1 ? "pattern" : "patterns"}</span>
      </section>

      {filtered.length ? view === "cards" ? (
        <section className="grammar-lesson-grid" aria-label="Grammar pattern cards">
          {filtered.map((entry) => (
            <article key={entry.lesson.id} className="grammar-lesson-card clay-card grammar-full-card">
              <header className="grammar-lesson-card-header">
                <div className="grammar-lesson-card-meta">
                  <span className="grammar-meta-left">
                    <span className="grammar-list-number">#{entry.number}</span>
                    <ClayBadge tone="lavender">Ch {formatChapter(entry.chapter)}</ClayBadge>
                    <span className="grammar-lesson-number">பாடம் {String(lessonNumberById.get(entry.lesson.id) ?? 1).padStart(2, "0")}</span>
                  </span>
                  <span className="grammar-lesson-pages">புத்தகப் பக்கம் {entry.lesson.sourcePages.join(", ")}</span>
                </div>
                <div className="grammar-card-pattern-row">
                  <div>
                    <h3 className="grammar-lesson-pattern" lang="ko">{entry.lesson.koreanPattern}</h3>
                    <h4 className="grammar-lesson-title" lang="ta">{entry.lesson.tamilTitle}</h4>
                  </div>
                  <KoreanAudioButton text={entry.lesson.koreanPattern} label={`Listen to ${entry.lesson.koreanPattern}`} />
                </div>
              </header>
              <GrammarLessonBody lesson={entry.lesson} />
              <footer className="grammar-full-footer">
                <Link href={`/chapters/${entry.chapter}`} className="text-link">Open Chapter {formatChapter(entry.chapter)}{entry.chapterEnglishTitle ? ` · ${entry.chapterEnglishTitle}` : ""} <ArrowRight size={13} /></Link>
              </footer>
            </article>
          ))}
        </section>
      ) : (
        <section className="grammar-list-wrap clay-card" aria-label="Grammar patterns numbered list">
          <ul className="grammar-list">
            {filtered.map((entry) => (
              <li key={entry.lesson.id} className="grammar-list-row">
                <span className="grammar-list-number" aria-label={`Pattern number ${entry.number}`}>{entry.number}</span>
                <button
                  type="button"
                  className="grammar-list-main"
                  onClick={() => setSelected(entry)}
                  aria-label={`Open grammar pattern ${entry.lesson.koreanPattern}, chapter ${formatChapter(entry.chapter)}`}
                >
                  <span className="grammar-list-pattern"><strong lang="ko">{entry.lesson.koreanPattern}</strong></span>
                  <span className="grammar-list-tamil" lang="ta">{entry.lesson.tamilTitle}</span>
                </button>
                <span className="grammar-list-chapter">
                  <strong>Ch {formatChapter(entry.chapter)}</strong>
                  {entry.chapterEnglishTitle && <small>{entry.chapterEnglishTitle}</small>}
                </span>
                <span className="grammar-list-examples">{entry.lesson.examples.length} {entry.lesson.examples.length === 1 ? "example" : "examples"}</span>
                <ChevronRight size={16} className="grammar-list-chevron" aria-hidden="true" />
              </li>
            ))}
          </ul>
        </section>
      ) : (
        <div className="empty-state">
          <div className="empty-state-icon"><Search size={23} /></div>
          <h3>No patterns found.</h3>
          <p>Try a different spelling, or clear the chapter filter.</p>
          <button type="button" className="text-link" onClick={clearFilters}>Clear search and filters <ArrowRight size={15} /></button>
        </div>
      )}

      <ClayModal
        open={Boolean(selected)}
        onClose={() => setSelected(null)}
        label={selected ? `Grammar pattern ${selected.lesson.koreanPattern} details` : "Grammar pattern details"}
      >
        {selected && <GrammarDetails entry={selected} />}
      </ClayModal>

      <div className="explorer-source-note">
        <ALargeSmall size={14} />
        <span>Patterns and textbook examples come from the chapter pages; Tamil explanations are supplementary learner support.</span>
      </div>
    </div>
  );
}

function GrammarLessonBody({ lesson }: { lesson: GrammarLesson }) {
  return (
    <>
      <div className="grammar-lesson-summary" lang="ta">
        <strong>சுருக்கமாக</strong>
        <p>{lesson.beginnerSummaryTamil}</p>
      </div>

      <div className="grammar-rule-list">
        {lesson.rules.map((rule, ruleIndex) => (
          <section className="grammar-rule-card" key={`${lesson.id}-${ruleIndex}`}>
            <div className="grammar-rule-heading">
              <span>விதி {ruleIndex + 1}</span>
              <strong lang="ta">{rule.titleTamil}</strong>
            </div>
            <p className="grammar-rule-formula">{rule.formula}</p>
            <p className="grammar-rule-explanation" lang="ta">{rule.explanationTamil}</p>
          </section>
        ))}
      </div>

      <div className="grammar-example-list">
        <h5>உதாரணங்கள்</h5>
        {lesson.examples.map((example, exampleIndex) => (
          <article className="grammar-example" key={`${lesson.id}-example-${exampleIndex}`}>
            <div className="grammar-example-topline">
              <span className="grammar-example-korean" lang="ko">{example.korean}</span>
              <span className={`grammar-example-source ${example.source === "textbook" ? "is-textbook" : "is-practice"}`}>
                {example.source === "textbook" ? `புத்தக எடுத்துக்காட்டு · ப. ${example.sourcePage}` : "கூடுதல் எடுத்துக்காட்டு · பயிற்சி"}
              </span>
              <KoreanAudioButton text={example.korean} label={`Listen to example: ${example.korean}`} size="small" />
            </div>
            <p className="grammar-example-romanization" lang="ko-Latn">{example.romanization}</p>
            <p className="grammar-example-tamil" lang="ta">{example.tamilMeaning}</p>
          </article>
        ))}
      </div>

      {lesson.tipTamil && (
        <aside className="grammar-lesson-tip" lang="ta">
          <Lightbulb size={16} />
          <div><strong>நினைவில் கொள்ளுங்கள்</strong><p>{lesson.tipTamil}</p></div>
        </aside>
      )}
    </>
  );
}

function GrammarDetails({ entry }: { entry: GrammarLibraryEntry }) {
  const { lesson, chapter, chapterEnglishTitle, number } = entry;
  return (
    <div className="grammar-detail-content">
      <div className="grammar-detail-top">
        <span className="grammar-list-number">#{number}</span>
        <ClayBadge tone="lavender">Chapter {formatChapter(chapter)}{chapterEnglishTitle ? ` · ${chapterEnglishTitle}` : ""}</ClayBadge>
        <span className="grammar-detail-pages">Book pages {lesson.sourcePages.join(", ")}</span>
      </div>

      <div className="grammar-detail-pattern-row">
        <div>
          <h2 lang="ko">{lesson.koreanPattern}</h2>
          <p lang="ta">{lesson.tamilTitle}</p>
        </div>
        <KoreanAudioButton text={lesson.koreanPattern} label={`Listen to ${lesson.koreanPattern}`} />
      </div>

      <GrammarLessonBody lesson={lesson} />

      <div className="grammar-detail-footer">
        <Link href={`/chapters/${chapter}`} className="clay-button clay-button-soft">
          Open Chapter {formatChapter(chapter)} <ArrowRight size={15} />
        </Link>
      </div>
    </div>
  );
}
