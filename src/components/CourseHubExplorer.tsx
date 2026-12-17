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
    sub: "Rules, piece play & basic checkmates",
    tag: "EMPTY",
    coverSrc: "/images/topics/topic-beginner.webp",
    coverAlt: "Starting chess board highlighting central development squares e4 and d4",
  },
  {
    id: "intermediate",
    step: "LEVEL 02",
    title: "Intermediate",
    sub: "Tactical motifs, endgames & classic games",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/topics/topic-tactics.webp",
    coverAlt: "Tactical knight fork position targeting king and rook",
  },
  {
    id: "upper_intermediate",
    step: "LEVEL 03",
    title: "Upper Intermediate",
    sub: "Fundamentals I–II & opening blueprints",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/topics/topic-fundamentals.webp",
    coverAlt: "Central knight outpost and seventh-rank rook control",
  },
  {
    id: "advanced",
    step: "LEVEL 04",
    title: "Advanced",
    sub: "Calculation trees & dynamic analysis",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/topics/topic-calculation.webp",
    coverAlt: "Sharp attacking calculation diagram",
  },
];

const LEVEL_SECTIONS: { id: CourseLevel; heading: string; description: string }[] = [
  {
    id: "intermediate",
    heading: "LEVEL 02 · INTERMEDIATE",
    description: "Core tactical motifs, endgame technique & move-by-move instructive games",
  },
  {
    id: "upper_intermediate",
    heading: "LEVEL 03 · UPPER INTERMEDIATE",
    description: "Structured strategic & tactical fundamentals alongside opening repertoires",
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

const MEME_CARDS = [
  {
    id: "blunder",
    badge: "DAILY REMINDER",
    caption: "Calculating 9 moves deep... then hanging your Queen in 1.",
    tip: "Always run a final 3-second check for loose pieces and pawn captures before moving.",
    image: "/images/memes/meme_queen_blunder.webp",
    alt: "Retro pixel art illustration of a chess player thinking deeply while a White Queen is blundered in front of a Black pawn",
    ctaLabel: "Drill Blunder Checks ->",
    ctaHref: "/courses/core-tactical-motifs/Chapter01_Capturing_free_pieces",
  },
  {
    id: "gambit",
    badge: "OPENING TRAP",
    caption: "Me eyeing that totally 'free' b2 pawn on move 9.",
    tip: "Piece activity and open files outweigh a single poisoned flank pawn in dynamic positions.",
    image: "/images/memes/meme_poisoned_pawn.webp",
    alt: "Retro pixel art illustration of a knight in sunglasses beside a sparkling golden pawn trap while two rooks plot behind",
    ctaLabel: "Study Kingside Attacks ->",
    ctaHref: "/courses/move-by-move-master-games",
  },
  {
    id: "endgame",
    badge: "ENDGAME MINDSET",
    caption: "Just an easy drawn pawn endgame — what could go wrong?",
    tip: "Key squares, opposition, and tempo turn stubborn endgames into effortless wins.",
    image: "/images/memes/meme_endgame_crown.webp",
    alt: "Retro pixel art illustration of a weary White King and tiny White Pawn climbing uphill toward a golden promotion crown",
    ctaLabel: "Master Pawn Endings ->",
    ctaHref: "/courses/essential-endgame-studies",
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
    <div className="space-y-10">
      {/* 1. Horizontal 4-Card Skill Ladder Strip */}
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
          <span>SELECT ANY TIER TO FILTER</span>
        </div>

        <div className="grid grid-cols-1 gap-3.5 sm:grid-cols-2 lg:grid-cols-4">
          {LEVEL_CARDS.map((card) => {
            const isSelected = activeLevel === card.id;
            return (
              <button
                key={card.id}
                type="button"
                onClick={() => selectLevelCard(card.id)}
                className={`roadmap-card${isSelected ? " active-track" : ""}`}
                style={{ padding: "0.7rem" }}
              >
                <div className="roadmap-cover">
                  <img src={assetUrl(card.coverSrc)} alt={card.coverAlt} />
                </div>
                <div className="flex items-start justify-between gap-2">
                  <div>
                    <div className="font-mono-tech text-[10px] font-bold uppercase tracking-wider text-[var(--blue)]">
                      {card.step}
                    </div>
                    <h3 className="roadmap-title">{card.title}</h3>
                    <p className="roadmap-sub">{card.sub}</p>
                  </div>
                  <span className={`tag${card.tagLive ? " live" : ""}`}>
                    {card.tag}
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* 2. Split Progress & Curriculum Filter Bar + Bento Topic Cards */}
      <section id="curriculum" className="scroll-mt-20 space-y-5">
        <div className="grid gap-4 lg:grid-cols-[1.5fr_1fr]">
          <div
            className="flex flex-col justify-between gap-3 rounded-xl border p-4 shadow-[var(--shadow-sm)]"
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

        {/* Topic Bento Grid grouped cleanly by Skill Level */}
        <div className="space-y-8">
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

            const gridColsClass =
              matchingCourses.length >= 2 ? "md:grid-cols-2" : "grid-cols-1";

            return (
              <div key={levelSection.id} className="space-y-3.5">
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

                <div className={`grid grid-cols-1 gap-4 ${gridColsClass}`}>
                  {matchingCourses.map(({ course, matchingModules }) => {
                    const readyModules = course.modules.filter((m) => m.isReady);
                    const readyIds = readyModules.map((m) => m.moduleId);
                    const meta = TYPE_META[course.type];
                    const isExpanded = q.length > 0 || Boolean(expandedCards[course.id]);
                    const visibleModules = isExpanded
                      ? matchingModules
                      : matchingModules.slice(0, 4);

                    if (course.isPlaceholder) {
                      return (
                        <article
                          key={course.id}
                          className="flex flex-wrap items-center justify-between gap-4 rounded-xl border p-4 shadow-[var(--shadow-sm)]"
                          style={{
                            backgroundColor: "var(--surface)",
                            borderColor: "var(--border)",
                          }}
                        >
                          <div className="flex items-center gap-3.5">
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} diagram`}
                              className="h-16 w-24 shrink-0 rounded-lg border object-cover"
                              style={{ borderColor: "var(--border-strong)" }}
                            />
                            <div>
                              <div className="flex flex-wrap items-center gap-2">
                                <span className="module-num muted">BEGINNER</span>
                                <h3 className="font-mono-tech text-sm font-bold text-[var(--ink-900)]">
                                  {course.title}
                                </h3>
                              </div>
                              <p className="mt-1 max-w-2xl text-xs text-[var(--fg2)]">
                                {course.description}
                              </p>
                            </div>
                          </div>

                          <Link
                            href={`/courses/${course.id}`}
                            className="btn-secondary h-8 px-3 text-xs shrink-0"
                          >
                            Open Sandbox Board -&gt;
                          </Link>
                        </article>
                      );
                    }

                    return (
                      <article
                        key={course.id}
                        className="flex flex-col justify-between rounded-xl border shadow-[var(--shadow-sm)] overflow-hidden"
                        style={{
                          backgroundColor: "var(--surface)",
                          borderColor: "var(--border)",
                        }}
                      >
                        {/* Topic Card Header with Board Diagram Thumbnail */}
                        <div className="space-y-3 p-4">
                          <div className="flex items-start gap-3.5">
                            <Link
                              href={`/courses/${course.id}`}
                              className="block w-24 shrink-0 overflow-hidden rounded-lg border shadow-[var(--shadow-sm)] sm:w-28"
                              style={{ borderColor: "var(--border-strong)" }}
                            >
                              <img
                                src={getTopicImageUrl(course.id)}
                                alt={`${course.title} diagram`}
                                className="aspect-[16/10] w-full object-cover transition-transform hover:scale-105"
                              />
                            </Link>

                            <div className="min-w-0 flex-1">
                              <div className="flex flex-wrap items-center justify-between gap-1.5">
                                <span
                                  className={`module-num ${readyModules.length > 0 ? meta.tone : "muted"}`}
                                >
                                  {meta.label}
                                </span>
                                <div className="flex items-center gap-1.5">
                                  <CourseDoneCounter
                                    courseId={course.id}
                                    readyModuleIds={readyIds}
                                  />
                                  <span className="tag">
                                    {readyModules.length}/{course.totalChapters} READY
                                  </span>
                                </div>
                              </div>

                              <h3 className="font-mono-tech mt-1.5 text-base font-bold leading-snug text-[var(--ink-900)]">
                                <Link
                                  href={`/courses/${course.id}`}
                                  className="text-[var(--ink-900)] hover:text-[var(--blue)]"
                                >
                                  {course.title}
                                </Link>
                              </h3>

                              <p className="mt-1 line-clamp-2 text-xs leading-relaxed text-[var(--fg2)]">
                                {course.description}
                              </p>
                            </div>
                          </div>

                          {/* Ordered Module Quick-Launch Preview */}
                          <div
                            className="divide-y rounded-lg border overflow-hidden"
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
                                    Study -&gt;
                                  </span>
                                </Link>
                              );
                            })}
                          </div>
                        </div>

                        {/* Bento Card Action Footer */}
                        <div
                          className="flex flex-wrap items-center justify-between gap-2 border-t px-4 py-2.5"
                          style={{
                            borderColor: "var(--divider)",
                            backgroundColor: "var(--sidebar)",
                          }}
                        >
                          {matchingModules.length > 4 && q.length === 0 ? (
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
                                  Show less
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
                              {course.repertoire || `${matchingModules.length} chapters`}
                            </span>
                          )}

                          <Link
                            href={`/courses/${course.id}`}
                            className="btn-primary-dark h-7 px-2.5 text-[11px]"
                          >
                            <span>Open Workbench</span>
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

      {/* 3. Between Moves — Custom 8-Bit Chess Humor & Mindset Gallery */}
      <section id="humor" className="scroll-mt-20">
        <div className="section-head">
          <h2>
            <Sparkles className="h-4 w-4 text-[var(--blue)]" />
            Between Moves · Chess Mindset
          </h2>
          <span>REAL PATTERNS · ZERO FLUFF</span>
        </div>

        <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
          {MEME_CARDS.map((card) => (
            <article
              key={card.id}
              className="flex flex-col justify-between overflow-hidden rounded-xl border shadow-[var(--shadow-sm)]"
              style={{
                backgroundColor: "var(--surface)",
                borderColor: "var(--border)",
              }}
            >
              <div className="border-b bg-[#f8efe0]" style={{ borderColor: "var(--divider)" }}>
                <img
                  src={assetUrl(card.image)}
                  alt={card.alt}
                  className="aspect-[4/3] w-full object-cover"
                />
              </div>

              <div className="flex flex-1 flex-col justify-between space-y-2.5 p-4">
                <div>
                  <span className="meta-chip blue">{card.badge}</span>
                  <h3 className="font-mono-tech mt-2 text-sm font-bold leading-snug text-[var(--ink-900)]">
                    “{card.caption}”
                  </h3>
                  <p className="mt-1.5 text-xs leading-relaxed text-[var(--fg2)]">
                    {card.tip}
                  </p>
                </div>

                <Link
                  href={card.ctaHref}
                  className="font-mono-tech inline-flex items-center gap-1 pt-1 text-xs font-bold text-[var(--blue)]"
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
