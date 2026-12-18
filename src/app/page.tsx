import Link from "next/link";
import { ArrowRight, Compass } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { HeroResumeLine } from "@/components/CheckpointMeter";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

export const dynamic = "force-dynamic";

export default function HomePage() {
  const courses = getAllCourses();
  const featuredPositions = getFeaturedLessonPositions();
  const totalReadyModules = courses.reduce(
    (sum, c) => sum + c.modules.filter((m) => m.isReady).length,
    0
  );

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

  const resumeTracks = activeCourses.map((c) => ({
    id: c.id,
    readyModules: c.modules
      .filter((m) => m.isReady)
      .map((m) => ({ moduleId: m.moduleId, title: m.title })),
  }));

  return (
    <main>
      {/* Elevated Full-Viewport Hero Floating Directly Over the Cosmos */}
      <section className="hero-stage px-4 pb-6 pt-8 sm:px-6 sm:pb-8 sm:pt-11">
        <div className="relative z-10 mx-auto max-w-[760px] text-center">
          {/* Minimal Inline Brand Identity (Replaces Sticky Topbar) */}
          <div className="mb-5 inline-flex items-center gap-2.5 rounded-full border border-[var(--border)] bg-[var(--surface)] px-3.5 py-1.5 font-mono-tech text-xs backdrop-blur-md">
            <img
              className="h-4 w-4 shrink-0"
              src={assetUrl("/images/logo-mark.svg")}
              alt=""
              aria-hidden="true"
            />
            <span className="font-bold tracking-tight text-[var(--ink-900)]">
              chess.courses
            </span>
            <span aria-hidden="true" className="h-3 w-px bg-[var(--border-strong)]" />
            <span className="inline-flex items-center gap-1.5 text-[11px] text-[var(--fg2)]">
              <span className="status-dot" />
              {totalReadyModules} live modules
            </span>
          </div>

          <h1 className="font-mono-tech text-[2rem] font-bold leading-[1.14] tracking-[-0.03em] text-[var(--ink-900)] sm:text-[2.7rem]">
            Master Tactics, Endgames{" "}
            <span className="hidden sm:inline">
              <br />
            </span>
            &amp; Strategy.{" "}
            <span className="mapped-word text-[var(--blue)]">Board First.</span>
          </h1>

          <p className="mx-auto mt-3.5 max-w-[520px] text-sm leading-relaxed text-[var(--fg2)] sm:text-[15px]">
            Step through annotated games, drill interactive positions move by
            move, and follow clear roadmaps across every skill tier.
          </p>

          <div className="mt-6 flex flex-wrap items-center justify-center gap-2.5">
            <Link className="btn-primary-dark h-10 px-5 text-xs" href={latestHref}>
              <span>Continue Learning</span>
              <ArrowRight className="h-3.5 w-3.5" />
            </Link>
            <a className="btn-secondary h-10 px-4 text-xs" href="#tracks">
              <Compass className="h-3.5 w-3.5" />
              <span>Explore Tracks</span>
            </a>
            <CommandPaletteButton
              cmdItems={cmdItems}
              cmdPlaceholder="Jump to any track, course, or chapter..."
              label="Search"
              ariaLabel="Open quick search palette"
              className="btn-secondary h-10 px-3.5 text-xs"
            />
          </div>

          <HeroResumeLine
            tracks={resumeTracks}
            totalReady={totalReadyModules}
            latestHref={latestHref}
            latestTitle={
              latestModule ? latestModule.title : latestActiveCourse.title
            }
          />
        </div>
      </section>

      {/* Centered Single Interactive Lesson Preview Stage */}
      <section
        aria-label="Featured interactive exercise"
        className="mx-auto max-w-[960px] px-4 pb-12 sm:px-6"
      >
        <HomePuzzleWidget positions={featuredPositions} />
      </section>

      {/* Learning Tracks Gateway, Quick Drills & Minimal Footer */}
      <div className="mx-auto max-w-[820px] px-4 pb-12 sm:px-6">
        <CourseHubExplorer courses={courses} />

        <footer className="footer mt-10">
          <div className="flex flex-wrap items-center gap-2">
            <span className="font-bold text-[var(--ink-900)]">chess.courses</span>
            <span aria-hidden="true">·</span>
            <span className="footer-status">
              <span className="status-dot" />
              {totalReadyModules} modules live
            </span>
          </div>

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
