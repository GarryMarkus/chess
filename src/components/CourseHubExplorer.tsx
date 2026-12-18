"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight, ChevronDown, ChevronUp, Search } from "lucide-react";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { CourseInfo, ModuleSummary } from "@/lib/types";

type ActiveLevelFilter = "all" | "intermediate" | "upper_intermediate" | "advanced";

const LEVEL_SECTIONS: {
  id: Exclude<ActiveLevelFilter, "all">;
  heading: string;
  hint?: string;
}[] = [
  {
    id: "intermediate",
    heading: "LEVEL 02 / INTERMEDIATE",
    hint: "Recommended starting point",
  },
  {
    id: "upper_intermediate",
    heading: "LEVEL 03 / UPPER INTERMEDIATE",
  },
  {
    id: "advanced",
    heading: "LEVEL 04 / ADVANCED",
  },
];

const SHORT_SUMMARIES: Record<string, string> = {
  "core-tactical-motifs": "Hanging pieces, forks, pins, skewers & checkmates",
  "essential-endgame-studies": "123 key positions for pawn, rook & piece endings",
  "move-by-move-master-games": "Classical games explained move by move",
  "structured-fundamentals-1": "Mating motifs, principles, outposts & combinations",
  "deep-calculation-training": "Dynamic evaluation & candidate-move calculation",
};

interface DailyDrillSpec {
  id: string;
  category: string;
  title: string;
  href: string;
}

/**
 * Picks 3 concrete interactive study shortcuts strictly from live ready modules.
 */
function buildDailyDrills(courses: CourseInfo[]): DailyDrillSpec[] {
  const drills: DailyDrillSpec[] = [];

  const tactics = courses.find((c) => c.id === "core-tactical-motifs");
  const forkMod =
    tactics?.modules.find((m) => m.moduleId === "Chapter05_Forks" && m.isReady) ||
    tactics?.modules.find((m) => m.isReady);
  if (tactics && forkMod) {
    drills.push({
      id: "drill-fork",
      category: "Tactic · Knight Fork",
      title: forkMod.title,
      href: `/courses/${tactics.id}/${forkMod.moduleId}`,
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
      category: "Endgame · Opposition",
      title: endMod.title,
      href: `/courses/${endgames.id}/${endMod.moduleId}`,
    });
  }

  const games = courses.find((c) => c.id === "move-by-move-master-games");
  const firstGame =
    games?.modules.find((m) => m.isReady && /Game\d+/i.test(m.moduleId)) ||
    games?.modules.find((m) => m.isReady);
  if (games && firstGame) {
    drills.push({
      id: "drill-game",
      category: "Master Game · Move by Move",
      title: firstGame.title,
      href: `/courses/${games.id}/${firstGame.moduleId}`,
    });
  }

  return drills;
}

function formatModuleCountLabel(course: CourseInfo, readyCount: number, doneCount: number): string {
  if (doneCount > 0) return `${doneCount}/${readyCount} done`;
  if (course.id === "essential-endgame-studies") return "123 studies";
  if (course.id === "move-by-move-master-games") return `${readyCount} games`;
  return `${readyCount} ${readyCount === 1 ? "module" : "modules"}`;
}

function ExpandedChapterList({
  courseId,
  modules,
  completedMap,
}: {
  courseId: string;
  modules: ModuleSummary[];
  completedMap: Record<string, boolean>;
}) {
  return (
    <div
      className="grid grid-cols-1 gap-1.5 border-t px-4 py-3 sm:grid-cols-2"
      style={{
        borderColor: "var(--divider)",
        backgroundColor: "rgba(8, 10, 18, 0.45)",
      }}
    >
      {modules.map((mod) => {
        const cleanTitle = mod.title.replace(/^Chapter\s+\d+:\s*/i, "");
        const num = String(mod.order + 1).padStart(2, "0");
        const isDone = Boolean(completedMap[moduleStorageKey(courseId, mod.moduleId)]);

        if (!mod.isReady) {
          return (
            <div
              key={mod.moduleId}
              className="flex items-center justify-between gap-2 rounded-md px-2.5 py-1.5 font-mono-tech text-[11px] text-[var(--fg3)] opacity-60"
            >
              <span className="truncate">
                {num} · {cleanTitle}
              </span>
              <span className="shrink-0 text-[9.5px]">SOON</span>
            </div>
          );
        }

        return (
          <Link
            key={mod.moduleId}
            href={`/courses/${courseId}/${mod.moduleId}`}
            className="flex items-center justify-between gap-2 rounded-md px-2.5 py-1.5 font-mono-tech text-[11px] text-[var(--fg1)] transition-colors hover:bg-[var(--hover)] hover:text-[var(--ink-900)] hover:no-underline"
          >
            <span className="truncate">
              <span className={isDone ? "text-[var(--green)]" : "text-[var(--fg3)]"}>
                {isDone ? "✓ " : `${num} · `}
              </span>
              {cleanTitle}
            </span>
            <ArrowRight className="h-3 w-3 shrink-0 text-[var(--fg3)]" />
          </Link>
        );
      })}
    </div>
  );
}

