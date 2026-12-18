"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import {
  ArrowRight,
  ChevronDown,
  ChevronUp,
  Layers,
  Sparkles,
} from "lucide-react";
import { assetUrl, getTopicImageUrl } from "@/lib/assets";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { CourseInfo, CourseLevel, CourseType, ModuleSummary } from "@/lib/types";
import { CourseDoneCounter } from "@/components/CheckpointMeter";

type ActiveLevelFilter = "all" | "intermediate" | "upper_intermediate" | "advanced";

interface LevelCardSpec {
  id: CourseLevel;
  step: string;
  title: string;
  sub: string;
  coverSrc: string;
  coverAlt: string;
}

const LEVEL_CARDS: LevelCardSpec[] = [
  {
    id: "intermediate",
    step: "LEVEL 02",
    title: "Intermediate",
    sub: "Tactics, essential endgames & classic games",
    coverSrc: "/images/editorial/tactics_battery.webp",
    coverAlt: "Wooden chess pieces arranged in a Queen and Knight battery attack",
  },
  {
    id: "upper_intermediate",
    step: "LEVEL 03",
    title: "Upper Intermediate",
    sub: "Positional mastery, tactical motifs & combinations",
    coverSrc: "/images/editorial/fundamentals_simul.webp",
    coverAlt: "Master demonstrating positional moves over a tournament wooden board",
  },
  {
    id: "advanced",
    step: "LEVEL 04",
    title: "Advanced",
    sub: "Deep calculation & analytical candidate trees",
    coverSrc: "/images/editorial/calculation_street.webp",
    coverAlt: "Experienced chess players calculating a complex middlegame variation",
  },
  {
    id: "beginner",
    step: "LEVEL 01",
    title: "Beginner",
    sub: "Rules, piece movement & basic checkmates",
    coverSrc: "/images/editorial/beginner_kids.webp",
    coverAlt: "Two young students learning chess across a wooden board",
  },
];

const LEVEL_SECTIONS: { id: Exclude<ActiveLevelFilter, "all">; heading: string; description: string }[] = [
  {
    id: "intermediate",
    heading: "LEVEL 02 · INTERMEDIATE",
    description: "Core tactical motifs, endgame precision & instructive games",
  },
  {
    id: "upper_intermediate",
    heading: "LEVEL 03 · UPPER INTERMEDIATE",
    description: "Positional mastery, combinations & opening structure",
  },
  {
    id: "advanced",
    heading: "LEVEL 04 · ADVANCED",
    description: "Deep forcing variations, analytical trees & complex calculation",
  },
];

const TYPE_META: Record<CourseType, { label: string; tone: string }> = {
  fundamentals: { label: "FUNDAMENTALS", tone: "rose" },
  game_collection: { label: "INSTRUCTIVE GAMES", tone: "sage" },
  endgames: { label: "ENDGAMES", tone: "" },
  calculation: { label: "CALCULATION", tone: "kraft" },
  opening_repertoire: { label: "OPENINGS", tone: "muted" },
};

/**
 * Selects the 3 most relevant preview chapters for a course card, prioritizing
 * ready uncompleted modules first, then completed modules, then queued placeholders.
 */
function selectPreviewModules(
  modules: ModuleSummary[],
  courseId: string,
  completedMap: Record<string, boolean>,
  expanded: boolean
): ModuleSummary[] {
  if (expanded) return modules;

  const prioritized = [...modules].sort((a, b) => {
    const aDone = Boolean(completedMap[moduleStorageKey(courseId, a.moduleId)]);
    const bDone = Boolean(completedMap[moduleStorageKey(courseId, b.moduleId)]);
    const rank = (m: ModuleSummary, done: boolean) =>
      m.isReady ? (done ? 1 : 0) : 2;
    const diff = rank(a, aDone) - rank(b, bDone);
    return diff !== 0 ? diff : a.order - b.order;
  });

  return prioritized.slice(0, 3);
}

