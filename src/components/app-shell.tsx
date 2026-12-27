"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";
import {
  ALargeSmall,
  ArrowUpRight,
  BarChart3,
  BookOpen,
  ChevronRight,
  ClipboardList,
  Home,
  LibraryBig,
  Moon,
  RotateCcw,
  Search,
  Sparkles,
  Sun,
} from "lucide-react";
import { MotionConfig } from "framer-motion";
import { useEffect, useState } from "react";
import { KoreanAudioToolbar } from "@/components/korean-audio-toolbar";
import { StudyTimerWidget } from "@/components/study-timer-widget";
import { useLearningProgress } from "@/components/progress-provider";
import { LEGACY_STORAGE_KEYS, STORAGE_KEYS } from "@/lib/storage-keys";
import { cn, formatChapter } from "@/lib/utils";
import type { ChapterSummary } from "@/types/vocabulary";

const navigation = [
  { href: "/", label: "Home", icon: Home },
  { href: "/vocabulary", label: "Vocabulary library", icon: Search },
  { href: "/grammar", label: "Grammar library", icon: ALargeSmall },
  { href: "/chapters", label: "Chapters", icon: LibraryBig },
  { href: "/practice", label: "Practice", icon: Sparkles },
  { href: "/exam", label: "Exam", icon: ClipboardList },
  { href: "/revision", label: "Revision", icon: RotateCcw },
];

const mobileNavigation = [
  { href: "/", label: "Home", icon: Home },
  { href: "/vocabulary", label: "Vocab", icon: Search },
  { href: "/grammar", label: "Grammar", icon: ALargeSmall },
  { href: "/chapters", label: "Chapters", icon: LibraryBig },
  { href: "/practice", label: "Practice", icon: Sparkles },
  { href: "/exam", label: "Exam", icon: ClipboardList },
  { href: "/revision", label: "Review", icon: RotateCcw },
];

const routeLabels: Record<string, string> = {
  "/": "Your learning space",
  "/chapters": "Chapters",
  "/practice": "Practice",
  "/exam": "Exam mode",
  "/vocabulary": "Vocabulary library",
  "/grammar": "Grammar library",
  "/revision": "Revision room",
  "/progress": "Progress & backup",
};

function isActiveRoute(pathname: string, href: string) {
  return href === "/" ? pathname === "/" : pathname === href || pathname.startsWith(`${href}/`);
}