export function CourseHubExplorer({ courses }: { courses: CourseInfo[] }) {
  const [activeLevel, setActiveLevel] = useState<ActiveLevelFilter>("all");
  const [searchQuery, setSearchQuery] = useState("");
  const [completedMap, setCompletedMap] = useState<Record<string, boolean>>({});
  const [expandedCourses, setExpandedCourses] = useState<Record<string, boolean>>({});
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

  const activeCourses = useMemo(
    () => courses.filter((c) => c.modules.some((m) => m.isReady)),
    [courses]
  );

  const upcomingCourses = useMemo(
    () => courses.filter((c) => !c.modules.some((m) => m.isReady)),
    [courses]
  );

  const dailyDrills = useMemo(() => buildDailyDrills(courses), [courses]);

  const filterTabs: { id: ActiveLevelFilter; label: string }[] = [
    { id: "all", label: "All Levels" },
    { id: "intermediate", label: "Intermediate" },
    { id: "upper_intermediate", label: "Upper Intermediate" },
    { id: "advanced", label: "Advanced" },
  ];

  // Assign stable sequential display index (01..05) across live courses
  const courseStepMap = useMemo(() => {
    const map = new Map<string, string>();
    let n = 1;
    for (const sec of LEVEL_SECTIONS) {
      for (const c of activeCourses) {
        if (c.level === sec.id) {
          map.set(c.id, String(n++).padStart(2, "0"));
        }
      }
    }
    return map;
  }, [activeCourses]);

  const matchingActiveSections = useMemo(() => {
    return LEVEL_SECTIONS.map((section) => {
      if (activeLevel !== "all" && activeLevel !== section.id) return null;

      const matchingCourses = activeCourses
        .filter((c) => c.level === section.id)
        .map((course) => {
          const headerMatch =
            !q ||
            `${course.title} ${course.levelLabel} ${course.description} ${course.repertoire || ""} ${course.type}`
              .toLowerCase()
              .includes(q);

          const matchingModules = course.modules.filter((m) => {
            if (!q || headerMatch) return true;
            return `${m.title} ${m.moduleId} ${m.kind}`.toLowerCase().includes(q);
          });

          if (matchingModules.length === 0) return null;
          return { course, matchingModules };
        })
        .filter((entry): entry is NonNullable<typeof entry> => entry !== null);

      if (matchingCourses.length === 0) return null;
      return { section, matchingCourses };
    }).filter((entry): entry is NonNullable<typeof entry> => entry !== null);
  }, [activeCourses, activeLevel, q]);

  const matchingUpcoming = useMemo(() => {
    return upcomingCourses.filter((course) => {
      if (!q) return true;
      return `${course.title} ${course.levelLabel} ${course.description} ${course.repertoire || ""} ${course.modules.map((m) => m.title).join(" ")}`
        .toLowerCase()
        .includes(q);
    });
  }, [upcomingCourses, q]);

  return (
    <div className="mx-auto max-w-[820px] space-y-12">
      {/* 1. Calm, Scannable Curriculum Index */}
      <section id="curriculum" className="scroll-mt-20 space-y-5">
        <div className="flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <h2 className="font-mono-tech text-lg font-bold tracking-tight text-[var(--ink-900)]">
              Curriculum Index
            </h2>
            <p className="mt-0.5 text-xs text-[var(--fg2)]">
              Choose a course below to open the workbench, or search any chapter.
            </p>
          </div>

          <div className="relative w-full sm:w-64">
            <Search
              aria-hidden="true"
              className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-[var(--fg3)]"
            />
            <input
              id="course-search"
              className="search-input h-9 text-xs"
              style={{ paddingLeft: "2.1rem" }}
              type="search"
              placeholder="Search chapters..."
              aria-label="Search curriculum topics and chapters"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </div>

        {/* Simple Level Filter Tabs */}
        <div
          className="track-filter-row"
          style={{ marginBottom: 0 }}
          role="tablist"
          aria-label="Filter curriculum by skill level"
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

        {/* Empty State */}
        {matchingActiveSections.length === 0 && matchingUpcoming.length === 0 && (
          <div
            className="glass-panel flex flex-col items-center justify-center gap-2 rounded-xl border p-8 text-center"
            style={{ borderColor: "var(--border)" }}
          >
            <p className="font-mono-tech text-xs font-bold text-[var(--ink-900)]">
              No matching courses or chapters for &ldquo;{searchQuery.trim()}&rdquo;
            </p>
            <button
              type="button"
              onClick={() => {
                setSearchQuery("");
                setActiveLevel("all");
              }}
              className="btn-secondary h-8 px-3 text-xs"
            >
              Reset filters
            </button>
          </div>
        )}

        {/* Guided Tier Lists — Single Primary Action Per Row */}
        <div className="space-y-6">
          {matchingActiveSections.map(({ section, matchingCourses }) => (
            <div key={section.id} className="space-y-2">
              <div className="flex items-center justify-between gap-2 px-1">
                <span className="font-mono-tech text-[11px] font-bold uppercase tracking-wider text-[var(--blue)]">
                  {section.heading}
                </span>
                {section.hint && (
                  <span className="font-mono-tech text-[10.5px] text-[var(--fg3)]">
                    {section.hint}
                  </span>
                )}
              </div>

              <div
                className="glass-panel divide-y divide-[var(--divider)] overflow-hidden rounded-xl border"
                style={{ borderColor: "var(--border)" }}
              >
                {matchingCourses.map(({ course, matchingModules }) => {
                  const readyModules = course.modules.filter((m) => m.isReady);
                  const doneCount = readyModules.filter(
                    (m) => completedMap[moduleStorageKey(course.id, m.moduleId)]
                  ).length;
                  const stepNum = courseStepMap.get(course.id) || "00";
                  const summary = SHORT_SUMMARIES[course.id] || course.description;
                  const countLabel = formatModuleCountLabel(
                    course,
                    readyModules.length,
                    doneCount
                  );
                  const canExpand = readyModules.length > 1;
                  const isExpanded =
                    q.length > 0 || Boolean(expandedCourses[course.id]);

                  return (
                    <div key={course.id}>
                      <div className="flex items-center gap-2 pr-3 transition-colors hover:bg-white/[0.03]">
                        {/* Primary Single Clickable Row -> Opens Course Workbench */}
                        <Link
                          href={`/courses/${course.id}`}
                          className="group flex min-w-0 flex-1 items-center gap-3.5 px-4 py-3.5 hover:no-underline sm:gap-4 sm:py-4"
                        >
                          <span className="font-mono-tech w-6 shrink-0 text-xs font-bold text-[var(--fg3)] group-hover:text-[var(--blue)]">
                            {stepNum}
                          </span>

                          <div className="min-w-0 flex-1">
                            <div className="font-mono-tech truncate text-sm font-bold text-[var(--ink-900)] group-hover:text-[var(--blue)] sm:text-[15px]">
                              {course.title}
                            </div>
                            <p className="mt-0.5 truncate text-xs text-[var(--fg2)]">
                              {summary}
                            </p>
                          </div>

                          <div className="flex shrink-0 items-center gap-3">
                            <span
                              className={`hidden font-mono-tech text-[11px] sm:inline ${
                                doneCount > 0
                                  ? "font-bold text-[var(--green)]"
                                  : "text-[var(--fg3)]"
                              }`}
                            >
                              {countLabel}
                            </span>
                            <ArrowRight className="h-4 w-4 text-[var(--fg3)] transition-transform group-hover:translate-x-0.5 group-hover:text-[var(--blue)]" />
                          </div>
                        </Link>

                        {/* Optional Quiet Chapter Preview Toggle */}
                        {canExpand && q.length === 0 && (
                          <button
                            type="button"
                            onClick={() =>
                              setExpandedCourses((prev) => ({
                                ...prev,
                                [course.id]: !isExpanded,
                              }))
                            }
                            aria-expanded={isExpanded}
                            aria-label={`${isExpanded ? "Hide" : "Preview"} chapters for ${course.title}`}
                            title={isExpanded ? "Hide chapters" : "Preview chapters"}
                            className="flex h-8 w-8 shrink-0 items-center justify-center rounded-md border border-transparent text-[var(--fg3)] transition-colors hover:border-[var(--border)] hover:bg-[var(--hover)] hover:text-[var(--ink-900)]"
                          >
                            {isExpanded ? (
                              <ChevronUp className="h-4 w-4" />
                            ) : (
                              <ChevronDown className="h-4 w-4" />
                            )}
                          </button>
                        )}
                      </div>

                      {isExpanded && (
                        <ExpandedChapterList
                          courseId={course.id}
                          modules={matchingModules}
                          completedMap={completedMap}
                        />
                      )}
                    </div>
                  );
                })}
              </div>
            </div>
          ))}
        </div>

        {/* Quiet Collapsed Disclosure for Upcoming Courses */}
        {matchingUpcoming.length > 0 && (
          <div id="upcoming" className="scroll-mt-24 pt-1">
            <button
              type="button"
              onClick={() => setUpcomingOpen((prev) => !prev)}
              aria-expanded={upcomingOpen || q.length > 0}
              className="flex w-full items-center justify-between gap-3 rounded-lg border px-3.5 py-2.5 text-left font-mono-tech text-xs transition-colors hover:border-[var(--border-strong)] hover:bg-white/[0.03]"
              style={{ borderColor: "var(--divider)" }}
            >
              <span className="text-[var(--fg3)]">
                Upcoming Roadmap · {matchingUpcoming.length} planned courses
              </span>
              <span className="inline-flex shrink-0 items-center gap-1 font-bold text-[var(--fg2)]">
                {upcomingOpen || q.length > 0 ? (
                  <>
                    Hide <ChevronUp className="h-3.5 w-3.5" />
                  </>
                ) : (
                  <>
                    Show <ChevronDown className="h-3.5 w-3.5" />
                  </>
                )}
              </span>
            </button>

            {(upcomingOpen || q.length > 0) && (
              <div
                className="glass-panel mt-2 grid grid-cols-1 divide-y divide-[var(--divider)] overflow-hidden rounded-xl border sm:grid-cols-2 sm:divide-y-0"
                style={{ borderColor: "var(--border)" }}
              >
                {matchingUpcoming.map((course) => (
                  <Link
                    key={course.id}
                    href={`/courses/${course.id}`}
                    className="flex items-center justify-between gap-3 px-4 py-3 transition-colors hover:bg-white/[0.03] hover:no-underline"
                  >
                    <div className="min-w-0">
                      <div className="font-mono-tech text-[10px] uppercase tracking-wider text-[var(--fg3)]">
                        {course.levelLabel}
                        {course.totalChapters > 0
                          ? ` · ${course.totalChapters} planned`
                          : " · Empty"}
                      </div>
                      <div className="font-mono-tech truncate text-xs font-bold text-[var(--fg1)]">
                        {course.title}
                      </div>
                    </div>
                    <ArrowRight className="h-3.5 w-3.5 shrink-0 text-[var(--fg3)]" />
                  </Link>
                ))}
              </div>
            )}
          </div>
        )}
      </section>

      {/* 2. Quiet 3-Shortcut Quick Start Strip */}
      {dailyDrills.length > 0 && (
        <section id="practice" className="scroll-mt-20 space-y-2.5">
          <div className="flex items-baseline justify-between gap-2 px-1">
            <h2 className="font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--fg2)]">
              Quick Study Drills
            </h2>
            <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
              Jump straight to a position
            </span>
          </div>

          <div
            className="glass-panel grid grid-cols-1 divide-y divide-[var(--divider)] overflow-hidden rounded-xl border md:grid-cols-3 md:divide-x md:divide-y-0"
            style={{ borderColor: "var(--border)" }}
          >
            {dailyDrills.map((drill) => (
              <Link
                key={drill.id}
                href={drill.href}
                className="group flex flex-col justify-between gap-1.5 px-4 py-3.5 transition-colors hover:bg-white/[0.03] hover:no-underline"
              >
                <span className="font-mono-tech text-[10.5px] font-bold uppercase tracking-wider text-[var(--blue)]">
                  {drill.category}
                </span>
                <div className="flex items-center justify-between gap-2">
                  <span className="font-mono-tech truncate text-xs font-bold text-[var(--ink-900)] group-hover:text-[var(--blue)]">
                    {drill.title}
                  </span>
                  <ArrowRight className="h-3.5 w-3.5 shrink-0 text-[var(--fg3)] transition-transform group-hover:translate-x-0.5 group-hover:text-[var(--blue)]" />
                </div>
              </Link>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
