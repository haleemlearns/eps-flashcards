export type Difficulty = "easy" | "medium" | "hard";

export interface ExampleSentence {
  korean: string;
  romanization: string;
  tamilMeaning: string;
  englishMeaning: string;
  /** Practice examples use the unit's taught sentence pattern; they are not textbook quotations. */
  source?: "textbook" | "guided-practice";
}

export interface VocabularyItem {
  id: string;
  chapter: number;
  korean: string;
  romanization: string;
  tamilMeaning: string;
  englishMeaning: string;
  category: string;
  image: string;
  audio: string | null;
  exampleSentence: ExampleSentence;
  tags: string[];
  difficulty: Difficulty;
  sourcePage?: number;
}

export interface PracticePattern {
  korean: string;
  romanization: string;
  tamilMeaning: string;
  englishMeaning: string;
  note?: string;
}

export interface ChapterContent {
  chapter: number;
  slug: string;
  title: string;
  englishTitle: string;
  description?: string;
  heroImage?: string;
  categoryDescriptions?: Record<string, string>;
  practicePattern?: PracticePattern;
  source: {
    file: string;
    pages: string;
    notes: string;
  };
  categories: string[];
  vocabulary: VocabularyItem[];
}

export interface ChapterSummary {
  chapter: number;
  slug: string;
  title: string | null;
  englishTitle: string | null;
  available: boolean;
  vocabularyCount: number;
}
