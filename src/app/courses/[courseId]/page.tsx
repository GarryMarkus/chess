import Link from "next/link";
import { notFound } from "next/navigation";
import { assetUrl, getTopicImageUrl } from "@/lib/assets";
import { getAllCourses, getCourseById } from "@/lib/curriculum";
import { buildCourseCommandItems } from "@/lib/commands";
import { Topbar } from "@/components/Topbar";
import { CourseSidebarProgress, ModuleRow } from "@/components/CourseProgress";

export const dynamic = "force-dynamic";

export function generateStaticParams() {
  return getAllCourses().map((c) => ({ courseId: c.id }));
}

export default async function CoursePage({
  params,
}: {
  params: Promise<{ courseId: string }>;
}) {
  const { courseId } = await params;
  const allCourses = getAllCourses();
  const course = getCourseById(courseId);
  if (!course) notFound();

  const readyModules = course.modules.filter((m) => m.isReady);
  const firstReady = readyModules[0] || null;
  const cmdItems = buildCourseCommandItems(course);

  return (
    <>
      <Topbar
        pillText={course.levelLabel}
        brandHref="/"
        navAriaLabel="Topic navigation"
        navItems={[
          { label: "All Levels", href: "/" },
          { label: "Curriculum", href: "/#curriculum" },
          { label: "Syllabus", href: "#syllabus" },
          ...(firstReady
            ? [
                {
                  label: "Start First",
                  href: `/courses/${course.id}/${firstReady.moduleId}`,
                },
              ]
            : []),
        ]}
        searchLabel="Jump"
        searchAriaLabel="Open topic command palette"
        cmdPlaceholder={`Search inside ${course.title}...`}
        cmdItems={cmdItems}
      />

      <div className="lesson-shell">
        <aside className="lesson-sidebar" aria-label="Topic Outline">
          <div className="side-group-title">TOPIC // OUTLINE</div>
          <ul className="side-nav">
            <li>
              <a href="#overview">01 · Overview</a>
            </li>
            <li>
              <a href="#syllabus">02 · Syllabus ({course.modules.length})</a>
            </li>
          </ul>

          <div className="side-group-title">CHECKPOINT</div>
          <CourseSidebarProgress
            courseId={course.id}
            readyModuleIds={readyModules.map((m) => m.moduleId)}
            totalChapters={course.totalChapters}
          />

          <details className="side-track-details" open>
            <summary>ALL TOPICS ({allCourses.length})</summary>
            <ul className="side-track-list">
              {allCourses.map((c) => (
                <li key={c.id}>
                  <Link
                    href={`/courses/${c.id}`}
                    className={c.id === course.id ? "current" : undefined}
                  >
                    {c.levelLabel}: {c.title}
                  </Link>
                </li>
              ))}
            </ul>
          </details>
        </aside>

        <main className="lesson-main">
          <nav className="pill-nav" aria-label="Quick section links">
            <Link href="/">All Levels</Link>
            <a href="#overview">01 Overview</a>
            <a href="#syllabus">02 Syllabus</a>
            {firstReady && (
              <Link href={`/courses/${course.id}/${firstReady.moduleId}`}>
                Open Module 01
              </Link>
            )}
          </nav>

          <section id="overview" className="lesson-header-card">
            <div className="flex flex-col gap-5 sm:flex-row sm:items-start sm:justify-between">
              <div className="min-w-0 flex-1">
                <div className="meta-row">
                  <span className="meta-chip blue">{course.levelLabel}</span>
                  <span className="meta-chip">
                    {course.type.replace("_", " ")}
                  </span>
                  <span className="meta-chip">
                    {course.isPlaceholder
                      ? "COMING SOON"
                      : `${readyModules.length} / ${course.totalChapters} READY`}
                  </span>
                  {course.color && (
                    <span className="meta-chip">{course.color} Repertoire</span>
                  )}
                </div>

                <h1>{course.title}</h1>
                <p className="text-sm text-[var(--fg2)]">
                  {course.description}
                </p>
              </div>

              <div
                className="w-40 shrink-0 overflow-hidden rounded-lg border bg-[#422617] shadow-[var(--shadow-md)] sm:w-48"
                style={{ borderColor: "var(--border-strong)" }}
              >
                <img
                  src={getTopicImageUrl(course.id)}
                  alt={`${course.title} chess diagram`}
                  className="aspect-[16/10] w-full object-cover"
                />
              </div>
            </div>

            <div className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t pt-4" style={{ borderColor: "var(--divider)" }}>
              <span className="font-mono-tech text-xs text-[var(--fg2)]">
                {course.isPlaceholder
                  ? "This beginner track is currently empty and reserved for upcoming uploads."
                  : "Interactive move trees, annotated sidelines & tactical boards ordered by level progression."}
              </span>
              {firstReady && (
                <Link
                  href={`/courses/${course.id}/${firstReady.moduleId}`}
                  className="btn-primary-dark"
                >
                  Open First Module -&gt;
                </Link>
              )}
            </div>
          </section>

          <div className="wavy-divider">
            {course.isPlaceholder
              ? "BEGINNER SYLLABUS · RESERVED FOR UPCOMING LESSONS"
              : `TOPIC SYLLABUS · ${course.modules.length} CHAPTERS`}
          </div>

          <section id="syllabus" className="note-section" style={{ padding: 0, overflow: "hidden" }}>
            <div className="note-section-head" style={{ padding: "1rem 1.2rem", margin: 0 }}>
              <span className="sec-num">02</span>
              <img
                className="pixel-ico"
                src={assetUrl("/images/pixel-icon-book.svg")}
                alt=""
                aria-hidden="true"
              />
              <span>Complete Chapter List</span>
            </div>
            <div className="module-lessons">
              {course.modules.length > 0 ? (
                course.modules.map((mod) => (
                  <ModuleRow key={mod.moduleId} courseId={course.id} mod={mod} />
                ))
              ) : (
                <div className="px-6 py-8 text-center">
                  <div className="font-mono-tech text-sm font-bold text-[var(--ink-900)]">
                    No modules uploaded in Beginner yet
                  </div>
                  <p className="mx-auto mt-1.5 max-w-md text-xs text-[var(--fg2)]">
                    Foundational beginner topics will appear here once uploaded. In the meantime, explore the Intermediate and Upper Intermediate modules.
                  </p>
                </div>
              )}
            </div>
          </section>

          <nav className="lesson-pager" aria-label="Course navigation">
            <Link className="pager-card" href="/">
              <span className="pager-dir">Back</span>
              <span className="pager-title">&lt;- All Courses</span>
            </Link>

            <Link
              className="pager-card"
              href="/#curriculum"
              style={{ justifyContent: "center", textAlign: "center" }}
            >
              <span className="pager-dir">Index</span>
              <span className="pager-title">Curriculum Tree</span>
            </Link>

            {firstReady ? (
              <Link
                className="pager-card right"
                href={`/courses/${course.id}/${firstReady.moduleId}`}
              >
                <span className="pager-dir">Start</span>
                <span className="pager-title">{firstReady.title}</span>
              </Link>
            ) : (
              <div className="pager-card right disabled">
                <span className="pager-dir">Status</span>
                <span className="pager-title">Queued in syllabus</span>
              </div>
            )}
          </nav>

          <footer className="footer">
            <span>
              <Link href="/">&lt;- chess.courses</Link> · {course.title}
            </span>
            <span className="footer-status">
              <span className="status-dot" />
              {readyModules.length} ready modules
            </span>
          </footer>
        </main>
      </div>
    </>
  );
}
