import type { CommandItem } from "@/components/Topbar";
import type { CourseInfo } from "@/lib/types";

export function buildHubCommandItems(courses: CourseInfo[]): CommandItem[] {
  const items: CommandItem[] = [
    { href: "/#tracks", tag: "Section", title: "Skill Levels & Topic Tracks" },
    { href: "/#curriculum", tag: "Section", title: "Full Curriculum by Level" },
  ];

  for (const course of courses) {
    items.push({
      href: `/courses/${course.id}`,
      tag: course.levelLabel,
      title: course.title,
    });

    for (const mod of course.modules) {
      if (!mod.isReady) continue;
      items.push({
        href: `/courses/${course.id}/${mod.moduleId}`,
        tag: `${course.levelLabel} · ${course.title}`,
        title: mod.title,
      });
    }
  }

  return items;
}

export function buildCourseCommandItems(course: CourseInfo): CommandItem[] {
  const items: CommandItem[] = [
    { href: "/", tag: "Hub", title: "All Skill Levels & Topics" },
    { href: `#syllabus`, tag: course.levelLabel, title: `${course.title} Syllabus` },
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
