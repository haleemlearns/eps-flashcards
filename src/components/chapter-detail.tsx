"use client";

import Link from "next/link";
import { ArrowLeft, ArrowRight, BookOpen, BookOpenCheck, Check, ChevronRight, Compass, FileText, FileUp, Flame, Globe, Headphones, Layers3, MessageCircle, Sparkles } from "lucide-react";
import { useMemo, useState } from "react";
import { ChapterBookView, ChapterMaterialView, type ChapterMaterialKind } from "@/components/chapter-book";
import { FlashcardStudy } from "@/components/flashcard-study";
import { GrammarLessons } from "@/components/grammar-lessons";
import { useLearningProgress } from "@/components/progress-provider";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { KoreanText } from "@/components/korean-text";
import { ClayBadge, ClayButton, ClayCard, VocabularyImage } from "@/components/ui-kit";
import { formatChapter } from "@/lib/utils";
import type { ChapterContent, VocabularyItem } from "@/types/vocabulary";

const EMPTY_VOCABULARY: VocabularyItem[] = [];
const EMPTY_CATEGORIES: string[] = [];

const chapterTabs = [
  { id: "overview", label: "Overview", icon: Compass },
  { id: "words", label: "Vocabulary", icon: BookOpen },
  { id: "conversation", label: "Conversation", icon: MessageCircle },
  { id: "culture", label: "Culture", icon: Globe },
  { id: "reading", label: "Reading Questions", icon: FileText },
  { id: "listening", label: "Listening Questions", icon: Headphones },
  { id: "book", label: "Book", icon: BookOpenCheck },
  { id: "flashcards", label: "Practice", icon: Sparkles },
  { id: "revision", label: "Revision", icon: Flame },
] as const;

type Mode = (typeof chapterTabs)[number]["id"];

function ChapterModeTabs({ mode, onChange }: { mode: Mode; onChange: (mode: Mode) => void }) {
  return <div className="chapter-mode-tabs" role="tablist" aria-label="Chapter sections">
    {chapterTabs.map((tab) => {
      const Icon = tab.icon;
      return <button key={tab.id} type="button" role="tab" aria-label={tab.label} aria-selected={mode === tab.id} className={mode === tab.id ? "is-active" : ""} onClick={() => onChange(tab.id)}><Icon size={16} /> {tab.label}</button>;
    })}
  </div>;
}

function ChapterMaterialUnavailable({ chapter, title }: { chapter: number; title: string }) {
  return <section className="chapter-material-empty clay-card"><div className="chapter-material-empty-icon"><BookOpen size={19} /></div><span className="eyebrow">CHAPTER {formatChapter(chapter)} · SOURCE MATERIAL</span><h2>{title}</h2><p>Textbook source material has not been added for this chapter yet. Content and answer keys are never invented.</p></section>;
}

