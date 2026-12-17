import Link from "next/link";
import { getAllCourses } from "@/lib/curriculum";
import { CourseCard, OverallProgressStat } from "@/components/CourseProgress";

export const dynamic = "force-dynamic";

export default function HomePage() {
  const courses = getAllCourses();
  const activeCourses = courses.filter((c) =>
    c.modules.some((m) => m.isReady)
  );
  const upcomingCourses = courses.filter(
    (c) => !c.modules.some((m) => m.isReady)
  );

  const totalReadyModules = courses.reduce(
    (sum, c) => sum + c.modules.filter((m) => m.isReady).length,
    0
  );

  const recentReady = activeCourses
    .flatMap((c) =>
      c.modules
        .filter((m) => m.isReady)
        .slice(-2)
        .map((m) => ({ course: c, module: m }))
    )
    .slice(0, 6);

  return (
    <div className="mx-auto max-w-6xl space-y-10 px-4 py-8 sm:px-6 sm:py-12">
      {/* Minimal fanout.sh-inspired Hero */}
      <section className="fanout-card rounded-xl p-6 sm:p-8">
        <div className="flex flex-wrap items-center gap-2">
          <span
            className="font-pixel rounded px-2 py-0.5 text-[11px] uppercase"
            style={{
              backgroundColor: "var(--ga-ink-strong)",
              color: "var(--ga-fg-inv)",
            }}
          >
            8-bit Curriculum
          </span>
          <span
            className="font-mono-tech rounded border px-2 py-0.5 text-[11px] text-[var(--ga-fg2)]"
            style={{
              borderColor: "var(--ga-border)",
              backgroundColor: "var(--ga-chip)",
            }}
          >
            {totalReadyModules} interactive modules live
          </span>
        </div>

        <h1 className="mt-4 max-w-2xl text-2xl font-semibold tracking-tight text-[var(--ga-fg1)] sm:text-3xl">
          Structured Chess Training Across Tactics, Strategy, Endgames & Master Games.
        </h1>
        <p className="mt-2.5 max-w-2xl text-sm leading-relaxed text-[var(--ga-fg2)]">
          Every built chapter and game from the PGN curriculum is playable
          directly in your browser with interactive move trees, tactical
          annotations, puzzle verification, and scoring rubrics.
        </p>

        <div
          className="mt-5 flex flex-wrap items-center justify-between gap-4 border-t pt-4"
          style={{ borderColor: "var(--ga-divider)" }}
        >
          <OverallProgressStat totalReady={totalReadyModules} />
          <div className="flex flex-wrap gap-2">
            <Link
              href="/courses/yusupov_fundamentals_1"
              className="fanout-btn-primary font-mono-tech rounded-md px-3.5 py-2 text-xs font-medium"
            >
              Start Fundamentals
            </Link>
            <Link
              href="/courses/giannatos_workbook"
              className="fanout-btn-secondary font-mono-tech rounded-md px-3.5 py-2 text-xs"
            >
              Practice Tactics
            </Link>
          </div>
        </div>
      </section>

      {/* Active Courses Grid */}
      <section className="space-y-4">
        <div className="flex items-baseline justify-between">
          <h2 className="font-pixel text-sm uppercase tracking-wider text-[var(--ga-fg1)]">
            Active Courses ({activeCourses.length})
          </h2>
          <span className="font-mono-tech text-xs text-[var(--ga-fg3)]">
            Ready to study & solve
          </span>
        </div>

        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {activeCourses.map((course) => (
            <CourseCard key={course.id} course={course} />
          ))}
        </div>
      </section>

      {/* Quick Jump to Latest Modules */}
      {recentReady.length > 0 && (
        <section className="space-y-4">
          <div className="flex items-baseline justify-between">
            <h2 className="font-pixel text-sm uppercase tracking-wider text-[var(--ga-fg1)]">
              Featured Ready Modules
            </h2>
            <span className="font-mono-tech text-xs text-[var(--ga-fg3)]">
              Direct launch
            </span>
          </div>

          <div className="grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
            {recentReady.map(({ course, module }) => (
              <Link
                key={`${course.id}-${module.moduleId}`}
                href={`/courses/${course.id}/${module.moduleId}`}
                className="fanout-card fanout-card-interactive rounded-lg p-4"
              >
                <div className="font-mono-tech text-[11px] text-[var(--ga-fg3)]">
                  {course.title}
                </div>
                <div className="mt-1 text-sm font-medium text-[var(--ga-fg1)]">
                  {module.title}
                </div>
                <div className="font-mono-tech mt-2 text-[11px] text-[var(--ga-accent)]">
                  {module.exerciseCount > 0
                    ? `${module.exerciseCount} exercises · ${module.maxPoints} pts`
                    : `${module.theoryCount} ${module.kind === "endgames" ? "studies" : "game"}`}
                </div>
              </Link>
            ))}
          </div>
        </section>
      )}

      {/* Roadmap / Upcoming Courses */}
      {upcomingCourses.length > 0 && (
        <section className="space-y-4">
          <div className="flex items-baseline justify-between">
            <h2 className="font-pixel text-sm uppercase tracking-wider text-[var(--ga-fg2)]">
              Upcoming Courses ({upcomingCourses.length})
            </h2>
            <span className="font-mono-tech text-xs text-[var(--ga-fg3)]">
              In syllabus queue
            </span>
          </div>

          <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {upcomingCourses.map((course) => (
              <CourseCard key={course.id} course={course} />
            ))}
          </div>
        </section>
      )}
    </div>
  );
}
