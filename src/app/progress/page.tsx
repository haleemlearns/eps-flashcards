import type { Metadata } from "next";
import { ProgressCenter } from "@/components/progress-center";
import { StudyTimeStats } from "@/components/study-time-stats";
import { getAllVocabulary, getChapters } from "@/lib/content";

export const metadata: Metadata = { title: "Progress & backup" };

export default function ProgressPage() {
  return (
    <div className="page-stack">
      <ProgressCenter chapters={getChapters()} vocabulary={getAllVocabulary()} />
      <StudyTimeStats />
    </div>
  );
}