export function AppShell({ children, primaryChapter }: { children: React.ReactNode; primaryChapter: ChapterSummary | null }) {
  const pathname = usePathname();
  const router = useRouter();
  const progress = useLearningProgress();
  const [dark, setDark] = useState(false);
  const [themeHydrated, setThemeHydrated] = useState(false);

  useEffect(() => {
    try {
      const current = window.localStorage.getItem(STORAGE_KEYS.theme);
      const legacy = window.localStorage.getItem(LEGACY_STORAGE_KEYS.theme);
      const stored = current === "dark" || current === "light" ? current : legacy;
      const prefersDark = window.matchMedia?.("(prefers-color-scheme: dark)").matches;
      // eslint-disable-next-line react-hooks/set-state-in-effect -- hydrate the theme preference from browser storage after SSR.
      setDark(stored === "dark" || (stored !== "light" && Boolean(prefersDark)));
    } catch {
      setDark(false);
    }
    setThemeHydrated(true);
  }, []);

  useEffect(() => {
    if (!themeHydrated) return;
    document.documentElement.classList.toggle("dark", dark);
    try {
      window.localStorage.setItem(STORAGE_KEYS.theme, dark ? "dark" : "light");
    } catch {
      // The current session theme still works when browser storage is unavailable.
    }
  }, [dark, themeHydrated]);

  useEffect(() => {
    const handleSearchShortcut = (event: KeyboardEvent) => {
      if (!(event.metaKey || event.ctrlKey) || event.key.toLowerCase() !== "k") return;
      event.preventDefault();
      const search = document.querySelector<HTMLInputElement>(".explorer-search-panel input");
      if (pathname.startsWith("/vocabulary") && search) search.focus();
      else router.push("/vocabulary?focus=search");
    };
    window.addEventListener("keydown", handleSearchShortcut);
    return () => window.removeEventListener("keydown", handleSearchShortcut);
  }, [pathname, router]);

  const routeLabel = pathname.startsWith("/chapters/") ? "Chapter study" : routeLabels[pathname] ?? "EPS TOPIK in Tamil";
  const chapterPrefix = primaryChapter ? `ch${formatChapter(primaryChapter.chapter)}-` : "";
  const chapterLearned = primaryChapter ? progress.learnedIds.filter((id) => id.startsWith(chapterPrefix)).length : 0;
  const chapterPercent = primaryChapter?.vocabularyCount ? Math.round(chapterLearned / primaryChapter.vocabularyCount * 100) : 0;
  const primaryChapterHref = primaryChapter ? `/chapters/${primaryChapter.chapter}` : "/chapters";

  return (
    <MotionConfig reducedMotion="user">
      <div className="app-frame">
        <aside className="desktop-sidebar" aria-label="Main navigation">
          <Link href="/" className="brand-lockup" aria-label="EPS TOPIK in Tamil home">
            <span className="brand-mark"><BookOpen size={25} strokeWidth={2.2} /></span>
            <span className="brand-name-wrap"><strong className="brand-name">EPS TOPIK</strong><span className="brand-caption">in Tamil</span></span>
          </Link>

          <div className="sidebar-section-label">LEARN</div>
          <nav className="side-nav">
            {navigation.map(({ href, label, icon: Icon }) => {
              const active = isActiveRoute(pathname, href);
              return <Link key={href} href={href} className={cn("side-nav-link", active && "is-active")} aria-current={active ? "page" : undefined}>
                <span className="nav-icon"><Icon size={19} strokeWidth={2} /></span><span>{label}</span>{active && <span className="nav-active-dot" aria-hidden="true" />}
              </Link>;
            })}
          </nav>

          {primaryChapter && <div className="sidebar-chapter-card clay-inset">
            <div className="sidebar-chapter-kicker"><span className="tiny-live-dot" /> VOCABULARY READY</div>
            <div className="sidebar-chapter-title">Chapter {formatChapter(primaryChapter.chapter)}</div>
            <div className="sidebar-chapter-subtitle">{primaryChapter.englishTitle ?? "Chapter study"}</div>
            <div className="sidebar-mini-progress"><span style={{ width: `${chapterPercent}%` }} /></div>
            <Link href={primaryChapterHref} className="sidebar-continue">Open chapter<ArrowUpRight size={15} /></Link>
          </div>}

          <div className="sidebar-spacer" />
          <div className="sidebar-footnote"><span className="sidebar-foot-icon"><Sparkles size={15} /></span><span><strong>One word at a time.</strong><small>Made for Tamil learners</small></span></div>
        </aside>

        <div className="main-column">
          <header className="topbar">
            <div className="topbar-heading">
              <Link href="/" className="topbar-brand-mobile" aria-label="EPS TOPIK in Tamil home">
                <span className="brand-mark small"><BookOpen size={19} /></span>
                <span className="brand-name-wrap"><b className="brand-name">EPS TOPIK</b><span className="brand-caption">in Tamil</span></span>
              </Link>
              <div className="breadcrumb"><span>LEARNING SPACE</span><ChevronRight size={13} /><strong>{routeLabel}</strong></div>
            </div>
            <div className="topbar-actions">
              <Link className="topbar-search" href="/vocabulary" aria-label="Search vocabulary"><Search size={16} /><span>Search your words</span><kbd>⌘ K</kbd></Link>
              {pathname !== "/chapters" && <KoreanAudioToolbar />}
              <Link href="/progress" className={cn("topbar-progress-button", pathname.startsWith("/progress") && "is-active")} aria-label="Progress" aria-current={pathname.startsWith("/progress") ? "page" : undefined} title="Progress"><BarChart3 size={18} /><span>Progress</span></Link>
              <button className="theme-toggle clay-icon-button" onClick={() => setDark((value) => !value)} aria-label={dark ? "Switch to light mode" : "Switch to dark mode"} title={dark ? "Light mode" : "Dark mode"}>{dark ? <Sun size={18} /> : <Moon size={18} />}</button>
              <div className="profile-chip" aria-label="Learner profile"><span className="profile-avatar">E</span><span className="profile-name">My learning</span></div>
            </div>
          </header>
          <main className="page-content">{children}</main>
        </div>

        <nav className="mobile-bottom-nav" aria-label="Learning modes">
          {mobileNavigation.map(({ href, label, icon: Icon }) => {
            const active = isActiveRoute(pathname, href);
            return <Link key={href} href={href} className={cn("mobile-nav-link", active && "is-active")} aria-current={active ? "page" : undefined}>
              <Icon size={20} strokeWidth={active ? 2.5 : 2} /><span>{label}</span>
            </Link>;
          })}
        </nav>
        <StudyTimerWidget />
      </div>
    </MotionConfig>
  );
}