function ChapterPreviewRow({
  courseId,
  mod,
  isDone,
  bordered,
}: {
  courseId: string;
  mod: ModuleSummary;
  isDone: boolean;
  bordered?: boolean;
}) {
  const cleanTitle = mod.title.replace(/^Chapter\s+\d+:\s*/i, "");
  const code = isDone ? "DONE" : String(mod.order + 1).padStart(2, "0");

  if (!mod.isReady) {
    return (
      <div
        className={`flex items-center justify-between gap-2 px-3 py-1.5 text-xs opacity-60${
          bordered ? " rounded-lg border" : ""
        }`}
        style={
          bordered
            ? { borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }
            : undefined
        }
      >
        <span className="font-mono-tech truncate text-[var(--fg2)]">
          {code} · {cleanTitle}
        </span>
        <span className="font-mono-tech shrink-0 text-[10px] text-[var(--fg3)]">
          QUEUED
        </span>
      </div>
    );
  }

  return (
    <Link
      href={`/courses/${courseId}/${mod.moduleId}`}
      className={`flex items-center justify-between gap-2 px-3 py-1.5 text-xs transition-colors hover:bg-[var(--hover)] hover:no-underline${
        bordered ? " rounded-lg border" : ""
      }`}
      style={
        bordered
          ? { borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }
          : undefined
      }
    >
      <div className="flex min-w-0 items-center gap-2">
        <span
          className={`lesson-day-code${isDone ? " done" : ""}`}
          style={{ fontSize: "0.66rem", padding: "0.08rem 0.38rem" }}
        >
          {code}
        </span>
        <span className="font-mono-tech truncate font-bold text-[var(--fg1)]">
          {cleanTitle}
        </span>
      </div>
      <span className="font-mono-tech shrink-0 text-[10px] font-bold text-[var(--blue)]">
        Open -&gt;
      </span>
    </Link>
  );
}

interface DailyDrillSpec {
  id: string;
  badge: string;
  badgeTone: string;
  courseLabel: string;
  title: string;
  focus: string;
  href: string;
  cta: string;
}

function buildDailyDrills(courses: CourseInfo[]): DailyDrillSpec[] {
  const drills: DailyDrillSpec[] = [];

  const tactics = courses.find((c) => c.id === "core-tactical-motifs");
  const forkMod =
    tactics?.modules.find((m) => m.moduleId === "Chapter05_Forks" && m.isReady) ||
    tactics?.modules.find((m) => m.isReady);
  if (tactics && forkMod) {
    drills.push({
      id: "drill-fork",
      badge: "TACTIC · KNIGHT FORK",
      badgeTone: "rose",
      courseLabel: tactics.title,
      title: forkMod.title,
      focus: "Spot double-attack forks and undefended targets in tactical middlegames.",
      href: `/courses/${tactics.id}/${forkMod.moduleId}`,
      cta: "Solve Tactic ->",
    });
  }

  const endgames = courses.find((c) => c.id === "essential-endgame-studies");
  const endMod =
    endgames?.modules.find(
      (m) => m.moduleId === "Essential_Endgame_Positions" && m.isReady
    ) || endgames?.modules.find((m) => m.isReady);
  if (endgames && endMod) {
    drills.push({
      id: "drill-opposition",
      badge: "ENDGAME · OPPOSITION",
      badgeTone: "",
      courseLabel: endgames.title,
      title: endMod.title,
      focus: "Drill key squares, opposition tempo, and King & Pawn breakthroughs.",
      href: `/courses/${endgames.id}/${endMod.moduleId}`,
      cta: "Drill Opposition ->",
    });
  }

  const games = courses.find((c) => c.id === "move-by-move-master-games");
  const firstGame =
    games?.modules.find((m) => m.isReady && /Game\d+/i.test(m.moduleId)) ||
    games?.modules.find((m) => m.isReady);
  if (games && firstGame) {
    drills.push({
      id: "drill-game",
      badge: "MASTER GAME · MOVE BY MOVE",
      badgeTone: "sage",
      courseLabel: games.title,
      title: firstGame.title,
      focus: "Follow annotated classical play move by move to link openings and plans.",
      href: `/courses/${games.id}/${firstGame.moduleId}`,
      cta: "Study Game ->",
    });
  }

  return drills;
}

