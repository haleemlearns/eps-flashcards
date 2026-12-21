"use client";

import Image from "next/image";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { ArrowLeft, ArrowRight, BookOpen, BookOpenCheck, Bookmark, BookmarkCheck, Check, CircleAlert, ExternalLink, FileText, Globe, Headphones, Languages, ListMusic, MessageCircle, VolumeX } from "lucide-react";
import { KoreanListenAllButton } from "@/components/korean-listen-all-button";
import { KoreanText } from "@/components/korean-text";
import { useLearningProgress } from "@/components/progress-provider";
import { ClayBadge, VocabularyImage } from "@/components/ui-kit";
import { cn, formatChapter } from "@/lib/utils";
import type { BookActivity, BookBlock, BookPage, BookQuestion, BookText, ChapterBook, VocabularyItem } from "@/types/vocabulary";
import type { KoreanSpeechItem } from "@/lib/korean-speech";

function TextLine({ text, id, compact = false }: { text: BookText; id: string; compact?: boolean }) {
  return (
    <div className={cn("book-text-line", compact && "is-compact")}>
      {text.korean && <KoreanText text={text.korean} id={id} label={text.korean} className="book-text-korean" showAudioButton={false} />}
      {text.sourceEnglish && <p className="book-text-translation book-text-source" lang="en"><span>Textbook English</span>{text.sourceEnglish}</p>}
      {text.learnerEnglish && <p className="book-text-translation" lang="en"><span>English learner support · supplementary</span>{text.learnerEnglish}</p>}
      {text.learnerTamil && <p className="book-text-translation book-text-tamil" lang="ta"><span lang="en">Tamil learner support · supplementary</span>{text.learnerTamil}</p>}
    </div>
  );
}

function SourceQuestion({ question, blockId, page }: { question: BookQuestion; blockId: string; page: number }) {
  return (
    <div className="book-question">
      <TextLine text={question.prompt} id={`${blockId}:question:${question.id}:prompt`} />
      {question.stimulus?.map((line, index) => <TextLine key={index} text={line} id={`${blockId}:question:${question.id}:stimulus:${index}`} compact />)}
      {question.options?.length ? (
        <ol className="book-options">
          {question.options.map((option) => <li key={option.id}><TextLine text={option.text} id={`${blockId}:question:${question.id}:option:${option.id}`} compact /></li>)}
        </ol>
      ) : null}
      <small className="book-source-page-ref">Printed source · p. {page}</small>
    </div>
  );
}

function Activity({ activity, blockId, page }: { activity: BookActivity; blockId: string; page: number }) {
  return (
    <div className="book-activity">
      <TextLine text={activity.instructions} id={`${blockId}:activity:${activity.id}:instructions`} />
      {activity.promptItems?.length ? <div className="book-prompt-items">{activity.promptItems.map((item, index) => <div className="book-prompt-item" key={index}><TextLine text={item} id={`${blockId}:activity:${activity.id}:item:${index}`} compact /></div>)}</div> : null}
      {activity.questions?.map((question) => <SourceQuestion key={question.id} question={question} blockId={`${blockId}:activity:${activity.id}`} page={page} />)}
      {activity.note && <p className="book-editorial-note"><CircleAlert size={14} /> {activity.note}</p>}
      {(activity.answerKeyStatus !== "not-provided" || activity.kind === "select-one" || activity.kind === "matching") && (
        <p className="book-answer-note">The supplied source does not include an answer key for this activity. No textbook answers are shown.</p>
      )}
    </div>
  );
}

