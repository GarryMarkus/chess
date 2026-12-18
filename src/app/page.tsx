import Link from "next/link";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { Topbar } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { HomeResumeStrip, type ActiveTrackSummary } from "@/components/CheckpointMeter";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

const TRACK_SHORT_TITLES: Record<string, string> = {
  "core-tactical-motifs": "Core Tactical Motifs",
  "essential-endgame-studies": "Essential Endgames",
  "move-by-move-master-games": "Instructive Games",
  "structured-fundamentals-1": "Fundamentals I",
  "deep-calculation-training": "Deep Calculation",
};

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

  const activeTracks: ActiveTrackSummary[] = courses
    .filter((c) => c.modules.some((m) => m.isReady))
    .map((c) => ({
      id: c.id,
      title: c.title,
      shortTitle: TRACK_SHORT_TITLES[c.id] || c.title,
      levelLabel: c.levelLabel,
      readyModules: c.modules
        .filter((m) => m.isReady)
        .map((m) => ({ moduleId: m.moduleId, title: m.title })),
      href: `/courses/${c.id}`,
    }));

  return (
    <>
      <Topbar
        pillText="STUDY STUDIO"
        brandHref="/"
        navAriaLabel="Main"
        navItems={[
          { label: "Skill Ladder", href: "#levels" },
          { label: "Curriculum", href: "#curriculum" },
          { label: "Workbench", href: intermediateHref },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any level, topic, or module..."
        cmdItems={cmdItems}
      />

      <main>
        {/* Above-the-Fold Split Hero + Live Preview Board */}
        <section className="mx-auto max-w-[1180px] px-4 pb-4 pt-4 sm:px-6 lg:pb-6 lg:pt-5">
          <div className="grid items-center gap-5 lg:grid-cols-12 lg:gap-6">
            <div
              className="glass-panel flex flex-col justify-between rounded-2xl border p-5 sm:p-6 lg:col-span-7"
              style={{
                borderColor: "var(--border)",
              }}
            >
              <div>
                <h1 className="font-mono-tech text-2xl font-bold leading-[1.15] tracking-tight text-[var(--ink-900)] sm:text-[2.1rem]">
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

                <p className="mt-2.5 max-w-lg text-sm leading-snug text-[var(--fg2)]">
                  Step through annotated variations in a unified full-board
                  workbench, test candidate moves live, and track mastery across
                  every tier.
                </p>

                <div className="mt-4 flex flex-wrap items-center gap-2.5">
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

              {/* Compact 3-Column Metrics Strip */}
              <div
                className="mt-5 grid grid-cols-3 gap-3 border-t pt-3.5"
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
                    Endgame Positions
                  </div>
                </div>
                <div>
                  <div className="font-mono-tech text-lg font-bold text-[var(--ink-900)] sm:text-xl">
                    4 Tiers
                  </div>
                  <div className="font-mono-tech text-[11px] text-[var(--fg2)]">
                    Skill Ladder
                  </div>
                </div>
              </div>
            </div>

            <div className="mx-auto w-full max-w-[390px] lg:col-span-5 lg:max-w-none">
              <HomePuzzleWidget positions={featuredPositions} />
            </div>
          </div>
        </section>

        <HomeResumeStrip
          tracks={activeTracks}
          totalReady={totalReadyModules}
          latestHref={latestHref}
          latestLabel={latestActiveCourse.title}
          latestTitle={latestModule ? latestModule.title : latestActiveCourse.title}
        />

        <div className="mx-auto max-w-[1180px] px-4 pb-12 sm:px-6">
          <CourseHubExplorer
            courses={courses}
            totalReady={totalReadyModules}
            latestHref={latestHref}
            latestLabel={latestActiveCourse.title}
            latestTitle={latestModule ? latestModule.title : latestActiveCourse.title}
          />

          <footer className="footer">
            <div className="flex flex-wrap items-center gap-2">
              <span className="font-bold text-[var(--ink-900)]">chess.courses</span>
              <span aria-hidden="true">·</span>
              <span className="footer-status">
                <span className="status-dot" />
                {totalReadyModules} live modules
              </span>
            </div>

            <nav aria-label="Live tracks" className="flex flex-wrap items-center gap-x-4 gap-y-1">
              {courses
                .filter((c) => c.modules.some((m) => m.isReady))
                .map((c) => (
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
