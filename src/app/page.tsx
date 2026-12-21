import { Dashboard } from "@/components/dashboard";
import { getAllVocabulary, getChapters } from "@/lib/content";

export default function HomePage() {
  return <Dashboard chapters={getChapters()} vocabulary={getAllVocabulary()} />;
}