function VocabSet({ block, vocabulary, page }: { block: BookBlock; vocabulary: VocabularyItem[]; page: number }) {
  const progress = useLearningProgress();
  const itemsById = useMemo(() => new Map(vocabulary.map((item) => [item.id, item])), [vocabulary]);
  const words = (block.vocabularyIds ?? []).map((id) => itemsById.get(id)).filter((item): item is VocabularyItem => Boolean(item));

  return (
    <>
      <p className="book-vocabulary-note"><Languages size={14} /> Each card shows English and Tamil meanings for the Korean headword. Printed English glosses are kept where supplied; Tamil is supplementary learner support.</p>
      <div className="book-word-grid">
        {words.map((item) => {
          const learned = progress.learnedIds.includes(item.id);
          const favorite = progress.favoriteIds.includes(item.id);
          return (
            <article className="book-word-card" key={item.id}>
              <VocabularyImage src={item.image} alt={`${item.englishMeaning} source illustration`} />
              <div className="book-word-copy">
                <KoreanText text={item.korean} id={`book:p${page}:vocab:${item.id}`} label={`Vocabulary, ${item.korean}`} className="book-vocabulary-korean" showAudioButton={false} />
                <small lang="ko-Latn">{item.romanization}</small>
                <span className="book-word-gloss" lang="en"><b>English</b><span>{item.englishMeaning}</span></span>
                <span className="book-word-gloss book-word-tamil-gloss" lang="ta"><b lang="en">Tamil</b><span>{item.tamilMeaning}</span></span>
              </div>
              <div className="book-word-actions">
                <button type="button" className={cn("tiny-action", learned && "is-learned")} onClick={() => progress.toggleLearned(item.id)} aria-label={learned ? `Mark ${item.korean} not learned` : `Mark ${item.korean} learned`} title={learned ? "Mark not learned" : "Mark learned"}>{learned ? <Check size={15} /> : <BookOpen size={15} />}</button>
                <button type="button" className={cn("tiny-action", favorite && "is-saved")} onClick={() => progress.toggleFavorite(item.id)} aria-label={favorite ? `Remove ${item.korean} from favorites` : `Save ${item.korean} to favorites`} title={favorite ? "Remove favorite" : "Save favorite"}><span aria-hidden="true">{favorite ? "♥" : "♡"}</span></button>
              </div>
            </article>
          );
        })}
      </div>
    </>
  );
}

function verificationLabel(status: BookBlock["source"]["verification"]) {
  if (status === "verified") return "Source checked";
  if (status === "needs-review") return "Needs review";
  return "Unavailable";
}

function BookBlockView({ block, vocabulary, printedPage }: { block: BookBlock; vocabulary: VocabularyItem[]; printedPage: number }) {
  const title = block.title;
  const blockKey = `${printedPage}-${block.id}`;
  const domId = `book-block-${formatChapter(printedPage)}-${block.id}`;

  return (
    <section id={domId} data-source-block={blockKey} className={cn("book-block", `book-block-${block.kind}`)} aria-label={title.sourceEnglish ?? title.learnerEnglish ?? title.korean ?? block.kind}>
      <div className="book-block-heading">
        <div>
          {title.korean && <KoreanText text={title.korean} id={`book:p${printedPage}:${block.id}:title`} label={`Section heading: ${title.korean}`} className="book-block-korean" showAudioButton={false} />}
          {title.sourceEnglish && <p className="book-block-english" lang="en">{title.sourceEnglish}</p>}
          {title.learnerEnglish && <p className="book-block-english book-support-label" lang="en">{title.learnerEnglish}</p>}
          {title.learnerTamil && <p className="book-block-tamil" lang="ta">{title.learnerTamil}</p>}
        </div>
        <ClayBadge tone={block.source.verification === "verified" ? "mint" : block.source.verification === "needs-review" ? "peach" : "neutral"}>
          {verificationLabel(block.source.verification)} · p. {block.source.printedPage}
        </ClayBadge>
      </div>

      {block.kind === "vocabulary" || block.kind === "related-words" ? <VocabSet block={block} vocabulary={vocabulary} page={printedPage} /> : null}

      {block.paragraphs?.map((line, index) => <TextLine key={index} text={line} id={`book:p${printedPage}:${block.id}:paragraph:${index}`} />)}

      {block.dialogue?.map((turn, turnIndex) => (
        <div className="book-dialogue-turn" key={`${turn.speaker}-${turnIndex}`}>
          <KoreanText text={turn.speaker} id={`book:p${printedPage}:${block.id}:speaker:${turnIndex}`} label={`Dialogue speaker ${turn.speaker}`} className="book-dialogue-speaker" showAudioButton={false} />
          <div>{turn.lines.map((line, index) => <TextLine key={index} text={line} id={`book:p${printedPage}:${block.id}:dialogue:${turnIndex}:${index}`} />)}</div>
        </div>
      ))}

      {block.examples?.length ? <div className="book-examples">{block.examples.map((line, index) => <TextLine key={index} text={line} id={`book:p${printedPage}:${block.id}:example:${index}`} compact />)}</div> : null}
      {block.activities?.map((activity) => <Activity key={activity.id} activity={activity} blockId={`book:p${printedPage}:${block.id}`} page={printedPage} />)}
      {block.audio && (
        <div className="book-audio-unavailable">
          <VolumeX size={17} />
          <span><strong>Original audio unavailable</strong><small>{block.audio.track ? `The page references audio track ${block.audio.track}. ` : "The page shows an unnumbered play icon. "}{block.audio.note} Browser-generated speech is supplementary and is not a textbook recording.</small></span>
        </div>
      )}
      {block.source.note && <p className="book-editorial-note"><CircleAlert size={14} /> {block.source.note}</p>}
      {block.kind === "pronunciation" && <p className="book-pronunciation-note"><Headphones size={14} /> The original pronunciation recording is not included; the printed explanation and examples above are from the source page.</p>}
    </section>
  );
}

