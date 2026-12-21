"use client";

import Image from "next/image";
import { ArrowUpRight, BookOpen, Check, CircleAlert, FileText, Headphones, Heart, Languages, VolumeX } from "lucide-react";
import { useMemo } from "react";
import { useLearningProgress } from "@/components/progress-provider";
import { ClayBadge, VocabularyImage } from "@/components/ui-kit";
import type { BookActivity, BookBlock, BookPage, BookQuestion, BookText, ChapterBook, VocabularyItem } from "@/types/vocabulary";

function TextLine({ text, compact = false }: { text: BookText; compact?: boolean }) {
  return (
    <div className={`book-text-line ${compact ? "is-compact" : ""}`}>
      {text.korean && <p className="book-text-korean" lang="ko">{text.korean}</p>}
      {text.sourceEnglish && <p className="book-text-translation book-text-source"><span>Textbook English</span>{text.sourceEnglish}</p>}
      {text.learnerEnglish && <p className="book-text-translation"><span>English learner support · supplementary</span>{text.learnerEnglish}</p>}
      {text.learnerTamil && <p className="book-text-translation book-text-tamil" lang="ta"><span>Tamil learner support · supplementary</span>{text.learnerTamil}</p>}
    </div>
  );
}

function SourceQuestion({ question }: { question: BookQuestion }) {
  return (
    <div className="book-question">
      <TextLine text={question.prompt} />
      {question.stimulus?.map((line, index) => <TextLine key={index} text={line} compact />)}
      {question.options?.length ? (
        <ol className="book-options">
          {question.options.map((option) => <li key={option.id}><TextLine text={option.text} compact /></li>)}
        </ol>
      ) : null}
    </div>
  );
}

function Activity({ activity }: { activity: BookActivity }) {
  return (
    <div className="book-activity">
      <TextLine text={activity.instructions} />
      {activity.promptItems?.length ? <div className="book-prompt-items">{activity.promptItems.map((item, index) => <div className="book-prompt-item" key={index}><TextLine text={item} compact /></div>)}</div> : null}
      {activity.questions?.map((question) => <SourceQuestion key={question.id} question={question} />)}
      {activity.note && <p className="book-editorial-note"><CircleAlert size={14} /> {activity.note}</p>}
      {activity.answerKeyStatus !== "not-provided" || activity.kind === "select-one" || activity.kind === "matching" ? (
        <p className="book-answer-note">The supplied source does not include an answer key for this activity. No textbook answers are shown.</p>
      ) : null}
    </div>
  );
}

function VocabSet({ block, vocabulary }: { block: BookBlock; vocabulary: VocabularyItem[] }) {
  const progress = useLearningProgress();
  const itemsById = useMemo(() => new Map(vocabulary.map((item) => [item.id, item])), [vocabulary]);
  const words = (block.vocabularyIds ?? []).map((id) => itemsById.get(id)).filter((item): item is VocabularyItem => Boolean(item));

  return (
    <>
      <p className="book-vocabulary-note"><Languages size={14} /> The Korean headwords and any <strong>Textbook English</strong> glosses come from the printed spread. Tamil meanings are supplementary learner translations.</p>
      <div className="book-word-grid">
        {words.map((item) => {
          const learned = progress.learnedIds.includes(item.id);
          const favorite = progress.favoriteIds.includes(item.id);
          return (
            <article className="book-word-card" key={item.id}>
              <VocabularyImage src={item.image} alt={`${item.englishMeaning} source illustration`} />
              <div className="book-word-copy">
                <strong lang="ko">{item.korean}</strong>
                <small>{item.romanization}</small>
                <span className="book-word-source-gloss"><b>Textbook English</b> · {item.sourceEnglish ?? item.englishMeaning}</span>
                {item.sourceEnglish && item.englishMeaning.trim().toLocaleLowerCase() !== item.sourceEnglish.trim().toLocaleLowerCase() && <span className="book-word-learner-gloss">Supplementary English note · {item.englishMeaning}</span>}
                <span className="book-word-tamil-gloss">Tamil learner support · <span lang="ta">{item.tamilMeaning}</span></span>
              </div>
              <div className="book-word-actions">
                <button type="button" className={`tiny-action ${learned ? "is-learned" : ""}`} onClick={() => progress.toggleLearned(item.id)} aria-label={learned ? `Mark ${item.korean} not learned` : `Mark ${item.korean} learned`} title={learned ? "Mark not learned" : "Mark learned"}>{learned ? <Check size={15} /> : <BookOpen size={15} />}</button>
                <button type="button" className={`tiny-action ${favorite ? "is-saved" : ""}`} onClick={() => progress.toggleFavorite(item.id)} aria-label={favorite ? `Remove ${item.korean} from favorites` : `Save ${item.korean} to favorites`} title={favorite ? "Remove favorite" : "Save favorite"}><Heart size={15} fill={favorite ? "currentColor" : "none"} /></button>
              </div>
            </article>
          );
        })}
      </div>
    </>
  );
}

