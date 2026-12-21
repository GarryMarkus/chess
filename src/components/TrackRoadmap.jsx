"use client";
import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowLeft, ArrowRight, Check, ChevronDown, ChevronUp, Circle, Lock, Play } from "lucide-react";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import { TRACK_LADDER_ORDER, TRACK_SPECS } from "@/lib/tracks";

const DEFAULT_VISIBLE_CHAPTERS = 8;

function ChapterTile({ courseId, mod, isDone, isNextUp }) {
  const cleanTitle = mod.title.replace(/^Chapter\s+\d+:\s*/i, "");
  const num = String(mod.order + 1).padStart(2, "0");

  if (!mod.isReady) {
    return (
      <div
        className="flex items-center justify-between gap-2 rounded-lg border px-3 py-2.5 font-mono-tech text-[13px] opacity-50"
        style={{ borderColor: "var(--divider)", backgroundColor: "rgba(10, 12, 20, 0.3)" }}
      >
        <span className="flex min-w-0 items-center gap-2.5">
          <span className="shrink-0 text-xs text-[var(--fg3)]">{num}</span>
          <span className="truncate text-[var(--fg2)]">{cleanTitle}</span>
        </span>
        <Lock className="h-3 w-3 shrink-0 text-[var(--fg3)]" aria-label="Upcoming" />
      </div>
    );
  }

  return (
    <Link
      href={`/courses/${courseId}/${mod.moduleId}`}
      className="group flex items-center justify-between gap-2 rounded-lg border px-3 py-2.5 font-mono-tech text-[13px] transition-colors hover:border-[var(--border-strong)] hover:bg-[var(--hover)] hover:no-underline"
      style={{
        borderColor: isDone
          ? "rgba(52, 211, 153, 0.38)"
          : isNextUp
            ? "rgba(251, 191, 36, 0.5)"
            : "var(--divider)",
        backgroundColor: isDone
          ? "var(--green-soft)"
          : isNextUp
            ? "var(--blue-soft)"
            : "var(--elevated)",
      }}
    >
      <span className="flex min-w-0 items-center gap-2.5">
        <span
          className="inline-flex h-5 w-5 shrink-0 items-center justify-center rounded-full text-[11px] font-bold"
          style={{
            backgroundColor: isDone
              ? "rgba(52, 211, 153, 0.16)"
              : isNextUp
                ? "rgba(251, 191, 36, 0.18)"
                : "rgba(255, 255, 255, 0.06)",
            color: isDone ? "var(--green)" : isNextUp ? "var(--blue)" : "var(--fg2)",
          }}
          aria-hidden="true"
        >
          {isDone ? <Check className="h-3 w-3" /> : num}
        </span>
        <span className="truncate font-bold text-[var(--fg1)] group-hover:text-[var(--ink-900)]">
          {cleanTitle}
        </span>
      </span>

      <ArrowRight
        className="h-3.5 w-3.5 shrink-0 transition-transform group-hover:translate-x-0.5"
        style={{ color: isDone ? "var(--green)" : isNextUp ? "var(--blue)" : "var(--fg3)" }}
        aria-hidden="true"
      />
    </Link>
  );
}

