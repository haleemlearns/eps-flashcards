"use client";

import Image from "next/image";
import { useMemo } from "react";
import { BookOpen, BookOpenCheck, Check, CircleAlert, Globe, Headphones, Languages, MessageCircle, VolumeX } from "lucide-react";
import { KoreanText } from "@/components/korean-text";
import { useLearningProgress } from "@/components/progress-provider";
import { ClayBadge, VocabularyImage } from "@/components/ui-kit";
import { cn, formatChapter } from "@/lib/utils";
import type { BookActivity, BookBlock, BookQuestion, BookText, ChapterBook, VocabularyItem } from "@/types/vocabulary";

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
      {activity.illustration && (
        <figure className="book-block-illustration">
          <Image
            src={activity.illustration.src}
            alt={activity.illustration.alt}
            width={activity.illustration.width}
            height={activity.illustration.height}
            sizes="(max-width: 760px) 100vw, 700px"
          />
          {activity.illustration.caption && <figcaption><TextLine text={activity.illustration.caption} id={`${blockId}:activity:${activity.id}:illustration-caption`} compact /></figcaption>}
        </figure>
      )}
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
                <span className="book-word-gloss" lang="en"><b>{item.sourceEnglish ? "Textbook English" : "English"}</b><span>{item.sourceEnglish ?? item.englishMeaning}</span></span>
                {item.sourceEnglish && item.englishMeaning.trim().toLocaleLowerCase() !== item.sourceEnglish.trim().toLocaleLowerCase() && <span className="book-word-gloss" lang="en"><b>Supplementary English note</b><span>{item.englishMeaning}</span></span>}
                <span className="book-word-gloss book-word-tamil-gloss" lang="ta"><b lang="en">Tamil learner support</b><span>{item.tamilMeaning}</span></span>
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

      {block.illustration && (
        <figure className="book-block-illustration">
          <Image
            src={block.illustration.src}
            alt={block.illustration.alt}
            width={block.illustration.width}
            height={block.illustration.height}
            sizes="(max-width: 760px) 100vw, 700px"
          />
          {block.illustration.caption && <figcaption><TextLine text={block.illustration.caption} id={`book:p${printedPage}:${block.id}:illustration-caption`} compact /></figcaption>}
        </figure>
      )}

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

export function ChapterBookView({ book, chapter }: { book: ChapterBook; chapter: number }) {
  const pages = useMemo(() => [...book.pages].sort((a, b) => a.pdfPage - b.pdfPage), [book.pages]);

  return (
    <section className="chapter-book-pages" aria-label={`Original PDF pages for Chapter ${formatChapter(chapter)}`}>
      {pages.map((page, index) => (
        <figure className="chapter-book-page" key={page.pdfPage}>
          <a
            className="chapter-book-page-image"
            href={page.image}
            target="_blank"
            rel="noreferrer"
            aria-label={`Open original textbook PDF page ${page.pdfPage} at full size`}
          >
            <Image
              src={page.image}
              alt={`Original textbook PDF page ${page.pdfPage}, printed page ${page.printedPage}`}
              width={page.imageWidth ?? 1530}
              height={page.imageHeight ?? 1980}
              sizes="(max-width: 760px) 100vw, 900px"
              priority={index === 0}
            />
          </a>
          <figcaption>
            <span>PDF page {page.pdfPage}</span>
            <span>Printed page {page.printedPage}</span>
            <span className="chapter-book-page-zoom">Open original scan at full size</span>
          </figcaption>
        </figure>
      ))}
    </section>
  );
}
