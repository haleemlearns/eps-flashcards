import type { Metadata, Viewport } from "next";
import { AppShell } from "@/components/app-shell";
import { KoreanSpeechProvider } from "@/components/korean-speech-provider";
import { ProgressProvider } from "@/components/progress-provider";
import { getChapters } from "@/lib/content";
import "./globals.css";

export const metadata: Metadata = {
  title: {
    default: "Malar — EPS-TOPIK Korean",
    template: "%s · Malar",
  },
  description:
    "A calm, visual Korean vocabulary practice space for Tamil-speaking EPS-TOPIK learners.",
  applicationName: "Malar Korean",
  appleWebApp: { capable: true, title: "Malar Korean", statusBarStyle: "default" },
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
          <KoreanSpeechProvider>
            <AppShell primaryChapter={getChapters().find((chapter) => chapter.chapter === 1) ?? null}>{children}</AppShell>
          </KoreanSpeechProvider>
        </ProgressProvider>
      </body>
    </html>
  );
}
