"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { loadAllProgress, loadModuleProgress, moduleStorageKey } from "@/lib/progress";

const PROGRESS_EVENT = "chess-courses:progress";

export function HomeLatestCheckpoint({
  totalReady,
  latestHref,
  latestLabel,
  latestTitle,
}: {
  totalReady: number;
  latestHref: string;
  latestLabel: string;
  latestTitle: string;
}) {
  const [completedCount, setCompletedCount] = useState(0);

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      setCompletedCount(Object.values(all).filter((p) => p.completed).length);
    };
    sync();
    window.addEventListener(PROGRESS_EVENT, sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener(PROGRESS_EVENT, sync);
      window.removeEventListener("storage", sync);
    };
  }, []);

  const totalBars = 12;
  const filledBars =
    totalReady > 0
      ? Math.min(totalBars, Math.round((completedCount / totalReady) * totalBars))
      : 0;

  return (
    <article className="checkpoint-widget">
      <div className="cp-head-row">
        <span className="cp-latest-badge">
          <span className="status-dot" />
          PROGRESS · {latestLabel}
        </span>
        <span className="cp-count-text">
          {completedCount} / {totalReady} done
        </span>
      </div>

      <Link className="cp-latest-title" href={latestHref}>
        {latestTitle}
      </Link>

      <div className="checkpoint-bars" aria-hidden="true">
        {Array.from({ length: totalBars }, (_, idx) => (
          <span
            key={idx}
            className={`cp-bar${idx < filledBars ? " done" : ""}`}
          />
        ))}
      </div>

      <div className="cp-actions-row">
        <Link className="cp-link" href={latestHref}>
          Resume training -&gt;
        </Link>
        <a className="cp-link secondary" href="#curriculum">
          All courses
        </a>
      </div>
    </article>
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
