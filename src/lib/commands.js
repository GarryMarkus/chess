import { TRACK_SPECS } from "@/lib/tracks";
export function buildHubCommandItems(courses) {
    const items = [
        { href: "/#tracks", tag: "Section", title: "Learning Tracks" },
        { href: "/booklets", tag: "PDFs", title: "Chapter Booklets Index" },
        ...TRACK_SPECS.map((t) => ({
            href: `/tracks/${t.slug}`,
            tag: "Roadmap",
            title: `${t.title} Track Roadmap`,
        })),
    ];
    for (const course of courses) {
        items.push({
            href: `/courses/${course.id}`,
            tag: course.levelLabel,
            title: course.title,
        });
        for (const mod of course.modules) {
            if (!mod.isReady)
                continue;
            items.push({
                href: `/courses/${course.id}/${mod.moduleId}`,
                tag: `${course.levelLabel} · ${course.title}`,
                title: mod.title,
            });
        }
    }
    return items;
}
export function buildCourseCommandItems(course) {
    const items = [
        { href: "/", tag: "Hub", title: "All Skill Levels & Topics" },
        { href: `#syllabus`, tag: course.levelLabel, title: `${course.title} Syllabus` },
    ];
    for (const mod of course.modules) {
        if (!mod.isReady)
            continue;
        items.push({
            href: `/courses/${course.id}/${mod.moduleId}`,
            tag: `Mod ${String(mod.order + 1).padStart(2, "0")}`,
            title: mod.title,
        });
    }
    return items;
}
