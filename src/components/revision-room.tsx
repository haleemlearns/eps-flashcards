"use client";

import Link from "next/link";
import { ArrowLeft, ArrowRight, Bookmark, CalendarClock, Check, Clock3, Flame, Heart, History, Shuffle, Sparkles } from "lucide-react";
import { useMemo, useState } from "react";
import { FlashcardStudy } from "@/components/flashcard-study";
import { useLearningProgress } from "@/components/progress-provider";
import { isReviewDue } from "@/lib/progress-storage";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { ClayBadge, ClayCard, VocabularyImage } from "@/components/ui-kit";
import type { VocabularyItem } from "@/types/vocabulary";

type RevisionMode = "due" | "focus" | "favorites" | "recent" | "random";
const modes: { id: RevisionMode; label: string; description: string; icon: typeof Flame }[] = [
  { id: "due", label: "Due for review", description: "Scheduled or flagged cards", icon: CalendarClock },
  { id: "focus", label: "Focus words", description: "Words marked difficult", icon: Flame },
  { id: "favorites", label: "Favorites", description: "Your saved collection", icon: Heart },
  { id: "recent", label: "Recently seen", description: "Words you have visited", icon: History },
  { id: "random", label: "Surprise me", description: "A gentle mixed review", icon: Shuffle },
];

function takeRandom<T>(items: T[], count: number) {
  const shuffled = [...items];
  for (let index = shuffled.length - 1; index > 0; index -= 1) {
    const other = Math.floor(Math.random() * (index + 1));
    [shuffled[index], shuffled[other]] = [shuffled[other], shuffled[index]];
  }
  return shuffled.slice(0, count);
}

