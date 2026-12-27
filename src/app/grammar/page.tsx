import type { Metadata } from "next";
import { GrammarLibrary, type GrammarLibraryEntry } from "@/components/grammar-library";
import { getChapter, getChapters } from "@/lib/content";

export const metadata: Metadata = { title: "Grammar library" };

export default function GrammarPage() {
  const entries: GrammarLibraryEntry[] = [];
  for (const summary of getChapters()) {
    if (!summary.available) continue;
    const full = getChapter(summary.chapter);
    for (const lesson of full?.grammarLessons ?? []) {
      entries.push({
        number: entries.length + 1,
        chapter: summary.chapter,
        chapterEnglishTitle: summary.englishTitle ?? null,
        lesson,
      });
    }
  }
  return <GrammarLibrary entries={entries} />;
}
