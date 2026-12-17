"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight, ChevronDown, ChevronUp, Sparkles } from "lucide-react";
import { assetUrl, getTopicImageUrl } from "@/lib/assets";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { CourseInfo, CourseLevel, CourseType } from "@/lib/types";
import { CourseDoneCounter, HomeLatestCheckpoint } from "@/components/CheckpointMeter";

type LevelFilter = "all" | CourseLevel;

interface LevelCardSpec {
  id: CourseLevel;
  step: string;
  title: string;
  sub: string;
  tag: string;
  tagLive?: boolean;
  coverSrc: string;
  coverAlt: string;
}

const LEVEL_CARDS: LevelCardSpec[] = [
  {
    id: "beginner",
    step: "LEVEL 01",
    title: "Beginner",
    sub: "Rules, piece movement & basic checkmates",
    tag: "EMPTY",
    coverSrc: "/images/editorial/beginner_kids.webp",
    coverAlt: "Two young students learning chess across a wooden board",
  },
  {
    id: "intermediate",
    step: "LEVEL 02",
    title: "Intermediate",
    sub: "Tactics, essential endgames & classic games",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/editorial/tactics_battery.webp",
    coverAlt: "Wooden chess pieces arranged in a Queen and Knight battery attack",
  },
  {
    id: "upper_intermediate",
    step: "LEVEL 03",
    title: "Upper Intermediate",
    sub: "Strategic mastery & opening systems",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/editorial/fundamentals_simul.webp",
    coverAlt: "Master demonstrating positional moves over a tournament wooden board",
  },
  {
    id: "advanced",
    step: "LEVEL 04",
    title: "Advanced",
    sub: "Deep calculation & analytical candidate trees",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/editorial/calculation_street.webp",
    coverAlt: "Experienced chess players calculating a complex middlegame variation",
  },
];

const LEVEL_SECTIONS: { id: CourseLevel; heading: string; description: string }[] = [
  {
    id: "intermediate",
    heading: "LEVEL 02 · INTERMEDIATE",
    description: "Core tactical motifs, endgame precision & instructive games",
  },
  {
    id: "upper_intermediate",
    heading: "LEVEL 03 · UPPER INTERMEDIATE",
    description: "Positional mastery, tactical combinations & opening systems",
  },
  {
    id: "advanced",
    heading: "LEVEL 04 · ADVANCED",
    description: "Deep forcing variations, analytical trees & complex calculation",
  },
  {
    id: "beginner",
    heading: "LEVEL 01 · BEGINNER",
    description: "Reserved category — starter lessons uploading soon",
  },
];

const TYPE_META: Record<CourseType, { label: string; tone: string }> = {
  fundamentals: { label: "FUNDAMENTALS", tone: "rose" },
  game_collection: { label: "INSTRUCTIVE GAMES", tone: "sage" },
  endgames: { label: "ENDGAMES", tone: "" },
  calculation: { label: "CALCULATION", tone: "kraft" },
  opening_repertoire: { label: "OPENINGS", tone: "muted" },
};

const REAL_CHESS_MOMENTS = [
  {
    id: "knight-duel",
    badge: "CLASSICAL ILLUSTRATION · 1871",
    caption: "When both sides jump into a chaotic knight skirmish.",
    tip: "Before jumping in with a tactical fork, check whether the opponent has an intermediate check or counter-pin.",
    image: "/images/editorial/knights_duel_1871.webp",
    alt: "Original 1871 wood engraving of opposing knights clashing on horseback",
    ctaLabel: "Practice Knight Tactics ->",
    ctaHref: "/courses/core-tactical-motifs/Chapter05_Forks",
  },
  {
    id: "time-trouble",
    badge: "OVER-THE-BOARD REALITY",
    caption: "Spending 12 minutes early, then blitzing an endgame with seconds left.",
    tip: "Automate key-square and opposition patterns in advance so endgames run on instinct when the clock drops.",
    image: "/images/editorial/endgame_clock.webp",
    alt: "Hand pressing an analog wooden chess clock beside King and Pawn endgame pieces",
    ctaLabel: "Train 123 Endgames ->",
    ctaHref: "/courses/essential-endgame-studies",
  },
  {
    id: "study-session",
    badge: "TIMELESS STUDY HABIT",
    caption: "Every strong player began by testing ideas across a wooden board.",
    tip: "Review full move-by-move annotated master games to connect openings directly to middlegame plans.",
    image: "/images/editorial/lesson_portrait_met.webp",
    alt: "Historic 19th-century photograph of a young player smiling while making a move across the chessboard",
    ctaLabel: "Browse Instructive Games ->",
    ctaHref: "/courses/move-by-move-master-games",
  },
];

