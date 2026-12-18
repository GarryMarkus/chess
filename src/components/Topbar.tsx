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
            <span className="beta-pill hidden whitespace-nowrap sm:inline-flex">
              {pillText}
            </span>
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