export type ChapterMaterialKind = "conversation" | "culture" | "reading" | "listening";

const chapterMaterialLabels: Record<ChapterMaterialKind, { title: string; description: string; icon: typeof MessageCircle }> = {
  conversation: { title: "Conversation", description: "Dialogue and conversation practice from the supplied chapter pages.", icon: MessageCircle },
  culture: { title: "Culture", description: "Culture notes transcribed from the supplied chapter pages.", icon: Globe },
  reading: { title: "Reading Questions", description: "Reading passages and source questions. Textbook answer keys are not added unless supplied.", icon: BookOpenCheck },
  listening: { title: "Listening Questions", description: "Listening prompts and printed scripts. Original recordings are shown as unavailable when they were not supplied.", icon: Headphones },
};

export function ChapterMaterialView({ book, vocabulary, chapter, kind }: { book?: ChapterBook; vocabulary: VocabularyItem[]; chapter: number; kind: ChapterMaterialKind }) {
  const material = chapterMaterialLabels[kind];
  const Icon = material.icon;
  const blocks = book?.pages.flatMap((page) => page.blocks
    .filter((block) => block.kind === kind)
    .map((block) => ({ page: page.printedPage, block }))) ?? [];

  return (
    <div className={`chapter-material-page page-stack chapter-material-${kind}`}>
      <section className="chapter-material-intro clay-card">
        <span className="chapter-material-icon"><Icon size={20} /></span>
        <div><span className="eyebrow">CHAPTER {formatChapter(chapter)} · SOURCE MATERIAL</span><h2>{material.title}</h2><p>{material.description}</p></div>
        {book && <ClayBadge tone="mint">{blocks.length} source sections</ClayBadge>}
      </section>
      {blocks.length ? (
        <div className="chapter-material-blocks book-page-blocks">
          {blocks.map(({ page, block }) => <BookBlockView key={`${page}-${block.id}`} block={block} vocabulary={vocabulary} printedPage={page} />)}
        </div>
      ) : (
        <section className="chapter-material-empty clay-card">
          <div className="chapter-material-empty-icon"><Icon size={19} /></div>
          <h3>{book ? `No ${material.title.toLocaleLowerCase()} section appears in the supplied pages.` : "Source material has not been added for this chapter yet."}</h3>
          <p>Textbook conversations, culture notes, and questions are added only from supplied source pages. No source content or answers are invented.</p>
        </section>
      )}
    </div>
  );
}

