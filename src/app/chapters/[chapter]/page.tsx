import type { Metadata } from "next";
import { notFound } from "next/navigation";
import { ChapterDetail } from "@/components/chapter-detail";
import { getChapter } from "@/lib/content";

export const metadata: Metadata = { title: "Chapter study" };

type PageProps = {
  params: Promise<{ chapter: string }>;
};

export function generateStaticParams() {
  return Array.from({ length: 60 }, (_, index) => ({ chapter: String(index + 1) }));
}

export default async function ChapterPage({ params }: PageProps) {
  const { chapter: chapterParam } = await params;
  const chapterNumber = Number.parseInt(chapterParam, 10);
  if (!Number.isInteger(chapterNumber) || chapterNumber < 1 || chapterNumber > 60) notFound();
  const content = getChapter(chapterNumber);
  return <ChapterDetail key={chapterNumber} chapterNumber={chapterNumber} content={content} />;
}
