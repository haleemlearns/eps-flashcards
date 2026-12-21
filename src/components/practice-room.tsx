"use client";

import Link from "next/link";
import { ArrowLeft, ArrowRight, BookOpen, CalendarClock, Check, Compass, Flame, Heart, Layers3, Sparkles } from "lucide-react";
import { useMemo, useState } from "react";
import { FlashcardStudy } from "@/components/flashcard-study";
import { useLearningProgress } from "@/components/progress-provider";
import { isReviewDue } from "@/lib/progress-storage";
import { ClayBadge, ClayCard } from "@/components/ui-kit";
import type { VocabularyItem } from "@/types/vocabulary";

type PracticeCollection = "due" | "new" | "focus" | "favorites" | "all";
const collectionOptions: { id: PracticeCollection; label: string; short: string; icon: typeof CalendarClock }[] = [
  { id: "due", label: "Due for review", short: "Due", icon: CalendarClock },
  { id: "new", label: "New to you", short: "New", icon: Sparkles },
  { id: "focus", label: "Focus words", short: "Focus", icon: Flame },
  { id: "favorites", label: "Favorites", short: "Saved", icon: Heart },
  { id: "all", label: "All vocabulary", short: "All", icon: Layers3 },
];

export function PracticeRoom({ items }: { items: VocabularyItem[] }) {
  const progress = useLearningProgress();
  const [collection, setCollection] = useState<PracticeCollection>("due");
  const [chapterFilter, setChapterFilter] = useState("all");
  const [activeItems, setActiveItems] = useState<VocabularyItem[]>([]);
  const [practicing, setPracticing] = useState(false);
  const availableChapters = useMemo(() => Array.from(new Set(items.map((item) => item.chapter))).sort((a, b) => a - b), [items]);
  const chapterItems = useMemo(() => chapterFilter === "all" ? items : items.filter((item) => item.chapter === Number(chapterFilter)), [chapterFilter, items]);
  const now = new Date();

  const dueItems = chapterItems.filter((item) => {
    const schedule = progress.reviewSchedule[item.id];
    return schedule ? isReviewDue(schedule, now) : progress.difficultIds.includes(item.id) || progress.favoriteIds.includes(item.id);
  });
  const counts: Record<PracticeCollection, number> = {
    due: dueItems.length,
    new: chapterItems.filter((item) => !progress.seenIds.includes(item.id)).length,
    focus: chapterItems.filter((item) => progress.difficultIds.includes(item.id)).length,
    favorites: chapterItems.filter((item) => progress.favoriteIds.includes(item.id)).length,
    all: chapterItems.length,
  };
  const selectedItems = useMemo(() => {
    if (collection === "due") return dueItems;
    if (collection === "new") return chapterItems.filter((item) => !progress.seenIds.includes(item.id));
    if (collection === "focus") return chapterItems.filter((item) => progress.difficultIds.includes(item.id));
    if (collection === "favorites") return chapterItems.filter((item) => progress.favoriteIds.includes(item.id));
    return chapterItems;
  }, [chapterItems, collection, dueItems, progress.difficultIds, progress.favoriteIds, progress.seenIds]);

  if (practicing) {
    return <div className="practice-page page-stack"><button className="study-back-link" type="button" onClick={() => setPracticing(false)}><ArrowLeft size={15} /> Back to practice setup</button><FlashcardStudy key={activeItems.map((item) => item.id).join("-")} items={activeItems} title={`${collectionOptions.find((option) => option.id === collection)?.label ?? "Practice"} · ${activeItems.length} cards`} onExit={() => setPracticing(false)} /></div>;
  }

  return (
    <div className="practice-page page-stack">
      <section className="page-heading-row">
        <div><div className="eyebrow"><Sparkles size={14} /> RETRIEVE · REVEAL · REVIEW</div><h1>Practice</h1><p>Study from the same vocabulary library used in Book Mode.</p></div>
        <div className="practice-total clay-card"><strong>{items.length}</strong><span>words in library</span></div>
      </section>

      <section className="practice-intro clay-card">
        <div className="practice-intro-icon"><CalendarClock size={22} /></div>
        <div><strong>Review when your cards are due.</strong><p>After you reveal a card, rate how well you recalled it. A local schedule sets the next review; it does not score textbook activities.</p></div>
        <ClayBadge tone="mint">Saved on this device</ClayBadge>
      </section>

      <div className="practice-filter-row">
        <label className="select-filter"><span>Chapter</span><select value={chapterFilter} onChange={(event) => setChapterFilter(event.target.value)} aria-label="Filter practice by chapter"><option value="all">All available</option>{availableChapters.map((chapter) => <option value={chapter} key={chapter}>Chapter {String(chapter).padStart(2, "0")}</option>)}</select></label>
        <div className="filter-pills practice-collection-pills" role="tablist" aria-label="Practice collection">
          {collectionOptions.map(({ id, label, icon: Icon }) => <button key={id} type="button" role="tab" aria-selected={collection === id} className={`filter-pill ${collection === id ? "is-selected" : ""}`} onClick={() => setCollection(id)}><Icon size={14} /> <span>{label}</span><b>{counts[id]}</b></button>)}
        </div>
      </div>

      <section className="practice-session-card clay-card">
        <div className="practice-session-art"><BookOpen size={26} /></div>
        <div className="practice-session-copy">
          <div className="eyebrow">{collectionOptions.find((option) => option.id === collection)?.short.toUpperCase()} SET</div>
          <h2>{collectionOptions.find((option) => option.id === collection)?.label}</h2>
          <p>{selectedItems.length ? `${selectedItems.length} cards ready. Try to recall the meaning before turning a card over.` : collection === "due" ? "Nothing is due yet. Mark a focus word or rate a card after recalling it to start a personal review schedule." : "There are no cards in this collection yet. Explore the vocabulary library to begin."}</p>
        </div>
        <button type="button" className="clay-button clay-button-primary" disabled={!selectedItems.length} onClick={() => { setActiveItems(selectedItems); setPracticing(true); }}><Sparkles size={16} /> Start practice <ArrowRight size={16} /></button>
      </section>

      <section className="practice-how-grid" aria-label="How review scheduling works">
        <ClayCard className="practice-how-card"><span className="practice-how-number">01</span><div><strong>Recall first</strong><p>Look at the Korean word and try to remember its meaning.</p></div></ClayCard>
        <ClayCard className="practice-how-card"><span className="practice-how-number">02</span><div><strong>Reveal the support</strong><p>Check the English gloss, Tamil learner translation, and supplementary example.</p></div></ClayCard>
        <ClayCard className="practice-how-card"><span className="practice-how-number">03</span><div><strong>Set your next review</strong><p>Again, Hard, Good, or Easy updates a local spaced-review date.</p></div></ClayCard>
      </section>

      <div className="practice-bottom-links"><span><Check size={14} /> No account needed · local-only progress</span><Link href="/vocabulary" className="text-link">Open the global vocabulary library <Compass size={15} /></Link></div>
    </div>
  );
}
