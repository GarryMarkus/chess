import Link from "next/link";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { Topbar } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

export const dynamic = "force-dynamic";

export default function HomePage() {
  const courses = getAllCourses();
  const featuredPositions = getFeaturedLessonPositions();
  const totalReadyModules = courses.reduce(
    (sum, c) => sum + c.modules.filter((m) => m.isReady).length,
    0
  );

  const firstActiveCourse =
    courses.find((c) => c.modules.some((m) => m.isReady)) || courses[0];
  const latestActiveCourse =
    courses.find(
      (c) => c.id === "move-by-move-master-games" && c.modules.some((m) => m.isReady)
    ) || firstActiveCourse;
  const latestReadyList = latestActiveCourse.modules.filter((m) => m.isReady);
  const latestModule = latestReadyList[latestReadyList.length - 1] || null;

  const latestHref = latestModule
    ? `/courses/${latestActiveCourse.id}/${latestModule.moduleId}`
    : `/courses/${firstActiveCourse.id}`;

  const intermediateHref = `/courses/${firstActiveCourse.id}`;
  const cmdItems = buildHubCommandItems(courses);

  return (
    <>
      <Topbar
        pillText="STUDY STUDIO"
        brandHref="/"
        navAriaLabel="Main"
        navItems={[
          { label: "Skill Ladder", href: "#levels" },
          { label: "Curriculum", href: "#curriculum" },
          { label: "Real Moments", href: "#moments" },
          { label: "Workbench", href: intermediateHref },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any level, topic, or module..."
        cmdItems={cmdItems}
      />

      <main>
        {/* Balanced 12-Column Editorial Hero + Interactive Board */}
        <section className="mx-auto max-w-[1180px] px-4 pb-8 pt-8 sm:px-6 lg:pb-10 lg:pt-11">
          <div className="grid items-center gap-8 lg:grid-cols-12">
            <div
              className="glass-panel flex flex-col justify-between rounded-2xl border p-6 sm:p-9 lg:col-span-7"
              style={{
                borderColor: "var(--border)",
              }}
            >
              <div>
                <div
                  className="font-mono-tech mb-4 inline-flex items-center gap-2 rounded-md border px-2.5 py-1 text-[11px] font-bold uppercase tracking-wider"
                  style={{
                    borderColor: "var(--border)",
                    backgroundColor: "var(--chip)",
                    color: "var(--blue)",
                  }}
                >
                  <span className="status-dot" />
                  Split-Pane Study Workbench · Levels 01–04
                </div>

                <h1 className="font-mono-tech text-3xl font-bold leading-[1.18] tracking-tight text-[var(--ink-900)] sm:text-[2.45rem]">
                  Study Tactics, Endgames &amp; Plans.{" "}
                  <span
                    className="inline-block rounded-md border px-2 py-0.5 text-[var(--blue)]"
                    style={{
                      backgroundColor: "var(--elevated)",
                      borderColor: "var(--border-strong)",
                    }}
                  >
                    Board First.
                  </span>
                </h1>

                <p className="mt-4 max-w-xl text-sm leading-relaxed text-[var(--fg2)] sm:text-[15px]">
                  Open any level or module directly in a unified full-board workbench:
                  step through variation trees with keyboard arrows, test calculations
                  move by move, and track mastery across every stage.
                </p>

                <div className="mt-6 flex flex-wrap items-center gap-3">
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
                    <span>Explore Curriculum</span>
                  </a>
                </div>
              </div>

              {/* Clean 3-Column Metrics Strip */}
              <div
                className="mt-8 grid grid-cols-3 gap-4 border-t pt-5"
                style={{ borderColor: "var(--divider)" }}
              >
                <div>
                  <div className="font-mono-tech text-xl font-bold text-[var(--ink-900)] sm:text-2xl">
                    {totalReadyModules}
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Live Modules
                  </div>
                </div>
                <div>
                  <div className="font-mono-tech text-xl font-bold text-[var(--ink-900)] sm:text-2xl">
                    123
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Endgame Positions
                  </div>
                </div>
                <div>
                  <div className="font-mono-tech text-xl font-bold text-[var(--ink-900)] sm:text-2xl">
                    4 Tiers
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Progressive Path
                  </div>
                </div>
              </div>
            </div>

            <div className="mx-auto w-full max-w-[410px] lg:col-span-5 lg:max-w-none">
              <HomePuzzleWidget positions={featuredPositions} />
            </div>
          </div>
        </section>

        <div className="mx-auto max-w-[1180px] px-4 pb-16 sm:px-6">
          <CourseHubExplorer
            courses={courses}
            totalReady={totalReadyModules}
            latestHref={latestHref}
            latestLabel={latestActiveCourse.title}
            latestTitle={latestModule ? latestModule.title : latestActiveCourse.title}
          />

          <footer className="footer">
            <span>
              chess.courses · Progressive Chess Curriculum &amp; Split Workbench
            </span>
            <span className="footer-status">
              <span className="status-dot" />
              {totalReadyModules} modules live across active skill tiers
            </span>
          </footer>
        </div>
      </main>
    </>
  );
}
