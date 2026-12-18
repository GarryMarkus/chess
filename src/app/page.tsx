import Link from "next/link";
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
      {/* Monumental Split Masthead + Board-Centered Triptych Hero (matched to python-and-AIML-learning) */}
      <section className="hero-stage">
        <div className="hero-poster">
          <div className="hero-masthead-meta">
            <Link className="brand" href="/">
              <img
                className="brand-logo"
                src={assetUrl("/images/logo-mark.svg")}
                alt=""
                aria-hidden="true"
              />
              <span>chess</span>
            </Link>

            <CommandPaletteButton
              cmdItems={cmdItems}
              cmdPlaceholder="Jump to any track, course, or chapter..."
              label="Search"
              ariaLabel="Open quick search palette"
              alwaysShowLabel
              className="wb-search-btn"
            />
          </div>

          <h1 className="hero-split-title">
            <span className="hero-split-left">THINK DEEPER.</span>
            <span className="hero-split-right">PLAY SHARPER.</span>
          </h1>

          <div className="wb-rule" aria-hidden="true" />

          <div className="hero-horizon">
            <p className="wb-subtitle">
              Structured chess tracks, annotated master games,
              <br className="wb-sub-break" /> and interactive tactical drills
              built around the board.
            </p>

            <div className="wb-cta-pair">
              <Link className="btn-primary-dark" href={latestHref}>
                <span>Continue Learning</span>
                <svg className="ico" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M5 12h14m-6-6 6 6-6 6" />
                </svg>
              </Link>
              <a className="btn-secondary" href="#tracks">
                <span>Explore Tracks</span>
                <svg className="ico" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M12 5v14m-6-6 6 6 6-6" />
                </svg>
              </a>
            </div>
          </div>

          <div className="wb-rule" aria-hidden="true" />

          <HomePuzzleWidget positions={featuredPositions} />
        </div>
      </section>

      <div className="hub-container">
        <CourseHubExplorer courses={courses} />

        <footer className="footer">
          <span>
            chess ·{" "}
            <Link href="/tracks/intermediate">Intermediate</Link> ·{" "}
            <Link href="/tracks/upper-intermediate">Upper Intermediate</Link> ·{" "}
            <Link href="/tracks/advanced">Advanced</Link> ·{" "}
            <Link href="/tracks/beginner">Beginner</Link>
          </span>
        </footer>
      </div>
    </main>
  );
}