export function CourseHubExplorer({
  courses,
}: {
  courses: CourseInfo[];
}) {
  const [activeLevel, setActiveLevel] = useState<ActiveLevelFilter>("all");
  const [searchQuery, setSearchQuery] = useState("");
  const [completedMap, setCompletedMap] = useState<Record<string, boolean>>({});
  const [expandedCards, setExpandedCards] = useState<Record<string, boolean>>({});
  const [upcomingOpen, setUpcomingOpen] = useState(false);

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

  const liveCountByLevel = useMemo(() => {
    const counts: Record<CourseLevel, number> = {
      beginner: 0,
      intermediate: 0,
      upper_intermediate: 0,
      advanced: 0,
    };
    for (const c of courses) {
      counts[c.level] += c.modules.filter((m) => m.isReady).length;
    }
    return counts;
  }, [courses]);

  const activeCourses = useMemo(
    () => courses.filter((c) => c.modules.some((m) => m.isReady)),
    [courses]
  );

  const upcomingCourses = useMemo(
    () => courses.filter((c) => !c.modules.some((m) => m.isReady)),
    [courses]
  );

  const totalLiveModules = useMemo(
    () => activeCourses.reduce((sum, c) => sum + c.modules.filter((m) => m.isReady).length, 0),
    [activeCourses]
  );

  const totalUpcomingChapters = useMemo(
    () => upcomingCourses.reduce((sum, c) => sum + c.totalChapters, 0),
    [upcomingCourses]
  );

  const dailyDrills = useMemo(() => buildDailyDrills(courses), [courses]);

  function selectLevelCard(levelId: CourseLevel) {
    if (levelId === "beginner") {
      setUpcomingOpen(true);
      const target = document.getElementById("upcoming");
      if (target) target.scrollIntoView({ behavior: "smooth" });
      return;
    }
    setActiveLevel((prev) => (prev === levelId ? "all" : levelId));
    const target = document.getElementById("curriculum");
    if (target) target.scrollIntoView({ behavior: "smooth" });
  }

  const filterTabs: { id: ActiveLevelFilter; label: string }[] = useMemo(
    () => [
      { id: "all", label: "All Levels" },
      { id: "intermediate", label: "Intermediate" },
      { id: "upper_intermediate", label: "Upper Intermediate" },
      { id: "advanced", label: "Advanced" },
    ],
    []
  );

  const matchingUpcoming = useMemo(() => {
    return upcomingCourses.filter((course) => {
      if (!q) return true;
      return `${course.title} ${course.levelLabel} ${course.description} ${course.repertoire || ""} ${course.modules.map((m) => m.title).join(" ")}`
        .toLowerCase()
        .includes(q);
    });
  }, [upcomingCourses, q]);

  const matchingActiveSections = useMemo(() => {
    return LEVEL_SECTIONS.map((levelSection) => {
      if (activeLevel !== "all" && activeLevel !== levelSection.id) return null;

      const levelCourses = activeCourses.filter((c) => c.level === levelSection.id);

      const matchingCourses = levelCourses
        .map((course) => {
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
      return { levelSection, matchingCourses };
    }).filter((entry): entry is NonNullable<typeof entry> => entry !== null);
  }, [activeCourses, activeLevel, q]);

  return (
    <div className="space-y-12">
      {/* 1. Skill Ladder (Live Tiers First, Upcoming Tier Subdued Last) */}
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
          <span>CLICK A TIER TO FILTER · {totalLiveModules} LIVE MODULES</span>
        </div>

        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
          {LEVEL_CARDS.map((card) => {
            const liveCount = liveCountByLevel[card.id];
            const isLive = liveCount > 0;
            const isSelected = activeLevel === card.id;
            const countLabel = isLive
              ? `${liveCount} ${liveCount === 1 ? "MODULE" : "MODULES"}`
              : "0 LIVE · SOON";

            return (
              <button
                key={card.id}
                type="button"
                onClick={() => selectLevelCard(card.id)}
                className={`roadmap-card h-full justify-between transition-opacity${
                  isSelected ? " active-track" : ""
                }${!isLive ? " opacity-70 hover:opacity-100" : ""}`}
                style={{
                  padding: "0.75rem",
                  borderStyle: isLive ? "solid" : "dashed",
                }}
              >
                <div className={`roadmap-cover${!isLive ? " saturate-50" : ""}`}>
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
                  <span className={`tag shrink-0${isLive ? " live" : ""}`}>
                    {countLabel}
                  </span>
                </div>
              </button>
            );
          })}
        </div>
      </section>

      {/* 2. Compact Sticky Curriculum Toolbar + Active Topic Cards */}
      <section id="curriculum" className="scroll-mt-20 space-y-6">
        <div
          className="glass-panel rounded-xl border p-3.5 sm:px-4 sm:py-3.5 md:sticky md:top-[58px] md:z-20"
          style={{ borderColor: "var(--border)" }}
        >
          <div className="flex flex-col gap-3 lg:flex-row lg:items-center lg:justify-between">
            <div className="flex flex-wrap items-center gap-3">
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

              <div
                className="track-filter-row"
                style={{ marginBottom: 0 }}
                role="tablist"
                aria-label="Filter topics by skill level"
              >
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
            </div>

            <div className="w-full lg:max-w-xs">
              <input
                id="course-search"
                className="search-input"
                type="search"
                placeholder="Search live modules or chapters..."
                aria-label="Filter active courses and chapters"
                value={searchQuery}
                onChange={(e) => setSearchQuery(e.target.value)}
              />
            </div>
          </div>
        </div>

        {/* Active Level Sections (53 live modules across 5 live courses) */}
        <div className="space-y-8">
          {matchingActiveSections.length === 0 && matchingUpcoming.length === 0 && (
            <div
              className="glass-panel flex flex-col items-center justify-center gap-2 rounded-xl border p-6 text-center"
              style={{ borderColor: "var(--border)" }}
            >
              <p className="font-mono-tech text-xs font-bold text-[var(--ink-900)]">
                No matching modules found for &ldquo;{searchQuery.trim()}&rdquo;
              </p>
              <button
                type="button"
                onClick={() => {
                  setSearchQuery("");
                  setActiveLevel("all");
                }}
                className="btn-secondary h-7 px-3 text-[11px]"
              >
                Reset filters
              </button>
            </div>
          )}

          {matchingActiveSections.map(({ levelSection, matchingCourses }) => {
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
                    const visibleModules = selectPreviewModules(
                      matchingModules,
                      course.id,
                      completedMap,
                      isExpanded
                    );

                    // Single-item sections render as horizontal split feature cards
                    if (count === 1) {
                      return (
                        <article
                          key={course.id}
                          className="glass-panel grid overflow-hidden rounded-xl border md:grid-cols-[300px_1fr]"
                          style={{ borderColor: "var(--border)" }}
                        >
                          <Link
                            href={`/courses/${course.id}`}
                            className="relative block min-h-[185px] border-b md:border-b-0 md:border-r"
                            style={{ borderColor: "var(--divider)" }}
                          >
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} photograph`}
                              className="h-full w-full object-cover"
                            />
                          </Link>

                          <div className="flex flex-col justify-between p-4 sm:p-5">
                            <div>
                              <div className="flex flex-wrap items-center justify-between gap-2">
                                <span className={`module-num ${meta.tone}`}>
                                  {meta.label}
                                </span>

                                <div className="flex items-center gap-2">
                                  <CourseDoneCounter
                                    courseId={course.id}
                                    readyModuleIds={readyIds}
                                  />
                                  <span className="tag live">
                                    {readyModules.length}/{course.totalChapters} READY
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

                              <p className="mt-1 max-w-2xl text-xs leading-relaxed text-[var(--fg2)] sm:text-[13px]">
                                {course.description}
                              </p>

                              {visibleModules.length > 0 && (
                                <div className="mt-3 grid gap-1.5 sm:grid-cols-3">
                                  {visibleModules.map((mod) => (
                                    <ChapterPreviewRow
                                      key={mod.moduleId}
                                      courseId={course.id}
                                      mod={mod}
                                      isDone={Boolean(
                                        completedMap[
                                          moduleStorageKey(course.id, mod.moduleId)
                                        ]
                                      )}
                                      bordered
                                    />
                                  ))}
                                </div>
                              )}
                            </div>

                            <div
                              className="mt-4 flex flex-wrap items-center justify-between gap-2 border-t pt-3"
                              style={{ borderColor: "var(--divider)" }}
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
                                      Show fewer chapters
                                    </>
                                  ) : (
                                    <>
                                      <ChevronDown className="h-3.5 w-3.5" />
                                      View all {matchingModules.length} chapters
                                    </>
                                  )}
                                </button>
                              ) : (
                                <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
                                  {readyModules.length} ready module(s)
                                </span>
                              )}

                              <Link
                                href={`/courses/${course.id}`}
                                className="btn-primary-dark h-8 px-3 text-xs"
                              >
                                <span>Open in Workbench</span>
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
                        className="glass-panel flex h-full flex-col justify-between overflow-hidden rounded-xl border"
                        style={{ borderColor: "var(--border)" }}
                      >
                        <div>
                          <Link
                            href={`/courses/${course.id}`}
                            className="relative block border-b"
                            style={{ borderColor: "var(--divider)" }}
                          >
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} photograph`}
                              className="aspect-[16/10] w-full object-cover transition-transform duration-300 hover:scale-[1.03]"
                            />
                            <span
                              className={`module-num absolute left-3 top-3 shadow-sm ${meta.tone}`}
                            >
                              {meta.label}
                            </span>
                            <span className="tag live absolute right-3 top-3 shadow-sm">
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
                              {visibleModules.map((mod) => (
                                <ChapterPreviewRow
                                  key={mod.moduleId}
                                  courseId={course.id}
                                  mod={mod}
                                  isDone={Boolean(
                                    completedMap[
                                      moduleStorageKey(course.id, mod.moduleId)
                                    ]
                                  )}
                                />
                              ))}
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
                                  View all chapters
                                </>
                              )}
                            </button>
                          ) : (
                            <span className="font-mono-tech truncate text-[11px] text-[var(--fg3)]">
                              {readyModules.length} ready
                            </span>
                          )}

                          <Link
                            href={`/courses/${course.id}`}
                            className="btn-primary-dark h-7 shrink-0 px-2.5 text-[11px]"
                          >
                            <span>Open in Workbench</span>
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

        {/* Collapsed Upcoming Roadmap for Unbuilt / 0-Ready Courses */}
        {matchingUpcoming.length > 0 && (
          <div
            id="upcoming"
            className="glass-panel scroll-mt-24 overflow-hidden rounded-xl border"
            style={{ borderColor: "var(--border)" }}
          >
            <button
              type="button"
              onClick={() => setUpcomingOpen((prev) => !prev)}
              aria-expanded={upcomingOpen || q.length > 0}
              className="flex w-full items-center justify-between gap-3 px-4 py-3 text-left transition-colors hover:bg-[var(--hover)]"
            >
              <div className="flex flex-wrap items-center gap-2.5">
                <Layers className="h-4 w-4 text-[var(--fg2)]" />
                <span className="font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--ink-900)]">
                  Upcoming Roadmap
                </span>
                <span className="tag">
                  {matchingUpcoming.length} COURSES · {totalUpcomingChapters} QUEUED CHAPTERS
                </span>
              </div>

              <span className="font-mono-tech inline-flex items-center gap-1 text-[11px] font-bold text-[var(--blue)]">
                {upcomingOpen || q.length > 0 ? (
                  <>
                    Hide <ChevronUp className="h-3.5 w-3.5" />
                  </>
                ) : (
                  <>
                    Preview roadmap <ChevronDown className="h-3.5 w-3.5" />
                  </>
                )}
              </span>
            </button>

            {(upcomingOpen || q.length > 0) && (
              <div
                className="grid grid-cols-1 gap-3 border-t p-4 sm:grid-cols-2 lg:grid-cols-4"
                style={{
                  borderColor: "var(--divider)",
                  backgroundColor: "var(--elevated)",
                }}
              >
                {matchingUpcoming.map((course) => (
                  <div
                    key={course.id}
                    className="flex flex-col justify-between gap-2 rounded-lg border p-3"
                    style={{
                      borderColor: "var(--divider)",
                      backgroundColor: "var(--surface)",
                    }}
                  >
                    <div className="space-y-1">
                      <div className="flex items-center justify-between gap-1.5">
                        <span className="font-mono-tech text-[10px] font-bold uppercase tracking-wider text-[var(--fg3)]">
                          {course.levelLabel}
                        </span>
                        <span className="font-mono-tech text-[10px] text-[var(--fg3)]">
                          0/{course.totalChapters} ready
                        </span>
                      </div>
                      <h4 className="font-mono-tech text-xs font-bold leading-snug text-[var(--ink-900)]">
                        {course.title}
                      </h4>
                      <p className="line-clamp-2 text-[11px] leading-snug text-[var(--fg2)]">
                        {course.description}
                      </p>
                    </div>

                    <Link
                      href={`/courses/${course.id}`}
                      className="font-mono-tech inline-flex items-center gap-1 text-[11px] font-bold text-[var(--blue)] hover:underline"
                    >
                      Inspect syllabus <ArrowRight className="h-3 w-3" />
                    </Link>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </section>

      {/* 3. Quick Daily Drills Strip Linking to 3 Live Interactive Exercises */}
      {dailyDrills.length > 0 && (
        <section id="drills" className="scroll-mt-20">
          <div className="section-head">
            <h2>
              <Sparkles className="h-4 w-4 text-[var(--blue)]" />
              Quick Daily Drills · Featured Study Lines
            </h2>
            <span>3 INTERACTIVE BOARD EXERCISES</span>
          </div>

          <div className="grid grid-cols-1 gap-3.5 md:grid-cols-3">
            {dailyDrills.map((drill) => (
              <article
                key={drill.id}
                className="glass-panel flex h-full flex-col justify-between overflow-hidden rounded-xl border transition-colors hover:border-[var(--border-strong)]"
                style={{ borderColor: "var(--border)" }}
              >
                <div className="space-y-2 p-4">
                  <div className="flex items-center justify-between gap-2">
                    <span className={`module-num ${drill.badgeTone}`}>
                      {drill.badge}
                    </span>
                  </div>

                  <p className="font-mono-tech truncate text-[10.5px] font-bold uppercase tracking-wider text-[var(--fg3)]">
                    {drill.courseLabel}
                  </p>

                  <h3 className="font-mono-tech text-sm font-bold leading-snug text-[var(--ink-900)]">
                    <Link
                      href={drill.href}
                      className="text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline"
                    >
                      {drill.title}
                    </Link>
                  </h3>

                  <p className="text-xs leading-relaxed text-[var(--fg2)]">
                    {drill.focus}
                  </p>
                </div>

                <div
                  className="border-t px-4 py-2.5"
                  style={{
                    borderColor: "var(--divider)",
                    backgroundColor: "var(--sidebar)",
                  }}
                >
                  <Link
                    href={drill.href}
                    className="font-mono-tech inline-flex items-center gap-1 text-xs font-bold text-[var(--blue)] hover:underline"
                  >
                    {drill.cta}
                  </Link>
                </div>
              </article>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
