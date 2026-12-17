import { notFound } from "next/navigation";
import { getModuleDetail } from "@/lib/curriculum";
import { LessonWorkspace } from "@/components/LessonWorkspace";

export const dynamic = "force-dynamic";

export default async function ModulePage({
  params,
}: {
  params: Promise<{ courseId: string; moduleId: string }>;
}) {
  const { courseId, moduleId } = await params;
  const detail = getModuleDetail(courseId, moduleId);
  if (!detail) notFound();

  const readyList = detail.course.modules.filter((m) => m.isReady);
  const currentIdx = readyList.findIndex((m) => m.moduleId === moduleId);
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
      prevModule={prevModule}
      nextModule={nextModule}
    />
  );
}
