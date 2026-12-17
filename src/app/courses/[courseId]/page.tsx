import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft } from "lucide-react";
import { getAllCourses, getCourseById } from "@/lib/curriculum";
import { ModuleRow } from "@/components/CourseProgress";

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
  const course = getCourseById(courseId);
  if (!course) notFound();

  const readyModules = course.modules.filter((m) => m.isReady);
  const firstReady = readyModules[0] || null;

  return (
    <div className="mx-auto max-w-5xl space-y-6 px-4 py-8 sm:px-6">
      <div className="fanout-card rounded-xl p-6">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <Link
            href="/"
            className="font-mono-tech inline-flex items-center gap-1.5 text-xs text-[var(--ga-fg2)] hover:text-[var(--ga-fg1)]"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            All Courses
          </Link>

          <span
            className="font-mono-tech rounded px-2 py-0.5 text-[10px] font-semibold uppercase tracking-wider"
            style={{
              backgroundColor: "var(--ga-accent-bg)",
              color: "var(--ga-accent)",
            }}
          >
            {course.type.replace("_", " ")}
          </span>
        </div>

        <h1 className="mt-3 text-2xl font-semibold tracking-tight text-[var(--ga-fg1)] sm:text-3xl">
          {course.title}
        </h1>
        <p className="font-mono-tech mt-1 text-xs text-[var(--ga-fg2)]">
          {course.author}
          {course.series ? ` · ${course.series}` : ""}
          {course.repertoire ? ` · ${course.repertoire}` : ""}
        </p>

        <div
          className="mt-5 flex flex-wrap items-center justify-between gap-3 border-t pt-4"
          style={{ borderColor: "var(--ga-divider)" }}
        >
          <div className="font-mono-tech text-xs text-[var(--ga-fg2)]">
            <strong className="text-[var(--ga-fg1)]">
              {readyModules.length}
            </strong>{" "}
            of {course.totalChapters} modules built and playable
          </div>

          {firstReady && (
            <Link
              href={`/courses/${course.id}/${firstReady.moduleId}`}
              className="fanout-btn-primary font-mono-tech rounded-md px-3.5 py-2 text-xs font-medium"
            >
              Open First Module
            </Link>
          )}
        </div>
      </div>

      {/* Syllabus List */}
      <section className="space-y-3">
        <div className="flex items-baseline justify-between">
          <h2 className="font-pixel text-sm uppercase tracking-wider text-[var(--ga-fg1)]">
            Course Syllabus
          </h2>
          <span className="font-mono-tech text-xs text-[var(--ga-fg3)]">
            {course.modules.length} entries
          </span>
        </div>

        <div className="space-y-2">
          {course.modules.map((mod) => (
            <ModuleRow key={mod.moduleId} courseId={course.id} mod={mod} />
          ))}
        </div>
      </section>
    </div>
  );
}
