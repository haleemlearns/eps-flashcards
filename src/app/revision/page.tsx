import type { Metadata } from "next";
import { RevisionRoom } from "@/components/revision-room";
import { getAllVocabulary } from "@/lib/content";

export const metadata: Metadata = { title: "Revision room" };

export default function RevisionPage() {
  return <RevisionRoom items={getAllVocabulary()} />;
}