function BookPageCard({ page, vocabulary, chapter, bookmarked, completed, onToggleBookmark, onToggleComplete }: { page: BookPage; vocabulary: VocabularyItem[]; chapter: number; bookmarked: boolean; completed: boolean; onToggleBookmark: (page: number) => void; onToggleComplete: (page: number) => void }) {
  const statusLabel = page.verification === "verified" ? "Verified" : page.verification === "needs-review" ? "Needs review" : "Unavailable";
  return (
    <article className="book-page-card" id={`printed-page-${page.printedPage}`} data-printed-page={page.printedPage} aria-labelledby={`book-page-heading-${page.printedPage}`}>
      <header className="book-page-header">
        <div className="book-page-number"><span>PRINTED PAGE</span><strong>{page.printedPage}</strong></div>
        <div className="book-page-title">
          <div className="eyebrow"><FileText size={13} /> PDF PAGE {page.pdfPage} · CHAPTER {formatChapter(chapter)}</div>
          <div id={`book-page-heading-${page.printedPage}`}>
            <TextLine text={page.title} id={`book:p${page.printedPage}:page-title`} />
          </div>
        </div>
        <ClayBadge tone={page.verification === "verified" ? "mint" : page.verification === "needs-review" ? "peach" : "neutral"}>{statusLabel}</ClayBadge>
      </header>
      {page.verificationNote && <p className="book-verification-note"><Check size={14} /> {page.verificationNote}</p>}
      <div className="book-page-blocks">
        {page.blocks.map((block) => <BookBlockView key={block.id} block={block} vocabulary={vocabulary} printedPage={page.printedPage} />)}
      </div>
      <div className="book-page-reader-actions">
        <button type="button" className={cn("book-reader-small-action", bookmarked && "is-bookmarked")} onClick={() => onToggleBookmark(page.printedPage)} aria-pressed={bookmarked} aria-label={bookmarked ? `Remove page ${page.printedPage} bookmark` : `Bookmark page ${page.printedPage}`}>
          {bookmarked ? <BookmarkCheck size={15} /> : <Bookmark size={15} />}{bookmarked ? "Bookmarked" : "Bookmark page"}
        </button>
        <button type="button" className={cn("book-reader-small-action", completed && "is-complete")} onClick={() => onToggleComplete(page.printedPage)} aria-pressed={completed} aria-label={completed ? `Mark page ${page.printedPage} as not complete` : `Mark page ${page.printedPage} complete`}>
          <Check size={15} />{completed ? "Completed" : "Mark complete"}
        </button>
      </div>
      <details className="book-source-details">
        <summary><FileText size={15} /> View original textbook page <span>PDF p. {page.pdfPage} · printed p. {page.printedPage}</span></summary>
        <a className="book-source-open" href={page.image} target="_blank" rel="noreferrer" aria-label={`Open original source page ${page.printedPage} at full size`}>
          <Image src={page.image} alt={`Original EPS-TOPIK textbook page ${page.printedPage}, PDF page ${page.pdfPage}`} width={1530} height={1980} sizes="(max-width: 760px) 100vw, 900px" />
          <span><ExternalLink size={14} /> Open full-size page to zoom</span>
        </a>
      </details>
    </article>
  );
}

interface ReaderProgress {
  activePage: number;
  scrollY: number;
  bookmarkedPages: number[];
  completedPages: number[];
}

function normalizeReaderProgress(value: unknown, pageNumbers: Set<number>, firstPage: number): ReaderProgress {
  if (!value || typeof value !== "object" || Array.isArray(value)) return { activePage: firstPage, scrollY: 0, bookmarkedPages: [], completedPages: [] };
  const raw = value as Record<string, unknown>;
  const pages = (candidate: unknown) => Array.isArray(candidate) ? [...new Set(candidate.filter((page): page is number => typeof page === "number" && pageNumbers.has(page)))] : [];
  return {
    activePage: typeof raw.activePage === "number" && pageNumbers.has(raw.activePage) ? raw.activePage : firstPage,
    scrollY: typeof raw.scrollY === "number" && Number.isFinite(raw.scrollY) ? Math.max(0, raw.scrollY) : 0,
    bookmarkedPages: pages(raw.bookmarkedPages),
    completedPages: pages(raw.completedPages),
  };
}

function isKorean(value: string) {
  return /[\uac00-\ud7af]/u.test(value);
}

function collectKorean(value: unknown, path = "source"): KoreanSpeechItem[] {
  if (!value) return [];
  if (Array.isArray(value)) return value.flatMap((item, index) => collectKorean(item, `${path}:${index}`));
  if (typeof value !== "object") return [];
  const record = value as Record<string, unknown>;
  const ownKorean = typeof record.korean === "string" && record.korean.trim()
    ? [{ id: `${path}:ko`, text: record.korean, label: `Textbook Korean · ${record.korean}` }]
    : [];
  const speaker = typeof record.speaker === "string" && isKorean(record.speaker)
    ? [{ id: `${path}:speaker`, text: record.speaker, label: `Dialogue speaker · ${record.speaker}` }]
    : [];
  return [
    ...ownKorean,
    ...speaker,
    ...Object.entries(record)
      .filter(([key]) => key !== "korean" && key !== "speaker" && key !== "source" && key !== "verificationNote" && key !== "note" && key !== "id")
      .flatMap(([key, child]) => collectKorean(child, `${path}:${key}`)),
  ];
}

