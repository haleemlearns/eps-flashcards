import type { Metadata, Viewport } from "next";
import { AppShell } from "@/components/app-shell";
import { KoreanSpeechProvider } from "@/components/korean-speech-provider";
import { ProgressProvider } from "@/components/progress-provider";
import { StudyTimerProvider } from "@/components/study-timer-provider";
import { getChapters } from "@/lib/content";
import "./globals.css";

export const metadata: Metadata = {
  title: {
    default: "EPS TOPIK in Tamil",
    template: "%s · EPS TOPIK in Tamil",
  },
  description:
    "A calm, visual Korean vocabulary practice space from EPS TOPIK in Tamil, made for Tamil-speaking EPS-TOPIK learners.",
  applicationName: "EPS TOPIK in Tamil",
  appleWebApp: { capable: true, title: "EPS TOPIK in Tamil", statusBarStyle: "default" },
};

export const viewport: Viewport = {
  width: "device-width",
  initialScale: 1,
  themeColor: "#f4f0ff",
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <ProgressProvider>
          <StudyTimerProvider>
            <KoreanSpeechProvider>
              <AppShell primaryChapter={getChapters().find((chapter) => chapter.chapter === 1) ?? null}>{children}</AppShell>
            </KoreanSpeechProvider>
          </StudyTimerProvider>
        </ProgressProvider>
      </body>
    </html>
  );
}
