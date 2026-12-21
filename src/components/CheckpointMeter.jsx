"use client";
import { useEffect, useState } from "react";
import { CheckCircle2 } from "lucide-react";
import { loadAllProgress, loadModuleProgress, moduleStorageKey } from "@/lib/progress";

const PROGRESS_EVENT = "chess-courses:progress";

export function SidebarModuleCheckpoint({ courseId, moduleId, exerciseCount, maxPoints }) {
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
        <span className="inline-flex items-center gap-1.5">
          {completed && <CheckCircle2 className="h-3 w-3 text-[var(--green)]" aria-hidden="true" />}
          {exerciseCount > 0 ? `${solvedCount}/${exerciseCount}` : completed ? "Done" : "Progress"}
        </span>
        {maxPoints > 0 && (
          <span className="text-[var(--fg2)]">
            <strong className="text-[var(--fg1)]">{earnedPoints}</strong>/{maxPoints} pts
          </span>
        )}
      </div>
      <div className="checkpoint-bars" aria-hidden="true">
        {Array.from({ length: barCount }, (_, idx) => (
          <span key={idx} className={`cp-bar${idx < filledBars ? " done" : ""}`} />
        ))}
      </div>
    </div>
  );
}

export function CourseDoneCounter({ courseId, readyModuleIds }) {
  const [doneCount, setDoneCount] = useState(0);

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      setDoneCount(
        readyModuleIds.filter((mid) => all[moduleStorageKey(courseId, mid)]?.completed).length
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
  return <span className="tag live">{doneCount} DONE</span>;
}
