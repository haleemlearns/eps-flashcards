"use client";

import { AnimatePresence, motion, useDragControls, type Variants } from "framer-motion";
import { ArrowLeft, ArrowRight, Check, Heart, HelpCircle, Repeat2, RotateCw, Shuffle, Sparkles, Volume2 } from "lucide-react";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { useLearningProgress, type ReviewRating } from "@/components/progress-provider";
import { ClayBadge, ClayCard, VocabularyImage } from "@/components/ui-kit";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { useKoreanSpeech } from "@/components/korean-speech-provider";
import { getFlashcardSwipeDirection } from "@/lib/flashcard-gestures";
import { KOREAN_SPEECH_SPEEDS, type KoreanSpeechSpeed } from "@/lib/korean-speech";
import type { VocabularyItem } from "@/types/vocabulary";

function shuffled<T>(values: T[]) {
  const result = [...values];
  for (let index = result.length - 1; index > 0; index -= 1) {
    const swapIndex = Math.floor(Math.random() * (index + 1));
    [result[index], result[swapIndex]] = [result[swapIndex], result[index]];
  }
  return result;
}

function formatSpeechSpeed(speed: KoreanSpeechSpeed) {
  return `${speed.toFixed(speed % 1 ? 2 : 1).replace(/0+$/u, "").replace(/\.$/u, "")}×`;
}

const flashcardSlideVariants: Variants = {
  enter: (direction: number) => ({ x: direction * 180 }),
  center: { x: 0, transition: { type: "tween", duration: 0.24, ease: [0.22, 1, 0.36, 1] } },
  exit: (direction: number) => ({ x: direction * -180, transition: { type: "tween", duration: 0.2, ease: [0.4, 0, 1, 1] } }),
};

