import type { Metadata } from "next";
import { ExamRoom } from "@/components/exam-room";
import { getSupplementaryExams } from "@/lib/content";

export const metadata: Metadata = { title: "Exam mode" };

export default function ExamPage() {
  return <ExamRoom packs={getSupplementaryExams()} />;
}
