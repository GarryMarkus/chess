"use client";
import Link from "next/link";
import { useMemo, useState } from "react";
import { ArrowLeft, ArrowRight, Download, ExternalLink, Search, X } from "lucide-react";
import { assetUrl, getTopicImageUrl } from "@/lib/assets";
import { TRACK_LADDER_ORDER, TRACK_SPECS } from "@/lib/tracks";

function formatBytes(bytes) {
  if (!bytes || bytes <= 0) return null;
  if (bytes >= 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  return `${Math.round(bytes / 1024)} KB`;
}

function shortenCourseTitle(title) {
  return title
    .replace("Core Tactical Motifs & Checkmates", "Tactical Motifs")
    .replace("Essential Endgame Studies", "Endgames")
    .replace("Move-by-Move Instructive Games", "Master Games")
    .replace("Structured Chess Fundamentals I", "Fundamentals I")
    .replace("Calculation & Analytical Method", "Calculation");
}

function DifficultyBars({ level, active }) {
  const idx = TRACK_LADDER_ORDER.findIndex((slug) => {
    const spec = TRACK_SPECS.find((t) => t.slug === slug);
    return spec?.level === level;
  });
  return (
    <span className="inline-flex h-2.5 items-end gap-[2px]" aria-hidden="true">
      {TRACK_LADDER_ORDER.map((step, i) => (
        <i
          key={step}
          style={{
            width: 2.5,
            height: 4 + i * 2,
            background:
              i <= idx
                ? active
                  ? "var(--fg-inv)"
                  : "var(--gold)"
                : active
                  ? "rgba(0,0,0,0.22)"
                  : "rgba(255,255,255,0.18)",
          }}
        />
      ))}
    </span>
  );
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
  const isFiltered = selectedLevel !== "all" || Boolean(normalizedQuery);

  return (
    <main className="pb-16 pt-5 sm:pt-7">
      {/* Open Editorial Masthead */}
      <header className="booklets-hero">
        <Link href="/" className="booklets-crumb">
          <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
          <span>Home</span>
        </Link>

        <div className="booklets-hero-row">
          <div>
            <h1 className="booklets-title">
              Chapter <span>booklets</span>
            </h1>
            <p className="booklets-sub">
              Print-ready grayscale PDFs synced with every live study module.
            </p>
          </div>

          <div className="booklets-stats" aria-label="Library summary">
            <div className="booklets-stat">
              <strong>{totalCount}</strong>
              <span>PDFs</span>
            </div>
            <div className="booklets-stat">
              <strong>{groups.length}</strong>
              <span>Courses</span>
            </div>
            {totalBytes > 0 && (
              <div className="booklets-stat">
                <strong>{formatBytes(totalBytes)}</strong>
                <span>Total</span>
              </div>
            )}
          </div>
        </div>
      </header>

      {/* Filter & Search Toolbar */}
      <div className="booklets-toolbar">
        <div className="booklets-filters" role="group" aria-label="Filter by track">
          <button
            type="button"
            onClick={() => setSelectedLevel("all")}
            className={`booklets-pill${selectedLevel === "all" ? " is-active" : ""}`}
          >
            <span>All</span>
            <span className="booklets-pill-count">{totalCount}</span>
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
                className={`booklets-pill${active ? " is-active" : ""}`}
              >
                <DifficultyBars level={track.level} active={active} />
                <span>{track.shortTitle.replace("Upper Intermediate", "Upper Int.")}</span>
                <span className="booklets-pill-count">{count}</span>
              </button>
            );
          })}
        </div>

        <div className="booklets-search">
          <Search className="booklets-search-ico" aria-hidden="true" />
          <input
            type="search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search chapters..."
            aria-label="Filter chapter booklets"
          />
          {query && (
            <button
              type="button"
              onClick={() => setQuery("")}
              aria-label="Clear search"
              className="booklets-search-clear"
            >
              <X className="h-3.5 w-3.5" />
            </button>
          )}
        </div>
      </div>

      {/* Quick Course Jump Strip */}
      {!isFiltered && groups.length > 1 && (
        <nav className="booklets-jumps" aria-label="Jump to course">
          {groups.map((group) => (
            <a
              key={group.courseId}
              href={`#course-${group.courseId}`}
              className="booklets-jump"
            >
              <span>{shortenCourseTitle(group.courseTitle)}</span>
              <span className="booklets-jump-num">{group.booklets.length}</span>
            </a>
          ))}
        </nav>
      )}

      {isFiltered && (
        <div className="booklets-result-bar">
          <span>
            Showing <strong>{shownCount}</strong> of {totalCount} booklets
          </span>
          <button
            type="button"
            onClick={() => {
              setSelectedLevel("all");
              setQuery("");
            }}
          >
            Reset filters
          </button>
        </div>
      )}

      {visibleGroups.length === 0 ? (
        <div className="booklets-empty">
          <p>No booklets match your filter.</p>
          <button
            type="button"
            className="btn-secondary h-9 px-4 text-xs"
            onClick={() => {
              setSelectedLevel("all");
              setQuery("");
            }}
          >
            Show all {totalCount} booklets
          </button>
        </div>
      ) : (
        <div className="booklets-groups">
          {visibleGroups.map((group) => {
            const groupBytes = group.booklets.reduce(
              (sum, b) => sum + (b.sizeBytes || 0),
              0
            );
            const maxBytes = Math.max(
              1,
              ...group.booklets.map((b) => b.sizeBytes || 0)
            );
            const coverSrc = getTopicImageUrl(group.courseId);

            return (
              <section
                key={group.courseId}
                id={`course-${group.courseId}`}
                aria-labelledby={`booklet-group-${group.courseId}`}
                className="booklets-group"
              >
                {/* Editorial Faded Cover Header */}
                <div className="booklets-group-head">
                  <img
                    src={coverSrc}
                    alt=""
                    aria-hidden="true"
                    className="booklets-group-cover"
                  />
                  <div className="booklets-group-scrim" aria-hidden="true" />

                  <div className="booklets-group-meta">
                    <div className="booklets-group-badges">
                      <span className="meta-chip blue">{group.levelLabel}</span>
                      <span className="booklets-group-stat">
                        {group.booklets.length}{" "}
                        {group.booklets.length === 1 ? "PDF" : "PDFs"}
                      </span>
                      {groupBytes > 0 && (
                        <span className="booklets-group-stat">
                          {formatBytes(groupBytes)}
                        </span>
                      )}
                    </div>
                    <h2 id={`booklet-group-${group.courseId}`}>
                      {group.courseTitle}
                    </h2>
                    <Link
                      href={`/courses/${group.courseId}`}
                      className="booklets-group-link"
                    >
                      <span>Open course</span>
                      <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                    </Link>
                  </div>
                </div>

                {/* Booklet Card Grid */}
                <div className="booklets-grid">
                  {group.booklets.map((booklet) => {
                    const cleanTitle = booklet.title.replace(
                      /^Chapter\s+\d+:\s*/i,
                      ""
                    );
                    const sizeLabel = formatBytes(booklet.sizeBytes);
                    const sizePct = booklet.sizeBytes
                      ? Math.max(8, Math.round((booklet.sizeBytes / maxBytes) * 100))
                      : 0;
                    const num = String(booklet.order + 1).padStart(2, "0");

                    return (
                      <article key={booklet.moduleId} className="booklet-card">
                        <a
                          href={assetUrl(booklet.pdfHref)}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="booklet-card-main"
                          title={`Open PDF: ${booklet.title}`}
                        >
                          <span className="booklet-num">{num}</span>
                          <div className="booklet-body">
                            <h3>{cleanTitle}</h3>
                            <div className="booklet-size-row">
                              <span>{sizeLabel || "PDF"}</span>
                              {sizePct > 0 && (
                                <span
                                  className="booklet-size-bar"
                                  aria-hidden="true"
                                >
                                  <i style={{ width: `${sizePct}%` }} />
                                </span>
                              )}
                            </div>
                          </div>
                        </a>

                        <div className="booklet-actions">
                          <a
                            href={assetUrl(booklet.pdfHref)}
                            target="_blank"
                            rel="noopener noreferrer"
                            className="booklet-act is-open"
                            aria-label={`Open ${cleanTitle} PDF`}
                            title="Open PDF"
                          >
                            <ExternalLink className="h-3.5 w-3.5" />
                          </a>
                          <a
                            href={assetUrl(booklet.pdfHref)}
                            download
                            className="booklet-act is-dl"
                            aria-label={`Download ${cleanTitle} PDF`}
                            title="Download PDF"
                          >
                            <Download className="h-3.5 w-3.5" />
                          </a>
                          <Link
                            href={`/courses/${group.courseId}/${booklet.moduleId}`}
                            className="booklet-act is-lesson"
                            aria-label={`Study ${cleanTitle}`}
                            title="Open interactive lesson"
                          >
                            <ArrowRight className="h-3.5 w-3.5" />
                          </Link>
                        </div>
                      </article>
                    );
                  })}
                </div>
              </section>
            );
          })}
        </div>
      )}
    </main>
  );
}
