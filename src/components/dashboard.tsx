"use client";

import Link from "next/link";
import { ArrowRight, ArrowUpRight, BookOpen, Check, ChevronRight, CircleDot, Flame, Heart, Languages, Sparkles, Target } from "lucide-react";
import { motion } from "framer-motion";
import { useLearningProgress } from "@/components/progress-provider";
import { KoreanAudioButton } from "@/components/korean-audio-button";
import { ClayBadge, ClayCard, VocabularyImage } from "@/components/ui-kit";
import { formatChapter } from "@/lib/utils";
import type { ChapterSummary, VocabularyItem } from "@/types/vocabulary";

export function Dashboard({ chapters, vocabulary }: { chapters: ChapterSummary[]; vocabulary: VocabularyItem[] }) {
  const progress = useLearningProgress();
  const total = vocabulary.length;
  const learnedCount = vocabulary.filter((item) => progress.learnedIds.includes(item.id)).length;
  const learnedPercent = total ? Math.round((learnedCount / total) * 100) : 0;
  const learnedSet = new Set(progress.learnedIds);
  const learnedByChapter = new Map<number, { learned: number; total: number }>();
  vocabulary.forEach((item) => {
    const entry = learnedByChapter.get(item.chapter) ?? { learned: 0, total: 0 };
    entry.total += 1;
    if (learnedSet.has(item.id)) entry.learned += 1;
    learnedByChapter.set(item.chapter, entry);
  });
  const chapterStats = (chapterNumber: number) => learnedByChapter.get(chapterNumber) ?? { learned: 0, total: 0 };
  const availableChapters = chapters.filter((chapter) => chapter.available);
  const inProgressChapters = availableChapters.filter((chapter) => { const s = chapterStats(chapter.chapter); return s.learned > 0 && s.learned < s.total; });
  const allChaptersComplete = availableChapters.length > 0 && availableChapters.every((chapter) => { const s = chapterStats(chapter.chapter); return s.total > 0 && s.learned >= s.total; });
  const continueChapter: ChapterSummary = inProgressChapters[inProgressChapters.length - 1] ?? availableChapters.find((chapter) => chapterStats(chapter.chapter).learned === 0) ?? availableChapters[availableChapters.length - 1] ?? chapters[0];
  const continueStats = chapterStats(continueChapter.chapter);
  const continuePercent = continueStats.total ? Math.round((continueStats.learned / continueStats.total) * 100) : 0;
  const continueItems = vocabulary.filter((item) => item.chapter === continueChapter.chapter);
  const continueCategories = [...new Set(continueItems.map((item) => item.category))].slice(0, 3);
  const continueLabel = allChaptersComplete ? `Revisit Chapter ${formatChapter(continueChapter.chapter)}` : continueStats.learned > 0 ? `Continue Chapter ${formatChapter(continueChapter.chapter)}` : learnedCount === 0 ? `Start Chapter ${formatChapter(continueChapter.chapter)}` : `Open Chapter ${formatChapter(continueChapter.chapter)}`;
  const continueIndex = chapters.findIndex((chapter) => chapter.chapter === continueChapter.chapter);
  const nextChapter = chapters[continueIndex + 1];
  const prevChapter = chapters[continueIndex - 1];
  const pathChapters = (nextChapter ? [continueChapter, nextChapter] : [prevChapter, continueChapter].filter((chapter): chapter is ChapterSummary => Boolean(chapter)));
  const dailyCount = progress.todayLearnedIds.filter((id) => vocabulary.some((item) => item.id === id)).length;
  const goalPercent = Math.min(100, Math.round((dailyCount / progress.dailyGoal) * 100));
  const readyChapters = chapters.filter((chapter) => chapter.available).length;

  const loadedDifficult = progress.difficultIds.filter((id) => vocabulary.some((item) => item.id === id)).length;
  const loadedFavorites = progress.favoriteIds.filter((id) => vocabulary.some((item) => item.id === id)).length;
  const stats = [
    { label: "Chapters on path", value: chapters.length, note: readyChapters === chapters.length ? "all ready to study" : `${readyChapters} of ${chapters.length} ready`, icon: BookOpen, tone: "lavender" },
    { label: "Vocabulary words", value: total, note: `across ${chapters.length} chapters`, icon: Languages, tone: "blue" },
    { label: "Learned words", value: learnedCount, note: `${learnedPercent}% of your library`, icon: Check, tone: "mint" },
    { label: "In your focus list", value: loadedDifficult, note: "ready for revision", icon: Flame, tone: "peach" },
    { label: "Saved favorites", value: loadedFavorites, note: "your personal collection", icon: Heart, tone: "pink" },
  ] as const;

  return (
    <div className="dashboard-page page-stack">
      <motion.section className="welcome-row" initial={{ opacity: 0, y: 8 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.4 }}>
        <div>
          <div className="eyebrow"><Sparkles size={14} /> A SOFTER WAY TO STUDY</div>
          <h1>Good to see you, <span>learner.</span></h1>
          <p>Your next small step in Korean starts right here.</p>
        </div>
        <div className="welcome-tag"><span className="welcome-tag-icon"><Languages size={19} /></span><span><strong><span lang="ta">தமிழ்</span> · <span lang="ko">한국어</span></strong><small>Your study languages</small></span><KoreanAudioButton text="한국어" label="Say the Korean word for Korean" size="small" /></div>
      </motion.section>

      <motion.section className="hero-clay" initial={{ opacity: 0, y: 14 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5, delay: 0.05 }}>
        <div className="hero-orb hero-orb-one" /><div className="hero-orb hero-orb-two" />
        <div className="hero-copy">
          <ClayBadge tone="lavender"><span className="tiny-live-dot" /> YOUR LEARNING JOURNEY</ClayBadge>
          <h2>A little Korean,<br /><em>every day.</em></h2>
          <p>Meet people, introduce yourself, and grow your vocabulary one tactile flashcard at a time.</p>
          <Link href={`/chapters/${continueChapter.chapter}`} className="clay-button clay-button-primary hero-cta">
            <span>{continueLabel}</span><ArrowRight size={17} />
          </Link>
          <div className="hero-meta"><span><CircleDot size={13} /> {readyChapters} {readyChapters === 1 ? "chapter" : "chapters"} available</span><span className="hero-meta-dot">·</span><span>{total} source-based words</span></div>
        </div>
        <div className="hero-art">
          <div className="hero-sunburst" aria-hidden="true"><Sparkles size={17} /></div>
          <div className="hero-sticker hero-sticker-top" aria-hidden="true"><span>가</span><small>say it gently</small></div>
          <div className="hero-illustration-wrap">
            <VocabularyImage src="/images/chapter-01/occupations/seonsaengnim-teacher.webp" alt="" className="hero-person-image" priority />
          </div>
          <div className="hero-word-pop"><div><strong lang="ko">안녕하세요</strong><span lang="ko-Latn">annyeonghaseyo</span></div><KoreanAudioButton text="안녕하세요" label="Listen to the Korean greeting annyeonghaseyo" size="small" /></div>
          <div className="hero-sticker hero-sticker-bottom" lang="ta">நல்வரவு <span>✦</span></div>
        </div>
        <div className="hero-bottom-note"><span className="hero-bottom-icon"><BookOpen size={15} /></span><span><b>Chapter {formatChapter(continueChapter.chapter)} · {continueChapter.englishTitle ?? "Korean chapter"}</b><small>{continueCategories.join(" · ")}</small></span><ArrowUpRight size={17} /></div>
      </motion.section>

      <section className="stats-grid" aria-label="Your learning statistics">
        {stats.map(({ label, value, note, icon: Icon, tone }, index) => (
          <motion.div key={label} initial={{ opacity: 0, y: 10 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.35, delay: 0.08 + index * 0.06 }}>
            <ClayCard className={`stat-card stat-${tone}`}>
              <div className="stat-top"><span>{label}</span><span className="stat-icon"><Icon size={17} /></span></div>
              <div className="stat-number">{value.toLocaleString()}</div>
              <div className="stat-note">{note}</div>
              <div className="stat-bottom-line"><span style={{ width: `${Math.max(8, Math.min(100, value ? 18 + value * 2 : 8))}%` }} /></div>
            </ClayCard>
          </motion.div>
        ))}
      </section>

      <section className="dashboard-lower-grid">
        <ClayCard className="daily-card">
          <div className="section-card-heading">
            <div><span className="eyebrow">YOUR DAILY RHYTHM</span><h3>Small steps add up.</h3></div>
            <span className="daily-icon"><Target size={20} /></span>
          </div>
          <div className="daily-progress-row">
            <div className="daily-ring" style={{ ["--progress" as string]: `${goalPercent}%` }}>
              <div><strong>{dailyCount}</strong><span>of {progress.dailyGoal}</span></div>
            </div>
            <div className="daily-copy"><strong>{goalPercent >= 100 ? "Goal reached — lovely work!" : "Today's word goal"}</strong><p>{goalPercent >= 100 ? "You showed up for your Korean today." : "Learn a few new words and give them time to settle."}</p><div className="goal-adjust"><span>Daily goal</span><button type="button" onClick={() => progress.setDailyGoal(progress.dailyGoal - 5)} aria-label="Decrease daily goal" disabled={progress.dailyGoal <= 5}>−</button><b>{progress.dailyGoal}</b><button type="button" onClick={() => progress.setDailyGoal(progress.dailyGoal + 5)} aria-label="Increase daily goal" disabled={progress.dailyGoal >= 30}>+</button><span>words</span></div></div>
          </div>
          <div className="daily-track"><span style={{ width: `${goalPercent}%` }} /></div>
          <p className="daily-footnote"><span className="footnote-spark">✦</span> Gentle consistency beats a perfect study day.</p>
        </ClayCard>

        <ClayCard className="chapter-snapshot">
          <div className="chapter-snapshot-top"><div><span className="eyebrow">{learnedCount === 0 ? "START YOUR JOURNEY" : "PICK UP WHERE YOU LEFT OFF"}</span><h3>Chapter {formatChapter(continueChapter.chapter)}</h3><p>{continueChapter.englishTitle ?? `Chapter ${formatChapter(continueChapter.chapter)}`}{continueChapter.title && <> · <span lang="ko">{continueChapter.title}</span> <KoreanAudioButton text={continueChapter.title} label={`Listen to the Chapter ${continueChapter.chapter} Korean title`} size="small" /></>}</p></div><div className="chapter-number-bubble">{formatChapter(continueChapter.chapter)}</div></div>
          <div className="chapter-snapshot-content">
            <div className="snapshot-image"><VocabularyImage src={continueItems[0]?.image ?? "/images/chapter-01/countries/nepal-nepal.webp"} alt={continueItems[0] ? `${continueItems[0].englishMeaning} illustration` : "Chapter illustration"} /></div>
            <div className="snapshot-text"><ClayBadge tone="blue">{continueItems.length} vocabulary cards</ClayBadge><p>{continueCategories.join(" · ")}</p><div className="snapshot-meter-label"><span>Chapter {formatChapter(continueChapter.chapter)} mastery</span><b>{continuePercent}%</b></div><div className="snapshot-meter"><span style={{ width: `${continuePercent}%` }} /></div></div>
          </div>
          <Link href={`/chapters/${continueChapter.chapter}`} className="text-link">{continueLabel} <ChevronRight size={16} /></Link>
        </ClayCard>
      </section>

      <section className="path-section">
        <div className="section-heading-row"><div><span className="eyebrow">YOUR {chapters.length}-CHAPTER PATH</span><h2>Learn at your own pace.</h2><p>All {chapters.length} chapters are ready — move at your own pace.</p></div><Link href="/chapters" className="text-link">See all chapters <ArrowRight size={16} /></Link></div>
        <div className="chapter-preview-grid">
          {pathChapters.map((chapter) => {
            const s = chapterStats(chapter.chapter);
            const pct = s.total ? Math.round((s.learned / s.total) * 100) : 0;
            const isCurrent = chapter.chapter === continueChapter.chapter;
            return <Link key={chapter.chapter} href={chapter.available ? `/chapters/${chapter.chapter}` : "/chapters"} className={`chapter-preview-card ${chapter.available ? "is-ready" : "is-pending"}`}>
              <span className={`chapter-preview-number ${isCurrent ? "number-current" : ""}`}>{formatChapter(chapter.chapter)}</span>
              <span className="chapter-preview-copy"><strong>{chapter.englishTitle ?? `Chapter ${formatChapter(chapter.chapter)}`}</strong><small>{s.learned > 0 ? `${s.learned} of ${s.total} words · ${pct}% learned` : `${chapter.vocabularyCount} words · Ready to study`}</small>{s.learned > 0 && <span className="chapter-preview-progress"><i style={{ width: `${pct}%` }} /></span>}</span>
              <ChevronRight size={17} />
            </Link>;
          })}
        </div>
      </section>
      <div className="source-note"><Sparkles size={14} /><span>All {chapters.length} chapters are built from the supplied textbook — English glosses use textbook wording, and Tamil meanings are learner-support translations. No guessed textbook words.</span></div>
    </div>
  );
}
