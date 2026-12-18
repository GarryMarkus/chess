import Link from "next/link";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { Topbar } from "@/components/Topbar";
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

  const workbenchHref = `/courses/${firstActiveCourse.id}`;
  const cmdItems = buildHubCommandItems(courses);

  const resumeTracks = activeCourses.map((c) => ({
    id: c.id,
    readyModules: c.modules
      .filter((m) => m.isReady)
      .map((m) => ({ moduleId: m.moduleId, title: m.title })),
  }));

  return (
    <>
      <Topbar
        pillText="STUDY STUDIO"
        brandHref="/"
        navAriaLabel="Main"
        navItems={[
          { label: "Curriculum", href: "#curriculum" },
          { label: "Practice", href: "#practice" },
          { label: "Workbench", href: workbenchHref },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any level, topic, or module..."
        cmdItems={cmdItems}
      />

      <main>
        {/* Airy Centered Hero Floating Directly Over Cosmos Backdrop */}
        <section className="hero-stage px-4 pb-6 pt-7 sm:px-6 sm:pb-8 sm:pt-9">
          <div className="relative z-10 mx-auto max-w-[740px] text-center">
            <p className="font-mono-tech mb-2.5 text-[11px] font-bold uppercase tracking-widest text-[var(--fg3)]">
              {totalReadyModules} live modules · 123 endgame studies · 4 skill tiers
            </p>

            <h1 className="font-mono-tech text-[1.8rem] font-bold leading-[1.18] tracking-tight text-[var(--ink-900)] sm:text-[2.45rem]">
              Master Tactics, Endgames &amp; Strategy.{" "}
              <span className="mapped-word text-[var(--blue)]">Board First.</span>
            </h1>

            <p className="mx-auto mt-3 max-w-[560px] text-sm leading-relaxed text-[var(--fg2)]">
              Step through annotated variations in a unified split workbench,
              solve positions move by move, and progress across every tier.
            </p>

            <div className="mt-5 flex flex-wrap items-center justify-center gap-3">
              <Link className="btn-primary-dark" href={latestHref}>
                <span>Continue Latest Module</span>
                <svg className="ico" viewBox="0 0 24 24">
                  <path d="M5 12h14m-6-6 6 6-6 6" />
                </svg>
              </Link>
              <a className="btn-secondary" href="#curriculum">
                <svg className="ico" viewBox="0 0 24 24">
                  <path d="M4 6h16M4 12h16M4 18h10" />
                </svg>
                <span>Browse Curriculum</span>
              </a>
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

        {/* Text-First Monospace Curriculum Directory, Drills & Minimal Footer */}
        <div className="mx-auto max-w-[920px] px-4 pb-12 sm:px-6">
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
    </>
  );
}