export function FlashcardStudy({ items, title = "Flashcard practice", onExit }: { items: VocabularyItem[]; title?: string; onExit?: () => void }) {
  const progress = useLearningProgress();
  const speech = useKoreanSpeech();
  const originalOrder = useMemo(() => items.map((item) => item.id), [items]);
  const [order, setOrder] = useState<string[]>(originalOrder);
  const [index, setIndex] = useState(0);
  const [flipped, setFlipped] = useState(false);
  const [slideDirection, setSlideDirection] = useState<-1 | 1>(1);
  const dragControls = useDragControls();
  const suppressCardTapRef = useRef(false);
  const suppressCardTapTimerRef = useRef<number | null>(null);
  const touchScrollLockRef = useRef(false);
  const touchScrollPositionRef = useRef<{ x: number; y: number } | null>(null);
  const speed = speech.defaultSpeed;

  // Resolve the whole card by stable ID so its Korean, meanings, and image stay paired.
  const itemById = useMemo(() => {
    const lookup = new Map<string, VocabularyItem>();
    for (const item of items) lookup.set(item.id, item);
    return lookup;
  }, [items]);
  const current = itemById.get(order[index] ?? "");
  const currentIndex = index + 1;
  const isLearned = current ? progress.learnedIds.includes(current.id) : false;
  const isDifficult = current ? progress.difficultIds.includes(current.id) : false;
  const isFavorite = current ? progress.favoriteIds.includes(current.id) : false;
  const hasDistinctLearnerEnglish = current?.sourceEnglish
    ? current.englishMeaning.trim().toLocaleLowerCase() !== current.sourceEnglish.trim().toLocaleLowerCase()
    : false;
  const percent = items.length ? (currentIndex / items.length) * 100 : 0;
  const currentId = current?.id;
  const { markSeen } = progress;

  useEffect(() => {
    if (currentId) markSeen(currentId);
  }, [currentId, markSeen]);

  useEffect(() => () => {
    if (suppressCardTapTimerRef.current !== null) window.clearTimeout(suppressCardTapTimerRef.current);
  }, []);

  useEffect(() => {
    const preventTouchScroll = (event: TouchEvent) => {
      if (touchScrollLockRef.current && event.cancelable) event.preventDefault();
    };
    const restoreViewportPosition = () => {
      const position = touchScrollPositionRef.current;
      if (!touchScrollLockRef.current || !position) return;
      if (window.scrollX !== position.x || window.scrollY !== position.y) {
        window.scrollTo({ left: position.x, top: position.y, behavior: "instant" });
      }
    };
    const releaseTouchScrollLock = () => {
      touchScrollLockRef.current = false;
      touchScrollPositionRef.current = null;
    };

    document.addEventListener("touchmove", preventTouchScroll, { passive: false });
    document.addEventListener("pointerup", releaseTouchScrollLock);
    document.addEventListener("pointercancel", releaseTouchScrollLock);
    document.addEventListener("touchend", releaseTouchScrollLock);
    document.addEventListener("touchcancel", releaseTouchScrollLock);
    window.addEventListener("scroll", restoreViewportPosition, { passive: true });
    window.addEventListener("blur", releaseTouchScrollLock);
    return () => {
      document.removeEventListener("touchmove", preventTouchScroll);
      document.removeEventListener("pointerup", releaseTouchScrollLock);
      document.removeEventListener("pointercancel", releaseTouchScrollLock);
      document.removeEventListener("touchend", releaseTouchScrollLock);
      document.removeEventListener("touchcancel", releaseTouchScrollLock);
      window.removeEventListener("scroll", restoreViewportPosition);
      window.removeEventListener("blur", releaseTouchScrollLock);
    };
  }, []);

  const next = useCallback(() => {
    if (!items.length) return;
    setSlideDirection(1);
    setFlipped(false);
    setIndex((value) => (value + 1) % items.length);
  }, [items.length]);

  const previous = useCallback(() => {
    if (!items.length) return;
    setSlideDirection(-1);
    setFlipped(false);
    setIndex((value) => (value - 1 + items.length) % items.length);
  }, [items.length]);

  const flip = useCallback(() => setFlipped((value) => !value), []);

  const handleTouchPointerDown = useCallback((event: React.PointerEvent<HTMLDivElement>) => {
    if (event.pointerType !== "touch") return;
    touchScrollPositionRef.current = { x: window.scrollX, y: window.scrollY };
    touchScrollLockRef.current = true;
  }, []);

  const handleDragStart = useCallback(() => {
    suppressCardTapRef.current = true;
    if (suppressCardTapTimerRef.current !== null) window.clearTimeout(suppressCardTapTimerRef.current);
    suppressCardTapTimerRef.current = window.setTimeout(() => {
      suppressCardTapRef.current = false;
      suppressCardTapTimerRef.current = null;
    }, 500);
  }, []);

  const handleTapLayerPointerDown = useCallback((event: React.PointerEvent<HTMLButtonElement>) => {
    if (suppressCardTapTimerRef.current !== null) window.clearTimeout(suppressCardTapTimerRef.current);
    suppressCardTapTimerRef.current = null;
    suppressCardTapRef.current = false;
    dragControls.start(event);
  }, [dragControls]);

  const handleTapLayerClick = useCallback((event: React.MouseEvent<HTMLButtonElement>, reveal: boolean) => {
    if (suppressCardTapRef.current) {
      event.preventDefault();
      event.stopPropagation();
      suppressCardTapRef.current = false;
      if (suppressCardTapTimerRef.current !== null) window.clearTimeout(suppressCardTapTimerRef.current);
      suppressCardTapTimerRef.current = null;
      return;
    }
    setFlipped(reveal);
  }, []);
  const rateRecall = (rating: ReviewRating) => {
    if (!current) return;
    progress.rateReview(current.id, rating);
    next();
  };

  useEffect(() => {
    const handleKeys = (event: KeyboardEvent) => {
      const target = event.target as HTMLElement | null;
      if (target?.matches("input, textarea, select, [contenteditable='true']")) return;
      if (event.key === "ArrowRight") { event.preventDefault(); next(); }
      if (event.key === "ArrowLeft") { event.preventDefault(); previous(); }
      if (event.code === "Space" && !target?.closest("button, a")) { event.preventDefault(); flip(); }
    };
    window.addEventListener("keydown", handleKeys);
    return () => window.removeEventListener("keydown", handleKeys);
  }, [flip, next, previous]);

  const randomize = () => {
    setSlideDirection(1);
    setOrder(shuffled(originalOrder));
    setIndex(0);
    setFlipped(false);
  };

  if (!items.length) {
    return (
      <div className="study-empty-state">
        <div className="study-empty-orb"><Sparkles size={24} /></div>
        <h2>Nothing to revise just yet.</h2>
        <p>As you study, mark unfamiliar words as difficult and they’ll gather here for a focused review.</p>
        {onExit && <button type="button" className="text-link" onClick={onExit}>Back to chapter <ArrowRight size={16} /></button>}
      </div>
    );
  }

  if (!current) return null;

  return (
    <section className="study-area" aria-label={title}>
      <div className="study-heading-row">
        <div className="study-heading-copy">
          {onExit && <button className="study-back-link" onClick={onExit} type="button"><ArrowLeft size={15} /> Back to chapter</button>}
          <div className="eyebrow"><Sparkles size={14} /> MAKE THE WORDS YOURS</div>
          <h2>{title}</h2>
          <p>Listen, recall, then reveal the meaning. Little by little, it sticks.</p>
        </div>
        <div className="study-tools">
          <label className={`speed-toggle ${speed < 1 ? "is-slow" : ""}`} title="Set the shared Korean speech speed">
            <span className="speed-toggle-dot" aria-hidden="true" />
            <span className="sr-only">Default Korean speech speed</span>
            <select value={speed} onChange={(event) => speech.setDefaultSpeed(Number(event.target.value) as KoreanSpeechSpeed)} aria-label="Default Korean speech speed">
              {KOREAN_SPEECH_SPEEDS.map((option) => <option value={option} key={option}>{formatSpeechSpeed(option)}{option === 1 ? " Normal" : ""}</option>)}
            </select>
          </label>
          <button type="button" className="study-tool-button" onClick={randomize}><Shuffle size={15} /> Shuffle</button>
        </div>
      </div>

      <div className="study-progress-row">
        <div className="study-progress-track"><span style={{ width: `${percent}%` }} /></div>
        <div className="study-counter"><strong>{String(currentIndex).padStart(2, "0")}</strong><span> / {String(items.length).padStart(2, "0")}</span></div>
      </div>

      <div className="flashcard-stage">
        <div className="card-side-decoration card-side-left" aria-hidden="true"><span>{items.length > 1 ? items[(index - 1 + items.length) % items.length].korean : "말"}</span></div>
        <AnimatePresence initial={false} mode="sync" custom={slideDirection}>
          <motion.div
            key={current.id}
            className="flashcard-slide"
            onPointerDownCapture={handleTouchPointerDown}
            custom={slideDirection}
            variants={flashcardSlideVariants}
            initial="enter"
            animate="center"
            exit="exit"
            drag="x"
            dragControls={dragControls}
            dragListener={false}
            dragConstraints={{ left: 0, right: 0 }}
            dragElastic={0.45}
            dragMomentum={false}
            dragTransition={{ bounceStiffness: 520, bounceDamping: 38 }}
            onDragStart={handleDragStart}
            onDragEnd={(_, info) => {
              const swipe = getFlashcardSwipeDirection(info.offset.x, info.offset.y, info.velocity.x);
              if (swipe === 1) next();
              else if (swipe === -1) previous();
            }}
          >
            <motion.div className="flashcard-rotator" animate={{ rotateY: flipped ? 180 : 0 }} transition={{ duration: 0.54, ease: [0.22, 1, 0.36, 1] }}>
              <ClayCard className="flashcard-surface" aria-label={`Flashcard ${currentIndex} of ${items.length}`}>
                <div className="flashcard-front flashcard-face" aria-hidden={flipped} inert={flipped}>
                  <button className="card-tap-layer" type="button" onPointerDown={handleTapLayerPointerDown} onClick={(event) => handleTapLayerClick(event, true)} aria-label="Reveal the meaning" />
                  <div className="flashcard-topline">
                    <ClayBadge tone={current.category === "Countries" ? "blue" : current.category === "Occupations" ? "mint" : "lavender"}>{current.category}</ClayBadge>
                    <div className="flashcard-top-actions">
                      <button type="button" className={`tiny-action ${isFavorite ? "is-saved" : ""}`} onClick={() => progress.toggleFavorite(current.id)} aria-label={isFavorite ? "Remove from favorites" : "Add to favorites"} title={isFavorite ? "Remove favorite" : "Add to favorites"}><Heart size={17} fill={isFavorite ? "currentColor" : "none"} /></button>
                      <span className="card-chapter-label">CH. {String(current.chapter).padStart(2, "0")}</span>
                    </div>
                  </div>
                  <div className="flashcard-image-wrap"><VocabularyImage src={current.image} alt={`${current.englishMeaning} illustration`} className="flashcard-image" /></div>
                  <div className="flashcard-korean-row">
                    <div><h3 lang="ko">{current.korean}</h3><span className="flashcard-romanization">{current.romanization}</span></div>
                    <KoreanAudioButton text={current.korean} label={`Listen to ${current.korean}`} speed={speed} className="flashcard-audio" />
                  </div>
                  <div className="flashcard-footer"><span><RotateCw size={14} /> Tap card to reveal meaning</span><span className="flashcard-card-num">{currentIndex} / {items.length}</span></div>
                </div>

                <div className="flashcard-back flashcard-face" aria-hidden={!flipped} inert={!flipped}>
                  <button className="card-tap-layer" type="button" onPointerDown={handleTapLayerPointerDown} onClick={(event) => handleTapLayerClick(event, false)} aria-label="Show the Korean word" />
                  <div className="flashcard-topline">
                    <ClayBadge tone="pink">MEANING</ClayBadge>
                    <button type="button" className={`tiny-action ${isFavorite ? "is-saved" : ""}`} onClick={() => progress.toggleFavorite(current.id)} aria-label={isFavorite ? "Remove from favorites" : "Add to favorites"}><Heart size={17} fill={isFavorite ? "currentColor" : "none"} /></button>
                  </div>
                  <div className="meaning-block">
                    <span className="meaning-label">தமிழ் · LEARNER SUPPORT</span><strong className="meaning-tamil" lang="ta">{current.tamilMeaning}</strong>
                    <span className="meaning-divider" />
                    <span className="meaning-label">{current.sourceEnglish ? "ENGLISH · TEXTBOOK GLOSS" : "ENGLISH"}</span>
                    <strong className="meaning-english">{current.sourceEnglish ?? current.englishMeaning}</strong>
                    {hasDistinctLearnerEnglish && <><span className="meaning-label meaning-label-support">ENGLISH LEARNER NOTE · SUPPLEMENTARY</span><strong className="meaning-english meaning-english-support">{current.englishMeaning}</strong></>}
                    <span className="meaning-romanization">{current.romanization}</span>
                  </div>
                  <div className="example-block">
                    <div className="example-heading"><span>{current.exampleSentence.source === "textbook" ? "TEXTBOOK KOREAN EXAMPLE · TRANSLATIONS BELOW" : "SUPPLEMENTARY GUIDED PRACTICE · NOT A TEXTBOOK QUOTE"}</span><KoreanAudioButton text={current.exampleSentence.korean} label={`Play browser-generated Korean speech for example: ${current.exampleSentence.korean}`} speed={speed} size="small" /></div>
                    <p className="example-korean" lang="ko">{current.exampleSentence.korean}</p>
                    <p className="example-romanization">{current.exampleSentence.romanization}</p>
                    <div className="example-translation-row"><span className="example-translation-label">{current.exampleSentence.source === "textbook" ? "Tamil translation" : "Tamil learner support · supplementary"}</span><p className="example-tamil" lang="ta">{current.exampleSentence.tamilMeaning}</p></div>
                    <div className="example-translation-row"><span className="example-translation-label">{current.exampleSentence.source === "textbook" ? "English translation" : "English learner support · supplementary"}</span><p className="example-english">{current.exampleSentence.englishMeaning}</p></div>
                  </div>
                  <div className="flashcard-footer"><span><Volume2 size={14} /> Browser-generated Korean speech · not textbook audio</span><button type="button" className="back-to-word" onClick={() => setFlipped(false)}>Korean side <RotateCw size={13} /></button></div>
                </div>
              </ClayCard>
            </motion.div>
          </motion.div>
        </AnimatePresence>
        <div className="card-side-decoration card-side-right" aria-hidden="true"><span>{items.length > 1 ? items[(index + 1) % items.length].korean : "안"}</span></div>
      </div>

      <div className="flashcard-controls">
        <button className="control-previous" onClick={previous} type="button" aria-label="Previous flashcard"><ArrowLeft size={18} /><span>Previous</span></button>
        <div className="flashcard-mark-actions">
          <button type="button" className={`mark-button mark-difficult ${isDifficult ? "is-marked" : ""}`} onClick={() => progress.toggleDifficult(current.id)}><HelpCircle size={17} /><span>{isDifficult ? "On focus list" : "Difficult"}</span></button>
          <button type="button" className={`mark-button mark-learned ${isLearned ? "is-marked" : ""}`} onClick={() => progress.toggleLearned(current.id)}><Check size={17} /><span>{isLearned ? "Learned" : "Mark learned"}</span></button>
        </div>
        <button className="control-next" onClick={next} type="button" aria-label="Next flashcard"><span>Next</span><ArrowRight size={18} /></button>
      </div>
      {flipped && <div className="review-rating-panel" aria-label="Schedule the next vocabulary review">
        <div><strong>How well did you recall it?</strong><span>Choose a rating to schedule the next review. No textbook answer is scored.</span></div>
        <div className="review-rating-options">
          {([{ id: "again", label: "Again" }, { id: "hard", label: "Hard" }, { id: "good", label: "Good" }, { id: "easy", label: "Easy" }] as const).map(({ id, label }) => <button type="button" className={`review-rating review-rating-${id}`} key={id} onClick={() => rateRecall(id)}>{label}</button>)}
        </div>
      </div>}
      <div className="study-shortcuts"><span><kbd>←</kbd><kbd>→</kbd> move between cards</span><span><kbd>space</kbd> flip card</span><span className="study-swipe-hint">Swipe to change cards</span><span><Repeat2 size={13} /> progress saves on this device</span></div>
    </section>
  );
}
