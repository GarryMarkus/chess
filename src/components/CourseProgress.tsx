"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import type { ModuleSummary } from "@/lib/types";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";

const PROGRESS_EVENT = "chess-courses:progress";

export function CourseSidebarProgress({
  courseId,
  readyModuleIds,
  totalChapters,
}: {
  courseId: string;
  readyModuleIds: string[];
  totalChapters: number;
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

  const barCount = Math.min(12, Math.max(1, readyModuleIds.length));
  const filledBars =
    readyModuleIds.length > 0
      ? Math.min(barCount, Math.round((doneCount / readyModuleIds.length) * barCount))
      : 0;

  return (
    <div className="side-progress-box">
      <div className="side-progress-title">
        <span>Course Progress</span>
        <span>
          {doneCount} / {readyModuleIds.length} done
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
      <div className="mt-2 font-mono-tech text-[11px] text-[var(--fg3)]">
        {readyModuleIds.length} / {totalChapters} chapters ready
      </div>
    </div>
  );
}

export function ModuleRow({
  courseId,
  mod,
}: {
  courseId: string;
  mod: ModuleSummary;
}) {
  const [done, setDone] = useState(false);
  const [earnedPts, setEarnedPts] = useState(0);

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      const entry = all[moduleStorageKey(courseId, mod.moduleId)];
      if (entry) {
        setDone(entry.completed);
        setEarnedPts(entry.earnedPoints);
      }
    };
    sync();
    window.addEventListener(PROGRESS_EVENT, sync);
    window.addEventListener("storage", sync);
    return () => {
      window.removeEventListener(PROGRESS_EVENT, sync);
      window.removeEventListener("storage", sync);
    };
  }, [courseId, mod.moduleId]);

  if (!mod.isReady) {
    return (
      <div className="lesson-row planned">
        <div className="lesson-row-left">
          <span className="lesson-day-code">QUEUED</span>
          <div>
            <div className="lesson-row-title">{mod.title}</div>
            <div className="lesson-row-sub">Planned PGN &amp; LaTeX module</div>
          </div>
        </div>
        <span className="lesson-row-action">Upcoming</span>
      </div>
    );
  }

  const meta = [
    mod.kind === "game"
      ? "Annotated Master Game"
      : mod.kind === "intro"
        ? "Section Intro"
        : mod.theoryCount > 0
          ? `${mod.theoryCount} studies`
          : null,
    mod.exerciseCount > 0 ? `${mod.exerciseCount} exercises` : null,
    mod.maxPoints > 0
      ? `${earnedPts > 0 ? `${earnedPts}/` : ""}${mod.maxPoints} pts`
      : null,
    mod.hasLatexPdf ? "LaTeX PDF" : null,
  ]
    .filter(Boolean)
    .join(" · ");

  return (
    <Link
      href={`/courses/${courseId}/${mod.moduleId}`}
      className="lesson-row"
    >
      <div className="lesson-row-left">
        <span className={`lesson-day-code${done ? " done" : ""}`}>
          {done ? "DONE" : `MOD ${String(mod.order + 1).padStart(2, "0")}`}
        </span>
        <div>
          <div className="lesson-row-title">{mod.title}</div>
          {meta && <div className="lesson-row-sub">{meta}</div>}
        </div>
      </div>
      <span className="lesson-row-action">Open -&gt;</span>
    </Link>
  );
}
