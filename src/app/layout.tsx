import type { Metadata } from "next";
import { IBM_Plex_Mono, Inter, Silkscreen } from "next/font/google";
import "./globals.css";
import { ThemeProvider } from "@/components/ThemeProvider";
import { PixelBackground } from "@/components/PixelBackground";
import { TopNav } from "@/components/TopNav";

const inter = Inter({
  subsets: ["latin"],
  variable: "--font-sans",
  display: "swap",
});

const ibmPlexMono = IBM_Plex_Mono({
  subsets: ["latin"],
  weight: ["400", "500", "600"],
  variable: "--font-mono",
  display: "swap",
});

const silkscreen = Silkscreen({
  subsets: ["latin"],
  weight: ["400", "700"],
  variable: "--font-pixel",
  display: "swap",
});

export const metadata: Metadata = {
  title: "chess.courses — Structured Chess Curriculum",
  description:
    "Interactive study modules, annotated master games, endgame guides, and tactical workbooks.",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${inter.variable} ${ibmPlexMono.variable} ${silkscreen.variable}`}
      suppressHydrationWarning
    >
      <body className="flex min-h-screen flex-col">
        <ThemeProvider>
          <PixelBackground />
          <TopNav />
          <main className="flex-1">{children}</main>
          <footer
            className="border-t py-6"
            style={{
              borderColor: "var(--ga-border)",
              backgroundColor: "var(--ga-topbar-glass)",
            }}
          >
            <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-2 px-4 text-xs text-[var(--ga-fg3)] sm:px-6 font-mono-tech">
              <span>chess.courses · Interactive PGN & Workbook Curriculum</span>
              <span>Printable XeLaTeX booklets preserved under latex/</span>
            </div>
          </footer>
        </ThemeProvider>
      </body>
    </html>
  );
}
