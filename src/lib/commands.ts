import type { CommandItem } from "@/components/Topbar";
import type { CourseInfo, CourseType } from "@/lib/types";

const TYPE_LABEL: Record<CourseType, string> = {
  fundamentals: "Fundamentals",
  game_collection: "Master Games",
  endgames: "Endgames",
  calculation: "Calculation",
  opening_repertoire: "Openings",
};

export function buildHubCommandItems(courses: CourseInfo[]): CommandItem[] {
  const items: CommandItem[] = [
    { href: "/#tracks", tag: "Section", title: "Training Tracks" },
    { href: "/#curriculum", tag: "Section", title: "Full Course Curriculum" },
  ];

  for (const course of courses) {
    items.push({
      href: `/courses/${course.id}`,
      tag: TYPE_LABEL[course.type] || "Course",
      title: `${course.title} (${course.author})`,
    });

    for (const mod of course.modules) {
      if (!mod.isReady) continue;
      items.push({
        href: `/courses/${course.id}/${mod.moduleId}`,
        tag: course.title.split(":")[0],
        title: mod.title,
      });
    }
  }

  return items;
}

export function buildCourseCommandItems(course: CourseInfo): CommandItem[] {
  const items: CommandItem[] = [
    { href: "/", tag: "Hub", title: "All Chess Courses" },
    { href: `#syllabus`, tag: "Section", title: `${course.title} Syllabus` },
  ];

  for (const mod of course.modules) {
    if (!mod.isReady) continue;
    items.push({
      href: `/courses/${course.id}/${mod.moduleId}`,
      tag: `Mod ${String(mod.order + 1).padStart(2, "0")}`,
      title: mod.title,
    });
  }

  return items;
}
