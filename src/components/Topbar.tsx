"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { assetUrl } from "@/lib/assets";

export interface TopbarNavItem {
  label: string;
  href: string;
  external?: boolean;
}

export interface CommandItem {
  href: string;
  tag: string;
  title: string;
}

interface TopbarProps {
  pillText: string;
  brandHref?: string;
  navAriaLabel?: string;
  navItems: TopbarNavItem[];
  searchLabel?: string;
  searchAriaLabel?: string;
  cmdPlaceholder?: string;
  cmdItems: CommandItem[];
}

export function Topbar({
  pillText,
  brandHref = "/",
  navAriaLabel = "Main navigation",
  navItems,
  searchLabel = "Search",
  searchAriaLabel = "Open command palette",
  cmdPlaceholder = "Jump to any course, chapter, or master game...",
  cmdItems,
}: TopbarProps) {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const [isDark, setIsDark] = useState(false);
  const inputRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    try {
      const saved = localStorage.getItem("chess-courses:theme");
      const dark = saved === "dark";
      document.documentElement.classList.toggle("dark", dark);
      setIsDark(dark);
    } catch {
      // ignore storage failure
    }
  }, []);

  function toggleTheme() {
    setIsDark((prev) => {
      const next = !prev;
      document.documentElement.classList.toggle("dark", next);
      try {
        localStorage.setItem("chess-courses:theme", next ? "dark" : "light");
      } catch {
        // ignore storage failure
      }
      return next;
    });
  }

  useEffect(() => {
    function onKeyDown(e: KeyboardEvent) {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
        e.preventDefault();
        setOpen((prev) => {
          const next = !prev;
          if (next) setQuery("");
          return next;
        });
      } else if (e.key === "Escape") {
        setOpen(false);
      }
    }
    document.addEventListener("keydown", onKeyDown);
    return () => document.removeEventListener("keydown", onKeyDown);
  }, []);

  useEffect(() => {
    if (!open) return;
    const timer = setTimeout(() => {
      inputRef.current?.focus();
    }, 20);
    return () => clearTimeout(timer);
  }, [open]);

  const normalizedQuery = query.trim().toLowerCase();
  const visibleItems = cmdItems
    .filter((item) => {
      if (!normalizedQuery) return true;
      return `${item.tag} ${item.title}`.toLowerCase().includes(normalizedQuery);
    })
    .slice(0, 40);

  function openPalette() {
    setQuery("");
    setOpen(true);
  }

  return (
    <>
      <header className="topbar">
        <div className="topbar-inner">
          <Link className="brand" href={brandHref}>
            <img
              className="brand-logo"
              src={assetUrl("/images/logo-mark.svg")}
              alt=""
              aria-hidden="true"
            />
            <span>chess.courses</span>
            <span className="beta-pill">{pillText}</span>
          </Link>

          <nav className="topbar-nav" aria-label={navAriaLabel}>
            {navItems.map((item) =>
              item.external ? (
                <a
                  key={item.label}
                  href={item.href}
                  target="_blank"
                  rel="noopener noreferrer"
                >
                  {item.label}
                </a>
              ) : (
                <Link key={item.label} href={item.href}>
                  {item.label}
                </Link>
              )
            )}
          </nav>

          <div className="topbar-actions">
            <button
              className="btn-icon"
              type="button"
              aria-label={isDark ? "Switch to sunlit study palette" : "Switch to twilight walnut palette"}
              onClick={toggleTheme}
              title={isDark ? "Sunlit Birch Theme" : "Twilight Walnut Theme"}
            >
              {isDark ? (
                <svg className="ico" viewBox="0 0 24 24">
                  <circle cx="12" cy="12" r="4" />
                  <path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M6.34 17.66l-1.41 1.41M19.07 4.93l-1.41 1.41" />
                </svg>
              ) : (
                <svg className="ico" viewBox="0 0 24 24">
                  <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" />
                </svg>
              )}
              <span className="hidden sm:inline">{isDark ? "Sunlit" : "Walnut"}</span>
            </button>
            <button
              id="cmd-open"
              className="btn-icon"
              type="button"
              aria-label={searchAriaLabel}
              onClick={openPalette}
            >
              <svg className="ico" viewBox="0 0 24 24">
                <circle cx="11" cy="11" r="7" />
                <path d="m20 20-3.5-3.5" />
              </svg>
              <span>{searchLabel}</span>
              <span className="kbd">Ctrl+K</span>
            </button>
          </div>
        </div>
      </header>

      <div
        id="cmd-backdrop"
        className={`cmd-backdrop${open ? " open" : ""}`}
        role="dialog"
        aria-modal="true"
        aria-label="Quick navigation"
        onClick={(e) => {
          if (e.target === e.currentTarget) setOpen(false);
        }}
      >
        <div className="cmd-modal">
          <div className="cmd-input-row">
            <svg className="ico" viewBox="0 0 24 24">
              <circle cx="11" cy="11" r="7" />
              <path d="m20 20-3.5-3.5" />
            </svg>
            <input
              ref={inputRef}
              id="cmd-input"
              className="cmd-input"
              type="text"
              placeholder={cmdPlaceholder}
              value={query}
              onChange={(e) => setQuery(e.target.value)}
            />
            <span className="kbd">ESC</span>
          </div>
          <div className="cmd-results">
            {visibleItems.length > 0 ? (
              visibleItems.map((item) =>
                item.href.startsWith("#") ? (
                  <a
                    key={`${item.tag}-${item.href}`}
                    className="cmd-item"
                    href={item.href}
                    onClick={() => setOpen(false)}
                  >
                    <span className="cmd-item-tag">{item.tag}</span>
                    <span className="cmd-item-title">{item.title}</span>
                  </a>
                ) : (
                  <Link
                    key={`${item.tag}-${item.href}`}
                    className="cmd-item"
                    href={item.href}
                    onClick={() => setOpen(false)}
                  >
                    <span className="cmd-item-tag">{item.tag}</span>
                    <span className="cmd-item-title">{item.title}</span>
                  </Link>
                )
              )
            ) : (
              <div className="col-span-full px-2 py-4 text-center font-mono-tech text-xs text-[var(--fg3)]">
                No matching courses or modules.
              </div>
            )}
          </div>
        </div>
      </div>
    </>
  );
}