function blockSpeechItems(block: BookBlock, printedPage: number, index: number, vocabulary: Map<string, VocabularyItem>) {
  const path = `p${printedPage}:b${index}`;
  const vocabularyItems = block.kind === "vocabulary" || block.kind === "related-words"
    ? (block.vocabularyIds ?? []).flatMap((id) => {
      const item = vocabulary.get(id);
      return item ? [{ id: `${path}:vocab:${id}`, text: item.korean, label: `Textbook vocabulary · ${item.korean}` }] : [];
    })
    : [];
  return [
    ...collectKorean(block.title, `${path}:title`),
    ...vocabularyItems,
    ...collectKorean(block.paragraphs, `${path}:paragraphs`),
    ...collectKorean(block.dialogue, `${path}:dialogue`),
    ...collectKorean(block.examples, `${path}:examples`),
    ...collectKorean(block.activities, `${path}:activities`),
  ];
}

export function ChapterBookView({ book, vocabulary, chapter }: { book: ChapterBook; vocabulary: VocabularyItem[]; chapter: number }) {
  const pages = useMemo(() => [...book.pages].sort((a, b) => a.printedPage - b.printedPage), [book.pages]);
  const firstPage = pages[0]?.printedPage ?? 1;
  const pageNumbers = useMemo(() => new Set(pages.map((page) => page.printedPage)), [pages]);
  const pageOrder = useMemo(() => pages.map((page) => page.printedPage), [pages]);
  const pageMap = useMemo(() => new Map(pages.map((page) => [page.printedPage, page])), [pages]);
  const totalVerified = pages.filter((page) => page.verification === "verified").length;
  const storageKey = `malar-eps-book-reader-v1:chapter-${formatChapter(chapter)}`;
  const [activePage, setActivePage] = useState(firstPage);
  const [bookmarkedPages, setBookmarkedPages] = useState<number[]>([]);
  const [completedPages, setCompletedPages] = useState<number[]>([]);
  const [activeSection, setActiveSection] = useState<string | null>(null);
  const [progressLoaded, setProgressLoaded] = useState(false);
  const activePageRef = useRef(firstPage);
  const bookmarkedRef = useRef<number[]>([]);
  const completedRef = useRef<number[]>([]);
  const saveFrame = useRef<number | null>(null);

  const vocabularyMap = useMemo(() => new Map(vocabulary.map((item) => [item.id, item])), [vocabulary]);
  const sections = useMemo(() => pages.flatMap((page) => page.blocks.map((block) => ({
    key: `${page.printedPage}-${block.id}`,
    page: page.printedPage,
    blockId: `book-block-${formatChapter(page.printedPage)}-${block.id}`,
    label: block.title.sourceEnglish ?? block.title.learnerEnglish ?? block.title.korean ?? block.kind,
  }))), [pages]);

  useEffect(() => {
    let restored: ReaderProgress = { activePage: firstPage, scrollY: 0, bookmarkedPages: [], completedPages: [] };
    try {
      const raw = window.localStorage.getItem(storageKey);
      if (raw) restored = normalizeReaderProgress(JSON.parse(raw), pageNumbers, firstPage);
    } catch {
      // Reader navigation works even if local storage is disabled or the stored data is invalid.
    }
    activePageRef.current = restored.activePage;
    bookmarkedRef.current = restored.bookmarkedPages;
    completedRef.current = restored.completedPages;
    // eslint-disable-next-line react-hooks/set-state-in-effect -- restore this browser-only reader preference after hydration.
    setActivePage(restored.activePage);
    setBookmarkedPages(restored.bookmarkedPages);
    setCompletedPages(restored.completedPages);
    window.requestAnimationFrame(() => {
      if (restored.scrollY > 0) window.scrollTo({ top: restored.scrollY, behavior: "auto" });
      else document.getElementById(`printed-page-${restored.activePage}`)?.scrollIntoView({ block: "start", behavior: "auto" });
    });
    setProgressLoaded(true);
  }, [firstPage, pageNumbers, storageKey]);

  const saveProgress = useCallback(() => {
    if (!progressLoaded) return;
    try {
      window.localStorage.setItem(storageKey, JSON.stringify({
        activePage: activePageRef.current,
        scrollY: Math.max(0, Math.round(window.scrollY)),
        bookmarkedPages: bookmarkedRef.current,
        completedPages: completedRef.current,
      } satisfies ReaderProgress));
    } catch {
      // This reader-only convenience does not affect the existing learning progress record.
    }
  }, [progressLoaded, storageKey]);

  useEffect(() => {
    if (!progressLoaded) return;
    saveProgress();
  }, [activePage, bookmarkedPages, completedPages, progressLoaded, saveProgress]);

  useEffect(() => {
    if (!progressLoaded) return;
    const onScroll = () => {
      if (saveFrame.current !== null) return;
      saveFrame.current = window.requestAnimationFrame(() => {
        saveFrame.current = null;
        saveProgress();
      });
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    window.addEventListener("pagehide", saveProgress);
    return () => {
      window.removeEventListener("scroll", onScroll);
      window.removeEventListener("pagehide", saveProgress);
      if (saveFrame.current !== null) window.cancelAnimationFrame(saveFrame.current);
    };
  }, [progressLoaded, saveProgress]);

  useEffect(() => {
    if (!progressLoaded || typeof IntersectionObserver === "undefined") return;
    const pageElements = pageOrder.map((page) => document.getElementById(`printed-page-${page}`)).filter((element): element is HTMLElement => element !== null);
    const pageObserver = new IntersectionObserver((entries) => {
      const current = entries.filter((entry) => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!current) return;
      const page = Number(current.target.getAttribute("data-printed-page"));
      if (!pageNumbers.has(page)) return;
      activePageRef.current = page;
      setActivePage(page);
    }, { rootMargin: "-18% 0px -62% 0px", threshold: [0, 0.1, 0.35, 0.65] });
    pageElements.forEach((element) => pageObserver.observe(element));

    const sectionElements = sections.map((section) => document.getElementById(section.blockId)).filter((element): element is HTMLElement => element !== null);
    const sectionObserver = new IntersectionObserver((entries) => {
      const current = entries.filter((entry) => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (current) setActiveSection(current.target.getAttribute("data-source-block"));
    }, { rootMargin: "-22% 0px -68% 0px", threshold: [0, 0.1, 0.4] });
    sectionElements.forEach((element) => sectionObserver.observe(element));
    return () => { pageObserver.disconnect(); sectionObserver.disconnect(); };
  }, [pageOrder, pageNumbers, progressLoaded, sections]);

  const currentPage = pageMap.get(activePage) ?? pages[0];
  const pageIndex = Math.max(0, pageOrder.indexOf(currentPage?.printedPage ?? firstPage));
  const previousPage = pageIndex > 0 ? pageOrder[pageIndex - 1] : null;
  const nextPage = pageIndex < pageOrder.length - 1 ? pageOrder[pageIndex + 1] : null;
  const currentSectionIndex = sections.findIndex((section) => section.key === activeSection);
  const previousSection = currentSectionIndex > 0 ? sections[currentSectionIndex - 1] : null;
  const nextSection = currentSectionIndex >= 0 && currentSectionIndex < sections.length - 1 ? sections[currentSectionIndex + 1] : null;
  const positionPercent = pageOrder.length ? Math.round(((pageIndex + 1) / pageOrder.length) * 100) : 0;
  const visitedPercent = pages.length ? Math.round((completedPages.length / pages.length) * 100) : 0;

  const goToPage = (page: number) => document.getElementById(`printed-page-${page}`)?.scrollIntoView({ block: "start", behavior: "smooth" });
  const goToSection = (section: (typeof sections)[number]) => document.getElementById(section.blockId)?.scrollIntoView({ block: "start", behavior: "smooth" });
  const toggleBookmark = (page: number) => {
    setBookmarkedPages((current) => {
      const next = current.includes(page) ? current.filter((item) => item !== page) : [...current, page].sort((a, b) => a - b);
      bookmarkedRef.current = next;
      return next;
    });
  };
  const toggleComplete = (page: number) => {
    setCompletedPages((current) => {
      const next = current.includes(page) ? current.filter((item) => item !== page) : [...current, page].sort((a, b) => a - b);
      completedRef.current = next;
      return next;
    });
  };

  const allPageItems = useMemo(() => pages.flatMap((page) => [
    ...collectKorean(page.title, `p${page.printedPage}:page-title`),
    ...page.blocks.flatMap((block, index) => blockSpeechItems(block, page.printedPage, index, vocabularyMap)),
  ]), [pages, vocabularyMap]);
  const currentPageItems = useMemo(() => {
    if (!currentPage) return [];
    return [
      ...collectKorean(currentPage.title, `p${currentPage.printedPage}:page-title`),
      ...currentPage.blocks.flatMap((block, index) => blockSpeechItems(block, currentPage.printedPage, index, vocabularyMap)),
    ];
  }, [currentPage, vocabularyMap]);
  const pageQueueId = `book-page-${currentPage?.printedPage ?? firstPage}`;
  const chapterKey = `chapter-${formatChapter(chapter)}`;
  const currentPageIsBookmarked = bookmarkedPages.includes(activePage);
  const currentPageIsComplete = completedPages.includes(activePage);

  return (
    <div className="chapter-book page-stack">
      <section className="book-intro-card clay-card">
        <div className="book-intro-icon"><BookOpen size={22} /></div>
        <div>
          <div className="eyebrow"><Check size={13} /> BOOK · SOURCE FIRST</div>
          <h2>Read in the textbook’s order.</h2>
          <p>{book.verificationNote}</p>
          <div className="book-support-disclaimer"><Languages size={14} /> Tap any Korean text directly to hear browser-generated speech. Korean and printed English are source text; Tamil and any added English are supplementary learner translations.</div>
        </div>
        <div className="book-review-count"><strong>{totalVerified}/{pages.length}</strong><span>pages verified</span></div>
      </section>

      {book.limitations?.length ? <div className="book-limitations"><CircleAlert size={16} /><div><strong>Source limitations are explicit</strong><ul>{book.limitations.map((item) => <li key={item}>{item}</li>)}</ul></div></div> : null}

      <section className="book-reader-panel clay-card" aria-label="Reader position and navigation">
        <div className="book-reader-panel-top">
          <div className="book-reader-position"><span>YOUR PLACE IN THE BOOK</span><strong>Printed page {activePage} <small>· {pageIndex + 1} of {pages.length}</small></strong></div>
          <div className="book-reader-completion"><strong>{completedPages.length}/{pages.length}</strong><span>pages marked complete</span></div>
        </div>
        <div className="book-reader-progress-track" role="progressbar" aria-label="Completed textbook pages" aria-valuemin={0} aria-valuemax={pages.length} aria-valuenow={completedPages.length}><span style={{ width: `${visitedPercent}%` }} /></div>
        <div className="book-reader-current-place" aria-live="polite"><span>Reading now</span><strong>{currentPage?.title.sourceEnglish ?? currentPage?.title.learnerEnglish ?? currentPage?.title.korean ?? `Page ${activePage}`}</strong><small>Position {positionPercent}% through the source pages</small></div>
        <div className="book-reader-control-groups">
          <div className="book-reader-controls">
            <button type="button" className="book-reader-control" onClick={() => previousPage && goToPage(previousPage)} disabled={!previousPage} aria-label={previousPage ? `Go to previous page ${previousPage}` : "No previous page"}><ArrowLeft size={15} /><span>Previous page</span></button>
            <button type="button" className="book-reader-control" onClick={() => nextPage && goToPage(nextPage)} disabled={!nextPage} aria-label={nextPage ? `Go to next page ${nextPage}` : "No next page"}><span>Next page</span><ArrowRight size={15} /></button>
          </div>
          <div className="book-reader-controls">
            <button type="button" className="book-reader-control" onClick={() => previousSection && goToSection(previousSection)} disabled={!previousSection} aria-label={previousSection ? `Go to previous section: ${previousSection.label}` : "No previous section"}><ArrowLeft size={14} /><span>Previous section</span></button>
            <button type="button" className="book-reader-control" onClick={() => nextSection && goToSection(nextSection)} disabled={!nextSection} aria-label={nextSection ? `Go to next section: ${nextSection.label}` : "No next section"}><span>Next section</span><ArrowRight size={14} /></button>
          </div>
        </div>
        <div className="book-reader-quick-actions">
          <button type="button" className={cn("clay-button clay-button-soft", currentPageIsBookmarked && "is-bookmarked")} onClick={() => toggleBookmark(activePage)} aria-pressed={currentPageIsBookmarked} aria-label={currentPageIsBookmarked ? `Remove page ${activePage} bookmark` : `Bookmark page ${activePage}`}>
            {currentPageIsBookmarked ? <BookmarkCheck size={15} /> : <Bookmark size={15} />}{currentPageIsBookmarked ? "Bookmarked" : "Bookmark current page"}
          </button>
          <button type="button" className={cn("clay-button clay-button-soft", currentPageIsComplete && "is-complete")} onClick={() => toggleComplete(activePage)} aria-pressed={currentPageIsComplete} aria-label={currentPageIsComplete ? `Mark page ${activePage} as not complete` : `Mark page ${activePage} complete`}>
            <Check size={15} />{currentPageIsComplete ? "Page complete" : "Mark page complete"}
          </button>
          <KoreanListenAllButton items={currentPageItems} sessionId={pageQueueId} label={`Korean text on printed page ${activePage}`} />
        </div>
        <details className="book-contents-disclosure">
          <summary><span><ListMusic size={15} /> Table of contents · {pages.length} source pages</span><span className="book-contents-current">Page {activePage}</span></summary>
          <nav aria-label="Textbook table of contents"><ol>{pages.map((page) => <li key={page.printedPage} className="book-contents-entry"><button type="button" className={cn("book-contents-jump", page.printedPage === activePage && "is-current")} onClick={() => goToPage(page.printedPage)}><span className="book-contents-page">p. {page.printedPage}</span><span className="book-contents-title">{page.title.sourceEnglish ?? page.title.learnerEnglish ?? page.title.korean}</span>{bookmarkedPages.includes(page.printedPage) && <BookmarkCheck size={13} aria-label="Bookmarked" />}</button>{page.title.korean && <KoreanText text={page.title.korean} id={`book:toc:p${page.printedPage}:title`} label={`Table of contents title: ${page.title.korean}`} className="book-contents-korean" showAudioButton={false} />}</li>)}</ol></nav>
        </details>
        {bookmarkedPages.length > 0 && <div className="book-saved-pages" aria-label="Bookmarked pages"><strong>Bookmarks</strong>{bookmarkedPages.map((page) => <button key={page} type="button" onClick={() => goToPage(page)}>Page {page}</button>)}</div>}
        {progressLoaded && <p className="book-local-save-note" aria-live="polite">Reader position, bookmarks, and page completion are saved locally on this device.</p>}
      </section>

      <div className="book-page-jump" aria-label="Jump to textbook page">{pages.map((page) => <button key={page.printedPage} type="button" className={cn(page.printedPage === activePage && "is-current")} onClick={() => goToPage(page.printedPage)} aria-current={page.printedPage === activePage ? "location" : undefined}>p. {page.printedPage}</button>)}</div>

      <section className="book-reader-source-order" aria-label="Textbook pages in source order">
        <div className="book-source-order-heading"><div><span className="eyebrow">CHAPTER {formatChapter(chapter)} · SOURCE ORDER</span><h2>Read page by page</h2><p>Use Listen to All for this page or hear every Korean segment across the source in order.</p></div><KoreanListenAllButton items={allPageItems} sessionId={`book-chapter-${chapterKey}`} label={`all Korean source text in Chapter ${formatChapter(chapter)}, in printed page order`} /></div>
        <div className="book-pages-sequence">
          {pages.map((page) => <BookPageCard key={page.printedPage} page={page} vocabulary={vocabulary} chapter={chapter} bookmarked={bookmarkedPages.includes(page.printedPage)} completed={completedPages.includes(page.printedPage)} onToggleBookmark={toggleBookmark} onToggleComplete={toggleComplete} />)}
        </div>
      </section>
      <footer className="book-reader-footer"><div className="book-reader-footer-icon"><BookOpen size={19} /></div><div><strong>End of the available source pages</strong><p>{book.pages.length} source pages are included for this chapter. Original audio and textbook answer keys are only shown where they were supplied; browser voice playback is generated and supplementary.</p></div></footer>
      <Link href={`/chapters/${chapter}`} className="book-exit-link"><ArrowLeft size={15} /> Return to chapter study</Link>
    </div>
  );
}
