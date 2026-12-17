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
        pillText="STUDY HUB"
        brandHref="/"
        navAriaLabel="Main"
        navItems={[
          { label: "Levels", href: "#tracks" },
          { label: "Curriculum", href: "#curriculum" },
          { label: "Latest", href: latestHref },
          { label: "Intermediate", href: intermediateHref },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any level, topic, or game (tactics, pins, endgames, forks, calculation)..."
        cmdItems={cmdItems}
      />

      <main>
        <section className="hero-stage">
          <div className="hub-hero">
            <h1>
              Train Tactics, Endgames &amp; Strategy.
              <br className="hero-break" /> Step by Step.{" "}
              <span className="mapped-word">Verified.</span>
            </h1>
            <p>
              Interactive study modules, annotated master games, endgame drills,
              and tactical calculation trees structured progressively by skill
              level.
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
                <span>Browse by Level</span>
              </a>
            </div>
          </div>
        </section>

        <div className="hub-container">
          <CourseHubExplorer
            courses={courses}
            totalReady={totalReadyModules}
            latestHref={latestHref}
            latestLabel={latestActiveCourse.title}
            latestTitle={latestModule ? latestModule.title : latestActiveCourse.title}
          />

          <footer className="footer">
            <span>
              chess.courses · Progressive Chess Curriculum by Skill Level
            </span>
            <span className="footer-status">
              <span className="status-dot" />
              {totalReadyModules} modules live across active study tracks
            </span>
          </footer>
        </div>
      </main>
    </>
  );
}
