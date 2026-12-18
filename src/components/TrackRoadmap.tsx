"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import {
  ArrowLeft,
  ArrowRight,
  Check,
  ChevronDown,
  ChevronUp,
  Circle,
  Play,
} from "lucide-react";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { TrackSpec } from "@/lib/tracks";
import type { CourseInfo, ModuleSummary } from "@/lib/types";

interface TrackRoadmapProps {
  track: TrackSpec;
  courses: CourseInfo[];
  prevTrack: TrackSpec | null;
  nextTrack: TrackSpec | null;
}

const DEFAULT_VISIBLE_CHAPTERS = 6;

function ChapterRow({
  courseId,
  mod,
  isDone,
  isNextUp,
}: {
  courseId: string;
  mod: ModuleSummary;
  isDone: boolean;
  isNextUp: boolean;
}) {
  const cleanTitle = mod.title.replace(/^Chapter\s+\d+:\s*/i, "");
  const num = String(mod.order + 1).padStart(2, "0");

  if (!mod.isReady) {
    return (
      <div
        className="flex items-center justify-between gap-2 rounded-lg border px-3 py-2 font-mono-tech text-[11px] opacity-55"
        style={{
          borderColor: "var(--divider)",
          backgroundColor: "rgba(10, 12, 20, 0.35)",
        }}
      >
        <span className="truncate text-[var(--fg2)]">
          {num} · {cleanTitle}
        </span>
        <span className="shrink-0 text-[9.5px] text-[var(--fg3)]">SOON</span>
      </div>
    );
  }

  return (
    <Link
      href={`/courses/${courseId}/${mod.moduleId}`}
      className="group flex items-center justify-between gap-2 rounded-lg border px-3 py-2 font-mono-tech text-[11px] transition-colors hover:border-[var(--border-strong)] hover:bg-[var(--hover)] hover:no-underline"
      style={{
        borderColor: isDone
          ? "rgba(52, 211, 153, 0.35)"
          : isNextUp
            ? "rgba(251, 191, 36, 0.45)"
            : "var(--divider)",
        backgroundColor: isDone
          ? "var(--green-soft)"
          : isNextUp
            ? "var(--blue-soft)"
            : "var(--elevated)",
      }}
    >
      <span className="flex min-w-0 items-center gap-2">
        <span
          className="shrink-0 text-[10.5px] font-bold"
          style={{
            color: isDone
              ? "var(--green)"
              : isNextUp
                ? "var(--blue)"
                : "var(--fg3)",
          }}
        >
          {isDone ? "✓" : num}
        </span>
        <span className="truncate font-bold text-[var(--fg1)] group-hover:text-[var(--ink-900)]">
          {cleanTitle}
        </span>
      </span>

      <span
        className="shrink-0 text-[10px] font-bold"
        style={{
          color: isDone
            ? "var(--green)"
            : isNextUp
              ? "var(--blue)"
              : "var(--fg3)",
        }}
      >
        {isDone ? "DONE" : isNextUp ? "NEXT" : "->"}
      </span>
    </Link>
  );
}

