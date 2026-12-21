import type { Metadata } from "next";
import { VocabularyExplorer } from "@/components/vocabulary-explorer";
import { getAllVocabulary, getChapters } from "@/lib/content";

export const metadata: Metadata = { title: "Word explorer" };

export default function VocabularyPage() {
  return <VocabularyExplorer items={getAllVocabulary()} chapters={getChapters()} />;
}
