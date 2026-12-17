"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { assetUrl, getTopicImageUrl } from "@/lib/assets";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { CourseInfo, CourseLevel, CourseType } from "@/lib/types";
import { CourseDoneCounter, HomeLatestCheckpoint } from "@/components/CheckpointMeter";

type LevelFilter = "all" | CourseLevel;

interface LevelCardSpec {
  id: CourseLevel;
  title: string;
  sub: string;
  tag: string;
  tagLive?: boolean;
  coverSrc: string;
  coverAlt: string;
}

const LEVEL_CARDS: LevelCardSpec[] = [
  {
    id: "beginner",
    title: "01 · Beginner",
    sub: "Board basics, piece movement, rules & elementary mates · Uploading soon",
    tag: "EMPTY",
    coverSrc: "/images/topics/topic-beginner.webp",
    coverAlt: "Starting chess board focusing on central development squares e4 and d4",
  },
  {
    id: "intermediate",
    title: "02 · Intermediate",
    sub: "Core tactical motifs, essential endgames & instructive move-by-move games",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/topics/topic-tactics.webp",
    coverAlt: "Tactical knight fork position targeting rook and king on wooden board",
  },
  {
    id: "upper_intermediate",
    title: "03 · Upper Intermediate",
    sub: "Structured fundamentals I & II + coordinated White and Black opening systems",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/topics/topic-fundamentals.webp",
    coverAlt: "Central knight outpost and rook seventh-rank control on wooden board",
  },
  {
    id: "advanced",
    title: "04 · Advanced",
    sub: "Dynamic vs. static evaluation, candidate move trees & tournament calculation",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/topics/topic-calculation.webp",
    coverAlt: "Complex middlegame calculation diagram showing candidate attacking lines",
  },
];

const LEVEL_SECTIONS: { id: CourseLevel; heading: string; description: string }[] = [
  {
    id: "beginner",
    heading: "LEVEL 01 · BEGINNER",
    description: "Reserved for foundational lessons — uploads starting soon",
  },
  {
    id: "intermediate",
    heading: "LEVEL 02 · INTERMEDIATE",
    description: "Tactical pattern mastery, core endgames & classic instructive games",
  },
  {
    id: "upper_intermediate",
    heading: "LEVEL 03 · UPPER INTERMEDIATE",
    description: "Structured strategic & tactical fundamentals alongside opening blueprints",
  },
  {
    id: "advanced",
    heading: "LEVEL 04 · ADVANCED",
    description: "Deep calculation, forcing move trees & analytical training",
  },
];

const TYPE_META: Record<CourseType, { label: string; tone: string }> = {
  fundamentals: { label: "FUNDAMENTALS", tone: "rose" },
  game_collection: { label: "INSTRUCTIVE GAMES", tone: "sage" },
  endgames: { label: "ENDGAMES", tone: "" },
  calculation: { label: "CALCULATION", tone: "kraft" },
  opening_repertoire: { label: "OPENINGS", tone: "muted" },
};

