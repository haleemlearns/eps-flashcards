"use client";

import Image from "next/image";
import { useKoreanSpeech } from "@/components/korean-speech-provider";
import { ArrowRight, Bookmark, Check, ChevronRight, Filter, Flame, Heart, LayoutGrid, List, Search, Sparkles, X } from "lucide-react";
import { useCallback, useEffect, useMemo, useState } from "react";
import { FlashcardStudy } from "@/components/flashcard-study";
import { useLearningProgress } from "@/components/progress-provider";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { ClayBadge, ClayButton, ClayCard, ClayModal, ClaySearchBar, VocabularyImage } from "@/components/ui-kit";
import { formatChapter } from "@/lib/utils";
import { STORAGE_KEYS } from "@/lib/storage-keys";
import type { ChapterSummary, VocabularyItem } from "@/types/vocabulary";

type CollectionFilter = "all" | "favorites" | "learned" | "difficult";
const collectionOptions: { id: CollectionFilter; label: string; icon: typeof Sparkles }[] = [
  { id: "all", label: "All words", icon: Sparkles },
  { id: "favorites", label: "Favorites", icon: Heart },
  { id: "learned", label: "Learned", icon: Check },
  { id: "difficult", label: "Difficult", icon: Flame },
];

export function VocabularyExplorer({ items, chapters }: { items: VocabularyItem[]; chapters: ChapterSummary[] }) {
  const progress = useLearningProgress();
  const speech = useKoreanSpeech();
  const playKorean = (item: VocabularyItem) => {
    if (!speech.supported) return;
    const id = `korean-text:${item.korean}`;
    if (speech.isCurrent(id) && speech.snapshot.status === "speaking") speech.pause();
    else if (speech.isCurrent(id) && speech.snapshot.status === "paused") speech.resume();
    else speech.speak(item.korean, { id, label: item.korean });
  };
  const [query, setQuery] = useState("");
  const [collection, setCollection] = useState<CollectionFilter>("all");
  const [chapter, setChapter] = useState("all");
  const [category, setCategory] = useState("all");
  const [difficulty, setDifficulty] = useState("all");
  const [selectedWord, setSelectedWord] = useState<VocabularyItem | null>(null);
  const [studying, setStudying] = useState(false);
  const [studyItems, setStudyItems] = useState<VocabularyItem[]>([]);
  const [view, setView] = useState<"cards" | "list">("cards");
  useEffect(() => {
    try {
      const stored = window.localStorage.getItem(STORAGE_KEYS.vocabularyView);
      if (stored === "list" || stored === "cards") {
        // eslint-disable-next-line react-hooks/set-state-in-effect -- restore the last-used library view from browser storage after hydration.
        setView(stored);
      }
    } catch {
      // Browser storage is optional; the default Cards view stays.
    }
  }, []);

  const changeView = (nextView: "cards" | "list") => {
    setView(nextView);
    try {
      window.localStorage.setItem(STORAGE_KEYS.vocabularyView, nextView);
    } catch {
      // The preference just will not persist in this browser session.
    }
  };

  const categories = useMemo(() => Array.from(new Set(items.map((item) => item.category))), [items]);
  // Stable global serial numbers (1..N across all chapters) that never change with filtering.
  const numberById = useMemo(() => {
    const sorted = [...items].sort((a, b) => a.chapter - b.chapter || a.id.localeCompare(b.id));
    return new Map(sorted.map((item, index) => [item.id, index + 1]));
  }, [items]);
  const filtered = useMemo(() => {
    const normalizedQuery = query.trim().toLocaleLowerCase();
    return items.filter((item) => {
      const matchesQuery = !normalizedQuery || [item.korean, item.romanization, item.tamilMeaning, item.englishMeaning, item.sourceEnglish ?? "", item.category].some((value) => value.toLocaleLowerCase().includes(normalizedQuery));
      const matchesCollection = collection === "all" ||
        (collection === "favorites" && progress.favoriteIds.includes(item.id)) ||
        (collection === "learned" && progress.learnedIds.includes(item.id)) ||
        (collection === "difficult" && progress.difficultIds.includes(item.id));
      return matchesQuery && matchesCollection && (chapter === "all" || item.chapter === Number(chapter)) && (category === "all" || item.category === category) && (difficulty === "all" || item.difficulty === difficulty);
    });
  }, [items, query, collection, chapter, category, difficulty, progress.favoriteIds, progress.learnedIds, progress.difficultIds]);

  const closeModal = useCallback(() => setSelectedWord(null), []);

  useEffect(() => {
    if (new URLSearchParams(window.location.search).get("focus") === "search") {
      document.querySelector<HTMLInputElement>(".explorer-search-panel input")?.focus();
    }
  }, []);

  if (studying) {
    return <div className="explorer-study-wrap page-stack"><button className="study-back-link" onClick={() => setStudying(false)}><X size={15} /> Close study set</button><FlashcardStudy key={studyItems.map((item) => item.id).join("-")} items={studyItems} title="Your filtered vocabulary" onExit={() => setStudying(false)} /></div>;
  }

  return (
    <div className="vocabulary-page page-stack">
      <section className="page-heading-row explorer-heading-row">
        <div><div className="eyebrow"><Search size={14} /> YOUR WORD COLLECTION</div><h1>Explore vocabulary</h1><p>Search by Korean, Tamil, English, or romanization.</p></div>
        <div className="explorer-total"><strong>{items.length}</strong><span>words in your library</span><div className="explorer-tiny-line"><span style={{ width: `${Math.min(100, chapters.filter((item) => item.available).length / 60 * 100)}%` }} /></div><small>{chapters.filter((item) => item.available).length} available chapters</small></div>
      </section>

      <section className="explorer-search-panel">
        <ClaySearchBar value={query} onChange={(event) => setQuery(event.target.value)} placeholder="Try 한국, student, or மாணவர்…" aria-label="Search vocabulary in Korean, Tamil, English, or romanization" />
        <div className="filter-pills collection-pills" role="group" aria-label="Choose vocabulary collection">
          {collectionOptions.map(({ id, label, icon: Icon }) => <button type="button" key={id} className={`filter-pill ${collection === id ? "is-selected" : ""}`} onClick={() => setCollection(id)}><Icon size={14} /> {label}{id === "favorites" && progress.favoriteIds.length > 0 && <span className="pill-count">{progress.favoriteIds.length}</span>}</button>)}
        </div>
      </section>

      <section className="explorer-filter-row" aria-label="Vocabulary filters">
        <span className="filter-row-label"><Filter size={14} /> FILTER BY</span>
        <label className="select-filter"><span>Chapter</span><select value={chapter} onChange={(event) => setChapter(event.target.value)}><option value="all">All chapters</option>{chapters.filter((item) => item.available).map((item) => <option key={item.chapter} value={item.chapter}>Chapter {formatChapter(item.chapter)}</option>)}</select></label>
        <label className="select-filter"><span>Category</span><select value={category} onChange={(event) => setCategory(event.target.value)}><option value="all">All categories</option>{categories.map((item) => <option key={item} value={item}>{item}</option>)}</select></label>
        <label className="select-filter"><span>Difficulty</span><select value={difficulty} onChange={(event) => setDifficulty(event.target.value)}><option value="all">Any level</option><option value="easy">Easy</option><option value="medium">Medium</option><option value="hard">Hard</option></select></label>
        <div className="explorer-filter-spacer" />
        <div className="vocabulary-view-toggle" role="group" aria-label="Vocabulary display">
          <button type="button" className={view === "cards" ? "is-selected" : ""} aria-pressed={view === "cards"} onClick={() => changeView("cards")}><LayoutGrid size={14} /> Cards</button>
          <button type="button" className={view === "list" ? "is-selected" : ""} aria-pressed={view === "list"} onClick={() => changeView("list")}><List size={14} /> Numbered list</button>
        </div>
        <span className="filtered-count"><strong>{filtered.length}</strong> {filtered.length === 1 ? "word" : "words"}</span>
        <ClayButton variant="soft" icon={<Sparkles size={15} />} disabled={filtered.length === 0} onClick={() => { setStudyItems(filtered); setStudying(true); }}>Study results</ClayButton>
      </section>

      {filtered.length ? view === "list" ? (
        <section className="vocabulary-list-wrap clay-card" aria-label="Vocabulary numbered list">
          <ul className="vocabulary-list">
            {filtered.map((item) => {
              const favorite = progress.favoriteIds.includes(item.id);
              const learned = progress.learnedIds.includes(item.id);
              const difficult = progress.difficultIds.includes(item.id);
              const number = numberById.get(item.id) ?? 0;
              return (
                <li key={item.id} className={`vocabulary-list-row vocab-list-row${learned ? " is-learned" : ""}`}>
                  <span className="vocabulary-list-number" aria-label={`Word number ${number}`}>{number}</span>
                  <button type="button" className="vocab-list-thumb" onClick={() => setSelectedWord(item)} aria-label={`Open details for ${item.korean}, ${item.englishMeaning}`}>
                    <Image src={item.image} alt="" width={144} height={144} sizes="72px" loading="lazy" />
                  </button>
                  <span className="vocab-list-copy">
                    <span className="vocab-list-category">{item.category}</span>
                    <button type="button" className="vocab-list-korean" lang="ko" onClick={() => playKorean(item)} aria-label={`Listen to ${item.korean}`} title="Click to listen">{item.korean}</button>
                    <span className="vocab-list-romaji">{item.romanization}</span>
                    <button type="button" className="vocab-list-meanings" onClick={() => setSelectedWord(item)} aria-label={`Open details for ${item.korean}, ${item.englishMeaning}`}>
                      <span className="vocab-list-tamil"><small>தமிழ் · LEARNER SUPPORT</small><strong lang="ta">{item.tamilMeaning}</strong></span>
                      <span className="vocab-list-english"><small>{item.sourceEnglish ? "TEXTBOOK ENGLISH" : "ENGLISH"}</small><strong>{item.sourceEnglish ?? item.englishMeaning}</strong></span>
                    </button>
                  </span>
                  <span className="vocab-list-side">
                    <span className="vocabulary-list-chapter">Ch {formatChapter(item.chapter)}</span>
                    {learned && <span className="vocabulary-list-learned" title="Learned"><Check size={14} /><span className="sr-only">Learned</span></span>}
                  </span>
                  <span className="vocabulary-list-actions">
                    <button type="button" className={`tile-action ${favorite ? "is-favorite" : ""}`} onClick={() => progress.toggleFavorite(item.id)} aria-label={favorite ? "Remove from favorites" : "Add to favorites"} title={favorite ? "Remove favorite" : "Add favorite"}><Heart size={15} fill={favorite ? "currentColor" : "none"} /></button>
                    <button type="button" className={`tile-action ${difficult ? "is-difficult" : ""}`} onClick={() => progress.toggleDifficult(item.id)} aria-label={difficult ? "Remove from difficult list" : "Mark as difficult"} title={difficult ? "Remove from difficult list" : "Mark difficult"}><Flame size={15} fill={difficult ? "currentColor" : "none"} /></button>
                  </span>
                </li>
              );
            })}
          </ul>
        </section>
      ) : (
        <section className="vocabulary-grid" aria-label="Vocabulary results">
        {filtered.map((item, index) => {
          const favorite = progress.favoriteIds.includes(item.id);
          const learned = progress.learnedIds.includes(item.id);
          const difficult = progress.difficultIds.includes(item.id);
          const tone = item.category === "Countries" ? "blue" : item.category === "Occupations" ? "mint" : "lavender";
          return (
            <ClayCard key={item.id} className="vocabulary-tile" style={{ animationDelay: `${Math.min(index * 35, 350)}ms` } as React.CSSProperties}>
              <button type="button" className="vocabulary-card-open" onClick={() => setSelectedWord(item)} aria-label={`Open details for ${item.korean}, ${item.englishMeaning}`}>
                <div className="vocabulary-card-image"><VocabularyImage src={item.image} alt={`${item.englishMeaning} illustration`} /></div>
                <div className="vocabulary-card-copy">
                  <div className="vocab-card-topline"><ClayBadge tone={tone}>{item.category}</ClayBadge>{learned && <span className="learned-marker"><Check size={12} /> Learned</span>}</div>
                  <div className="vocabulary-korean" lang="ko">{item.korean}</div>
                  <div className="vocabulary-romaji">{item.romanization}</div>
                  <div className="vocabulary-tamil"><span>தமிழ் · LEARNER SUPPORT</span><strong lang="ta">{item.tamilMeaning}</strong></div>
                  <div className="vocabulary-english"><span>{item.sourceEnglish ? "TEXTBOOK ENGLISH" : "ENGLISH"}</span><strong>{item.sourceEnglish ?? item.englishMeaning}</strong></div>
                </div>
                <span className="vocabulary-card-arrow"><ChevronRight size={16} /></span>
              </button>
              <div className="vocabulary-card-actions">
                <KoreanAudioButton text={item.korean} label={`Listen to ${item.korean}`} size="small" />
                <button type="button" className={`tile-action ${favorite ? "is-favorite" : ""}`} onClick={() => progress.toggleFavorite(item.id)} aria-label={favorite ? "Remove from favorites" : "Add to favorites"} title={favorite ? "Remove favorite" : "Add favorite"}><Heart size={15} fill={favorite ? "currentColor" : "none"} /></button>
                <button type="button" className={`tile-action ${difficult ? "is-difficult" : ""}`} onClick={() => progress.toggleDifficult(item.id)} aria-label={difficult ? "Remove from difficult list" : "Mark as difficult"} title={difficult ? "Remove from difficult list" : "Mark difficult"}><Flame size={15} fill={difficult ? "currentColor" : "none"} /></button>
              </div>
            </ClayCard>
          );
        })}
        </section>
      ) : <div className="empty-state"><div className="empty-state-icon"><Search size={23} /></div><h3>No words found.</h3><p>Try a different spelling, clear a filter, or switch to another collection.</p><button type="button" className="text-link" onClick={() => { setQuery(""); setCollection("all"); setChapter("all"); setCategory("all"); setDifficulty("all"); }}>Clear all filters <ArrowRight size={15} /></button></div>}

      <ClayModal open={Boolean(selectedWord)} onClose={closeModal} label={selectedWord ? `${selectedWord.korean} vocabulary details` : "Vocabulary details"} className="word-detail-modal">
        {selectedWord && <VocabularyDetails item={selectedWord} onClose={closeModal} />}
      </ClayModal>
      <div className="explorer-source-note"><Sparkles size={14} /><span>Words come from the available chapter data. Chapter 1’s printed English glosses are identified separately from its supplementary learner translations.</span></div>
    </div>
  );
}

