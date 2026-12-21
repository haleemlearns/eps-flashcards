export type Difficulty = "easy" | "medium" | "hard";

export interface ExampleSentence {
  korean: string;
  romanization: string;
  tamilMeaning: string;
  englishMeaning: string;
  /** Whether the Korean sentence itself is quoted from the source or is guided practice. */
  source: "textbook" | "guided-practice";
}

export interface VocabularyItem {
  id: string;
  chapter: number;
  korean: string;
  romanization: string;
  tamilMeaning: string;
  englishMeaning: string;
  /** Exact printed English gloss when it is transcribed from a textbook spread. */
  sourceEnglish?: string;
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

/** A Tamil-first, beginner-friendly grammar rule for a chapter overview. */
export interface GrammarLessonRule {
  titleTamil: string;
  formula: string;
  explanationTamil: string;
}

export interface GrammarLessonExample {
  korean: string;
  romanization: string;
  tamilMeaning: string;
  source: "textbook" | "guided-practice";
  sourcePage?: number;
}

export interface GrammarLesson {
  id: string;
  koreanPattern: string;
  tamilTitle: string;
  beginnerSummaryTamil: string;
  rules: GrammarLessonRule[];
  examples: GrammarLessonExample[];
  tipTamil?: string;
  sourcePages: number[];
}

export type SourceVerificationStatus = "verified" | "needs-review" | "unavailable";

export interface ExamText {
  korean?: string;
  sourceEnglish?: string;
  learnerEnglish?: string;
  learnerTamil?: string;
}

export interface ExamOption {
  id: string;
  text: ExamText;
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
  grammarLessons?: GrammarLesson[];
  source: {
    file: string;
    pages: string;
    notes: string;
    verificationStatus?: SourceVerificationStatus;
    reviewedAt?: string;
    reviewedPages?: number[];
    limitations?: string[];
  };
  categories: string[];
  vocabulary: VocabularyItem[];
}

export interface SupplementaryExamQuestion {
  id: string;
  prompt: ExamText;
  options: ExamOption[];
  correctOptionId: string;
  explanation: ExamText;
}

export interface SupplementaryExamPack {
  chapter: number;
  title: string;
  source: "supplementary";
  note: string;
  questions: SupplementaryExamQuestion[];
}

export interface ChapterSummary {
  chapter: number;
  slug: string;
  title: string | null;
  englishTitle: string | null;
  available: boolean;
  vocabularyCount: number;
}
