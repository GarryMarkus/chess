import { getAllCourses } from "@/lib/curriculum";
import { TRACK_SPECS } from "@/lib/tracks";
export const dynamic = "force-static";
const SITE_URL = "https://chess.garrymarkus.xyz";
export default function sitemap() {
    const entries = [
        {
            url: `${SITE_URL}/`,
        },
        {
            url: `${SITE_URL}/booklets/`,
        },
    ];
    for (const track of TRACK_SPECS) {
        entries.push({
            url: `${SITE_URL}/tracks/${track.slug}/`,
        });
    }
    const courses = getAllCourses();
    for (const course of courses) {
        entries.push({
            url: `${SITE_URL}/courses/${course.id}/`,
        });
        for (const mod of course.modules) {
            if (!mod.isReady)
                continue;
            entries.push({
                url: `${SITE_URL}/courses/${course.id}/${mod.moduleId}/`,
            });
        }
    }
    return entries;
}
