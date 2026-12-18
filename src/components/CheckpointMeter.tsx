"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { loadAllProgress, loadModuleProgress, moduleStorageKey } from "@/lib/progress";

const PROGRESS_EVENT = "chess-courses:progress";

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
