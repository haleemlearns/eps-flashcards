# EPS TOPIK in Tamil — Korean vocabulary

A mobile-first, Tamil-friendly Korean vocabulary learning app built around a soft claymorphism design system. It is a working learning product—not a static mockup—with chapter-based content, animated flashcards, Korean browser speech, search, revision collections, and locally saved progress.

## Current content scope

The supplied source file, `1.pdf`, contains Chapter 01, **자기소개 (Self Introduction)**, printed pages 50–59. Chapter 01 currently includes **43 cards**:

- 18 country names from the dedicated vocabulary spread (printed p. 51)
- 16 occupations from the dedicated vocabulary spread (printed p. 54)
- 9 related words shown in the two vocabulary strips on those spreads

Every card contains Korean, Revised Romanization, Tamil and English meanings, a chapter/category, a local illustration, a guided example sentence, tags, and a beginner difficulty label. The guided examples use Chapter 1 sentence patterns; they are **not represented as quotations from the textbook**. Source scope and page references live in `src/data/chapters/chapter-01.json`.

Chapters 02–60 are visible as pending source slots. They intentionally contain no guessed title or vocabulary. Add each chapter only after its source material is supplied and reviewed.

The 18 country flags and 16 occupation illustrations in `public/images/chapter-01/` are WebP crops from the corresponding Chapter 1 vocabulary spreads in the supplied PDF (printed pages 51 and 54). The 9 related-word entries use original SVG mnemonic icons because those source strips have no illustrations. The crop/source distinction is recorded in the chapter data.

## Features

- Responsive dashboard, 60-chapter catalogue, chapter study page, vocabulary explorer, and revision room
- Claymorphism cards, puffy controls, pastel design tokens, reduced-motion support, and light/dark themes
- 3D flashcard flip with next/previous, shuffle, keyboard shortcuts, and category-specific study
- Korean word and example-sentence speech using the Web Speech API (`ko-KR`), with async voice discovery, preferred Korean voices, and 0.75× / 1× speed
- Speech queue cancellation to prevent overlapping utterances; when no dedicated Korean voice is installed, the browser is asked for its `ko-KR` fallback voice
- Favorites, learned, difficult, recent, and daily-goal progress saved in `localStorage` on the learner’s device
- Search in Korean, Tamil, English, and romanization (`Ctrl/⌘+K` opens the explorer); chapter/category/difficulty and collection filters
- Local chapter artwork: 34 source-page WebP crops plus 9 original related-word SVG icons; all referenced paths are checked by the data validator
- Chapter data is discovered from separate JSON files rather than hard-coded into the UI

## Stack

- Next.js App Router (Next.js 16), React, TypeScript
- Tailwind CSS plus a reusable CSS-token layer for claymorphism components
- Framer Motion and Lucide icons
- JSON chapter content and local WebP/SVG assets
- Browser `SpeechSynthesis` (no external audio service or API key required)

## Run locally

Node.js 20.9+ is required (Node 22+ recommended).

```bash
npm install
npm run dev
```

Then open `http://localhost:3000`.

Quality checks:

```bash
npm run lint
npm run typecheck
npm run validate:data
npm run build
```

## Add a chapter without changing application UI code

1. Add `src/data/chapters/chapter-02.json` (continue the two-digit naming convention). Match the structure in `chapter-01.json`: chapter metadata, source attribution, categories, and a `vocabulary` array using the interface in `src/types/vocabulary.ts`.
2. Give each item a unique ID such as `ch02-v001`, an accurate Korean form, Revised Romanization, Tamil and English meanings, category, guided example, tags, and difficulty. Do not invent or attribute textbook vocabulary that is not present in the source.
3. Add any visual assets under `public/images/chapter-02/<category>/` and use their site-root paths, e.g. `/images/chapter-02/occupations/teacher.svg`.
4. Run `npm run validate:data`. `src/lib/content.ts` discovers chapter files automatically; chapter summaries, search, revision, and routes update from the data.

`next.config.ts` includes the chapter JSON directory in Vercel’s file-traced dynamic chapter route, so server-side filesystem discovery continues to work after deployment. There are no environment variables needed for the current app.

## Data shape

```ts
interface VocabularyItem {
  id: string;
  chapter: number;
  korean: string;
  romanization: string;
  tamilMeaning: string;
  englishMeaning: string;
  category: string;
  image: string;
  audio: string | null;
  exampleSentence: {
    korean: string;
    romanization: string;
    tamilMeaning: string;
    englishMeaning: string;
    source?: "textbook" | "guided-practice";
  };
  tags: string[];
  difficulty: "easy" | "medium" | "hard";
}
```

`audio` is currently `null` because speech is generated at runtime by browser speech synthesis. This leaves room for a future hosted TTS asset or service without changing the vocabulary card model.

## Progress and speech notes

- Learning data is stored under `eps-topik-in-tamil-progress-v1` in `localStorage`; it is not synced across browsers or devices. Progress from the previous storage key is migrated automatically, and existing progress backups remain importable.
- Korean speech quality and available voices vary by operating system/browser. The app requests `ko-KR`, listens for voices that load asynchronously, prefers a natural Korean voice when found, and still attempts speech with the language fallback.
- Browsers can require a user gesture before speaking. Use the speaker control after tapping/clicking; if speech synthesis is not supported, the control is disabled with an explanatory title.
- Dark mode preference is stored locally. The layout honors reduced-motion preferences.

## Deploy to Vercel

Import this GitHub repository into Vercel (or use the Vercel CLI). Vercel should detect Next.js automatically. The project has no required environment variables; use the standard build command `npm run build`. Deployment is not performed by the repository build itself.
