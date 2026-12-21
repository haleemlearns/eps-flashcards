import type { Metadata } from "next";
import { PracticeRoom } from "@/components/practice-room";
import { getAllVocabulary } from "@/lib/content";

export const metadata: Metadata = { title: "Practice" };

export default function PracticePage() {
  return <PracticeRoom items={getAllVocabulary()} />;
}