export function RevisionRoom({ items }: { items: VocabularyItem[] }) {
  const progress = useLearningProgress();
  const [mode, setMode] = useState<RevisionMode>("focus");
  const [practice, setPractice] = useState(false);
  const [practiceItems, setPracticeItems] = useState<VocabularyItem[]>([]);

  const currentItems = useMemo(() => {
    if (mode === "due") {
      const now = new Date();
      return items.filter((item) => {
        const schedule = progress.reviewSchedule[item.id];
        return schedule ? isReviewDue(schedule, now) : progress.difficultIds.includes(item.id) || progress.favoriteIds.includes(item.id);
      });
    }
    if (mode === "focus") return items.filter((item) => progress.difficultIds.includes(item.id));
    if (mode === "favorites") return items.filter((item) => progress.favoriteIds.includes(item.id));
    if (mode === "recent") return progress.seenIds.slice().reverse().map((id) => items.find((item) => item.id === id)).filter((item): item is VocabularyItem => Boolean(item)).slice(0, 12);
    return takeRandom(items, Math.min(items.length, 10));
  }, [mode, items, progress.difficultIds, progress.favoriteIds, progress.reviewSchedule, progress.seenIds]);

  if (practice) return <div className="revision-practice-page page-stack"><button type="button" className="study-back-link" onClick={() => setPractice(false)}><ArrowLeft size={15} /> Back to revision room</button><FlashcardStudy key={practiceItems.map((item) => item.id).join("-")} items={practiceItems} title={mode === "random" ? "Surprise review" : `${modes.find((item) => item.id === mode)?.label ?? "Revision"} practice`} onExit={() => setPractice(false)} /></div>;

  const now = new Date();
  const counts: Record<RevisionMode, number> = {
    due: items.filter((item) => progress.reviewSchedule[item.id] ? isReviewDue(progress.reviewSchedule[item.id], now) : progress.difficultIds.includes(item.id) || progress.favoriteIds.includes(item.id)).length,
    focus: items.filter((item) => progress.difficultIds.includes(item.id)).length,
    favorites: items.filter((item) => progress.favoriteIds.includes(item.id)).length,
    recent: Math.min(progress.seenIds.filter((id) => items.some((item) => item.id === id)).length, 12),
    random: Math.min(items.length, 10),
  };

  return (
    <div className="revision-page page-stack">
      <section className="page-heading-row revision-heading-row">
        <div><div className="eyebrow"><Sparkles size={14} /> A FRIENDLY SECOND LOOK</div><h1>Revision room</h1><p>Return to due cards, focus words, and favorites.</p></div>
        <div className="revision-ring"><span><strong>{new Set([...progress.difficultIds, ...progress.favoriteIds]).size}</strong><small>saved for later</small></span></div>
      </section>

      <section className="revision-welcome-card">
        <div className="revision-welcome-icon"><History size={22} /></div>
        <div><strong>Recall is where learning gets stronger.</strong><p>Choose a collection, listen once, and try to remember before you flip the card.</p></div>
        <div className="revision-welcome-tag"><Clock3 size={14} /> Your progress stays on this device</div>
      </section>

      <div className="revision-mode-grid" role="tablist" aria-label="Revision collections">
        {modes.map(({ id, label, description, icon: Icon }) => <button type="button" role="tab" aria-selected={mode === id} key={id} className={`revision-mode-card ${mode === id ? "is-selected" : ""}`} onClick={() => setMode(id)}><span className={`revision-mode-icon mode-${id}`}><Icon size={19} /></span><span className="revision-mode-copy"><strong>{label}</strong><small>{description}</small></span><span className="revision-mode-count">{counts[id]}</span></button>)}
      </div>

      <section className="revision-collection">
        <div className="section-heading-row"><div><span className="eyebrow">{mode === "random" ? "A LITTLE SURPRISE" : "YOUR COLLECTION"}</span><h2>{modes.find((item) => item.id === mode)?.label}</h2><p>{currentItems.length ? `${currentItems.length} words ready for your next review.` : "Your list is ready when you are."}</p></div><button type="button" className="clay-button clay-button-primary" onClick={() => { setPracticeItems(currentItems); setPractice(true); }} disabled={!currentItems.length}>{mode === "random" ? <Shuffle size={16} /> : <Sparkles size={16} />} Practice set <ArrowRight size={16} /></button></div>

        {currentItems.length ? <div className="revision-word-list">
          {currentItems.map((item, index) => {
            const learned = progress.learnedIds.includes(item.id);
            const favorite = progress.favoriteIds.includes(item.id);
            const difficult = progress.difficultIds.includes(item.id);
            return <ClayCard className="revision-word-row" key={item.id}><div className="revision-row-number">{String(index + 1).padStart(2, "0")}</div><VocabularyImage src={item.image} alt={`${item.englishMeaning} illustration`} /><div className="revision-row-copy"><div className="revision-row-top"><ClayBadge tone={item.category === "Countries" ? "blue" : item.category === "Occupations" ? "mint" : "lavender"}>{item.category}</ClayBadge>{learned && <span className="learned-marker"><Check size={12} /> Learned</span>}</div><strong className="revision-word-korean" lang="ko">{item.korean}</strong><span className="revision-gloss-labels"><span>தமிழ் learner support</span><i>·</i><span>{item.sourceEnglish ? "Textbook English" : "English"}</span></span><span className="revision-word-gloss"><span lang="ta">{item.tamilMeaning}</span><i>·</i><span>{item.sourceEnglish ?? item.englishMeaning}</span></span>{item.sourceEnglish && item.englishMeaning.trim().toLocaleLowerCase() !== item.sourceEnglish.trim().toLocaleLowerCase() && <small className="revision-learner-note">Supplementary English note: {item.englishMeaning}</small>}</div><div className="revision-row-actions"><KoreanAudioButton text={item.korean} size="small" label={`Listen to ${item.korean}`} /><button type="button" className={`tile-action ${favorite ? "is-favorite" : ""}`} onClick={() => progress.toggleFavorite(item.id)} aria-label={favorite ? "Remove favorite" : "Add favorite"}><Heart size={15} fill={favorite ? "currentColor" : "none"} /></button><button type="button" className={`tile-action ${difficult ? "is-difficult" : ""}`} onClick={() => progress.toggleDifficult(item.id)} aria-label={difficult ? "Remove difficult mark" : "Mark difficult"}><Flame size={15} fill={difficult ? "currentColor" : "none"} /></button></div></ClayCard>;
          })}
        </div> : <div className="revision-empty-state"><div className="revision-empty-art"><Bookmark size={23} /></div><h3>{mode === "due" ? "No cards are due right now." : mode === "focus" ? "No focus words yet." : mode === "favorites" ? "Your favorites will live here." : mode === "recent" ? "Your recent words will appear here." : "No words are ready for a surprise review."}</h3><p>{mode === "due" ? "Keep practicing, then rate a revealed card to set its next review time. Difficult words and favorites without a schedule also appear in this collection." : mode === "focus" ? "While studying, tap “Difficult” for any word you want to revisit." : mode === "favorites" ? "Tap the heart on any vocabulary card to save it for later." : "Explore the current chapter, then come back when you’re ready for a little review."}</p><Link href="/vocabulary" className="clay-button clay-button-soft"><span>Explore vocabulary</span><ArrowRight size={16} /></Link></div>}
      </section>

      <div className="spaced-repetition-note"><div className="spaced-note-icon"><Clock3 size={18} /></div><div><strong>Review dates are scheduled on this device.</strong><p>Rate a revealed flashcard as Again, Hard, Good, or Easy to update its next due date. Cards are never marked correct from missing textbook answer keys.</p></div><span className="ready-badge">LOCAL SRS</span></div>
    </div>
  );
}
