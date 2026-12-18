import Link from "next/link";
import { ArrowDown, ArrowRight } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

export const dynamic = "force-dynamic";

export default function HomePage() {
  const courses = getAllCourses();
  const featuredPositions = getFeaturedLessonPositions();

  const activeCourses = courses.filter((c) => c.modules.some((m) => m.isReady));
  const firstActiveCourse = activeCourses[0] || courses[0];
  const latestActiveCourse =
    courses.find(
      (c) => c.id === "move-by-move-master-games" && c.modules.some((m) => m.isReady)
    ) || firstActiveCourse;
  const latestReadyList = latestActiveCourse.modules.filter((m) => m.isReady);
  const latestModule = latestReadyList[latestReadyList.length - 1] || null;

  const latestHref = latestModule
    ? `/courses/${latestActiveCourse.id}/${latestModule.moduleId}`
    : `/courses/${firstActiveCourse.id}`;

  const cmdItems = buildHubCommandItems(courses);

  return (
    <main>
      {/* Monumental Split Masthead + Board-Centered Triptych Hero */}
      <section className="hero-stage px-4 pb-14 pt-6 sm:px-6 sm:pb-16 sm:pt-8">
        <div className="hero-poster">
          {/* Quiet Corner Masthead (Scrolls with page — zero navbar, zero pills) */}
          <div className="hero-masthead-meta">
            <Link
              href="/"
              className="inline-flex items-center gap-2 font-mono-tech text-sm font-bold text-[var(--ink-900)] hover:no-underline"
            >
              <img
                className="h-5 w-5 shrink-0"
                src={assetUrl("/images/logo-mark.svg")}
                alt=""
                aria-hidden="true"
              />
              <span className="tracking-tight">chess.courses</span>
            </Link>

            <CommandPaletteButton
              cmdItems={cmdItems}
              cmdPlaceholder="Jump to any track, course, or chapter..."
              label="Search"
              ariaLabel="Open quick search palette"
              alwaysShowLabel
              className="inline-flex cursor-pointer items-center gap-2 border-0 bg-transparent p-0 font-mono-tech text-xs font-bold text-[var(--fg2)] transition-colors hover:text-[var(--ink-900)]"
            />
          </div>

          {/* Opposing-Edge Monumental Display Headline */}
          <h1 className="hero-split-title">
            <span className="hero-split-left">Think deeper.</span>
            <span className="hero-split-right">Play sharper.</span>
          </h1>

          {/* Horizon Datum Rule with Subtitle & Primary Actions */}
          <div className="hero-horizon">
            <p className="m-0 max-w-[460px] text-sm leading-relaxed text-[var(--fg2)]">
              Structured chess tracks, annotated master games, and interactive
              tactical drills built around the board.
            </p>

            <div className="grid grid-cols-2 gap-2.5 sm:flex sm:shrink-0 sm:items-center">
              <Link
                className="btn-primary-dark h-10 rounded-md px-2.5 text-[11px] whitespace-nowrap sm:px-5 sm:text-xs"
                href={latestHref}
              >
                <span>Continue Learning</span>
                <ArrowRight className="h-3.5 w-3.5 shrink-0" />
              </Link>
              <a
                className="btn-secondary h-10 rounded-md px-2.5 text-[11px] whitespace-nowrap sm:px-4 sm:text-xs"
                href="#tracks"
              >
                <span>Explore Tracks</span>
                <ArrowDown className="h-3.5 w-3.5 shrink-0" />
              </a>
            </div>
          </div>

          {/* 3-Column Board-Centered Architectural Chess Triptych */}
          <HomePuzzleWidget positions={featuredPositions} />
        </div>
      </section>

      {/* Learning Tracks Gateway, Quick Drills & Minimal Footer */}
      <div className="mx-auto max-w-[820px] px-4 pb-12 sm:px-6">
        <CourseHubExplorer courses={courses} />

        <footer className="footer mt-12">
          <span className="font-bold text-[var(--ink-900)]">chess.courses</span>

          <nav
            aria-label="Live tracks"
            className="flex flex-wrap items-center gap-x-4 gap-y-1"
          >
            {activeCourses.map((c) => (
              <Link
                key={c.id}
                href={`/courses/${c.id}`}
                className="text-[var(--fg2)] transition-colors hover:text-[var(--ink-900)]"
              >
                {c.title}
              </Link>
            ))}
          </nav>
        </footer>
      </div>
    </main>
  );
}
