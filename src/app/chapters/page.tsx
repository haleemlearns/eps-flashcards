import type { Metadata } from "next";
import { ChaptersList } from "@/components/chapters-list";
import { getChapters } from "@/lib/content";

export const metadata: Metadata = { title: "Chapters" };

export default function ChaptersPage() {
  return <ChaptersList chapters={getChapters()} />;
}
