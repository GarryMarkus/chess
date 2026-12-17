"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { Moon, Sun } from "lucide-react";
import { useTheme } from "./ThemeProvider";

export function TopNav() {
  const pathname = usePathname();
  const { theme, toggleTheme } = useTheme();

  return (
    <header
      className="sticky top-0 z-40 border-b backdrop-blur-md"
      style={{
        backgroundColor: "var(--ga-topbar-glass)",
        borderColor: "var(--ga-border)",
      }}
    >
      <div className="mx-auto flex h-14 max-w-6xl items-center justify-between px-4 sm:px-6">
        <div className="flex items-center gap-6">
          <Link href="/" className="flex items-center gap-2.5">
            <span
              className="grid h-7 w-7 grid-cols-2 grid-rows-2 overflow-hidden rounded border"
              style={{ borderColor: "var(--ga-border-strong)" }}
            >
              <span style={{ backgroundColor: "var(--ga-fg1)" }} />
              <span style={{ backgroundColor: "var(--ga-surface)" }} />
              <span style={{ backgroundColor: "var(--ga-surface)" }} />
              <span style={{ backgroundColor: "var(--ga-fg1)" }} />
            </span>
            <span className="font-pixel text-base tracking-tight text-[var(--ga-fg1)]">
              chess.courses
            </span>
            <span
              className="font-mono-tech rounded-full px-2 py-0.5 text-[10px] font-medium uppercase tracking-wider"
              style={{
                backgroundColor: "var(--ga-ink-strong)",
                color: "var(--ga-fg-inv)",
              }}
            >
              8-bit
            </span>
          </Link>

          <nav className="hidden items-center gap-1 sm:flex">
            <Link
              href="/"
              className={`font-mono-tech rounded-md px-2.5 py-1.5 text-xs transition-colors ${
                pathname === "/"
                  ? "bg-[var(--ga-chip)] font-medium text-[var(--ga-fg1)]"
                  : "text-[var(--ga-fg2)] hover:bg-[var(--ga-hover)] hover:text-[var(--ga-fg1)]"
              }`}
            >
              Catalog
            </Link>
            <Link
              href="/courses/yusupov_fundamentals_1"
              className={`font-mono-tech rounded-md px-2.5 py-1.5 text-xs transition-colors ${
                pathname?.startsWith("/courses/yusupov")
                  ? "bg-[var(--ga-chip)] font-medium text-[var(--ga-fg1)]"
                  : "text-[var(--ga-fg2)] hover:bg-[var(--ga-hover)] hover:text-[var(--ga-fg1)]"
              }`}
            >
              Fundamentals
            </Link>
            <Link
              href="/courses/giannatos_workbook"
              className={`font-mono-tech rounded-md px-2.5 py-1.5 text-xs transition-colors ${
                pathname?.startsWith("/courses/giannatos")
                  ? "bg-[var(--ga-chip)] font-medium text-[var(--ga-fg1)]"
                  : "text-[var(--ga-fg2)] hover:bg-[var(--ga-hover)] hover:text-[var(--ga-fg1)]"
              }`}
            >
              Workbook
            </Link>
            <Link
              href="/courses/chernev_logical_chess"
              className={`font-mono-tech rounded-md px-2.5 py-1.5 text-xs transition-colors ${
                pathname?.startsWith("/courses/chernev")
                  ? "bg-[var(--ga-chip)] font-medium text-[var(--ga-fg1)]"
                  : "text-[var(--ga-fg2)] hover:bg-[var(--ga-hover)] hover:text-[var(--ga-fg1)]"
              }`}
            >
              Master Games
            </Link>
          </nav>
        </div>

        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={toggleTheme}
            aria-label="Toggle light or dark mode"
            className="fanout-btn-secondary font-mono-tech inline-flex h-8 items-center gap-1.5 rounded-md px-2.5 text-xs"
          >
            {theme === "dark" ? (
              <>
                <Sun className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">Light</span>
              </>
            ) : (
              <>
                <Moon className="h-3.5 w-3.5" />
                <span className="hidden sm:inline">Dark</span>
              </>
            )}
          </button>
        </div>
      </div>
    </header>
  );
}
