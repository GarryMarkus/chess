"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { loadAllProgress, loadModuleProgress, moduleStorageKey } from "@/lib/progress";

const PROGRESS_EVENT = "chess-courses:progress";

export interface ActiveTrackSummary {
  id: string;
  title: string;
  shortTitle: string;
  levelLabel: string;
  readyModules: { moduleId: string; title: string }[];
  href: string;
}

export function HomeResumeStrip({
  tracks,
  totalReady,
  latestHref,
  latestLabel,
  latestTitle,
}: {
  tracks: ActiveTrackSummary[];
  totalReady: number;
  latestHref: string;
  latestLabel: string;
  latestTitle: string;
}) {
  const [allProgress, setAllProgress] = useState<ReturnType<typeof loadAllProgress>>({});

  useEffect(() => {
    const sync = () => {
      setAllProgress(loadAllProgress());
    };
    sync();
    window.addEventListener(PROGRESS_EVENT, sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener(PROGRESS_EVENT, sync);
      window.removeEventListener("storage", sync);
    };
  }, []);

  const completedCount = Object.values(allProgress).filter((p) => p.completed).length;

  let activeHref = latestHref;
  let activeLabel = latestLabel;
  let activeTitle = latestTitle;
  let bestUpdatedAt = 0;

  for (const track of tracks) {
    for (const mod of track.readyModules) {
      const entry = allProgress[moduleStorageKey(track.id, mod.moduleId)];
      if (entry && entry.updatedAt > bestUpdatedAt) {
        bestUpdatedAt = entry.updatedAt;
        activeHref = `/courses/${track.id}/${mod.moduleId}`;
        activeLabel = track.title;
        activeTitle = mod.title;
      }
    }
  }

  const totalBars = 12;
  const filledBars =
    totalReady > 0
      ? Math.min(totalBars, Math.round((completedCount / totalReady) * totalBars))
      : 0;

  return (
    <section
      aria-label="Resume training and active track progress"
      className="mx-auto max-w-[1180px] px-4 pb-6 sm:px-6"
    >
      <div
        className="glass-panel rounded-xl border p-3.5 sm:px-5 sm:py-3.5"
        style={{ borderColor: "var(--border)" }}
      >
        {/* Top Row: Pick up where you left off */}
        <div className="flex flex-col gap-3 sm:flex-row sm:items-center sm:justify-between">
          <div className="min-w-0 flex-1 space-y-1">
            <div className="flex flex-wrap items-center gap-2">
              <span className="cp-latest-badge">
                <span className="status-dot" />
                PICK UP WHERE YOU LEFT OFF
              </span>
              <span className="font-mono-tech rounded border px-1.5 py-0.5 text-[10.5px] font-bold text-[var(--fg2)]" style={{ borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }}>
                {completedCount} / {totalReady} done
              </span>
              <span className="font-mono-tech truncate text-[11px] text-[var(--fg3)]">
                {activeLabel}
              </span>
            </div>

            <div className="flex items-center gap-2">
              <Link
                href={activeHref}
                className="font-mono-tech truncate text-sm font-bold text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline"
              >
                {activeTitle}
              </Link>
            </div>
          </div>

          <div className="flex shrink-0 items-center justify-between gap-3 sm:justify-end">
            <div className="hidden w-28 sm:block" aria-hidden="true">
              <div className="checkpoint-bars">
                {Array.from({ length: totalBars }, (_, idx) => (
                  <span
                    key={idx}
                    className={`cp-bar${idx < filledBars ? " done" : ""}`}
                  />
                ))}
              </div>
            </div>

            <Link
              href={activeHref}
              className="btn-primary-dark h-8 shrink-0 px-3 text-xs"
            >
              <span>Resume</span>
              <svg className="ico" viewBox="0 0 24 24">
                <path d="M5 12h14m-6-6 6 6-6 6" />
              </svg>
            </Link>
          </div>
        </div>

        {/* Bottom Row: Live Track Progress Strip */}
        <div
          className="mt-3 grid grid-cols-1 gap-2 border-t pt-3 sm:grid-cols-2 lg:grid-cols-5"
          style={{ borderColor: "var(--divider)" }}
        >
          {tracks.map((track) => {
            const totalMods = track.readyModules.length;
            const doneMods = track.readyModules.filter(
              (m) => allProgress[moduleStorageKey(track.id, m.moduleId)]?.completed
            ).length;
            const pct = totalMods > 0 ? Math.round((doneMods / totalMods) * 100) : 0;

            return (
              <div
                key={track.id}
                className="flex flex-col justify-between gap-1.5 rounded-lg border px-2.5 py-2 transition-colors hover:border-[var(--border-strong)]"
                style={{
                  borderColor: "var(--divider)",
                  backgroundColor: "var(--elevated)",
                }}
              >
                <div className="flex items-center justify-between gap-1.5">
                  <span className="font-mono-tech truncate text-[11px] font-bold text-[var(--ink-900)]">
                    {track.shortTitle}
                  </span>
                  <span className="font-mono-tech shrink-0 text-[10px] font-bold text-[var(--fg2)]">
                    {doneMods}/{totalMods}
                  </span>
                </div>

                <div
                  className="h-1 w-full overflow-hidden rounded-full"
                  style={{ backgroundColor: "var(--divider)" }}
                  aria-hidden="true"
                >
                  <div
                    className="h-full rounded-full transition-all"
                    style={{
                      width: `${pct}%`,
                      backgroundColor: "var(--green)",
                    }}
                  />
                </div>

                <div className="flex items-center justify-between gap-1">
                  <span className="font-mono-tech truncate text-[10px] text-[var(--fg3)]">
                    {track.levelLabel}
                  </span>
                  <Link
                    href={track.href}
                    className="font-mono-tech shrink-0 text-[10.5px] font-bold text-[var(--blue)] hover:underline"
                  >
                    Workbench -&gt;
                  </Link>
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}

/**
 * Minimal monospace inline resume line floating cleanly below the centered hero CTAs.
 */
export function HeroResumeLine({
  tracks,
  totalReady,
  latestHref,
  latestTitle,
}: {
  tracks: { id: string; readyModules: { moduleId: string; title: string }[] }[];
  totalReady: number;
  latestHref: string;
  latestTitle: string;
}) {
  const [allProgress, setAllProgress] = useState<ReturnType<typeof loadAllProgress>>({});

  useEffect(() => {
    const sync = () => setAllProgress(loadAllProgress());
    sync();
    window.addEventListener(PROGRESS_EVENT, sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener(PROGRESS_EVENT, sync);
      window.removeEventListener("storage", sync);
    };
  }, []);

  const completedCount = Object.values(allProgress).filter((p) => p.completed).length;

  let activeHref = latestHref;
  let activeTitle = latestTitle;
  let bestUpdatedAt = 0;

  for (const track of tracks) {
    for (const mod of track.readyModules) {
      const entry = allProgress[moduleStorageKey(track.id, mod.moduleId)];
      if (entry && entry.updatedAt > bestUpdatedAt) {
        bestUpdatedAt = entry.updatedAt;
        activeHref = `/courses/${track.id}/${mod.moduleId}`;
        activeTitle = mod.title;
      }
    }
  }

  return (
    <div className="mt-4 flex flex-wrap items-center justify-center gap-x-2.5 gap-y-1 font-mono-tech text-xs text-[var(--fg2)]">
      <span className="inline-flex items-center gap-1.5 text-[var(--fg3)]">
        <span className="status-dot" />
        Continue:
      </span>
      <Link
        href={activeHref}
        className="max-w-[320px] truncate font-bold text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline sm:max-w-none"
      >
        {activeTitle}
      </Link>
      <span aria-hidden="true" className="text-[var(--fg3)]">
        ·
      </span>
      <span className="text-[var(--fg3)]">
        {completedCount}/{totalReady} completed
      </span>
    </div>
  );
}

export function SidebarModuleCheckpoint({
  courseId,
  moduleId,
  exerciseCount,
  maxPoints,
}: {
  courseId: string;
  moduleId: string;
  exerciseCount: number;
  maxPoints: number;
}) {
  const [solvedCount, setSolvedCount] = useState(0);
  const [earnedPoints, setEarnedPoints] = useState(0);
  const [completed, setCompleted] = useState(false);

  useEffect(() => {
    const sync = () => {
      const p = loadModuleProgress(courseId, moduleId);
      setSolvedCount(Object.keys(p.solvedExercises).length);
      setEarnedPoints(p.earnedPoints);
      setCompleted(p.completed);
    };
    sync();
    window.addEventListener(PROGRESS_EVENT, sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener(PROGRESS_EVENT, sync);
      window.removeEventListener("storage", sync);
    };
  }, [courseId, moduleId]);

  const barCount = exerciseCount > 0 ? Math.min(10, exerciseCount) : 1;
  const filledBars =
    exerciseCount > 0
      ? Math.min(barCount, Math.round((solvedCount / exerciseCount) * barCount))
      : completed
        ? 1
        : 0;

  return (
    <div className="side-progress-box">
      <div className="side-progress-title">
        <span>{exerciseCount > 0 ? "Exercises" : "Module Status"}</span>
        <span>
          {exerciseCount > 0
            ? `${solvedCount} / ${exerciseCount}`
            : completed
              ? "Done"
              : "In study"}
        </span>
      </div>
      <div className="checkpoint-bars" aria-hidden="true">
        {Array.from({ length: barCount }, (_, idx) => (
          <span
            key={idx}
            className={`cp-bar${idx < filledBars ? " done" : ""}`}
          />
        ))}
      </div>
      {maxPoints > 0 && (
        <div className="mt-2 font-mono-tech text-[11px] text-[var(--fg3)]">
          Score: <strong className="text-[var(--fg1)]">{earnedPoints}</strong> / {maxPoints} pts
        </div>
      )}
    </div>
  );
}

export function CourseDoneCounter({
  courseId,
  readyModuleIds,
}: {
  courseId: string;
  readyModuleIds: string[];
}) {
  const [doneCount, setDoneCount] = useState(0);

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      setDoneCount(
        readyModuleIds.filter(
          (mid) => all[moduleStorageKey(courseId, mid)]?.completed
        ).length
      );
    };
    sync();
    window.addEventListener(PROGRESS_EVENT, sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener(PROGRESS_EVENT, sync);
      window.removeEventListener("storage", sync);
    };
  }, [courseId, readyModuleIds]);

  if (doneCount === 0) return null;

  return (
    <span className="tag live">
      {doneCount} DONE
    </span>
  );
}
