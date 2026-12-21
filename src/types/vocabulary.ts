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

/**
 * `sourceEnglish` is copied from the supplied textbook. `learnerEnglish` and
 * `learnerTamil` are clearly supplementary translations when the textbook has
 * no English equivalent; they must never be presented as source quotations.
 */
export interface BookText {
  korean?: string;
  sourceEnglish?: string;
  learnerEnglish?: string;
  learnerTamil?: string;
}

export interface BookSourceReference {
  pdfPage: number;
  printedPage: number;
  verification: SourceVerificationStatus;
  note?: string;
}

export interface BookOption {
  id: string;
  text: BookText;
}

export interface BookQuestion {
  id: string;
  prompt: BookText;
  options?: BookOption[];
  stimulus?: BookText[];
}

export interface BookActivity {
  id: string;
  kind: "open-response" | "select-one" | "matching" | "speaking" | "writing";
  instructions: BookText;
  questions?: BookQuestion[];
  /** Printed labels or matching terms. Their order is the source order, not an answer key. */
  promptItems?: BookText[];
  answerKeyStatus: "not-provided" | "unavailable";
  note?: string;
}

export interface BookAudioReference {
  track?: number;
  status: "unavailable";
  note: string;
}

export type BookBlockKind =
  | "chapter-intro"
  | "learning-objectives"
  | "vocabulary"
  | "related-words"
  | "grammar"
  | "conversation"
  | "pronunciation"
  | "culture"
  | "self-assessment"
  | "reading"
  | "listening"
  | "useful-expression"
  | "activity";

export interface BookDialogueTurn {
  speaker: string;
  speakerEnglish?: string;
  lines: BookText[];
}

export interface BookBlock {
  id: string;
  kind: BookBlockKind;
  title: BookText;
  source: BookSourceReference;
  paragraphs?: BookText[];
  examples?: BookText[];
  dialogue?: BookDialogueTurn[];
  vocabularyIds?: string[];
  activities?: BookActivity[];
  audio?: BookAudioReference;
  selfAssessmentIds?: string[];
}

export interface BookPage {
  pdfPage: number;
  printedPage: number;
  title: BookText;
  image: string;
  verification: SourceVerificationStatus;
  verificationNote?: string;
  blocks: BookBlock[];
}

export interface ChapterBook {
  chapter: number;
  sourceFile: string;
  verificationStatus: SourceVerificationStatus;
  reviewedAt?: string;
  verificationNote: string;
  limitations?: string[];
  pages: BookPage[];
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
  book?: ChapterBook;
}

export interface SupplementaryExamQuestion {
  id: string;
  prompt: BookText;
  options: BookOption[];
  correctOptionId: string;
  explanation: BookText;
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
  bookAvailable: boolean;
  vocabularyCount: number;
  bookPageCount: number;
}
