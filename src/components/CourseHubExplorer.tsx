"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight, ChevronDown, ChevronUp, Layers, Search } from "lucide-react";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { CourseInfo, CourseLevel, CourseType, ModuleSummary } from "@/lib/types";
import { CourseDoneCounter } from "@/components/CheckpointMeter";

type ActiveLevelFilter = "all" | "intermediate" | "upper_intermediate" | "advanced";

const LEVEL_SECTIONS: {
  id: Exclude<ActiveLevelFilter, "all">;
  label: string;
  heading: string;
}[] = [
  {
    id: "intermediate",
    label: "Intermediate",
    heading: "LEVEL 02 / INTERMEDIATE",
  },
  {
    id: "upper_intermediate",
    label: "Upper Intermediate",
    heading: "LEVEL 03 / UPPER INTERMEDIATE",
  },
  {
    id: "advanced",
    label: "Advanced",
    heading: "LEVEL 04 / ADVANCED",
  },
];

const TYPE_META: Record<CourseType, { label: string; tone: string }> = {
  fundamentals: { label: "FUNDAMENTALS", tone: "rose" },
  game_collection: { label: "MASTER GAMES", tone: "sage" },
  endgames: { label: "ENDGAMES", tone: "" },
  calculation: { label: "CALCULATION", tone: "kraft" },
  opening_repertoire: { label: "OPENINGS", tone: "muted" },
};

interface DailyDrillSpec {
  id: string;
  badge: string;
  badgeTone: string;
  title: string;
  subtitle: string;
  href: string;
  cta: string;
}