export function TrackRoadmap({
  track,
  courses,
  prevTrack,
  nextTrack,
}: TrackRoadmapProps) {
  const [completedMap, setCompletedMap] = useState<Record<string, boolean>>({});
  const [expandedStages, setExpandedStages] = useState<Record<string, boolean>>({});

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

  const orderedCourses = useMemo(() => {
    const live = courses.filter((c) => c.modules.some((m) => m.isReady));
    const upcoming = courses.filter((c) => !c.modules.some((m) => m.isReady));
    return [...live, ...upcoming];
  }, [courses]);

  const allReadyModules = useMemo(() => {
    const list: { courseId: string; moduleId: string; title: string }[] = [];
    for (const c of orderedCourses) {
      for (const m of c.modules) {
        if (m.isReady) {
          list.push({ courseId: c.id, moduleId: m.moduleId, title: m.title });
        }
      }
    }
    return list;
  }, [orderedCourses]);

  const totalReady = allReadyModules.length;
  const completedCount = allReadyModules.filter(
    (m) => completedMap[moduleStorageKey(m.courseId, m.moduleId)]
  ).length;
  const overallPct =
    totalReady > 0 ? Math.round((completedCount / totalReady) * 100) : 0;

  const nextUpModule =
    allReadyModules.find(
      (m) => !completedMap[moduleStorageKey(m.courseId, m.moduleId)]
    ) ||
    allReadyModules[0] ||
    null;

  const primaryCtaHref = nextUpModule
    ? `/courses/${nextUpModule.courseId}/${nextUpModule.moduleId}`
    : `/courses/${orderedCourses[0]?.id || "beginner"}`;

  const primaryCtaLabel = nextUpModule
    ? completedCount > 0
      ? "Continue Roadmap"
      : "Start Track"
    : "Open Starter Board";

  return (
    <main className="mx-auto max-w-[880px] px-4 pb-16 pt-6 sm:px-6 sm:pt-8">
      {/* Breadcrumb back to Homepage Tracks */}
      <nav
        aria-label="Breadcrumb"
        className="mb-5 flex flex-wrap items-center gap-2 font-mono-tech text-xs text-[var(--fg3)]"
      >
        <Link
          href="/#tracks"
          className="inline-flex items-center gap-1.5 text-[var(--fg2)] hover:text-[var(--ink-900)]"
        >
          <ArrowLeft className="h-3.5 w-3.5" />
          Learning Tracks
        </Link>
        <span aria-hidden="true">/</span>
        <span className="font-bold text-[var(--ink-900)]">{track.title}</span>
      </nav>

      {/* Track Overview Hero */}
      <header
        className="glass-panel rounded-xl border p-5 sm:p-6"
        style={{ borderColor: "var(--border)" }}
      >
        <div className="flex flex-col gap-4 sm:flex-row sm:items-start sm:justify-between">
          <div className="min-w-0 flex-1 space-y-2">
            <div className="flex flex-wrap items-center gap-2">
              <span className="meta-chip blue">{track.step}</span>
              {track.recommended && <span className="tag live">START HERE</span>}
              <span className="font-mono-tech text-[11px] font-bold text-[var(--fg3)]">
                {totalReady > 0
                  ? `${totalReady} live ${totalReady === 1 ? "module" : "modules"}`
                  : "Upcoming curriculum"}
              </span>
            </div>

            <h1 className="font-mono-tech text-2xl font-bold tracking-tight text-[var(--ink-900)] sm:text-[1.9rem]">
              {track.title} Roadmap
            </h1>

            <p className="max-w-xl text-sm leading-relaxed text-[var(--fg2)]">
              {track.description}
            </p>
          </div>

          <Link href={primaryCtaHref} className="btn-primary-dark h-10 shrink-0 px-4 text-xs">
            <Play className="h-3.5 w-3.5" />
            <span>{primaryCtaLabel}</span>
            <ArrowRight className="h-3.5 w-3.5" />
          </Link>
        </div>

        {/* Overall Track Progress Bar */}
        {totalReady > 0 && (
          <div
            className="mt-5 space-y-1.5 border-t pt-4"
            style={{ borderColor: "var(--divider)" }}
          >
            <div className="flex items-center justify-between font-mono-tech text-[11px]">
              <span className="font-bold text-[var(--fg2)]">Track Progress</span>
              <span className="font-bold text-[var(--ink-900)]">
                {completedCount} / {totalReady} completed ({overallPct}%)
              </span>
            </div>
            <div
              className="h-1.5 w-full overflow-hidden rounded-full"
              style={{ backgroundColor: "rgba(255, 255, 255, 0.1)" }}
            >
              <div
                className="h-full rounded-full transition-all duration-300"
                style={{
                  width: `${overallPct}%`,
                  backgroundColor:
                    overallPct === 100 ? "var(--green)" : "var(--blue)",
                }}
              />
            </div>
          </div>
        )}
      </header>

      {/* Vertical Visual Learning Roadmap */}
      <section aria-label="Track stages" className="mt-8">
        <div className="mb-4 flex items-baseline justify-between gap-2 px-1">
          <h2 className="font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--fg2)]">
            Learning Path ({orderedCourses.length}{" "}
            {orderedCourses.length === 1 ? "stage" : "stages"})
          </h2>
          <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
            Follow stages in order
          </span>
        </div>

        <ol className="relative space-y-5">
          {orderedCourses.map((course, stageIdx) => {
            const readyModules = course.modules.filter((m) => m.isReady);
            const isStageLive = readyModules.length > 0;
            const stageDoneCount = readyModules.filter(
              (m) => completedMap[moduleStorageKey(course.id, m.moduleId)]
            ).length;
            const isStageComplete =
              isStageLive && stageDoneCount === readyModules.length;
            const isStageActive =
              isStageLive &&
              nextUpModule !== null &&
              nextUpModule.courseId === course.id;
            const stagePct =
              readyModules.length > 0
                ? Math.round((stageDoneCount / readyModules.length) * 100)
                : 0;
            const isLastStage = stageIdx === orderedCourses.length - 1;
            const isExpanded =
              Boolean(expandedStages[course.id]) ||
              course.modules.length <= 8;
            const visibleModules = isExpanded
              ? course.modules
              : course.modules.slice(0, DEFAULT_VISIBLE_CHAPTERS);

            return (
              <li key={course.id} className="relative flex gap-4 sm:gap-5">
                {/* Vertical Timeline Spine + Node */}
                <div className="relative flex w-8 shrink-0 flex-col items-center">
                  <div
                    className="relative z-10 flex h-8 w-8 items-center justify-center rounded-full border font-mono-tech text-xs font-bold"
                    style={{
                      borderColor: isStageComplete
                        ? "var(--green)"
                        : isStageActive
                          ? "var(--blue)"
                          : isStageLive
                            ? "var(--border-strong)"
                            : "var(--divider)",
                      backgroundColor: isStageComplete
                        ? "var(--green-soft)"
                        : isStageActive
                          ? "var(--blue-soft)"
                          : "var(--elevated)",
                      color: isStageComplete
                        ? "var(--green)"
                        : isStageActive
                          ? "var(--blue)"
                          : "var(--fg2)",
                    }}
                    aria-hidden="true"
                  >
                    {isStageComplete ? (
                      <Check className="h-4 w-4" />
                    ) : isStageLive ? (
                      String(stageIdx + 1).padStart(2, "0")
                    ) : (
                      <Circle className="h-3 w-3 opacity-50" />
                    )}
                  </div>

                  {!isLastStage && (
                    <div
                      aria-hidden="true"
                      className="mt-1 w-px flex-1"
                      style={{
                        backgroundColor: isStageComplete
                          ? "rgba(52, 211, 153, 0.4)"
                          : "var(--divider)",
                      }}
                    />
                  )}
                </div>

                {/* Stage Content Card */}
                <div
                  className={`glass-panel mb-1 min-w-0 flex-1 overflow-hidden rounded-xl border${
                    !isStageLive ? " opacity-75" : ""
                  }`}
                  style={{
                    borderColor: isStageActive
                      ? "rgba(251, 191, 36, 0.45)"
                      : "var(--border)",
                    borderStyle: isStageLive ? "solid" : "dashed",
                  }}
                >
                  <div className="p-4 sm:p-5">
                    <div className="flex flex-col gap-3 sm:flex-row sm:items-start sm:justify-between">
                      <div className="min-w-0 space-y-1">
                        <div className="flex flex-wrap items-center gap-2 font-mono-tech text-[10.5px]">
                          <span className="font-bold uppercase tracking-wider text-[var(--fg3)]">
                            Stage {String(stageIdx + 1).padStart(2, "0")}
                          </span>
                          <span aria-hidden="true" className="text-[var(--fg3)]">
                            ·
                          </span>
                          {isStageLive ? (
                            <span
                              className="font-bold"
                              style={{
                                color: isStageComplete
                                  ? "var(--green)"
                                  : "var(--blue)",
                              }}
                            >
                              {stageDoneCount}/{readyModules.length} done
                              {course.id === "essential-endgame-studies"
                                ? " (123 positions)"
                                : ""}
                            </span>
                          ) : (
                            <span className="text-[var(--fg3)]">
                              Upcoming
                              {course.totalChapters > 0
                                ? ` · ${course.totalChapters} planned`
                                : ""}
                            </span>
                          )}
                        </div>

                        <h3 className="font-mono-tech text-base font-bold text-[var(--ink-900)]">
                          <Link
                            href={`/courses/${course.id}`}
                            className="text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline"
                          >
                            {course.title}
                          </Link>
                        </h3>

                        <p className="max-w-xl text-xs leading-relaxed text-[var(--fg2)]">
                          {course.description}
                        </p>
                      </div>

                      <Link
                        href={`/courses/${course.id}`}
                        className={
                          isStageActive
                            ? "btn-primary-dark h-8 shrink-0 px-3 text-xs"
                            : "btn-secondary h-8 shrink-0 px-3 text-xs"
                        }
                      >
                        <span>
                          {isStageLive ? "Open Workbench" : "Inspect"}
                        </span>
                        <ArrowRight className="h-3.5 w-3.5" />
                      </Link>
                    </div>

                    {isStageLive && (
                      <div
                        className="mt-3 h-1 w-full overflow-hidden rounded-full"
                        style={{ backgroundColor: "rgba(255, 255, 255, 0.08)" }}
                        aria-hidden="true"
                      >
                        <div
                          className="h-full rounded-full transition-all duration-300"
                          style={{
                            width: `${stagePct}%`,
                            backgroundColor: isStageComplete
                              ? "var(--green)"
                              : "var(--blue)",
                          }}
                        />
                      </div>
                    )}
                  </div>

                  {/* Chapter Checklist inside Stage */}
                  {course.modules.length > 0 && (
                    <div
                      className="border-t p-3 sm:px-5 sm:py-3.5"
                      style={{
                        borderColor: "var(--divider)",
                        backgroundColor: "rgba(8, 10, 18, 0.4)",
                      }}
                    >
                      <div className="grid grid-cols-1 gap-1.5 sm:grid-cols-2">
                        {visibleModules.map((mod) => {
                          const isDone = Boolean(
                            completedMap[moduleStorageKey(course.id, mod.moduleId)]
                          );
                          const isNext =
                            nextUpModule !== null &&
                            nextUpModule.courseId === course.id &&
                            nextUpModule.moduleId === mod.moduleId;
                          return (
                            <ChapterRow
                              key={mod.moduleId}
                              courseId={course.id}
                              mod={mod}
                              isDone={isDone}
                              isNextUp={isNext}
                            />
                          );
                        })}
                      </div>

                      {course.modules.length > 8 && (
                        <button
                          type="button"
                          onClick={() =>
                            setExpandedStages((prev) => ({
                              ...prev,
                              [course.id]: !isExpanded,
                            }))
                          }
                          className="mt-2.5 inline-flex items-center gap-1 font-mono-tech text-[11px] font-bold text-[var(--fg2)] hover:text-[var(--ink-900)]"
                        >
                          {isExpanded ? (
                            <>
                              Show fewer chapters <ChevronUp className="h-3.5 w-3.5" />
                            </>
                          ) : (
                            <>
                              Show all {course.modules.length} chapters{" "}
                              <ChevronDown className="h-3.5 w-3.5" />
                            </>
                          )}
                        </button>
                      )}
                    </div>
                  )}
                </div>
              </li>
            );
          })}
        </ol>
      </section>

      {/* Previous / Next Track Navigation */}
      <nav
        aria-label="Adjacent tracks"
        className="mt-10 grid grid-cols-1 gap-3 border-t pt-6 sm:grid-cols-2"
        style={{ borderColor: "var(--divider)" }}
      >
        {prevTrack ? (
          <Link
            href={`/tracks/${prevTrack.slug}`}
            className="glass-panel group flex items-center gap-3 rounded-xl border p-4 transition-colors hover:border-[var(--border-strong)] hover:no-underline"
            style={{ borderColor: "var(--border)" }}
          >
            <ArrowLeft className="h-4 w-4 shrink-0 text-[var(--fg3)] transition-transform group-hover:-translate-x-0.5 group-hover:text-[var(--blue)]" />
            <div className="min-w-0">
              <div className="font-mono-tech text-[10px] uppercase tracking-wider text-[var(--fg3)]">
                Previous Track
              </div>
              <div className="font-mono-tech truncate text-sm font-bold text-[var(--ink-900)]">
                {prevTrack.title}
              </div>
            </div>
          </Link>
        ) : (
          <div />
        )}

        {nextTrack && (
          <Link
            href={`/tracks/${nextTrack.slug}`}
            className="glass-panel group flex items-center justify-end gap-3 rounded-xl border p-4 text-right transition-colors hover:border-[var(--border-strong)] hover:no-underline"
            style={{ borderColor: "var(--border)" }}
          >
            <div className="min-w-0">
              <div className="font-mono-tech text-[10px] uppercase tracking-wider text-[var(--fg3)]">
                Next Track
              </div>
              <div className="font-mono-tech truncate text-sm font-bold text-[var(--ink-900)]">
                {nextTrack.title}
              </div>
            </div>
            <ArrowRight className="h-4 w-4 shrink-0 text-[var(--fg3)] transition-transform group-hover:translate-x-0.5 group-hover:text-[var(--blue)]" />
          </Link>
        )}
      </nav>
    </main>
  );
}
