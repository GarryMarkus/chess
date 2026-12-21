"use client";
import Link from "next/link";
import { useMemo, useState } from "react";
import { ArrowRight, BookOpen, Download, FileText, Search } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { TRACK_LADDER_ORDER, TRACK_SPECS } from "@/lib/tracks";

function formatBytes(bytes) {
  if (!bytes || bytes <= 0) return null;
  if (bytes >= 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  return `${Math.round(bytes / 1024)} KB`;
}

export function BookletsIndex({ groups }) {
  const [selectedLevel, setSelectedLevel] = useState("all");
  const [query, setQuery] = useState("");

  const totalCount = useMemo(
    () => groups.reduce((sum, g) => sum + g.booklets.length, 0),
    [groups]
  );
  const totalBytes = useMemo(
    () =>
      groups.reduce(
        (sum, g) => sum + g.booklets.reduce((s, b) => s + (b.sizeBytes || 0), 0),
        0
      ),
    [groups]
  );

  const availableTracks = useMemo(() => {
    const levelSet = new Set(groups.map((g) => g.level));
    return TRACK_LADDER_ORDER.map((slug) =>
      TRACK_SPECS.find((t) => t.slug === slug)
    ).filter((t) => t && levelSet.has(t.level));
  }, [groups]);

  const normalizedQuery = query.trim().toLowerCase();

  const visibleGroups = useMemo(() => {
    return groups
      .filter((g) => selectedLevel === "all" || g.level === selectedLevel)
      .map((g) => ({
        ...g,
        booklets: normalizedQuery
          ? g.booklets.filter((b) =>
              `${b.title} ${g.courseTitle} ${g.levelLabel}`
                .toLowerCase()
                .includes(normalizedQuery)
            )
          : g.booklets,
      }))
      .filter((g) => g.booklets.length > 0);
  }, [groups, selectedLevel, normalizedQuery]);

  const shownCount = visibleGroups.reduce((sum, g) => sum + g.booklets.length, 0);

  return (
    <main className="pb-16 pt-4 sm:pt-5">
      <header
        className="glass-panel rounded-xl border p-4 sm:p-5"
        style={{ borderColor: "var(--border)" }}
      >
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="space-y-1.5">
            <div className="flex flex-wrap items-center gap-2">
              <span className="meta-chip blue">
                <BookOpen className="h-3 w-3" aria-hidden="true" />
                {totalCount} PDFs
              </span>
              {totalBytes > 0 && (
                <span className="font-mono-tech text-xs text-[var(--fg3)]">
                  {formatBytes(totalBytes)}
                </span>
              )}
            </div>
            <h1 className="text-3xl font-bold tracking-tight text-[var(--ink-900)] sm:text-[2.15rem]">
              Chapter booklets
            </h1>
          </div>

          <div className="relative w-full sm:w-64">
            <Search
              aria-hidden="true"
              className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-[var(--fg3)]"
            />
            <input
              type="search"
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Filter booklets..."
              aria-label="Filter chapter booklets"
              className="search-input h-9 text-xs"
              style={{ paddingLeft: "2.1rem" }}
            />
          </div>
        </div>

        <div className="mt-4 flex flex-wrap items-center gap-1.5 border-t pt-3.5" style={{ borderColor: "var(--divider)" }}>
          <button
            type="button"
            onClick={() => setSelectedLevel("all")}
            className={
              selectedLevel === "all"
                ? "btn-primary-dark h-8 px-3 text-xs"
                : "btn-secondary h-8 px-3 text-xs"
            }
          >
            All ({totalCount})
          </button>
          {availableTracks.map((track) => {
            const count = groups
              .filter((g) => g.level === track.level)
              .reduce((sum, g) => sum + g.booklets.length, 0);
            const active = selectedLevel === track.level;
            return (
              <button
                key={track.slug}
                type="button"
                onClick={() => setSelectedLevel(track.level)}
                className={
                  active
                    ? "btn-primary-dark h-8 px-3 text-xs"
                    : "btn-secondary h-8 px-3 text-xs"
                }
              >
                {track.shortTitle.replace("Upper Intermediate", "Upper Int.")} ({count})
              </button>
            );
          })}
          {(selectedLevel !== "all" || normalizedQuery) && (
            <span className="ml-auto font-mono-tech text-xs text-[var(--fg3)]">
              {shownCount} shown
            </span>
          )}
        </div>
      </header>

      {visibleGroups.length === 0 ? (
        <div
          className="glass-panel mt-6 rounded-xl border p-8 text-center font-mono-tech text-sm text-[var(--fg3)]"
          style={{ borderColor: "var(--border)" }}
        >
          No matching booklets.
        </div>
      ) : (
        <div className="mt-6 space-y-6">
          {visibleGroups.map((group) => (
            <section
              key={group.courseId}
              aria-labelledby={`booklet-group-${group.courseId}`}
              className="glass-panel overflow-hidden rounded-xl border"
              style={{ borderColor: "var(--border)" }}
            >
              <div
                className="flex flex-wrap items-center justify-between gap-2 border-b px-4 py-3.5 sm:px-5"
                style={{ borderColor: "var(--divider)" }}
              >
                <div className="flex min-w-0 flex-wrap items-center gap-2">
                  <span className="meta-chip blue shrink-0">{group.levelLabel}</span>
                  <h2
                    id={`booklet-group-${group.courseId}`}
                    className="truncate text-[16px] font-bold text-[var(--ink-900)]"
                    style={{ fontFamily: "var(--font-display)" }}
                  >
                    {group.courseTitle}
                  </h2>
                </div>
                <div className="flex items-center gap-2">
                  <span className="font-mono-tech text-xs text-[var(--fg3)]">
                    {group.booklets.length}{" "}
                    {group.booklets.length === 1 ? "PDF" : "PDFs"}
                  </span>
                  <Link
                    href={`/courses/${group.courseId}`}
                    className="btn-secondary h-7 px-2.5 text-[11px]"
                  >
                    Course
                    <ArrowRight className="h-3 w-3" aria-hidden="true" />
                  </Link>
                </div>
              </div>

              <div
                className="grid grid-cols-1 gap-1.5 p-3 sm:grid-cols-2 sm:p-4"
                style={{ backgroundColor: "rgba(8, 10, 18, 0.36)" }}
              >
                {group.booklets.map((booklet) => {
                  const cleanTitle = booklet.title.replace(/^Chapter\s+\d+:\s*/i, "");
                  const sizeLabel = formatBytes(booklet.sizeBytes);
                  const num = String(booklet.order + 1).padStart(2, "0");

                  return (
                    <div
                      key={booklet.moduleId}
                      className="flex items-center justify-between gap-2 rounded-lg border px-3 py-2.5 transition-colors hover:border-[var(--border-strong)]"
                      style={{
                        borderColor: "var(--divider)",
                        backgroundColor: "var(--elevated)",
                      }}
                    >
                      <a
                        href={assetUrl(booklet.pdfHref)}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="group flex min-w-0 flex-1 items-center gap-2.5 hover:no-underline"
                        title={`Open PDF: ${booklet.title}`}
                      >
                        <span
                          className="inline-flex h-7 w-7 shrink-0 items-center justify-center rounded-md"
                          style={{
                            backgroundColor: "var(--blue-soft)",
                            color: "var(--blue)",
                          }}
                          aria-hidden="true"
                        >
                          <FileText className="h-3.5 w-3.5" />
                        </span>
                        <span className="min-w-0 flex-1">
                          <span className="block truncate text-[13px] font-bold text-[var(--fg1)] group-hover:text-[var(--blue)]">
                            {cleanTitle}
                          </span>
                          <span className="font-mono-tech flex items-center gap-2 text-[11px] text-[var(--fg3)]">
                            <span>#{num}</span>
                            {sizeLabel && <span>{sizeLabel}</span>}
                          </span>
                        </span>
                      </a>

                      <div className="flex shrink-0 items-center gap-1">
                        <a
                          href={assetUrl(booklet.pdfHref)}
                          download
                          className="btn-secondary cb-icon-btn h-7 w-7"
                          aria-label={`Download ${cleanTitle} PDF`}
                          title="Download PDF"
                        >
                          <Download className="h-3.5 w-3.5" />
                        </a>
                        <Link
                          href={`/courses/${group.courseId}/${booklet.moduleId}`}
                          className="btn-secondary cb-icon-btn h-7 w-7"
                          aria-label={`Open interactive lesson: ${cleanTitle}`}
                          title="Open lesson"
                        >
                          <ArrowRight className="h-3.5 w-3.5" />
                        </Link>
                      </div>
                    </div>
                  );
                })}
              </div>
            </section>
          ))}
        </div>
      )}
    </main>
  );
}
