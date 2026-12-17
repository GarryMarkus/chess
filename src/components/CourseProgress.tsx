"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import { CheckCircle2, ArrowUpRight, Lock } from "lucide-react";
import type { CourseInfo, ModuleSummary } from "@/lib/types";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";

export function OverallProgressStat({
  totalReady,
}: {
  totalReady: number;
}) {
  const [completedCount, setCompletedCount] = useState(0);

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      setCompletedCount(
        Object.values(all).filter((p) => p.completed).length
      );
    };
    sync();
    window.addEventListener("chess-courses:progress", sync);
    return () => window.removeEventListener("chess-courses:progress", sync);
  }, []);

  return (
    <span className="font-mono-tech text-xs text-[var(--ga-fg2)]">
      <strong className="text-[var(--ga-fg1)]">{completedCount}</strong> / {totalReady}{" "}
      completed locally
    </span>
  );
}

export function CourseCard({ course }: { course: CourseInfo }) {
  const [solvedModules, setSolvedModules] = useState(0);
  const readyModules = course.modules.filter((m) => m.isReady);

  useEffect(() => {
    const sync = () => {
      const all = loadAllProgress();
      const count = readyModules.filter(
        (m) => all[moduleStorageKey(course.id, m.moduleId)]?.completed
      ).length;
      setSolvedModules(count);
    };
    sync();
    window.addEventListener("chess-courses:progress", sync);
    return () => window.removeEventListener("chess-courses:progress", sync);
  }, [course.id, readyModules]);

  const pct =
    course.totalChapters > 0
      ? Math.round((readyModules.length / course.totalChapters) * 100)
      : 0;

  return (
    <Link
      href={`/courses/${course.id}`}
      className="fanout-card fanout-card-interactive group flex flex-col justify-between rounded-xl p-5"
    >
      <div className="space-y-3">
        <div className="flex items-start justify-between gap-3">
          <span
            className="font-mono-tech rounded px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider"
            style={{
              backgroundColor:
                readyModules.length > 0
                  ? "var(--ga-accent-bg)"
                  : "var(--ga-chip)",
              color:
                readyModules.length > 0
                  ? "var(--ga-accent)"
                  : "var(--ga-fg3)",
            }}
          >
            {course.type.replace("_", " ")}
          </span>
          <ArrowUpRight className="h-4 w-4 text-[var(--ga-fg3)] transition-transform group-hover:-translate-y-0.5 group-hover:translate-x-0.5 group-hover:text-[var(--ga-fg1)]" />
        </div>

        <div>
          <h2 className="text-base font-semibold tracking-tight text-[var(--ga-fg1)]">
            {course.title}
          </h2>
          <p className="font-mono-tech mt-1 text-xs text-[var(--ga-fg2)]">
            {course.author}
            {course.series ? ` · ${course.series}` : ""}
          </p>
        </div>
      </div>

      <div className="mt-5 space-y-2.5">
        <div
          className="h-1.5 w-full overflow-hidden rounded-full"
          style={{ backgroundColor: "var(--ga-chip)" }}
        >
          <div
            className="h-full rounded-full transition-all"
            style={{
              width: `${pct}%`,
              backgroundColor:
                readyModules.length > 0
                  ? "var(--ga-accent)"
                  : "var(--ga-border-strong)",
            }}
          />
        </div>

        <div className="font-mono-tech flex items-center justify-between text-[11px] text-[var(--ga-fg2)]">
          <span>
            {readyModules.length} / {course.totalChapters} web modules ready
          </span>
          {solvedModules > 0 && (
            <span className="text-[var(--ga-success)]">
              {solvedModules} done
            </span>
          )}
        </div>
      </div>
    </Link>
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
    window.addEventListener("chess-courses:progress", sync);
    return () => window.removeEventListener("chess-courses:progress", sync);
  }, [courseId, mod.moduleId]);

  if (!mod.isReady) {
    return (
      <div
        className="flex items-center justify-between gap-4 rounded-lg border px-4 py-3 opacity-60"
        style={{
          backgroundColor: "var(--ga-sidebar)",
          borderColor: "var(--ga-divider)",
        }}
      >
        <div className="flex items-center gap-3">
          <Lock className="h-3.5 w-3.5 shrink-0 text-[var(--ga-fg3)]" />
          <span className="text-sm text-[var(--ga-fg2)]">{mod.title}</span>
        </div>
        <span className="font-mono-tech text-[11px] uppercase tracking-wider text-[var(--ga-fg3)]">
          Planned
        </span>
      </div>
    );
  }

  return (
    <Link
      href={`/courses/${courseId}/${mod.moduleId}`}
      className="fanout-card fanout-card-interactive group flex flex-wrap items-center justify-between gap-3 rounded-lg px-4 py-3.5"
    >
      <div className="flex items-center gap-3">
        <span
          className={`flex h-6 w-6 shrink-0 items-center justify-center rounded border font-mono-tech text-[11px] font-semibold ${
            done
              ? "border-[var(--ga-success)] bg-[var(--ga-success-bg)] text-[var(--ga-success)]"
              : "border-[var(--ga-border)] bg-[var(--ga-chip)] text-[var(--ga-fg2)]"
          }`}
        >
          {done ? <CheckCircle2 className="h-3.5 w-3.5" /> : mod.order + 1}
        </span>

        <div>
          <div className="text-sm font-medium text-[var(--ga-fg1)] group-hover:text-[var(--ga-accent)]">
            {mod.title}
          </div>
          <div className="font-mono-tech mt-0.5 text-[11px] text-[var(--ga-fg3)]">
            {[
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
            ]
              .filter(Boolean)
              .join(" · ")}
          </div>
        </div>
      </div>

      <span className="fanout-btn-secondary font-mono-tech rounded-md px-2.5 py-1 text-xs group-hover:border-[var(--ga-border-strong)]">
        Open
      </span>
    </Link>
  );
}
