import { notFound } from "next/navigation";
import { getAllCourses, getCourseById, getModuleDetail } from "@/lib/curriculum";
import type { ModuleDetail } from "@/lib/types";
import { LessonWorkspace } from "@/components/LessonWorkspace";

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
  const secondReady = readyModules[1] || null;

  if (firstReady) {
    const detail = getModuleDetail(course.id, firstReady.moduleId);
    if (detail) {
      return (
        <LessonWorkspace
          detail={detail}
          allCourses={allCourses}
          prevModule={null}
          nextModule={
            secondReady
              ? { moduleId: secondReady.moduleId, title: secondReady.title }
              : null
          }
        />
      );
    }
  }

  // Empty / upcoming topics still open in the identical 3-pane ChessBase workbench with an interactive board
  const fallbackDetail: ModuleDetail = {
    course,
    module: {
      courseId: course.id,
      moduleId: "overview",
      order: 0,
      title: course.isPlaceholder
        ? "Starter Sandbox Board"
        : "Topic Overview & Queued Chapters",
      kind: "workbook",
      isReady: true,
      theoryCount: 0,
      exerciseCount: 0,
      diagramCount: 0,
      maxPoints: 0,
      hasLatexPdf: false,
    },
    overview: [course.description],
    themes: [],
    theoryGames: [],
    exerciseGames: [],
    diagrams: [],
    scoring: null,
  };

  return (
    <LessonWorkspace
      detail={fallbackDetail}
      allCourses={allCourses}
      prevModule={null}
      nextModule={null}
    />
  );
}