function BookBlockView({ block, vocabulary }: { block: BookBlock; vocabulary: VocabularyItem[] }) {
  const progress = useLearningProgress();
  const title = block.title;
  const assessmentLines = block.kind === "self-assessment" ? block.paragraphs ?? [] : [];

  return (
    <section className={`book-block book-block-${block.kind}`} aria-labelledby={`book-block-${block.id}`}>
      <div className="book-block-heading">
        <div>
          {title.korean && <h3 id={`book-block-${block.id}`} lang="ko">{title.korean}</h3>}
          {title.sourceEnglish && <p className="book-block-english">{title.sourceEnglish}</p>}
          {title.learnerEnglish && <p className="book-block-english book-support-label">{title.learnerEnglish}</p>}
        </div>
        <ClayBadge tone={block.source.verification === "verified" ? "mint" : block.source.verification === "needs-review" ? "peach" : "neutral"}>
          {block.source.verification === "verified" ? "Source checked" : block.source.verification === "needs-review" ? "Needs review" : "Unavailable"} · p. {block.source.printedPage}
        </ClayBadge>
      </div>

      {block.kind === "vocabulary" || block.kind === "related-words" ? <VocabSet block={block} vocabulary={vocabulary} /> : null}

      {block.paragraphs?.map((line, index) => {
        if (block.kind === "self-assessment") {
          const id = block.selfAssessmentIds?.[index] ?? `${block.id}-${index}`;
          const checked = progress.selfAssessmentIds.includes(id);
          return (
            <label className="book-self-check" key={id}>
              <input type="checkbox" checked={checked} onChange={() => progress.toggleSelfAssessment(id)} />
              <span><TextLine text={line} /></span>
            </label>
          );
        }
        return <TextLine key={index} text={line} />;
      })}

      {block.dialogue?.map((turn, turnIndex) => (
        <div className="book-dialogue-turn" key={`${turn.speaker}-${turnIndex}`}>
          <strong className="book-dialogue-speaker" lang="ko">{turn.speaker}</strong>
          <div>{turn.lines.map((line, index) => <TextLine key={index} text={line} />)}</div>
        </div>
      ))}

      {block.examples?.length ? <div className="book-examples">{block.examples.map((line, index) => <TextLine key={index} text={line} compact />)}</div> : null}
      {block.activities?.map((activity) => <Activity key={activity.id} activity={activity} />)}
      {block.audio && (
        <div className="book-audio-unavailable">
          <VolumeX size={17} />
          <span><strong>Original audio unavailable</strong><small>{block.audio.track ? `The page references audio track ${block.audio.track}. ` : "The page shows an unnumbered play icon. "}{block.audio.note} Browser-generated speech is not a textbook recording.</small></span>
        </div>
      )}
      {block.source.note && <p className="book-editorial-note"><CircleAlert size={14} /> {block.source.note}</p>}
      {block.kind === "pronunciation" && <p className="book-pronunciation-note"><Headphones size={14} /> The original pronunciation recording is not included; the printed explanation and examples above are from the source page.</p>}
      {assessmentLines.length > 0 && <p className="book-save-note">Your self-assessment ticks are saved locally on this device. They are learner progress, not textbook answers.</p>}
    </section>
  );
}

