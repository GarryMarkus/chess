import Link from "next/link";
import { ArrowRight } from "lucide-react";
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
      {/* Open Editorial Split Hero — Zero Navbar, Zero Status Pills */}
      <section className="hero-stage px-4 pb-12 pt-10 sm:px-6 sm:pb-16 sm:pt-14 lg:pt-16">
        <div className="relative z-10 mx-auto grid max-w-[980px] items-center gap-10 lg:grid-cols-[1fr_396px] lg:gap-12">
          {/* Left: Clean Editorial Typography Floating Over the Cosmos */}
          <div className="text-center lg:text-left">
            <div className="mb-6 inline-flex items-center gap-2 font-mono-tech text-sm font-bold text-[var(--fg2)]">
              <img
                className="h-5 w-5 shrink-0"
                src={assetUrl("/images/logo-mark.svg")}
                alt=""
                aria-hidden="true"
              />
              <span className="tracking-tight text-[var(--ink-900)]">
                chess.courses
              </span>
            </div>

            <h1 className="font-mono-tech text-[2.35rem] font-bold leading-[1.08] tracking-[-0.035em] text-[var(--ink-900)] sm:text-[3.1rem]">
              Think deeper.
              <br />
              Play{" "}
              <span style={{ color: "var(--blue)" }}>sharper.</span>
            </h1>

            <p className="mx-auto mt-4 max-w-[430px] text-sm leading-relaxed text-[var(--fg2)] sm:text-[15.5px] lg:mx-0">
              Structured chess tracks, annotated master games, and interactive
              tactical drills built around the board.
            </p>

            <div className="mt-7 flex flex-wrap items-center justify-center gap-3 lg:justify-start">
              <Link className="btn-primary-dark h-10 px-5 text-xs" href={latestHref}>
                <span>Continue Learning</span>
                <ArrowRight className="h-3.5 w-3.5" />
              </Link>
              <a className="btn-secondary h-10 px-4 text-xs" href="#tracks">
                <span>Explore Tracks</span>
              </a>
            </div>

            <div className="mt-5 flex justify-center lg:justify-start">
              <CommandPaletteButton
                cmdItems={cmdItems}
                cmdPlaceholder="Jump to any track, course, or chapter..."
                label="Search tracks & chapters"
                ariaLabel="Open quick search palette"
                className="inline-flex cursor-pointer items-center gap-2 border-0 bg-transparent p-0 font-mono-tech text-xs text-[var(--fg3)] transition-colors hover:text-[var(--ink-900)]"
              />
            </div>
          </div>

          {/* Right: Live Interactive Lesson Board Preview */}
          <div className="mx-auto w-full max-w-[396px] lg:mx-0">
            <HomePuzzleWidget positions={featuredPositions} />
          </div>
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
