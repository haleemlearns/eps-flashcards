import { existsSync, readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import type { ChapterContent, ChapterSummary, SupplementaryExamPack, VocabularyItem } from "@/types/vocabulary";

const CHAPTER_DIR = path.join(process.cwd(), "src", "data", "chapters");
const EXAM_DIR = path.join(process.cwd(), "src", "data", "exams");
const CHAPTER_LIMIT = 60;
const TAMIL_SCRIPT = /\p{Script=Tamil}/u;
const LATIN_SCRIPT = /\p{Script=Latin}/u;

function chapterFile(chapter: number) {
  return path.join(CHAPTER_DIR, `chapter-${String(chapter).padStart(2, "0")}.json`);
}

function chapterBookFile(chapter: number) {
  return path.join(CHAPTER_DIR, `chapter-${String(chapter).padStart(2, "0")}-book.json`);
}

function parseChapter(filePath: string): ChapterContent {
  const parsed = JSON.parse(readFileSync(filePath, "utf8")) as ChapterContent;
  if (!Array.isArray(parsed.vocabulary)) {
    throw new Error(`Invalid chapter data in ${path.basename(filePath)}: vocabulary must be an array.`);
  }
  for (const item of parsed.vocabulary) {
    const context = `${path.basename(filePath)} / ${item.id ?? "(missing id)"}`;
    if (!item.id || !item.korean || !item.romanization || !item.tamilMeaning || !item.englishMeaning) {
      throw new Error(`Invalid vocabulary entry in ${context}: required fields are missing.`);
    }
    if (!TAMIL_SCRIPT.test(item.tamilMeaning) || !LATIN_SCRIPT.test(item.englishMeaning) || TAMIL_SCRIPT.test(item.englishMeaning)) {
      throw new Error(`Invalid meanings in ${context}: keep Tamil-script and English/Latin text in their matching fields.`);
    }
    const example = item.exampleSentence;
    if (!example?.korean || !example.romanization || !example.tamilMeaning || !example.englishMeaning) {
      throw new Error(`Invalid example sentence in ${context}: Korean, romanization, Tamil, and English are required.`);
    }
    if (!TAMIL_SCRIPT.test(example.tamilMeaning) || !LATIN_SCRIPT.test(example.englishMeaning) || TAMIL_SCRIPT.test(example.englishMeaning)) {
      throw new Error(`Invalid example meanings in ${context}: keep Tamil-script and English/Latin text in their matching fields.`);
    }
  }

  const bookPath = chapterBookFile(parsed.chapter);
  if (existsSync(bookPath)) {
    const book = JSON.parse(readFileSync(bookPath, "utf8")) as NonNullable<ChapterContent["book"]>;
    if (book.chapter !== parsed.chapter || !Array.isArray(book.pages)) {
      throw new Error(`Invalid book data in ${path.basename(bookPath)}: chapter number and pages are required.`);
    }
    parsed.book = book;
  }
  return parsed;
}

export function getChapter(chapter: number): ChapterContent | null {
  if (!Number.isInteger(chapter) || chapter < 1 || chapter > CHAPTER_LIMIT) return null;
  const filePath = chapterFile(chapter);
  return existsSync(filePath) ? parseChapter(filePath) : null;
}

export function getChapters(): ChapterSummary[] {
  return Array.from({ length: CHAPTER_LIMIT }, (_, index) => {
    const chapter = index + 1;
    const content = getChapter(chapter);
    return {
      chapter,
      slug: `chapter-${String(chapter).padStart(2, "0")}`,
      title: content?.title ?? null,
      englishTitle: content?.englishTitle ?? null,
      available: Boolean(content),
      bookAvailable: Boolean(content?.book?.pages.length),
      vocabularyCount: content?.vocabulary.length ?? 0,
      bookPageCount: content?.book?.pages.length ?? 0,
    };
  });
}

export function getAllVocabulary(): VocabularyItem[] {
  if (!existsSync(CHAPTER_DIR)) return [];
  const chapterFiles = readdirSync(CHAPTER_DIR)
    .filter((name) => /^chapter-\d{2}\.json$/.test(name))
    .sort();

  return chapterFiles.flatMap((name) => {
    const chapter = parseChapter(path.join(CHAPTER_DIR, name));
    return chapter.vocabulary;
  });
}

export function getCategories(chapter: number) {
  const content = getChapter(chapter);
  if (!content) return [];
  return content.categories.map((name) => ({
    name,
    count: content.vocabulary.filter((item) => item.category === name).length,
  }));
}

export function getSupplementaryExams(): SupplementaryExamPack[] {
  if (!existsSync(EXAM_DIR)) return [];
  return readdirSync(EXAM_DIR)
    .filter((name) => /^chapter-\d{2}\.json$/.test(name))
    .sort()
    .flatMap((name) => {
      const filePath = path.join(EXAM_DIR, name);
      const pack = JSON.parse(readFileSync(filePath, "utf8")) as SupplementaryExamPack;
      if (pack.source !== "supplementary" || !Array.isArray(pack.questions)) {
        throw new Error(`Invalid exam data in ${name}: use a supplementary question array.`);
      }
      if (!getChapter(pack.chapter)) return [];
      for (const question of pack.questions) {
        if (!question.id || !question.prompt || !Array.isArray(question.options) || question.options.length < 2) {
          throw new Error(`Invalid question in ${name}: each question needs an ID, prompt, and at least two choices.`);
        }
        if (!question.options.some((option) => option.id === question.correctOptionId)) {
          throw new Error(`Invalid question ${question.id} in ${name}: correct choice ID is not listed.`);
        }
      }
      return [pack];
    });
}