function BookPageCard({ page, vocabulary }: { page: BookPage; vocabulary: VocabularyItem[] }) {
  return (
    <article className="book-page-card" id={`printed-page-${page.printedPage}`}>
      <header className="book-page-header">
        <div className="book-page-number"><span>PRINTED PAGE</span><strong>{page.printedPage}</strong></div>
        <div className="book-page-title">
          <div className="eyebrow"><FileText size={13} /> PDF PAGE {page.pdfPage} · CHAPTER 01</div>
          {page.title.korean && <h2 lang="ko">{page.title.korean}</h2>}
          {page.title.sourceEnglish && <p>{page.title.sourceEnglish}</p>}
        </div>
        <ClayBadge tone={page.verification === "verified" ? "mint" : page.verification === "needs-review" ? "peach" : "neutral"}>
          {page.verification === "verified" ? "Verified" : page.verification === "needs-review" ? "Needs review" : "Unavailable"}
        </ClayBadge>
      </header>
      {page.verificationNote && <p className="book-verification-note"><Check size={14} /> {page.verificationNote}</p>}
      <div className="book-page-blocks">
        {page.blocks.map((block) => <BookBlockView key={block.id} block={block} vocabulary={vocabulary} />)}
      </div>
      <details className="book-source-details">
        <summary><FileText size={15} /> View original textbook page <span>PDF p. {page.pdfPage} · printed p. {page.printedPage}</span></summary>
        <a className="book-source-open" href={page.image} target="_blank" rel="noreferrer" aria-label={`Open original source page ${page.printedPage} at full size`}>
          <Image src={page.image} alt={`Original EPS-TOPIK textbook page ${page.printedPage}, PDF page ${page.pdfPage}`} width={1530} height={1980} sizes="(max-width: 760px) 100vw, 900px" />
          <span><ArrowUpRight size={14} /> Open full-size page to zoom</span>
        </a>
      </details>
    </article>
  );
}

export function ChapterBookView({ book, vocabulary }: { book: ChapterBook; vocabulary: VocabularyItem[] }) {
  const verifiedPages = book.pages.filter((page) => page.verification === "verified").length;
  return (
    <div className="chapter-book page-stack">
      <section className="book-intro-card clay-card">
        <div className="book-intro-icon"><BookOpen size={22} /></div>
        <div>
          <div className="eyebrow"><Check size={13} /> BOOK MODE · SOURCE FIRST</div>
          <h2>Read in the textbook’s order.</h2>
          <p>{book.verificationNote}</p>
          <div className="book-support-disclaimer"><Languages size={14} /> Korean and printed English are source text. Tamil and any added English are supplementary learner translations.</div>
        </div>
        <div className="book-review-count"><strong>{verifiedPages}/{book.pages.length}</strong><span>pages verified</span></div>
      </section>

      {book.limitations?.length ? <div className="book-limitations"><CircleAlert size={16} /><div><strong>Source limitations are explicit</strong><ul>{book.limitations.map((item) => <li key={item}>{item}</li>)}</ul></div></div> : null}

      <nav className="book-page-jump" aria-label="Jump to textbook page">
        {book.pages.map((page) => <a key={page.printedPage} href={`#printed-page-${page.printedPage}`}>p. {page.printedPage}</a>)}
      </nav>

      <div className="book-pages-sequence">
        {book.pages.map((page) => <BookPageCard key={page.printedPage} page={page} vocabulary={vocabulary} />)}
      </div>
      <p className="book-speech-disclaimer"><VolumeX size={14} /> None of the buttons in this Book Mode generate or replace textbook audio. Browser Korean speech elsewhere in the app is supplementary computer speech.</p>
    </div>
  );
}