/**
 * Selects concrete live study drills across tactics, endgames, and master games
 * using only real ready modules loaded from disk.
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
      badge: "TACTIC · KNIGHT FORK",
      badgeTone: "rose",
      title: forkMod.title,
      subtitle: "Double attacks & tactical coordination",
      href: `/courses/${tactics.id}/${forkMod.moduleId}`,
      cta: "Solve",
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
      title: endMod.title,
      subtitle: "Key squares & pawn breakthroughs",
      href: `/courses/${endgames.id}/${endMod.moduleId}`,
      cta: "Drill",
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
      title: firstGame.title,
      subtitle: "Move-by-move plans & piece activity",
      href: `/courses/${games.id}/${firstGame.moduleId}`,
      cta: "Study",
    });
  }

  return drills;
}

/**
 * Selects up to 3 relevant preview chapters, prioritizing ready uncompleted modules first,
 * then completed modules, then queued chapters.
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

function ChapterEntry({
  courseId,
  mod,
  isDone,
  compactPill,
}: {
  courseId: string;
  mod: ModuleSummary;
  isDone: boolean;
  compactPill?: boolean;
}) {
  const cleanTitle = mod.title.replace(/^Chapter\s+\d+:\s*/i, "");
  const code = isDone ? "DONE" : String(mod.order + 1).padStart(2, "0");

  if (!mod.isReady) {
    return (
      <span
        className={`inline-flex items-center justify-between gap-2 rounded-md border px-2.5 py-1 font-mono-tech text-[11px] opacity-55 ${
          compactPill ? "max-w-[230px]" : "w-full"
        }`}
        style={{
          borderColor: "var(--divider)",
          backgroundColor: "var(--elevated)",
        }}
      >
        <span className="truncate text-[var(--fg2)]">
          {code} · {cleanTitle}
        </span>
        <span className="shrink-0 text-[9.5px] text-[var(--fg3)]">QUEUED</span>
      </span>
    );
  }

  return (
    <Link
      href={`/courses/${courseId}/${mod.moduleId}`}
      className={`inline-flex items-center justify-between gap-2 rounded-md border px-2.5 py-1 font-mono-tech text-[11px] transition-colors hover:border-[var(--border-strong)] hover:bg-[var(--hover)] hover:no-underline ${
        compactPill ? "max-w-[250px]" : "w-full"
      }`}
      style={{
        borderColor: "var(--divider)",
        backgroundColor: "var(--elevated)",
      }}
    >
      <span className="flex min-w-0 items-center gap-1.5">
        <span
          className={`lesson-day-code${isDone ? " done" : ""}`}
          style={{ fontSize: "0.62rem", padding: "0.05rem 0.34rem" }}
        >
          {code}
        </span>
        <span className="truncate font-bold text-[var(--fg1)]">{cleanTitle}</span>
      </span>
      {!compactPill && (
        <span className="shrink-0 text-[10px] font-bold text-[var(--blue)]">
          Open -&gt;
        </span>
      )}
    </Link>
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
    () =>
      activeCourses.reduce(
        (sum, c) => sum + c.modules.filter((m) => m.isReady).length,
        0
      ),
    [activeCourses]
  );

  const totalUpcomingChapters = useMemo(
    () => upcomingCourses.reduce((sum, c) => sum + c.totalChapters, 0),
    [upcomingCourses]
  );

  const dailyDrills = useMemo(() => buildDailyDrills(courses), [courses]);

  const filterTabs: { id: ActiveLevelFilter; label: string; count: number }[] = useMemo(
    () => [
      { id: "all", label: "All", count: totalLiveModules },
      {
        id: "intermediate",
        label: "Intermediate",
        count: liveCountByLevel.intermediate,
      },
      {
        id: "upper_intermediate",
        label: "Upper Intermediate",
        count: liveCountByLevel.upper_intermediate,
      },
      {
        id: "advanced",
        label: "Advanced",
        count: liveCountByLevel.advanced,
      },
    ],
    [totalLiveModules, liveCountByLevel]
  );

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
      return {
        section,
        matchingCourses,
        sectionReadyCount: matchingCourses.reduce(
          (sum, entry) =>
            sum + entry.course.modules.filter((m) => m.isReady).length,
          0
        ),
      };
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
    <div className="mx-auto max-w-[920px] space-y-10">
      {/* 1. Text-First Curriculum Directory */}
      <section id="curriculum" className="scroll-mt-20 space-y-5">
        <div className="flex flex-col gap-3 md:flex-row md:items-end md:justify-between">
          <div>
            <h2 className="font-mono-tech text-base font-bold tracking-tight text-[var(--ink-900)]">
              Curriculum Index
            </h2>
            <p className="font-mono-tech mt-0.5 text-xs text-[var(--fg3)]">
              {totalLiveModules} interactive modules across {activeCourses.length} active courses
            </p>
          </div>

          <div className="relative w-full md:max-w-xs">
            <Search
              aria-hidden="true"
              className="pointer-events-none absolute left-3 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-[var(--fg3)]"
            />
            <input
              id="course-search"
              className="search-input"
              style={{ paddingLeft: "2rem" }}
              type="search"
              placeholder="Filter topics or chapters..."
              aria-label="Filter curriculum topics and chapters"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
            />
          </div>
        </div>

        {/* Single-Row Tier Filter Pills with Live Counts */}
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
              <span>{tab.label}</span>
              <span className="ml-1.5 opacity-65">({tab.count})</span>
            </button>
          ))}
        </div>

        {/* Empty State */}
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

        {/* Active Level Sections (Clean Monospace Rows inside Single Unified Glass Panels) */}
        <div className="space-y-6">
          {matchingActiveSections.map(
            ({ section, matchingCourses, sectionReadyCount }) => (
              <div key={section.id} className="space-y-2.5">
                <div className="flex items-baseline justify-between gap-2 px-1">
                  <span className="font-mono-tech text-[11px] font-bold uppercase tracking-wider text-[var(--blue)]">
                    {section.heading}
                  </span>
                  <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
                    {sectionReadyCount}{" "}
                    {sectionReadyCount === 1 ? "live module" : "live modules"}
                  </span>
                </div>

                <div
                  className="glass-panel divide-y divide-[var(--divider)] overflow-hidden rounded-xl border"
                  style={{ borderColor: "var(--border)" }}
                >
                  {matchingCourses.map(({ course, matchingModules }) => {
                    const readyModules = course.modules.filter((m) => m.isReady);
                    const readyIds = readyModules.map((m) => m.moduleId);
                    const meta = TYPE_META[course.type];
                    const isExpanded =
                      q.length > 0 || Boolean(expandedCourses[course.id]);
                    const visibleModules = selectPreviewModules(
                      matchingModules,
                      course.id,
                      completedMap,
                      isExpanded
                    );

                    return (
                      <article
                        key={course.id}
                        className="p-4 transition-colors hover:bg-white/[0.02]"
                        style={{ borderColor: "var(--divider)" }}
                      >
                        <div className="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
                          <div className="min-w-0 space-y-1">
                            <div className="flex flex-wrap items-center gap-2">
                              <span className={`module-num ${meta.tone}`}>
                                {meta.label}
                              </span>
                              <span className="tag live">
                                {readyModules.length}/{course.totalChapters} READY
                              </span>
                              <CourseDoneCounter
                                courseId={course.id}
                                readyModuleIds={readyIds}
                              />
                            </div>

                            <h3 className="font-mono-tech pt-0.5 text-[15px] font-bold text-[var(--ink-900)]">
                              <Link
                                href={`/courses/${course.id}`}
                                className="text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline"
                              >
                                {course.title}
                              </Link>
                            </h3>

                            <p className="max-w-2xl text-xs leading-relaxed text-[var(--fg2)]">
                              {course.description}
                            </p>
                          </div>

                          <div className="flex shrink-0 items-center gap-2 pt-0.5">
                            <Link
                              href={`/courses/${course.id}`}
                              className="btn-primary-dark h-8 px-3 text-xs"
                            >
                              <span>Open Workbench</span>
                              <ArrowRight className="h-3.5 w-3.5" />
                            </Link>
                          </div>
                        </div>

                        {/* Inline 3-Chapter Quick Pills or Expanded Chapter Index Grid */}
                        <div className="mt-3">
                          {isExpanded ? (
                            <div className="grid grid-cols-1 gap-1.5 sm:grid-cols-2 lg:grid-cols-3">
                              {visibleModules.map((mod) => (
                                <ChapterEntry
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
                          ) : (
                            <div className="flex flex-wrap items-center gap-1.5">
                              {visibleModules.map((mod) => (
                                <ChapterEntry
                                  key={mod.moduleId}
                                  courseId={course.id}
                                  mod={mod}
                                  isDone={Boolean(
                                    completedMap[
                                      moduleStorageKey(course.id, mod.moduleId)
                                    ]
                                  )}
                                  compactPill
                                />
                              ))}

                              {matchingModules.length > 3 && (
                                <button
                                  type="button"
                                  onClick={() =>
                                    setExpandedCourses((prev) => ({
                                      ...prev,
                                      [course.id]: true,
                                    }))
                                  }
                                  className="font-mono-tech inline-flex items-center gap-1 rounded-md border px-2.5 py-1 text-[11px] font-bold text-[var(--fg2)] transition-colors hover:border-[var(--border-strong)] hover:text-[var(--ink-900)]"
                                  style={{ borderColor: "var(--divider)" }}
                                >
                                  <span>+{matchingModules.length - 3} chapters</span>
                                  <ChevronDown className="h-3 w-3" />
                                </button>
                              )}
                            </div>
                          )}

                          {isExpanded &&
                            matchingModules.length > 3 &&
                            q.length === 0 && (
                              <div className="mt-2.5">
                                <button
                                  type="button"
                                  onClick={() =>
                                    setExpandedCourses((prev) => ({
                                      ...prev,
                                      [course.id]: false,
                                    }))
                                  }
                                  className="font-mono-tech inline-flex items-center gap-1 text-[11px] font-bold text-[var(--fg2)] hover:text-[var(--ink-900)]"
                                >
                                  <ChevronUp className="h-3.5 w-3.5" />
                                  Show fewer chapters
                                </button>
                              </div>
                            )}
                        </div>
                      </article>
                    );
                  })}
                </div>
              </div>
            )
          )}
        </div>

        {/* Quiet Collapsed Disclosure for Upcoming / Unbuilt Tracks */}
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
              className="flex w-full items-center justify-between gap-3 px-4 py-2.5 text-left transition-colors hover:bg-[var(--hover)]"
            >
              <div className="flex flex-wrap items-center gap-2 font-mono-tech text-xs">
                <Layers className="h-3.5 w-3.5 text-[var(--fg3)]" />
                <span className="font-bold text-[var(--fg2)]">
                  Upcoming Roadmap
                </span>
                <span className="text-[var(--fg3)]">
                  · {matchingUpcoming.length} queued courses · {totalUpcomingChapters} planned chapters
                </span>
              </div>

              <span className="font-mono-tech inline-flex shrink-0 items-center gap-1 text-[11px] font-bold text-[var(--blue)]">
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
                className="grid grid-cols-1 gap-2 border-t p-3 sm:grid-cols-2"
                style={{
                  borderColor: "var(--divider)",
                  backgroundColor: "var(--elevated)",
                }}
              >
                {matchingUpcoming.map((course) => (
                  <Link
                    key={course.id}
                    href={`/courses/${course.id}`}
                    className="flex items-center justify-between gap-3 rounded-lg border px-3 py-2 transition-colors hover:border-[var(--border-strong)] hover:bg-[var(--hover)] hover:no-underline"
                    style={{
                      borderColor: "var(--divider)",
                      backgroundColor: "var(--surface)",
                    }}
                  >
                    <div className="min-w-0">
                      <div className="font-mono-tech text-[10px] uppercase tracking-wider text-[var(--fg3)]">
                        {course.levelLabel} · 0/{course.totalChapters} ready
                      </div>
                      <div className="font-mono-tech truncate text-xs font-bold text-[var(--ink-900)]">
                        {course.title}
                      </div>
                    </div>
                    <ArrowRight className="h-3.5 w-3.5 shrink-0 text-[var(--blue)]" />
                  </Link>
                ))}
              </div>
            )}
          </div>
        )}
      </section>

      {/* 2. Quick Practice Drills Strip (Single Unified Split Bar) */}
      {dailyDrills.length > 0 && (
        <section id="practice" className="scroll-mt-20 space-y-2.5">
          <div className="flex items-baseline justify-between gap-2 px-1">
            <h2 className="font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--fg2)]">
              Quick Study Drills
            </h2>
            <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
              Direct board exercises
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
                className="group flex flex-col justify-between gap-2 p-3.5 transition-colors hover:bg-[var(--hover)] hover:no-underline"
                style={{ borderColor: "var(--divider)" }}
              >
                <div className="space-y-1">
                  <span className={`module-num ${drill.badgeTone}`}>
                    {drill.badge}
                  </span>
                  <div className="font-mono-tech pt-0.5 text-xs font-bold text-[var(--ink-900)] group-hover:text-[var(--blue)]">
                    {drill.title}
                  </div>
                  <p className="text-[11px] text-[var(--fg2)]">{drill.subtitle}</p>
                </div>

                <span className="font-mono-tech inline-flex items-center gap-1 text-[11px] font-bold text-[var(--blue)]">
                  {drill.cta} <ArrowRight className="h-3 w-3" />
                </span>
              </Link>
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
