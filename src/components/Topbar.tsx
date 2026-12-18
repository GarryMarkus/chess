"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { Search } from "lucide-react";

export interface CommandItem {
  href: string;
  tag: string;
  title: string;
}

interface CommandPaletteButtonProps {
  cmdItems: CommandItem[];
  cmdPlaceholder?: string;
  label?: string;
  ariaLabel?: string;
  showKbd?: boolean;
  iconOnly?: boolean;
  alwaysShowLabel?: boolean;
  className?: string;
}

/**
 * Lightweight quick-jump button + modal palette triggered by click or Ctrl+K / Cmd+K,
 * allowing pages to remain navbar-free while preserving instant search.
 */
export function CommandPaletteButton({
  cmdItems,
  cmdPlaceholder = "Jump to any track, course, or chapter...",
  label = "Search",
  ariaLabel = "Open quick search palette",
  showKbd = true,
  iconOnly = false,
  alwaysShowLabel = false,
  className = "btn-icon shrink-0",
}: CommandPaletteButtonProps) {
  const [open, setOpen] = useState(false);
  const [query, setQuery] = useState("");
  const inputRef = useRef<HTMLInputElement>(null);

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

  return (
    <>
      <button
        id="cmd-open"
        className={className}
        type="button"
        aria-label={ariaLabel}
        title={`${label} (Ctrl+K)`}
        onClick={() => {
          setQuery("");
          setOpen(true);
        }}
      >
        <Search className="h-3.5 w-3.5" />
        {!iconOnly && (
          <span className={alwaysShowLabel ? "inline" : "hidden sm:inline"}>
            {label}
          </span>
        )}
        {!iconOnly && showKbd && (
          <span className="kbd hidden sm:inline-flex">Ctrl+K</span>
        )}
      </button>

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
            <Search className="h-4 w-4 shrink-0 text-[var(--fg3)]" />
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
                No matching tracks, courses, or modules.
              </div>
            )}
          </div>
        </div>
      </div>
    </>
  );
}
