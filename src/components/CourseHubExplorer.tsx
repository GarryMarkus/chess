"use client";

import Link from "next/link";
import { useEffect, useMemo, useState } from "react";
import { assetUrl, getCourseCoverUrl } from "@/lib/assets";
import { loadAllProgress, moduleStorageKey } from "@/lib/progress";
import type { CourseInfo, CourseType } from "@/lib/types";
import { CourseDoneCounter, HomeLatestCheckpoint } from "@/components/CheckpointMeter";

type FilterCategory =
  | "all"
  | "fundamentals"
  | "game_collection"
  | "endgames"
  | "calculation"
  | "opening_repertoire"
  | "calc_openings";

interface RoadmapPillar {
  id: FilterCategory;
  title: string;
  sub: string;
  tag: string;
  tagLive?: boolean;
  coverSrc: string;
  coverAlt: string;
}

const ROADMAP_PILLARS: RoadmapPillar[] = [
  {
    id: "fundamentals",
    title: "01 · Tactics & Fundamentals",
    sub: "Yusupov & Giannatos workbooks · Mates, forks, pins, double attacks",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/books/art_wood_tactics.webp",
    coverAlt: "Wooden chessboard tactics photography from Build Up Your Chess",
  },
  {
    id: "game_collection",
    title: "02 · Annotated Master Games",
    sub: "Chernev Logical Chess · Kingside attacks, Queen's Pawn & positional ideas",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/books/art_knights.webp",
    coverAlt: "Confronting knights artwork from Logical Chess Move By Move",
  },
  {
    id: "endgames",
    title: "03 · Endgame Technique",
    sub: "Basic Endings For Beginners · 123 king, pawn, rook & minor-piece studies",
    tag: "LIVE",
    tagLive: true,
    coverSrc: "/images/books/basic_endings.webp",
    coverAlt: "Endgame study board artwork from Silman's Complete Endgame Course",
  },
  {
    id: "calc_openings",
    title: "04 · Calculation & Openings",
    sub: "R.B. Ramesh calculation + London System & 1...d6 repertoire blueprints",
    tag: "ACTIVE",
    coverSrc: "/images/books/yusupov_evolution_1.webp",
    coverAlt: "Training cover artwork from Yusupov Chess Evolution",
  },
];

const TYPE_META: Record<CourseType, { label: string; tone: string }> = {
  fundamentals: { label: "FUNDAMENTALS", tone: "rose" },
  game_collection: { label: "MASTER GAMES", tone: "sage" },
  endgames: { label: "ENDGAMES", tone: "" },
  calculation: { label: "CALCULATION", tone: "kraft" },
  opening_repertoire: { label: "OPENINGS", tone: "muted" },
};

