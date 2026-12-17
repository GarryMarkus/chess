import Link from "next/link";
import { getAllCourses } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { Topbar } from "@/components/Topbar";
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
    courses.find((c) => c.id === "chernev_logical_chess" && c.modules.some((m) => m.isReady)) ||
    firstActiveCourse;
  const latestReadyList = latestActiveCourse.modules.filter((m) => m.isReady);
  const latestModule = latestReadyList[latestReadyList.length - 1] || null;

  const latestHref = latestModule
    ? `/courses/${latestActiveCourse.id}/${latestModule.moduleId}`
    : `/courses/${firstActiveCourse.id}`;

  const startCourseHref = `/courses/${firstActiveCourse.id}`;
  const cmdItems = buildHubCommandItems(courses);

  return (
    <>
      <Topbar
        pillText="PGN HUB"
        brandHref="/"
        navAriaLabel="Main"
        navItems={[
          { label: "Tracks", href: "#tracks" },
          { label: "Curriculum", href: "#curriculum" },
          { label: "Latest", href: latestHref },
          { label: "Fundamentals", href: startCourseHref },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any course, chapter, or game (yusupov, pins, endpoints, capablanca)..."
        cmdItems={cmdItems}
      />

      <main>
        <section className="hero-stage">
          <div className="hub-hero">
            <h1>
              Train Tactics, Endgames &amp; Master Games.
              <br className="hero-break" /> Move by Move.{" "}
              <span className="mapped-word">Verified.</span>
            </h1>
            <p>
              Interactive PGN study modules, annotated master games, endgame
              guides, and tactical puzzle trees with local progress tracking.
            </p>
            <div className="hero-cta-row">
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
          </div>
        </section>

        <div className="hub-container">
          <CourseHubExplorer
            courses={courses}
            totalReady={totalReadyModules}
            latestHref={latestHref}
            latestLabel={latestActiveCourse.title.split(":")[0]}
            latestTitle={latestModule ? latestModule.title : latestActiveCourse.title}
          />

          <footer className="footer">
            <span>
              chess.courses · Interactive PGN &amp; LaTeX Workbook Curriculum
            </span>
            <span className="footer-status">
              <span className="status-dot" />
              {totalReadyModules} modules live across {courses.length} courses
            </span>
          </footer>
        </div>
      </main>
    </>
  );
}
