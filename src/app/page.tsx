import Link from "next/link";
import { getAllCourses } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { Topbar } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

export const dynamic = "force-dynamic";

export default function HomePage() {
  const courses = getAllCourses();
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
          { label: "Topics", href: "#curriculum" },
          { label: "Between Moves", href: "#humor" },
          { label: "Workbench", href: intermediateHref },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any level, topic, or module..."
        cmdItems={cmdItems}
      />

      <main>
        {/* Asymmetric Split Hero + Live Interactive Warm-Up Board */}
        <section className="mx-auto max-w-[1160px] px-4 pb-6 pt-7 sm:pt-9">
          <div className="grid items-center gap-7 lg:grid-cols-[1.15fr_0.85fr]">
            <div
              className="rounded-2xl border p-6 shadow-[var(--shadow-md)] sm:p-8"
              style={{
                backgroundColor: "var(--surface)",
                borderColor: "var(--border)",
              }}
            >
              <div className="mb-3 inline-flex items-center gap-2 rounded-md border px-2.5 py-1 text-[11px] font-bold uppercase tracking-wider font-mono-tech" style={{ borderColor: "var(--border)", backgroundColor: "var(--chip)", color: "var(--blue)" }}>
                <span className="status-dot" />
                ChessBase-Style Split Workbench · 4 Skill Tiers
              </div>

              <h1 className="font-mono-tech text-2xl font-bold leading-tight tracking-tight text-[var(--ink-900)] sm:text-4xl">
                Study Tactics, Endgames &amp; Master Plans.{" "}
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

              <p className="mt-3.5 max-w-xl text-sm leading-relaxed text-[var(--fg2)] sm:text-[15px]">
                Every topic and chapter launches directly into a full-board 3-pane
                workbench — navigate moves with arrow keys, test lines against
                verified variation trees, and progress smoothly from Beginner to
                Advanced.
              </p>

              <div className="mt-5 flex flex-wrap items-center gap-3">
                <Link className="btn-primary-dark" href={latestHref}>
                  <span>Resume Latest Module</span>
                  <svg className="ico" viewBox="0 0 24 24">
                    <path d="M5 12h14m-6-6 6 6-6 6" />
                  </svg>
                </Link>
                <a className="btn-secondary" href="#curriculum">
                  <svg className="ico" viewBox="0 0 24 24">
                    <path d="M4 6h16M4 12h16M4 18h10" />
                  </svg>
                  <span>Browse Topics</span>
                </a>
              </div>

              {/* Compact Studio Metrics */}
              <div
                className="mt-6 grid grid-cols-3 gap-3 border-t pt-4"
                style={{ borderColor: "var(--divider)" }}
              >
                <div>
                  <div className="font-mono-tech text-lg font-bold text-[var(--ink-900)] sm:text-xl">
                    {totalReadyModules}
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Live Modules
                  </div>
                </div>
                <div>
                  <div className="font-mono-tech text-lg font-bold text-[var(--ink-900)] sm:text-xl">
                    123
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Endgame Studies
                  </div>
                </div>
                <div>
                  <div className="font-mono-tech text-lg font-bold text-[var(--ink-900)] sm:text-xl">
                    01–04
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Skill Levels
                  </div>
                </div>
              </div>
            </div>

            <HomePuzzleWidget />
          </div>
        </section>

        <div className="mx-auto max-w-[1160px] px-4 pb-14">
          <CourseHubExplorer
            courses={courses}
            totalReady={totalReadyModules}
            latestHref={latestHref}
            latestLabel={latestActiveCourse.title}
            latestTitle={latestModule ? latestModule.title : latestActiveCourse.title}
          />

          <footer className="footer">
            <span>
              chess.courses · Structured Chess Study Workbench
            </span>
            <span className="footer-status">
              <span className="status-dot" />
              {totalReadyModules} live modules across active skill levels
            </span>
          </footer>
        </div>
      </main>
    </>
  );
}
