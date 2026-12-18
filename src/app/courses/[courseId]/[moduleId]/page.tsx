import { notFound } from "next/navigation";
import { getAllCourses, getModuleDetail } from "@/lib/curriculum";
import { LessonWorkspace } from "@/components/LessonWorkspace";

export function generateStaticParams() {
  const courses = getAllCourses();
  const params: { courseId: string; moduleId: string }[] = [];
  for (const course of courses) {
    for (const mod of course.modules) {
      if (!mod.isReady) continue;
      params.push({ courseId: course.id, moduleId: mod.moduleId });
    }
  }
  return params;
}

export default async function ModulePage({
  params,
}: {
  params: Promise<{ courseId: string; moduleId: string }>;
}) {
  const { courseId, moduleId } = await params;
  const detail = getModuleDetail(courseId, moduleId);
  if (!detail) notFound();

  const allCourses = getAllCourses();
  const readyList = detail.course.modules.filter((m) => m.isReady);
  const currentIdx = readyList.findIndex((m) => m.moduleId === detail.module.moduleId);
  const prevModule =
    currentIdx > 0
      ? {
          moduleId: readyList[currentIdx - 1].moduleId,
          title: readyList[currentIdx - 1].title,
        }
      : null;
  const nextModule =
    currentIdx !== -1 && currentIdx < readyList.length - 1
      ? {
          moduleId: readyList[currentIdx + 1].moduleId,
          title: readyList[currentIdx + 1].title,
        }
      : null;

  return (
    <LessonWorkspace
      detail={detail}
      allCourses={allCourses}
      prevModule={prevModule}
      nextModule={nextModule}
    />
  );
}
