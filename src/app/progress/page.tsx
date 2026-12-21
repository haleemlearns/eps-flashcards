import type { Metadata } from "next";
import { ProgressCenter } from "@/components/progress-center";
import { getAllVocabulary, getChapters } from "@/lib/content";

export const metadata: Metadata = { title: "Progress & backup" };

export default function ProgressPage() {
  return <ProgressCenter chapters={getChapters()} vocabulary={getAllVocabulary()} />;
}