function matchesFilter(type: CourseType, filter: FilterCategory): boolean {
  if (filter === "all") return true;
  if (filter === "calc_openings") {
    return type === "calculation" || type === "opening_repertoire";
  }
  return type === filter;
}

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
  const [activeFilter, setActiveFilter] = useState<FilterCategory>("all");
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

  function selectRoadmapTrack(cat: FilterCategory) {
    setActiveFilter(cat);
    const matching = courses.filter((c) => matchesFilter(c.type, cat));
    if (matching.length > 0) {
      setOpenCourses((prev) => {
        const next = { ...prev };
        for (const c of matching) {
          if (c.modules.some((m) => m.isReady)) next[c.id] = true;
        }
        return next;
      });
    }
    const target = document.getElementById("curriculum");
    if (target) target.scrollIntoView({ behavior: "smooth" });
  }

  const filterTabs: { id: FilterCategory; label: string }[] = useMemo(
    () => [
      { id: "all", label: "All Courses" },
      { id: "fundamentals", label: "Fundamentals" },
      { id: "game_collection", label: "Master Games" },
      { id: "endgames", label: "Endgames" },
      { id: "calculation", label: "Calculation" },
      { id: "opening_repertoire", label: "Openings" },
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

      {/* 4-Pillar Visual Roadmap */}
      <div id="tracks" className="section-head">
        <h2>
          <img
            className="pixel-ico"
            src={assetUrl("/images/pixel-icon-map.svg")}
            alt=""
            aria-hidden="true"
          />
          Training tracks
        </h2>
        <span>CLICK A TRACK TO FILTER</span>
      </div>

      <section className="roadmap-grid" aria-label="Chess Training Tracks">
        {ROADMAP_PILLARS.map((pillar) => {
          const isSelected = activeFilter === pillar.id;
          return (
            <button
              key={pillar.id}
              className={`roadmap-card${isSelected ? " active-track" : ""}`}
              type="button"
              onClick={() => selectRoadmapTrack(pillar.id)}
            >
              <div className="roadmap-cover">
                <img src={assetUrl(pillar.coverSrc)} alt={pillar.coverAlt} />
              </div>
              <div className="roadmap-foot">
                <div>
                  <h3 className="roadmap-title">{pillar.title}</h3>
                  <p className="roadmap-sub">{pillar.sub}</p>
                </div>
                <span className={`tag${pillar.tagLive ? " live" : ""}`}>
                  {pillar.tag}
                </span>
              </div>
            </button>
          );
        })}
      </section>

      {/* Course Curriculum Explorer */}
      <div id="curriculum" className="section-head" style={{ marginTop: "2.35rem" }}>
        <h2>
          <img
            className="pixel-ico"
            src={assetUrl("/images/pixel-icon-book.svg")}
            alt=""
            aria-hidden="true"
          />
          Course curriculum
        </h2>
        <span>EXPAND ANY COURSE</span>
      </div>

      <div className="track-filter-row" role="tablist" aria-label="Filter courses by track">
        {filterTabs.map((tab) => (
          <button
            key={tab.id}
            type="button"
            className={`filter-tab${activeFilter === tab.id ? " active" : ""}`}
            onClick={() => setActiveFilter(tab.id)}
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
          placeholder="Filter courses or modules (e.g. mates, pin, fork, endings, Capablanca, London)..."
          aria-label="Filter courses and modules"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
        />
      </div>

      <div className="curriculum-stack">
        {courses.map((course) => {
          if (!matchesFilter(course.type, activeFilter)) return null;

          const courseHeaderMatches =
            !q ||
            `${course.title} ${course.author} ${course.series || ""} ${course.repertoire || ""} ${course.type}`
              .toLowerCase()
              .includes(q);

          const matchingModules = course.modules.filter((m) => {
            if (!q || courseHeaderMatches) return true;
            return `${m.title} ${m.moduleId} ${m.kind}`.toLowerCase().includes(q);
          });

          if (matchingModules.length === 0) return null;

          const readyModules = course.modules.filter((m) => m.isReady);
          const readyIds = readyModules.map((m) => m.moduleId);
          const meta = TYPE_META[course.type];
          const isExpanded = q.length > 0 ? true : Boolean(openCourses[course.id]);

          // Keep ready modules at top, and show upcoming planned placeholders concisely below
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
                  <span className="module-author">· {course.author}</span>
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
                      src={getCourseCoverUrl(course.id)}
                      alt={`${course.title} artwork`}
                      className="h-14 w-11 shrink-0 rounded border object-cover shadow-[var(--shadow-sm)]"
                      style={{ borderColor: "var(--border-strong)" }}
                    />
                    <div className="flex flex-col gap-0.5">
                      <span className="font-mono-tech font-bold text-[var(--fg1)]">
                        {course.series || "Chess Study Curriculum"}
                      </span>
                      <span className="font-mono-tech text-[var(--fg2)]">
                        {course.repertoire ? course.repertoire : `${readyModules.length} of ${course.totalChapters} modules ready`}
                      </span>
                    </div>
                  </div>
                  <Link
                    href={`/courses/${course.id}`}
                    className="font-mono-tech font-bold text-[var(--blue)]"
                  >
                    Course overview &amp; full syllabus -&gt;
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
                        <div className="lesson-row-sub">In PGN &amp; workbook build queue</div>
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
                          Includes {visiblePlanned.length} planned modules in syllabus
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
    </>
  );
}
