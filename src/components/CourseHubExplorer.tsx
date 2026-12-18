"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { ArrowRight } from "lucide-react";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import { TRACK_SPECS } from "@/lib/tracks";
import type { CourseInfo } from "@/lib/types";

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

export function CourseHubExplorer({ courses }: { courses: CourseInfo[] }) {
  const [completedMap, setCompletedMap] = useState<Record<string, boolean>>({});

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

  const trackCards = useMemo(() => {
    return TRACK_SPECS.map((track) => {
      const trackCourses = courses.filter((c) => c.level === track.level);
      const liveCourses = trackCourses.filter((c) =>
        c.modules.some((m) => m.isReady)
      );
      const readyModules = trackCourses.flatMap((c) =>
        c.modules
          .filter((m) => m.isReady)
          .map((m) => ({ courseId: c.id, moduleId: m.moduleId }))
      );
      return {
        track,
        liveCourseCount: liveCourses.length,
        upcomingCourseCount: trackCourses.length - liveCourses.length,
        readyModules,
      };
    });
  }, [courses]);

  const dailyDrills = useMemo(() => buildDailyDrills(courses), [courses]);

  return (
    <div className="mx-auto max-w-[820px] space-y-12">
      {/* 1. Learning Tracks — Clean 2x2 Gateway to Dedicated Roadmap Pages */}
      <section id="tracks" className="scroll-mt-20 space-y-4">
        <div className="px-1">
          <h2 className="font-mono-tech text-lg font-bold tracking-tight text-[var(--ink-900)]">
            Learning Tracks
          </h2>
          <p className="mt-0.5 text-xs text-[var(--fg2)]">
            Pick a track to view its full roadmap and step through chapters in order.
          </p>
        </div>

        <div className="grid grid-cols-1 gap-3.5 sm:grid-cols-2">
          {trackCards.map(
            ({ track, liveCourseCount, upcomingCourseCount, readyModules }) => {
              const totalReady = readyModules.length;
              const isLive = totalReady > 0;
              const doneCount = readyModules.filter(
                (m) => completedMap[moduleStorageKey(m.courseId, m.moduleId)]
              ).length;
              const pct =
                totalReady > 0 ? Math.round((doneCount / totalReady) * 100) : 0;

              const metaLabel = !isLive
                ? "Coming soon"
                : `${liveCourseCount} ${liveCourseCount === 1 ? "course" : "courses"} · ${totalReady} ${totalReady === 1 ? "module" : "modules"}${
                    upcomingCourseCount > 0 ? ` · ${upcomingCourseCount} upcoming` : ""
                  }`;

              return (
                <Link
                  key={track.slug}
                  href={`/tracks/${track.slug}`}
                  className={`glass-panel group flex h-full flex-col justify-between gap-4 rounded-xl border p-5 transition-colors hover:border-[var(--border-strong)] hover:bg-white/[0.03] hover:no-underline${
                    !isLive ? " opacity-75 hover:opacity-100" : ""
                  }`}
                  style={{
                    borderColor: track.recommended
                      ? "rgba(251, 191, 36, 0.35)"
                      : "var(--border)",
                    borderStyle: isLive ? "solid" : "dashed",
                  }}
                >
                  <div className="space-y-2">
                    <div className="flex items-center justify-between gap-2">
                      <span className="font-mono-tech text-[10.5px] font-bold uppercase tracking-wider text-[var(--blue)]">
                        {track.step}
                      </span>
                      {track.recommended ? (
                        <span className="tag live">START HERE</span>
                      ) : !isLive ? (
                        <span className="tag">UPCOMING</span>
                      ) : null}
                    </div>

                    <h3 className="font-mono-tech text-base font-bold text-[var(--ink-900)] group-hover:text-[var(--blue)]">
                      {track.title}
                    </h3>

                    <p className="text-xs leading-relaxed text-[var(--fg2)]">
                      {track.description}
                    </p>
                  </div>

                  <div className="space-y-2.5">
                    {isLive && doneCount > 0 && (
                      <div className="space-y-1">
                        <div className="flex items-center justify-between font-mono-tech text-[10.5px] text-[var(--fg3)]">
                          <span>Progress</span>
                          <span className="font-bold text-[var(--green)]">
                            {doneCount}/{totalReady} done
                          </span>
                        </div>
                        <div
                          className="h-1 w-full overflow-hidden rounded-full"
                          style={{ backgroundColor: "rgba(255, 255, 255, 0.08)" }}
                        >
                          <div
                            className="h-full rounded-full"
                            style={{
                              width: `${pct}%`,
                              backgroundColor: "var(--green)",
                            }}
                          />
                        </div>
                      </div>
                    )}

                    <div
                      className="flex items-center justify-between gap-2 border-t pt-3 font-mono-tech text-[11px]"
                      style={{ borderColor: "var(--divider)" }}
                    >
                      <span className="text-[var(--fg3)]">{metaLabel}</span>
                      <span className="inline-flex shrink-0 items-center gap-1 font-bold text-[var(--ink-900)] group-hover:text-[var(--blue)]">
                        {isLive ? "View Roadmap" : "Preview"}
                        <ArrowRight className="h-3.5 w-3.5 transition-transform group-hover:translate-x-0.5" />
                      </span>
                    </div>
                  </div>
                </Link>
              );
            }
          )}
        </div>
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