export function ChapterDetail({ chapterNumber, content }: { chapterNumber: number; content: ChapterContent | null }) {
  const [mode, setMode] = useState<Mode>("overview");
  const [category, setCategory] = useState("All words");
  const [studyItems, setStudyItems] = useState<VocabularyItem[]>(() => content?.vocabulary ?? EMPTY_VOCABULARY);
  const progress = useLearningProgress();

  const vocabulary = content?.vocabulary ?? EMPTY_VOCABULARY;
  const categoryNames = content?.categories ?? EMPTY_CATEGORIES;
  const chapterLabel = `Chapter ${formatChapter(content?.chapter ?? chapterNumber)}`;
  const chapterPrefix = `ch${formatChapter(content?.chapter ?? chapterNumber)}-`;
  const chapterDescription = content?.description ?? (content?.chapter === 1
    ? "Introduce yourself with the words for countries, occupations, and the essential expressions in between."
    : "Explore this chapter’s Korean vocabulary and build confidence one card at a time.");
  const aboutSet = content?.source.notes;
  const sourceReviewLabel = content?.source.verificationStatus === "verified" ? "VOCABULARY SOURCE REVIEWED" : "VOCABULARY READY";
  const heroImage = content?.heroImage ?? vocabulary[0]?.image;
  const practicePattern = content?.practicePattern;
  const selectedItems = useMemo(() => category === "All words" ? vocabulary : vocabulary.filter((item) => item.category === category), [category, vocabulary]);
  const categoryCounts = categoryNames.map((name) => ({ name, count: vocabulary.filter((item) => item.category === name).length }));
  const learnedCount = vocabulary.filter((item) => progress.learnedIds.includes(item.id)).length;
  const completion = vocabulary.length ? Math.round((learnedCount / vocabulary.length) * 100) : 0;
  const changeMode = (nextMode: Mode) => {
    if (nextMode === "flashcards") setStudyItems(selectedItems);
    if (nextMode === "revision") setStudyItems(vocabulary.filter((item) => progress.difficultIds.includes(item.id)));
    setMode(nextMode);
  };
  const renderSourceMode = () => {
    if (mode === "conversation" || mode === "culture" || mode === "reading" || mode === "listening") {
      return <ChapterMaterialView book={content?.book} vocabulary={vocabulary} chapter={chapterNumber} kind={mode as ChapterMaterialKind} />;
    }
    if (mode === "book") {
      return content?.book
        ? <ChapterBookView book={content.book} vocabulary={vocabulary} chapter={chapterNumber} />
        : <ChapterMaterialUnavailable chapter={chapterNumber} title="Book pages" />;
    }
    return null;
  };

  if (!content) {
    return (
      <div className="pending-chapter-page page-stack">
        <Link href="/chapters" className="study-back-link"><ArrowLeft size={15} /> All chapters</Link>
        <section className="pending-chapter-hero">
          <div className="pending-chapter-orbit"><span>{formatChapter(chapterNumber)}</span><FileUp size={26} /></div>
          <div className="eyebrow"><Sparkles size={14} /> SOURCE MATERIAL NEEDED</div>
          <h1>Chapter {formatChapter(chapterNumber)} is waiting for its source.</h1>
          <p>We haven’t added vocabulary for this chapter yet. Share its textbook pages when ready; this space will then fill with reviewed Korean, Tamil, English, romanization, and visual cards.</p>
          <ClayBadge tone="peach">No placeholder words · no invented textbook content</ClayBadge>
          <Link className="clay-button clay-button-soft pending-back-button" href="/chapters"><span>Return to chapter path</span><ArrowRight size={16} /></Link>
        </section>
        <ChapterModeTabs mode={mode} onChange={changeMode} />
        {mode === "overview" ? (
          <div className="pending-note-row"><div><BookOpen size={18} /><span><strong>Data-first chapter system</strong><small>Each chapter loads from a separate JSON file when it’s added.</small></span></div><Link href="/chapters" className="text-link">See available chapter <ChevronRight size={15} /></Link></div>
        ) : mode === "words" || mode === "flashcards" || mode === "revision" ? (
          <ChapterMaterialUnavailable chapter={chapterNumber} title={mode === "words" ? "Vocabulary" : mode === "flashcards" ? "Practice" : "Revision"} />
        ) : renderSourceMode()}
      </div>
    );
  }

  return (
    <div className="chapter-detail-page page-stack">
      <Link href="/chapters" className="study-back-link"><ArrowLeft size={15} /> All chapters</Link>
      <section className="chapter-detail-hero">
        <div className="chapter-hero-copy">
          <div className="eyebrow"><span className="tiny-live-dot" /> CHAPTER {formatChapter(content.chapter)} · {sourceReviewLabel}</div>
          <h1>{content.englishTitle}</h1>
          <KoreanText text={content.title} id={`chapter:${content.chapter}:title`} label={`Chapter title: ${content.title}`} className="chapter-title-korean" audioSize="normal" />
          <p className="chapter-hero-description">{chapterDescription}</p>
          <div className="chapter-hero-badges"><ClayBadge tone="blue"><BookOpen size={13} /> {content.vocabulary.length} vocabulary cards</ClayBadge><ClayBadge tone="mint"><Layers3 size={13} /> {categoryCounts.length} learning groups</ClayBadge></div>
          <div className="chapter-hero-actions"><ClayButton icon={<Sparkles size={16} />} onClick={() => changeMode("flashcards")}>Start learning</ClayButton><button className="chapter-secondary-action" onClick={() => { setCategory("All words"); changeMode("revision"); }}><Flame size={16} /> Review focus words <span>{progress.difficultIds.filter((id) => id.startsWith(chapterPrefix)).length}</span></button></div>
        </div>
        <div className="chapter-hero-art" aria-hidden="true"><div className="chapter-hero-halo" />{heroImage && <div className="chapter-hero-flag"><VocabularyImage src={heroImage} alt="" /></div>}<div className="chapter-hero-sticker">{content.title} <span>{formatChapter(content.chapter)}</span></div><div className="chapter-hero-mini"><strong>{completion}%</strong><small>chapter learned</small></div></div>
        <div className="chapter-hero-progress"><div className="chapter-hero-progress-label"><span>Your chapter progress</span><b>{learnedCount} / {content.vocabulary.length} words</b></div><div className="chapter-progress-track"><span style={{ width: `${completion}%` }} /></div></div>
      </section>

      <ChapterModeTabs mode={mode} onChange={changeMode} />

      {(mode === "flashcards" || mode === "revision") && <FlashcardStudy key={`${mode}-${category}`} items={studyItems} title={mode === "revision" ? `${chapterLabel} focus review` : `${category === "All words" ? chapterLabel : category} practice`} onExit={() => setMode("overview")} />}

      {mode === "overview" && (
        <>
          <div className="section-heading-row chapter-section-heading"><div><span className="eyebrow">A FEW WAYS IN</span><h2>Choose your first set.</h2><p>Pick a group to focus your practice—or mix every word together.</p></div><button className="text-link" onClick={() => setMode("words")}>See all vocabulary <ArrowRight size={16} /></button></div>
          <section className="category-card-grid">
            {categoryCounts.map((group, index) => {
              const colors = ["category-lavender", "category-mint", "category-peach"];
              const sample = content.vocabulary.find((item) => item.category === group.name);
              return (
                <button key={group.name} type="button" className={`category-card ${colors[index % colors.length]}`} onClick={() => { setCategory(group.name); setStudyItems(content.vocabulary.filter((item) => item.category === group.name)); setMode("flashcards"); }}>
                  <span className="category-card-count">{String(group.count).padStart(2, "0")} WORDS</span>
                  <span className="category-card-image">{sample && <VocabularyImage src={sample.image} alt="" />}</span>
                  <span className="category-card-title"><strong>{group.name === "Related words" ? "First expressions" : group.name}</strong><small>{content.categoryDescriptions?.[group.name] ?? (group.name === "Countries" ? "Where are you from?" : group.name === "Occupations" ? "What do you do?" : group.name === "Related words" ? "Small words, big meaning" : "Explore the words in this group")}</small></span>
                  <span className="category-card-arrow"><ArrowRight size={17} /></span>
                </button>
              );
            })}
          </section>
          {content.grammarLessons?.length ? (
            <GrammarLessons lessons={content.grammarLessons} />
          ) : (
            <ClayCard className="chapter-grammar-note"><div className="grammar-note-icon"><Sparkles size={19} /></div><div><span className="eyebrow">A PATTERN TO TRY</span><h3>{practicePattern?.korean ?? `저는 ${content.vocabulary.find((item) => item.category === "Occupations")?.korean ?? "학생"}입니다.`}</h3><p>{practicePattern ? <><span lang="ta">{practicePattern.tamilMeaning}</span> · {practicePattern.englishMeaning}{practicePattern.note && <small>{practicePattern.note}</small>}</> : <>“I am a …” · A guided practice pattern from this chapter, not a quoted textbook sentence.</>}</p></div><KoreanAudioButton text={practicePattern?.korean ?? `저는 ${content.vocabulary.find((item) => item.category === "Occupations")?.korean ?? "학생"}입니다.`} label="Listen to the sample pattern" /></ClayCard>
          )}
          <div className="chapter-source-callout"><Sparkles size={15} /><p><strong>About this set.</strong> {aboutSet}</p></div>
        </>
      )}

      {mode === "words" && (
        <section className="chapter-words-view">
          <div className="section-heading-row chapter-section-heading"><div><span className="eyebrow">CHAPTER {formatChapter(content.chapter)} WORD LIST</span><h2>Meet each word.</h2><p>Listen to pronunciation or save a word for a second look.</p></div><div className="word-list-count">{selectedItems.length} words</div></div>
          <div className="filter-pills chapter-word-filters"><button type="button" className={category === "All words" ? "filter-pill is-selected" : "filter-pill"} onClick={() => setCategory("All words")}>All words <span>{content.vocabulary.length}</span></button>{categoryCounts.map((group) => <button type="button" key={group.name} className={category === group.name ? "filter-pill is-selected" : "filter-pill"} onClick={() => setCategory(group.name)}>{group.name} <span>{group.count}</span></button>)}</div>
          <div className="chapter-word-grid">
            {selectedItems.map((item) => {
              const learned = progress.learnedIds.includes(item.id);
              return <ClayCard className="chapter-word-card" key={item.id}><VocabularyImage src={item.image} alt={`${item.englishMeaning} illustration`} /><div className="chapter-word-card-main"><ClayBadge tone={item.category === "Countries" ? "blue" : item.category === "Occupations" ? "mint" : "lavender"}>{item.category}</ClayBadge><div className="chapter-word-korean" lang="ko">{item.korean}</div><div className="chapter-word-romanization">{item.romanization}</div><div className="chapter-word-tamil"><span>தமிழ் · LEARNER SUPPORT</span><strong lang="ta">{item.tamilMeaning}</strong></div><div className="chapter-word-english"><span>{item.sourceEnglish ? "TEXTBOOK ENGLISH" : "ENGLISH"}</span><strong>{item.sourceEnglish ?? item.englishMeaning}</strong>{item.sourceEnglish && item.englishMeaning.trim().toLocaleLowerCase() !== item.sourceEnglish.trim().toLocaleLowerCase() && <small>Supplementary English note: {item.englishMeaning}</small>}</div></div><div className="chapter-word-actions"><KoreanAudioButton text={item.korean} label={`Listen to ${item.korean}`} size="small" /><button type="button" className={`tiny-action ${learned ? "is-learned" : ""}`} onClick={() => progress.toggleLearned(item.id)} aria-label={learned ? "Mark as not learned" : "Mark as learned"}>{learned ? <Check size={16} /> : <span className="word-check-empty" />}</button></div></ClayCard>;
            })}
          </div>
        </section>
      )}

      {renderSourceMode()}
    </div>
  );
}