export function CourseHubExplorer({
  courses,
  totalReady,
  latestHref,
  latestLabel,
  latestTitle,
}: {
  courses: CourseInfo[];
  totalReady: number;
  latestHref: string;
  latestLabel: string;
  latestTitle: string;
}) {
  const [activeLevel, setActiveLevel] = useState<LevelFilter>("all");
  const [searchQuery, setSearchQuery] = useState("");
  const [completedMap, setCompletedMap] = useState<Record<string, boolean>>({});
  const [expandedCards, setExpandedCards] = useState<Record<string, boolean>>({});

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      const map: Record<string, boolean> = {};
      for (const [k, v] of Object.entries(all)) {
        if (v.completed) map[k] = true;
      }
      setCompletedMap(map);
    };
    sync();
    window.addEventListener("chess-courses:progress", sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener("chess-courses:progress", sync);
      window.removeEventListener("storage", sync);
    };
  }, []);

  const q = searchQuery.trim().toLowerCase();

  function selectLevelCard(levelId: CourseLevel) {
    setActiveLevel(levelId);
    const target = document.getElementById("curriculum");
    if (target) target.scrollIntoView({ behavior: "smooth" });
  }

  const filterTabs: { id: LevelFilter; label: string }[] = useMemo(
    () => [
      { id: "all", label: "All Levels" },
      { id: "intermediate", label: "Intermediate" },
      { id: "upper_intermediate", label: "Upper Intermediate" },
      { id: "advanced", label: "Advanced" },
      { id: "beginner", label: "Beginner" },
    ],
    []
  );

  return (
    <div className="space-y-12">
      {/* 1. Balanced 4-Column Skill Ladder Strip */}
      <section id="levels" className="scroll-mt-20">
        <div className="section-head">
          <h2>
            <img
              className="pixel-ico"
              src={assetUrl("/images/pixel-icon-map.svg")}
              alt=""
              aria-hidden="true"
            />
            Skill Ladder
          </h2>
          <span>CLICK A TIER TO FILTER</span>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {LEVEL_CARDS.map((card) => {
            const isSelected = activeLevel === card.id;
            return (
              <button
                key={card.id}
                type="button"
                onClick={() => selectLevelCard(card.id)}
                className={`roadmap-card h-full justify-between${isSelected ? " active-track" : ""}`}
                style={{ padding: "0.75rem" }}
              >
                <div className="roadmap-cover">
                  <img src={assetUrl(card.coverSrc)} alt={card.coverAlt} />
                </div>
                <div className="flex w-full items-start justify-between gap-2 pt-1">
                  <div className="min-w-0">
                    <div className="font-mono-tech text-[10px] font-bold uppercase tracking-wider text-[var(--blue)]">
                      {card.step}
                    </div>
                    <h3 className="roadmap-title">{card.title}</h3>
                    <p className="roadmap-sub">{card.sub}</p>
                  </div>
                  <span className={`tag shrink-0${card.tagLive ? " live" : ""}`}>
                    {card.tag}
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* 2. Aligned Curriculum Toolbar + Zero-Orphan Bento Topic Cards */}
      <section id="curriculum" className="scroll-mt-20 space-y-6">
        <div className="grid items-stretch gap-4 lg:grid-cols-[1.6fr_1fr]">
          <div
            className="flex flex-col justify-between gap-3.5 rounded-xl border p-4 shadow-[var(--shadow-sm)] sm:p-5"
            style={{
              backgroundColor: "var(--surface)",
              borderColor: "var(--border)",
            }}
          >
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div className="section-head" style={{ marginBottom: 0 }}>
                <h2>
                  <img
                    className="pixel-ico"
                    src={assetUrl("/images/pixel-icon-book.svg")}
                    alt=""
                    aria-hidden="true"
                  />
                  Curriculum Topics
                </h2>
              </div>
              <span className="font-mono-tech text-[11px] font-bold text-[var(--fg3)]">
                ORDERED BY SKILL PROGRESSION
              </span>
            </div>

            <div className="track-filter-row" style={{ marginBottom: 0 }} role="tablist" aria-label="Filter topics by skill level">
              {filterTabs.map((tab) => (
                <button
                  key={tab.id}
                  type="button"
                  className={`filter-tab${activeLevel === tab.id ? " active" : ""}`}
                  onClick={() => setActiveLevel(tab.id)}
                >
                  {tab.label}
                </button>
              ))}
            </div>

            <input
              id="course-search"
              className="search-input"
              type="search"
              placeholder="Filter topics or chapters (e.g. forks, pins, opposition, outposts, openings)..."
              aria-label="Filter levels and topics"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>

          <HomeLatestCheckpoint
            totalReady={totalReady}
            latestHref={latestHref}
            latestLabel={latestLabel}
            latestTitle={latestTitle}
          />
        </div>

        {/* Grouped Level Sections — Symmetrical Grids (3-col, 2-col, or 1-col horizontal split) */}
        <div className="space-y-9">
          {LEVEL_SECTIONS.map((levelSection) => {
            if (activeLevel !== "all" && activeLevel !== levelSection.id) return null;

            const levelCourses = courses.filter((c) => c.level === levelSection.id);

            const matchingCourses = levelCourses
              .map((course) => {
                if (course.isPlaceholder) {
                  const placeholderMatches =
                    !q ||
                    `${course.title} ${course.levelLabel} ${course.description}`
                      .toLowerCase()
                      .includes(q);
                  return placeholderMatches ? { course, matchingModules: [] } : null;
                }

                const courseHeaderMatches =
                  !q ||
                  `${course.title} ${course.levelLabel} ${course.description} ${course.repertoire || ""} ${course.type}`
                    .toLowerCase()
                    .includes(q);

                const matchingModules = course.modules.filter((m) => {
                  if (!q || courseHeaderMatches) return true;
                  return `${m.title} ${m.moduleId} ${m.kind}`.toLowerCase().includes(q);
                });

                if (matchingModules.length === 0) return null;
                return { course, matchingModules };
              })
              .filter((entry): entry is NonNullable<typeof entry> => entry !== null);

            if (matchingCourses.length === 0) return null;

            const count = matchingCourses.length;
            const gridColsClass =
              count === 3
                ? "grid-cols-1 lg:grid-cols-3"
                : count >= 2
                  ? "grid-cols-1 md:grid-cols-2"
                  : "grid-cols-1";

            return (
              <div key={levelSection.id} className="space-y-4">
                <div
                  className="flex flex-wrap items-baseline justify-between gap-2 border-b pb-2"
                  style={{ borderColor: "var(--border)" }}
                >
                  <span className="font-mono-tech text-xs font-bold tracking-wider text-[var(--ink-900)]">
                    {levelSection.heading}
                  </span>
                  <span className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    {levelSection.description}
                  </span>
                </div>

                <div className={`grid gap-4 ${gridColsClass}`}>
                  {matchingCourses.map(({ course, matchingModules }) => {
                    const readyModules = course.modules.filter((m) => m.isReady);
                    const readyIds = readyModules.map((m) => m.moduleId);
                    const meta = TYPE_META[course.type];
                    const isExpanded = q.length > 0 || Boolean(expandedCards[course.id]);
                    const visibleModules = isExpanded
                      ? matchingModules
                      : matchingModules.slice(0, 3);

                    // Single-item sections render as wide horizontal split feature cards (zero empty half-row!)
                    if (count === 1) {
                      return (
                        <article
                          key={course.id}
                          className="grid overflow-hidden rounded-xl border shadow-[var(--shadow-sm)] md:grid-cols-[320px_1fr]"
                          style={{
                            backgroundColor: "var(--surface)",
                            borderColor: "var(--border)",
                          }}
                        >
                          <Link
                            href={`/courses/${course.id}`}
                            className="relative block min-h-[190px] border-b md:border-b-0 md:border-r"
                            style={{ borderColor: "var(--divider)" }}
                          >
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} photograph`}
                              className="h-full w-full object-cover grayscale contrast-[1.08]"
                            />
                          </Link>

                          <div className="flex flex-col justify-between p-5">
                            <div>
                              <div className="flex flex-wrap items-center justify-between gap-2">
                                <span
                                  className={`module-num ${
                                    course.isPlaceholder
                                      ? "muted"
                                      : readyModules.length > 0
                                        ? meta.tone
                                        : "muted"
                                  }`}
                                >
                                  {course.isPlaceholder ? "UPCOMING" : meta.label}
                                </span>

                                <div className="flex items-center gap-2">
                                  {!course.isPlaceholder && (
                                    <CourseDoneCounter
                                      courseId={course.id}
                                      readyModuleIds={readyIds}
                                    />
                                  )}
                                  <span className="tag">
                                    {course.isPlaceholder
                                      ? "EMPTY · COMING SOON"
                                      : `${readyModules.length}/${course.totalChapters} READY`}
                                  </span>
                                </div>
                              </div>

                              <h3 className="font-mono-tech mt-2 text-lg font-bold text-[var(--ink-900)]">
                                <Link
                                  href={`/courses/${course.id}`}
                                  className="text-[var(--ink-900)] hover:text-[var(--blue)]"
                                >
                                  {course.title}
                                </Link>
                              </h3>

                              <p className="mt-1.5 max-w-2xl text-xs leading-relaxed text-[var(--fg2)] sm:text-[13px]">
                                {course.description}
                              </p>

                              {!course.isPlaceholder && visibleModules.length > 0 && (
                                <div className="mt-3.5 grid gap-1.5 sm:grid-cols-2">
                                  {visibleModules.map((mod) => {
                                    const isDone = Boolean(
                                      completedMap[moduleStorageKey(course.id, mod.moduleId)]
                                    );
                                    return mod.isReady ? (
                                      <Link
                                        key={mod.moduleId}
                                        href={`/courses/${course.id}/${mod.moduleId}`}
                                        className="flex items-center justify-between gap-2 rounded-lg border px-2.5 py-1.5 text-xs transition-colors hover:bg-[var(--hover)] hover:no-underline"
                                        style={{
                                          borderColor: "var(--divider)",
                                          backgroundColor: "var(--elevated)",
                                        }}
                                      >
                                        <span className="font-mono-tech truncate font-bold text-[var(--fg1)]">
                                          {isDone ? "✓ " : `${String(mod.order + 1).padStart(2, "0")} · `}
                                          {mod.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                        </span>
                                        <span className="font-mono-tech shrink-0 text-[10px] font-bold text-[var(--blue)]">
                                          Open -&gt;
                                        </span>
                                      </Link>
                                    ) : (
                                      <div
                                        key={mod.moduleId}
                                        className="flex items-center justify-between gap-2 rounded-lg border px-2.5 py-1.5 text-xs opacity-60"
                                        style={{
                                          borderColor: "var(--divider)",
                                          backgroundColor: "var(--elevated)",
                                        }}
                                      >
                                        <span className="font-mono-tech truncate text-[var(--fg2)]">
                                          {String(mod.order + 1).padStart(2, "0")} ·{" "}
                                          {mod.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                        </span>
                                        <span className="font-mono-tech shrink-0 text-[10px] text-[var(--fg3)]">
                                          QUEUED
                                        </span>
                                      </div>
                                    );
                                  })}
                                </div>
                              )}
                            </div>

                            <div className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t pt-3" style={{ borderColor: "var(--divider)" }}>
                              {matchingModules.length > 3 && q.length === 0 ? (
                                <button
                                  type="button"
                                  onClick={() =>
                                    setExpandedCards((prev) => ({
                                      ...prev,
                                      [course.id]: !isExpanded,
                                    }))
                                  }
                                  className="font-mono-tech inline-flex items-center gap-1 text-[11px] font-bold text-[var(--fg2)] hover:text-[var(--ink-900)]"
                                >
                                  {isExpanded ? (
                                    <>
                                      <ChevronUp className="h-3.5 w-3.5" />
                                      Show fewer chapters
                                    </>
                                  ) : (
                                    <>
                                      <ChevronDown className="h-3.5 w-3.5" />
                                      Show all {matchingModules.length} chapters
                                    </>
                                  )}
                                </button>
                              ) : (
                                <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
                                  {course.isPlaceholder
                                    ? "Includes interactive starter board"
                                    : `${readyModules.length} ready module(s)`}
                                </span>
                              )}

                              <Link
                                href={`/courses/${course.id}`}
                                className="btn-primary-dark h-8 px-3 text-xs"
                              >
                                <span>
                                  {course.isPlaceholder ? "Open Starter Board" : "Open Workbench"}
                                </span>
                                <ArrowRight className="h-3.5 w-3.5" />
                              </Link>
                            </div>
                          </div>
                        </article>
                      );
                    }

                    // Multi-card symmetrical Bento Cards (3-col or 2-col uniform heights)
                    return (
                      <article
                        key={course.id}
                        className="flex h-full flex-col justify-between overflow-hidden rounded-xl border shadow-[var(--shadow-sm)]"
                        style={{
                          backgroundColor: "var(--surface)",
                          borderColor: "var(--border)",
                        }}
                      >
                        <div>
                          {/* Clean top edge-to-edge 16:10 real photograph */}
                          <Link
                            href={`/courses/${course.id}`}
                            className="relative block border-b"
                            style={{ borderColor: "var(--divider)" }}
                          >
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} photograph`}
                              className="aspect-[16/10] w-full object-cover grayscale contrast-[1.08] transition-transform duration-300 hover:scale-[1.03]"
                            />
                            <span
                              className={`module-num absolute left-3 top-3 shadow-sm ${
                                readyModules.length > 0 ? meta.tone : "muted"
                              }`}
                            >
                              {meta.label}
                            </span>
                            <span className="tag absolute right-3 top-3 shadow-sm">
                              {readyModules.length}/{course.totalChapters} READY
                            </span>
                          </Link>

                          <div className="space-y-3 p-4">
                            <div className="flex items-start justify-between gap-2">
                              <h3 className="font-mono-tech text-[15px] font-bold leading-snug text-[var(--ink-900)]">
                                <Link
                                  href={`/courses/${course.id}`}
                                  className="text-[var(--ink-900)] hover:text-[var(--blue)]"
                                >
                                  {course.title}
                                </Link>
                              </h3>
                              <CourseDoneCounter
                                courseId={course.id}
                                readyModuleIds={readyIds}
                              />
                            </div>

                            <p className="line-clamp-2 text-xs leading-relaxed text-[var(--fg2)]">
                              {course.description}
                            </p>

                            <div
                              className="divide-y overflow-hidden rounded-lg border"
                              style={{
                                borderColor: "var(--divider)",
                                backgroundColor: "var(--elevated)",
                              }}
                            >
                              {visibleModules.map((mod) => {
                                const isDone = Boolean(
                                  completedMap[moduleStorageKey(course.id, mod.moduleId)]
                                );
                                if (!mod.isReady) {
                                  return (
                                    <div
                                      key={mod.moduleId}
                                      className="flex items-center justify-between gap-2 px-3 py-1.5 text-xs opacity-60"
                                    >
                                      <span className="font-mono-tech truncate text-[var(--fg2)]">
                                        {String(mod.order + 1).padStart(2, "0")} ·{" "}
                                        {mod.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                      </span>
                                      <span className="font-mono-tech shrink-0 text-[10px] text-[var(--fg3)]">
                                        QUEUED
                                      </span>
                                    </div>
                                  );
                                }

                                return (
                                  <Link
                                    key={mod.moduleId}
                                    href={`/courses/${course.id}/${mod.moduleId}`}
                                    className="flex items-center justify-between gap-2 px-3 py-1.5 text-xs transition-colors hover:bg-[var(--hover)] hover:no-underline"
                                  >
                                    <div className="flex min-w-0 items-center gap-2">
                                      <span
                                        className={`lesson-day-code${isDone ? " done" : ""}`}
                                        style={{ fontSize: "0.66rem", padding: "0.08rem 0.38rem" }}
                                      >
                                        {isDone
                                          ? "DONE"
                                          : String(mod.order + 1).padStart(2, "0")}
                                      </span>
                                      <span className="font-mono-tech truncate font-bold text-[var(--fg1)]">
                                        {mod.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                      </span>
                                    </div>
                                    <span className="font-mono-tech shrink-0 text-[10px] font-bold text-[var(--blue)]">
                                      Open -&gt;
                                    </span>
                                  </Link>
                                );
                              })}
                            </div>
                          </div>
                        </div>

                        <div
                          className="flex items-center justify-between gap-2 border-t px-4 py-2.5"
                          style={{
                            borderColor: "var(--divider)",
                            backgroundColor: "var(--sidebar)",
                          }}
                        >
                          {matchingModules.length > 3 && q.length === 0 ? (
                            <button
                              type="button"
                              onClick={() =>
                                setExpandedCards((prev) => ({
                                  ...prev,
                                  [course.id]: !isExpanded,
                                }))
                              }
                              className="font-mono-tech inline-flex items-center gap-1 text-[11px] font-bold text-[var(--fg2)] hover:text-[var(--ink-900)]"
                            >
                              {isExpanded ? (
                                <>
                                  <ChevronUp className="h-3.5 w-3.5" />
                                  Less
                                </>
                              ) : (
                                <>
                                  <ChevronDown className="h-3.5 w-3.5" />
                                  All {matchingModules.length} chapters
                                </>
                              )}
                            </button>
                          ) : (
                            <span className="font-mono-tech truncate text-[11px] text-[var(--fg3)]">
                              {course.repertoire || `${matchingModules.length} chapters`}
                            </span>
                          )}

                          <Link
                            href={`/courses/${course.id}`}
                            className="btn-primary-dark h-7 shrink-0 px-2.5 text-[11px]"
                          >
                            <span>Workbench</span>
                            <ArrowRight className="h-3 w-3" />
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

      {/* 3. Authentic Archival Photography & Over-the-Board Study Insights */}
      <section id="moments" className="scroll-mt-20">
        <div className="section-head">
          <h2>
            <Sparkles className="h-4 w-4 text-[var(--blue)]" />
            Real Chess Moments · Practical Mindset
          </h2>
          <span>AUTHENTIC ARCHIVES · REAL BOARDS</span>
        </div>

        <div className="grid grid-cols-1 gap-4 lg:grid-cols-3">
          {REAL_CHESS_MOMENTS.map((card) => (
            <article
              key={card.id}
              className="flex h-full flex-col justify-between overflow-hidden rounded-xl border shadow-[var(--shadow-sm)]"
              style={{
                backgroundColor: "var(--surface)",
                borderColor: "var(--border)",
              }}
            >
              <div>
                <div className="border-b bg-[#0e0e0e]" style={{ borderColor: "var(--divider)" }}>
                  <img
                    src={assetUrl(card.image)}
                    alt={card.alt}
                    className="aspect-[16/10] w-full object-cover grayscale contrast-[1.08]"
                  />
                </div>

                <div className="space-y-2 p-4">
                  <span className="meta-chip blue">{card.badge}</span>
                  <h3 className="font-mono-tech text-sm font-bold leading-snug text-[var(--ink-900)]">
                    “{card.caption}”
                  </h3>
                  <p className="text-xs leading-relaxed text-[var(--fg2)]">
                    {card.tip}
                  </p>
                </div>
              </div>

              <div
                className="border-t px-4 py-2.5"
                style={{
                  borderColor: "var(--divider)",
                  backgroundColor: "var(--sidebar)",
                }}
              >
                <Link
                  href={card.ctaHref}
                  className="font-mono-tech inline-flex items-center gap-1 text-xs font-bold text-[var(--blue)]"
                >
                  {card.ctaLabel}
                </Link>
              </div>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