function VocabularyDetails({ item, onClose }: { item: VocabularyItem; onClose: () => void }) {
  const progress = useLearningProgress();
  const favorite = progress.favoriteIds.includes(item.id);
  const learned = progress.learnedIds.includes(item.id);
  const difficult = progress.difficultIds.includes(item.id);
  const tone = item.category === "Countries" ? "blue" : item.category === "Occupations" ? "mint" : "lavender";

  return (
    <div className="word-detail-content">
      <div className="word-detail-visual"><VocabularyImage src={item.image} alt={`${item.englishMeaning} illustration`} /><span className="detail-chapter-pill">Chapter {formatChapter(item.chapter)}</span></div>
      <div className="word-detail-copy">
        <div className="word-detail-top"><ClayBadge tone={tone}>{item.category}</ClayBadge><button type="button" className={`tile-action ${favorite ? "is-favorite" : ""}`} onClick={() => progress.toggleFavorite(item.id)} aria-label={favorite ? "Remove from favorites" : "Add to favorites"}><Heart size={17} fill={favorite ? "currentColor" : "none"} /></button></div>
        <div className="word-detail-korean-row"><div><h2 lang="ko">{item.korean}</h2><p>{item.romanization}</p></div><KoreanAudioButton text={item.korean} label={`Listen to ${item.korean}`} /></div>
        <div className="word-detail-translations">
          <div><span>தமிழ் · LEARNER SUPPORT</span><strong lang="ta">{item.tamilMeaning}</strong></div>
          <div><span>{item.sourceEnglish ? "ENGLISH · TEXTBOOK GLOSS" : "ENGLISH"}</span><strong>{item.sourceEnglish ?? item.englishMeaning}</strong></div>
          {item.sourceEnglish && item.englishMeaning.trim().toLocaleLowerCase() !== item.sourceEnglish.trim().toLocaleLowerCase() && <div><span>ENGLISH LEARNER NOTE · SUPPLEMENTARY</span><strong>{item.englishMeaning}</strong></div>}
        </div>
        <div className="word-detail-example">
          <div className="example-heading"><span>{item.exampleSentence.source === "textbook" ? "TEXTBOOK KOREAN EXAMPLE" : "SUPPLEMENTARY GUIDED PRACTICE · NOT A TEXTBOOK QUOTE"}</span><KoreanAudioButton text={item.exampleSentence.korean} label={`Listen to example ${item.exampleSentence.korean}`} size="small" /></div>
          <p className="example-korean" lang="ko">{item.exampleSentence.korean}</p><p className="example-romanization">{item.exampleSentence.romanization}</p>
          <div className="example-translation-row"><span className="example-translation-label">{item.exampleSentence.source === "textbook" ? "Tamil translation" : "Tamil learner support · supplementary"}</span><p className="example-tamil" lang="ta">{item.exampleSentence.tamilMeaning}</p></div>
          <div className="example-translation-row"><span className="example-translation-label">{item.exampleSentence.source === "textbook" ? "English translation" : "English learner support · supplementary"}</span><p className="example-english">{item.exampleSentence.englishMeaning}</p></div>
        </div>
        <div className="word-detail-actions"><button type="button" className={`mark-button mark-learned ${learned ? "is-marked" : ""}`} onClick={() => progress.toggleLearned(item.id)}>{learned ? <Check size={16} /> : <Bookmark size={16} />}{learned ? "Learned" : "Mark learned"}</button><button type="button" className={`mark-button mark-difficult ${difficult ? "is-marked" : ""}`} onClick={() => progress.toggleDifficult(item.id)}><Flame size={16} />{difficult ? "On focus list" : "Mark difficult"}</button><button type="button" className="clay-button clay-button-soft detail-done" onClick={onClose}>Done <ArrowRight size={15} /></button></div>
      </div>
    </div>
  );
}
