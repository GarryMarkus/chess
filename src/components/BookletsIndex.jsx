"use client";
import Link from "next/link";
import { useMemo, useState } from "react";
import { ArrowRight, Download, ExternalLink, Search, X } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { TRACK_LADDER_ORDER } from "@/lib/tracks";

function formatBytes(bytes) {
  if (!bytes || bytes <= 0) return null;
  if (bytes >= 1024 * 1024) return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
  return `${Math.round(bytes / 1024)} KB`;
}

function DifficultyBars({ slug, active }) {
  const idx = TRACK_LADDER_ORDER.indexOf(slug);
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
  const [selectedTrack, setSelectedTrack] = useState("all");
  const [query, setQuery] = useState("");

  const totalCount = useMemo(
    () => groups.reduce((sum, g) => sum + g.totalBooklets, 0),
    [groups]
  );
  const totalBytes = useMemo(
    () =>
      groups.reduce(
        (sum, g) =>
          sum +
          g.sections.reduce(
            (ss, sec) =>
              ss + sec.booklets.reduce((s, b) => s + (b.sizeBytes || 0), 0),
            0
          ),
        0
      ),
    [groups]
  );

  const normalizedQuery = query.trim().toLowerCase();

  const visibleGroups = useMemo(() => {
    return groups
      .filter((g) => selectedTrack === "all" || g.trackSlug === selectedTrack)
      .map((g) => {
        const sections = g.sections
          .map((sec) => ({
            ...sec,
            booklets: normalizedQuery
              ? sec.booklets.filter((b) =>
                  `${b.title} ${sec.courseTitle} ${g.trackTitle}`
                    .toLowerCase()
                    .includes(normalizedQuery)
                )
              : sec.booklets,
          }))
          .filter((sec) => sec.booklets.length > 0);
        return { ...g, sections };
      })
      .filter((g) => g.sections.length > 0);
  }, [groups, selectedTrack, normalizedQuery]);

  const shownCount = visibleGroups.reduce(
    (sum, g) => sum + g.sections.reduce((ss, sec) => ss + sec.booklets.length, 0),
    0
  );
  const isFiltered = selectedTrack !== "all" || Boolean(normalizedQuery);

  return (
    <main className="booklets-main">
      {/* Open Editorial Masthead */}
      <header className="booklets-hero">
        <div className="booklets-hero-row">
          <div>
            <h1 className="booklets-title">
              Chapter <span>booklets</span>
            </h1>
            <p className="booklets-sub">
              Print-ready grayscale PDFs synced with every live curriculum track.
            </p>
          </div>

          <div className="booklets-stats" aria-label="Library summary">
            <div className="booklets-stat">
              <strong>{totalCount}</strong>
              <span>PDFs</span>
            </div>
            <div className="booklets-stat">
              <strong>{groups.length}</strong>
              <span>{groups.length === 1 ? "Track" : "Tracks"}</span>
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
            onClick={() => setSelectedTrack("all")}
            className={`booklets-pill${selectedTrack === "all" ? " is-active" : ""}`}
          >
            <span>All</span>
            <span className="booklets-pill-count">{totalCount}</span>
          </button>
          {groups.map((group) => {
            const active = selectedTrack === group.trackSlug;
            return (
              <button
                key={group.trackSlug}
                type="button"
                onClick={() => setSelectedTrack(group.trackSlug)}
                className={`booklets-pill${active ? " is-active" : ""}`}
              >
                <DifficultyBars slug={group.trackSlug} active={active} />
                <span>{group.shortTitle.replace("Upper Intermediate", "Upper Int.")}</span>
                <span className="booklets-pill-count">{group.totalBooklets}</span>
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

      {isFiltered && (
        <div className="booklets-result-bar">
          <span>
            Showing <strong>{shownCount}</strong> of {totalCount} booklets
          </span>
          <button
            type="button"
            onClick={() => {
              setSelectedTrack("all");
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
              setSelectedTrack("all");
              setQuery("");
            }}
          >
            Show all {totalCount} booklets
          </button>
        </div>
      ) : (
        <div className="booklets-groups">
          {visibleGroups.map((group) => {
            const groupCount = group.sections.reduce(
              (sum, sec) => sum + sec.booklets.length,
              0
            );
            const groupBytes = group.sections.reduce(
              (sum, sec) =>
                sum + sec.booklets.reduce((s, b) => s + (b.sizeBytes || 0), 0),
              0
            );

            return (
              <section
                key={group.trackSlug}
                id={`track-${group.trackSlug}`}
                aria-labelledby={`booklet-group-${group.trackSlug}`}
                className="booklets-group"
              >
                {/* Curriculum Cover Banner (shared with homepage) */}
                <div className="booklets-group-head">
                  <img
                    src={assetUrl(group.coverSrc)}
                    alt=""
                    aria-hidden="true"
                    className="booklets-group-cover"
                  />
                  <div className="booklets-group-scrim" aria-hidden="true" />

                  <div className="booklets-group-meta">
                    <div className="booklets-group-badges">
                      <span className="meta-chip blue">{group.step}</span>
                      <span className="booklets-group-stat">
                        {groupCount} {groupCount === 1 ? "PDF" : "PDFs"}
                      </span>
                      {groupBytes > 0 && (
                        <span className="booklets-group-stat">
                          {formatBytes(groupBytes)}
                        </span>
                      )}
                    </div>
                    <h2 id={`booklet-group-${group.trackSlug}`}>
                      {group.trackTitle}
                    </h2>
                    <Link
                      href={`/tracks/${group.trackSlug}`}
                      className="booklets-group-link"
                    >
                      <span>Open track</span>
                      <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                    </Link>
                  </div>
                </div>

                {/* Text-only Topic Sub-sections (no images) */}
                <div className="booklets-subsections">
                  {group.sections.map((section) => {
                    const secBytes = section.booklets.reduce(
                      (sum, b) => sum + (b.sizeBytes || 0),
                      0
                    );
                    return (
                      <div
                        key={section.courseId}
                        className="booklets-subsection"
                      >
                        <div className="booklets-subsection-head">
                          <div className="booklets-subsection-title">
                            <h3>{section.courseTitle}</h3>
                            <span className="booklets-subsection-meta">
                              {section.booklets.length}{" "}
                              {section.booklets.length === 1 ? "PDF" : "PDFs"}
                              {secBytes > 0 ? ` · ${formatBytes(secBytes)}` : ""}
                            </span>
                          </div>
                          <Link
                            href={`/courses/${section.courseId}`}
                            className="booklets-subsection-link"
                          >
                            <span>Open course</span>
                            <ArrowRight className="h-3 w-3" aria-hidden="true" />
                          </Link>
                        </div>

                        <div className="booklets-grid">
                          {section.booklets.map((booklet, idx) => {
                            const cleanTitle = booklet.title.replace(
                              /^Chapter\s+\d+:\s*/i,
                              ""
                            );
                            const sizeLabel = formatBytes(booklet.sizeBytes);
                            const num = String(idx + 1).padStart(2, "0");

                            return (
                              <article
                                key={`${booklet.courseId}-${booklet.moduleId}`}
                                className="booklet-card"
                              >
                                <a
                                  href={assetUrl(booklet.pdfHref)}
                                  target="_blank"
                                  rel="noopener noreferrer"
                                  className="booklet-card-main"
                                  title={`Open PDF: ${booklet.title}`}
                                >
                                  <span className="booklet-num">{num}</span>
                                  <div className="booklet-body">
                                    <h4>{cleanTitle}</h4>
                                    <div className="booklet-size-row">
                                      <span>{sizeLabel || "PDF"}</span>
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
                                    href={`/courses/${booklet.courseId}/${booklet.moduleId}`}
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
                      </div>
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
