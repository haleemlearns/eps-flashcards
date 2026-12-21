import { existsSync, readFileSync, readdirSync } from "node:fs";
import path from "node:path";
import type { ChapterContent, ChapterSummary, VocabularyItem } from "@/types/vocabulary";

const CHAPTER_DIR = path.join(process.cwd(), "src", "data", "chapters");
const CHAPTER_LIMIT = 60;

function chapterFile(chapter: number) {
  return path.join(CHAPTER_DIR, `chapter-${String(chapter).padStart(2, "0")}.json`);
}

function parseChapter(filePath: string): ChapterContent {
  const parsed = JSON.parse(readFileSync(filePath, "utf8")) as ChapterContent;
  if (!Array.isArray(parsed.vocabulary)) {
    throw new Error(`Invalid chapter data in ${path.basename(filePath)}: vocabulary must be an array.`);
  }
  for (const item of parsed.vocabulary) {
    if (!item.id || !item.korean || !item.romanization || !item.tamilMeaning || !item.englishMeaning) {
      throw new Error(`Invalid vocabulary entry in ${path.basename(filePath)}: required fields are missing.`);
    }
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
      vocabularyCount: content?.vocabulary.length ?? 0,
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