export function TrackRoadmap({ track, courses, prevTrack, nextTrack }) {
  const [completedMap, setCompletedMap] = useState({});
  const [expandedStages, setExpandedStages] = useState({});

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      const map = {};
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
    const list = [];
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
  const overallPct = totalReady > 0 ? Math.round((completedCount / totalReady) * 100) : 0;

  const nextUpModule =
    allReadyModules.find((m) => !completedMap[moduleStorageKey(m.courseId, m.moduleId)]) ||
    allReadyModules[0] ||
    null;

  const primaryCtaHref = nextUpModule
    ? `/courses/${nextUpModule.courseId}/${nextUpModule.moduleId}`
    : `/courses/${orderedCourses[0]?.id || "beginner"}`;
  const primaryCtaLabel = nextUpModule ? (completedCount > 0 ? "Continue" : "Start") : "Sandbox";
  const ladderIdx = TRACK_LADDER_ORDER.indexOf(track.slug);

  return (
    <main className="pb-16 pt-4 sm:pt-5">
      {/* Visual Track Ladder Switcher */}
      <nav
        aria-label="Skill tracks"
        className="mb-5 grid grid-cols-2 gap-1.5 rounded-xl border p-1.5 sm:grid-cols-4"
        style={{ borderColor: "var(--border)", backgroundColor: "rgba(11, 13, 21, 0.72)" }}
      >
        {TRACK_LADDER_ORDER.map((slug, idx) => {
          const item = TRACK_SPECS.find((t) => t.slug === slug);
          if (!item) return null;
          const isCurrent = slug === track.slug;
          return (
            <Link
              key={slug}
              href={`/tracks/${slug}`}
              aria-current={isCurrent ? "page" : undefined}
              className="flex items-center gap-2 rounded-lg px-2.5 py-2 font-mono-tech text-xs transition-colors hover:no-underline"
              style={{
                backgroundColor: isCurrent ? "var(--blue-soft)" : "transparent",
                color: isCurrent ? "var(--blue)" : "var(--fg2)",
                border: isCurrent ? "1px solid rgba(251, 191, 36, 0.4)" : "1px solid transparent",
              }}
            >
              <span className="inline-flex h-2.5 items-end gap-[2px]" aria-hidden="true">
                {TRACK_LADDER_ORDER.map((dot, di) => (
                  <i
                    key={dot}
                    style={{
                      width: 2.5,
                      height: 4 + di * 2,
                      background: di <= idx ? (isCurrent ? "var(--blue)" : "var(--fg2)") : "rgba(255,255,255,0.16)",
                    }}
                  />
                ))}
              </span>
              <span className="truncate font-bold">
                {item.shortTitle.replace("Upper Intermediate", "Upper Int.")}
              </span>
            </Link>
          );
        })}
      </nav>

      {/* Compact Visual Track Header */}
      <header
        className="glass-panel rounded-xl border p-4 sm:p-5"
        style={{ borderColor: "var(--border)" }}
      >
        <div className="flex flex-wrap items-center justify-between gap-4">
          <div className="min-w-0 space-y-1.5">
            <div className="flex items-center gap-2">
              <span className="meta-chip blue">{track.step}</span>
              <span className="font-mono-tech text-xs font-bold text-[var(--fg3)]">
                {totalReady > 0 ? `${totalReady} live` : "Coming soon"}
              </span>
              {ladderIdx >= 0 && (
                <span className="font-mono-tech text-xs text-[var(--fg3)]">
                  · {orderedCourses.length} {orderedCourses.length === 1 ? "stage" : "stages"}
                </span>
              )}
            </div>
            <h1 className="font-mono-tech text-2xl font-bold tracking-tight text-[var(--ink-900)] sm:text-[1.75rem]">
              {track.title}
            </h1>
          </div>

          <div className="flex items-center gap-3">
            {totalReady > 0 && (
              <div className="flex items-center gap-2 font-mono-tech text-xs">
                <span className="font-bold text-[var(--ink-900)]">
                  {completedCount}/{totalReady}
                </span>
                <span className="text-[var(--fg3)]">{overallPct}%</span>
              </div>
            )}
            <Link href={primaryCtaHref} className="btn-primary-dark h-9 shrink-0 px-4 text-xs">
              <Play className="h-3.5 w-3.5" aria-hidden="true" />
              <span>{primaryCtaLabel}</span>
            </Link>
          </div>
        </div>

        {totalReady > 0 && (
          <div
            className="mt-4 h-1.5 w-full overflow-hidden rounded-full"
            style={{ backgroundColor: "rgba(255, 255, 255, 0.1)" }}
            role="progressbar"
            aria-valuenow={overallPct}
            aria-valuemin={0}
            aria-valuemax={100}
            aria-label="Track progress"
          >
            <div
              className="h-full rounded-full transition-all duration-300"
              style={{
                width: `${overallPct}%`,
                backgroundColor: overallPct === 100 ? "var(--green)" : "var(--blue)",
              }}
            />
          </div>
        )}
      </header>

      {/* Visual Stage Timeline */}
      <section aria-label="Track stages" className="mt-6">
        <ol className="relative space-y-4">
          {orderedCourses.map((course, stageIdx) => {
            const readyModules = course.modules.filter((m) => m.isReady);
            const isStageLive = readyModules.length > 0;
            const stageDoneCount = readyModules.filter(
              (m) => completedMap[moduleStorageKey(course.id, m.moduleId)]
            ).length;
            const isStageComplete = isStageLive && stageDoneCount === readyModules.length;
            const isStageActive =
              isStageLive && nextUpModule !== null && nextUpModule.courseId === course.id;
            const stagePct =
              readyModules.length > 0 ? Math.round((stageDoneCount / readyModules.length) * 100) : 0;
            const isLastStage = stageIdx === orderedCourses.length - 1;
            const isExpanded = Boolean(expandedStages[course.id]) || course.modules.length <= 8;
            const visibleModules = isExpanded
              ? course.modules
              : course.modules.slice(0, DEFAULT_VISIBLE_CHAPTERS);

            return (
              <li key={course.id} className="relative flex gap-3.5 sm:gap-4">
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

                <div
                  className={`glass-panel min-w-0 flex-1 overflow-hidden rounded-xl border${!isStageLive ? " opacity-70" : ""}`}
                  style={{
                    borderColor: isStageActive ? "rgba(251, 191, 36, 0.45)" : "var(--border)",
                    borderStyle: isStageLive ? "solid" : "dashed",
                  }}
                >
                  <div className="flex flex-wrap items-center justify-between gap-3 px-4 py-3.5 sm:px-5">
                    <div className="min-w-0">
                      <div className="flex flex-wrap items-center gap-2">
                        <h2 className="font-mono-tech text-[15px] font-bold text-[var(--ink-900)]">
                          <Link
                            href={`/courses/${course.id}`}
                            className="text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline"
                          >
                            {course.title}
                          </Link>
                        </h2>
                        {isStageLive ? (
                          <span
                            className="rounded px-1.5 py-0.5 font-mono-tech text-[11px] font-bold"
                            style={{
                              backgroundColor: isStageComplete ? "var(--green-soft)" : "var(--blue-soft)",
                              color: isStageComplete ? "var(--green)" : "var(--blue)",
                            }}
                          >
                            {stageDoneCount}/{readyModules.length}
                          </span>
                        ) : (
                          <span className="inline-flex items-center gap-1 rounded bg-white/5 px-1.5 py-0.5 font-mono-tech text-[11px] text-[var(--fg3)]">
                            <Lock className="h-2.5 w-2.5" aria-hidden="true" />
                            {course.totalChapters > 0 ? `${course.totalChapters}` : "Soon"}
                          </span>
                        )}
                      </div>
                    </div>

                    <Link
                      href={`/courses/${course.id}`}
                      className={
                        isStageActive
                          ? "btn-primary-dark h-8 shrink-0 px-3 text-xs"
                          : "btn-secondary h-8 shrink-0 px-3 text-xs"
                      }
                    >
                      <span>{isStageLive ? "Open" : "Board"}</span>
                      <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
                    </Link>
                  </div>

                  {isStageLive && (
                    <div
                      className="h-[2px] w-full"
                      style={{ backgroundColor: "rgba(255, 255, 255, 0.06)" }}
                      aria-hidden="true"
                    >
                      <div
                        className="h-full transition-all duration-300"
                        style={{
                          width: `${stagePct}%`,
                          backgroundColor: isStageComplete ? "var(--green)" : "var(--blue)",
                        }}
                      />
                    </div>
                  )}

                  {course.modules.length > 0 && (
                    <div
                      className="border-t p-3 sm:px-4 sm:py-3.5"
                      style={{
                        borderColor: "var(--divider)",
                        backgroundColor: "rgba(8, 10, 18, 0.36)",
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
                            <ChapterTile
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
                          className="mt-2.5 inline-flex items-center gap-1 font-mono-tech text-xs font-bold text-[var(--fg2)] hover:text-[var(--ink-900)]"
                        >
                          {isExpanded ? (
                            <>
                              Less <ChevronUp className="h-3.5 w-3.5" aria-hidden="true" />
                            </>
                          ) : (
                            <>
                              +{course.modules.length - DEFAULT_VISIBLE_CHAPTERS} more{" "}
                              <ChevronDown className="h-3.5 w-3.5" aria-hidden="true" />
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

      {/* Compact Prev / Next Track Links */}
      <nav
        aria-label="Adjacent tracks"
        className="mt-8 flex items-center justify-between gap-3 border-t pt-5"
        style={{ borderColor: "var(--divider)" }}
      >
        {prevTrack ? (
          <Link href={`/tracks/${prevTrack.slug}`} className="btn-secondary h-9 px-3.5 text-xs">
            <ArrowLeft className="h-3.5 w-3.5" aria-hidden="true" />
            <span>{prevTrack.title}</span>
          </Link>
        ) : (
          <div />
        )}

        {nextTrack && (
          <Link href={`/tracks/${nextTrack.slug}`} className="btn-secondary h-9 px-3.5 text-xs">
            <span>{nextTrack.title}</span>
            <ArrowRight className="h-3.5 w-3.5" aria-hidden="true" />
          </Link>
        )}
      </nav>
    </main>
  );
}