export function CourseHubExplorer({
  courses,
  totalReady,
  latestHref,
  latestLabel,
  latestTitle,
}: {
  courses: CourseInfo[];
  totalReady: number;
  latestHref: string;
  latestLabel: string;
  latestTitle: string;
}) {
  const [activeLevel, setActiveLevel] = useState<LevelFilter>("all");
  const [searchQuery, setSearchQuery] = useState("");
  const [completedMap, setCompletedMap] = useState<Record<string, boolean>>({});
  const [openCourses, setOpenCourses] = useState<Record<string, boolean>>(() => {
    const initial: Record<string, boolean> = {};
    let openedFirst = false;
    for (const c of courses) {
      const hasReady = c.modules.some((m) => m.isReady);
      if (hasReady && !openedFirst) {
        initial[c.id] = true;
        openedFirst = true;
      } else {
        initial[c.id] = false;
      }
    }
    return initial;
  });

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

  function selectLevelCard(levelId: CourseLevel) {
    setActiveLevel(levelId);
    const matching = courses.filter((c) => c.level === levelId);
    if (matching.length > 0) {
      setOpenCourses((prev) => {
        const next = { ...prev };
        for (const c of matching) {
          if (c.modules.some((m) => m.isReady) || c.isPlaceholder) {
            next[c.id] = true;
          }
        }
        return next;
      });
    }
    const target = document.getElementById("curriculum");
    if (target) target.scrollIntoView({ behavior: "smooth" });
  }

  const filterTabs: { id: LevelFilter; label: string }[] = useMemo(
    () => [
      { id: "all", label: "All Levels" },
      { id: "beginner", label: "Beginner" },
      { id: "intermediate", label: "Intermediate" },
      { id: "upper_intermediate", label: "Upper Intermediate" },
      { id: "advanced", label: "Advanced" },
    ],
    []
  );

  return (
    <>
      {/* Unified Horizontal Study Loop + Checkpoint Bar */}
      <section className="hub-utility-bar" aria-label="Study Workflow and Progress">
        <div className="utility-flow">
          <div className="mini-label">HOW EACH MODULE WORKS</div>
          <div className="flow-steps-inline">
            <div className="flow-step-chip">
              <span className="flow-step-num">01 · OVERVIEW</span>
              <span className="flow-step-name">Themes &amp; Ideas</span>
            </div>
            <div className="flow-step-chip">
              <span className="flow-step-num">02 · STUDY</span>
              <span className="flow-step-name">Move Tree &amp; Lines</span>
            </div>
            <div className="flow-step-chip">
              <span className="flow-step-num">03 · SOLVE</span>
              <span className="flow-step-name">Board Tactics</span>
            </div>
            <div className="flow-step-chip">
              <span className="flow-step-num">04 · VERIFY</span>
              <span className="flow-step-name">Score &amp; Mastery</span>
            </div>
          </div>
        </div>

        <HomeLatestCheckpoint
          totalReady={totalReady}
          latestHref={latestHref}
          latestLabel={latestLabel}
          latestTitle={latestTitle}
        />
      </section>

      {/* 4-Level Skill Roadmap */}
      <div id="tracks" className="section-head">
        <h2>
          <img
            className="pixel-ico"
            src={assetUrl("/images/pixel-icon-map.svg")}
            alt=""
            aria-hidden="true"
          />
          Curriculum levels
        </h2>
        <span>CLICK A LEVEL TO FILTER</span>
      </div>

      <section className="roadmap-grid" aria-label="Chess Curriculum Skill Levels">
        {LEVEL_CARDS.map((card) => {
          const isSelected = activeLevel === card.id;
          return (
            <button
              key={card.id}
              className={`roadmap-card${isSelected ? " active-track" : ""}`}
              type="button"
              onClick={() => selectLevelCard(card.id)}
            >
              <div className="roadmap-cover">
                <img src={assetUrl(card.coverSrc)} alt={card.coverAlt} />
              </div>
              <div className="roadmap-foot">
                <div>
                  <h3 className="roadmap-title">{card.title}</h3>
                  <p className="roadmap-sub">{card.sub}</p>
                </div>
                <span className={`tag${card.tagLive ? " live" : ""}`}>
                  {card.tag}
                </span>
              </div>
            </button>
          );
        })}
      </section>

      {/* Course Curriculum Explorer by Skill Level */}
      <div id="curriculum" className="section-head" style={{ marginTop: "2.35rem" }}>
        <h2>
          <img
            className="pixel-ico"
            src={assetUrl("/images/pixel-icon-book.svg")}
            alt=""
            aria-hidden="true"
          />
          Topics by skill level
        </h2>
        <span>ORDERED BY PROGRESSION</span>
      </div>

      <div className="track-filter-row" role="tablist" aria-label="Filter topics by skill level">
        {filterTabs.map((tab) => (
          <button
            key={tab.id}
            type="button"
            className={`filter-tab${activeLevel === tab.id ? " active" : ""}`}
            onClick={() => setActiveLevel(tab.id)}
          >
            {tab.label}
          </button>
        ))}
      </div>

      <div className="search-wrap">
        <input
          id="course-search"
          className="search-input"
          type="search"
          placeholder="Filter levels or topics (e.g. mates, pin, fork, endings, outposts, openings)..."
          aria-label="Filter levels and topics"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
        />
      </div>

      <div className="space-y-7">
        {LEVEL_SECTIONS.map((levelSection) => {
          if (activeLevel !== "all" && activeLevel !== levelSection.id) return null;

          const levelCourses = courses.filter((c) => c.level === levelSection.id);

          const matchingCourses = levelCourses
            .map((course) => {
              if (course.isPlaceholder) {
                const placeholderMatches =
                  !q ||
                  `${course.title} ${course.levelLabel} ${course.description}`
                    .toLowerCase()
                    .includes(q);
                return placeholderMatches ? { course, matchingModules: [] } : null;
              }

              const courseHeaderMatches =
                !q ||
                `${course.title} ${course.levelLabel} ${course.description} ${course.repertoire || ""} ${course.type}`
                  .toLowerCase()
                  .includes(q);

              const matchingModules = course.modules.filter((m) => {
                if (!q || courseHeaderMatches) return true;
                return `${m.title} ${m.moduleId} ${m.kind}`.toLowerCase().includes(q);
              });

              if (matchingModules.length === 0) return null;
              return { course, matchingModules };
            })
            .filter((entry): entry is NonNullable<typeof entry> => entry !== null);

          if (matchingCourses.length === 0) return null;

          return (
            <div key={levelSection.id} className="space-y-3">
              <div
                className="flex flex-wrap items-baseline justify-between gap-2 border-b pb-1.5"
                style={{ borderColor: "var(--border)" }}
              >
                <span className="font-mono-tech text-xs font-bold tracking-wider text-[var(--ink-900)]">
                  {levelSection.heading}
                </span>
                <span className="font-mono-tech text-[11px] text-[var(--fg2)]">
                  {levelSection.description}
                </span>
              </div>

              <div className="curriculum-stack">
                {matchingCourses.map(({ course, matchingModules }) => {
                  const readyModules = course.modules.filter((m) => m.isReady);
                  const readyIds = readyModules.map((m) => m.moduleId);
                  const meta = TYPE_META[course.type];
                  const isExpanded = q.length > 0 ? true : Boolean(openCourses[course.id]);

                  if (course.isPlaceholder) {
                    return (
                      <div
                        key={course.id}
                        className="rounded-xl border px-5 py-4 shadow-[var(--shadow-sm)]"
                        style={{
                          backgroundColor: "var(--surface)",
                          borderColor: "var(--border)",
                        }}
                      >
                        <div className="flex flex-wrap items-center justify-between gap-4">
                          <div className="flex items-center gap-3.5">
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} diagram`}
                              className="h-12 w-16 shrink-0 rounded border object-cover"
                              style={{ borderColor: "var(--border-strong)" }}
                            />
                            <div>
                              <div className="flex flex-wrap items-center gap-2">
                                <span className="module-num muted">BEGINNER</span>
                                <span className="font-mono-tech text-sm font-bold text-[var(--ink-900)]">
                                  {course.title}
                                </span>
                              </div>
                              <p className="mt-1 text-xs text-[var(--fg2)]">
                                {course.description}
                              </p>
                            </div>
                          </div>
                          <Link
                            href={`/courses/${course.id}`}
                            className="tag font-mono-tech shrink-0"
                          >
                            EMPTY · COMING SOON
                          </Link>
                        </div>
                      </div>
                    );
                  }

                  const visibleReady = matchingModules.filter((m) => m.isReady);
                  const visiblePlanned = matchingModules.filter((m) => !m.isReady);

                  return (
                    <details
                      key={course.id}
                      className="module-panel"
                      open={isExpanded}
                      onToggle={(e) => {
                        const nextOpen = e.currentTarget.open;
                        setOpenCourses((prev) => ({ ...prev, [course.id]: nextOpen }));
                      }}
                    >
                      <summary>
                        <span className="module-head-left">
                          <span className={`module-num ${readyModules.length > 0 ? meta.tone : "muted"}`}>
                            {meta.label}
                          </span>
                          <span className="module-title">{course.title}</span>
                          {course.color && (
                            <span className="module-author">· {course.color}</span>
                          )}
                        </span>
                        <span className="module-head-right">
                          <CourseDoneCounter courseId={course.id} readyModuleIds={readyIds} />
                          <span className="module-meta">
                            {readyModules.length} / {course.totalChapters} READY
                          </span>
                        </span>
                      </summary>

                      <div className="module-lessons">
                        <div
                          className="flex flex-wrap items-center justify-between gap-3 border-b px-5 py-3 text-xs"
                          style={{
                            borderColor: "var(--divider)",
                            backgroundColor: "var(--elevated)",
                          }}
                        >
                          <div className="flex items-center gap-3">
                            <img
                              src={getTopicImageUrl(course.id)}
                              alt={`${course.title} chess diagram`}
                              className="h-12 w-[76px] shrink-0 rounded border object-cover shadow-[var(--shadow-sm)]"
                              style={{ borderColor: "var(--border-strong)" }}
                            />
                            <div className="flex flex-col gap-0.5">
                              <span className="font-mono-tech font-bold text-[var(--fg1)]">
                                {course.levelLabel} · {course.title}
                              </span>
                              <span className="text-[var(--fg2)]">
                                {course.repertoire ? `${course.repertoire} · ` : ""}
                                {readyModules.length} of {course.totalChapters} modules ready
                              </span>
                            </div>
                          </div>
                          <Link
                            href={`/courses/${course.id}`}
                            className="font-mono-tech font-bold text-[var(--blue)]"
                          >
                            Topic overview &amp; full syllabus -&gt;
                          </Link>
                        </div>

                        {visibleReady.map((mod) => {
                          const isDone = Boolean(
                            completedMap[moduleStorageKey(course.id, mod.moduleId)]
                          );
                          const subtitle = [
                            mod.kind === "game"
                              ? "Annotated Master Game"
                              : mod.kind === "intro"
                                ? "Section Intro"
                                : mod.theoryCount > 0
                                  ? `${mod.theoryCount} studies`
                                  : null,
                            mod.exerciseCount > 0 ? `${mod.exerciseCount} exercises` : null,
                            mod.maxPoints > 0 ? `${mod.maxPoints} pts` : null,
                            mod.hasLatexPdf ? "PDF available" : null,
                          ]
                            .filter(Boolean)
                            .join(" · ");

                          return (
                            <Link
                              key={mod.moduleId}
                              className="lesson-row"
                              href={`/courses/${course.id}/${mod.moduleId}`}
                            >
                              <div className="lesson-row-left">
                                <span className={`lesson-day-code${isDone ? " done" : ""}`}>
                                  {isDone ? "DONE" : `MOD ${String(mod.order + 1).padStart(2, "0")}`}
                                </span>
                                <div>
                                  <div className="lesson-row-title">{mod.title}</div>
                                  {subtitle && <div className="lesson-row-sub">{subtitle}</div>}
                                </div>
                              </div>
                              <span className="lesson-row-action">Open -&gt;</span>
                            </Link>
                          );
                        })}

                        {visiblePlanned.slice(0, q ? 20 : 4).map((mod) => (
                          <div key={mod.moduleId} className="lesson-row planned">
                            <div className="lesson-row-left">
                              <span className="lesson-day-code">QUEUED</span>
                              <div>
                                <div className="lesson-row-title">{mod.title}</div>
                                <div className="lesson-row-sub">Planned in level progression</div>
                              </div>
                            </div>
                            <span className="lesson-row-action">Upcoming</span>
                          </div>
                        ))}

                        {!q && visiblePlanned.length > 4 && (
                          <Link href={`/courses/${course.id}`} className="lesson-row">
                            <div className="lesson-row-left">
                              <span className="lesson-day-code">+ {visiblePlanned.length - 4}</span>
                              <div>
                                <div className="lesson-row-title">
                                  View all {course.modules.length} chapters in {course.title}
                                </div>
                                <div className="lesson-row-sub">
                                  Includes {visiblePlanned.length} upcoming modules in syllabus
                                </div>
                              </div>
                            </div>
                            <span className="lesson-row-action">Syllabus -&gt;</span>
                          </Link>
                        )}
                      </div>
                    </details>
                  );
                })}
              </div>
            </div>
          );
        })}
      </div>
    </>
  );
}
