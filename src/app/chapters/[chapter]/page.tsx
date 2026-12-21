import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterDetail } from "@/components/chapter-detail";
import { getChapter } from "@/lib/content";

export const metadata: Metadata = { title: "Chapter study" };

type PageProps = {
  params: Promise<{ chapter: string }>;
  searchParams: Promise<{ study?: string | string[] }>;
};

export function generateStaticParams() {
  return Array.from({ length: 60 }, (_, index) => ({ chapter: String(index + 1) }));
}

export default async function ChapterPage({ params, searchParams }: PageProps) {
  const [{ chapter: chapterParam }, query] = await Promise.all([params, searchParams]);
  const chapterNumber = Number.parseInt(chapterParam, 10);
  if (!Number.isInteger(chapterNumber) || chapterNumber < 1 || chapterNumber > 60) notFound();
  const studyValue = Array.isArray(query.study) ? query.study[0] : query.study;
  return <ChapterDetail key={chapterNumber} chapterNumber={chapterNumber} content={getChapter(chapterNumber)} initialMode={studyValue === "1" ? "flashcards" : "overview"} />;
}
