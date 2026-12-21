import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterDetail } from "@/components/chapter-detail";
import { getChapter } from "@/lib/content";

export const metadata: Metadata = { title: "Chapter study" };

type PageProps = {
  params: Promise<{ chapter: string }>;
  searchParams: Promise<{ study?: string | string[]; mode?: string | string[] }>;
};

export function generateStaticParams() {
  return Array.from({ length: 60 }, (_, index) => ({ chapter: String(index + 1) }));
}

export default async function ChapterPage({ params, searchParams }: PageProps) {
  const [{ chapter: chapterParam }, query] = await Promise.all([params, searchParams]);
  const chapterNumber = Number.parseInt(chapterParam, 10);
  if (!Number.isInteger(chapterNumber) || chapterNumber < 1 || chapterNumber > 60) notFound();
  const content = getChapter(chapterNumber);
  const studyValue = Array.isArray(query.study) ? query.study[0] : query.study;
  const modeValue = Array.isArray(query.mode) ? query.mode[0] : query.mode;
  const initialMode = studyValue === "1"
    ? "flashcards"
    : modeValue === "words" || modeValue === "flashcards" || modeValue === "revision" || modeValue === "overview" || (modeValue === "book" && content?.book?.pages.length)
      ? modeValue
      : content?.book?.pages.length ? "book" : "overview";
  return <ChapterDetail key={chapterNumber} chapterNumber={chapterNumber} content={content} initialMode={initialMode} />;
}
