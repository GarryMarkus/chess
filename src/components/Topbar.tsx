"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { Search } from "lucide-react";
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
  brandHref?: string;
  navAriaLabel?: string;
  navItems: TopbarNavItem[];
  searchLabel?: string;
  searchAriaLabel?: string;
  cmdPlaceholder?: string;
  cmdItems: CommandItem[];
}

function isNavItemActive(pathname: string, href: string): boolean {
  if (href === "/#tracks" || href === "#tracks") {
    return pathname === "/tracks" || pathname.startsWith("/tracks/");
  }
  if (href.startsWith("/tracks/")) {
    return pathname === href;
  }
  if (href.startsWith("#")) return false;
  return pathname === href;
}

export function Topbar({
  brandHref = "/",
  navAriaLabel = "Main navigation",
  navItems,
  searchLabel = "Search",
  searchAriaLabel = "Open command palette",
  cmdPlaceholder = "Jump to any track, course, or chapter...",
  cmdItems,
}: TopbarProps) {
  const pathname = usePathname();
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
          <Link className="brand shrink-0" href={brandHref}>
            <img
              className="brand-logo"
              src={assetUrl("/images/logo-mark.svg")}
              alt=""
              aria-hidden="true"
            />
            <span>chess.courses</span>
          </Link>

          <div className="flex min-w-0 items-center gap-2 sm:gap-3">
            {navItems.length > 0 && (
              <nav className="topbar-nav" aria-label={navAriaLabel}>
                {navItems.map((item) => {
                  const active = isNavItemActive(pathname, item.href);
                  const cls = `topbar-link${active ? " active" : ""}`;
                  return item.external ? (
                    <a
                      key={item.label}
                      href={item.href}
                      target="_blank"
                      rel="noopener noreferrer"
                      className={cls}
                    >
                      {item.label}
                    </a>
                  ) : (
                    <Link key={item.label} href={item.href} className={cls}>
                      {item.label}
                    </Link>
                  );
                })}
              </nav>
            )}

            {navItems.length > 0 && (
              <span
                aria-hidden="true"
                className="hidden h-4 w-px bg-[var(--border)] sm:block"
              />
            )}

            <button
              id="cmd-open"
              className="btn-icon shrink-0"
              type="button"
              aria-label={searchAriaLabel}
              onClick={openPalette}
            >
              <Search className="h-3.5 w-3.5" />
              <span className="hidden sm:inline">{searchLabel}</span>
              <span className="kbd hidden sm:inline-flex">Ctrl+K</span>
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
