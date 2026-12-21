import { notFound } from "next/navigation";
import { getAllCourses } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { TRACK_SPECS, getAdjacentTracks, getTrackBySlug, } from "@/lib/tracks";
import { SiteHeader } from "@/components/SiteHeader";
import { TrackRoadmap } from "@/components/TrackRoadmap";
import { SiteFooter } from "@/components/SiteFooter";
export function generateStaticParams() {
    return TRACK_SPECS.map((t) => ({ trackId: t.slug }));
}
export default async function TrackPage({ params, }) {
    const { trackId } = await params;
    const track = getTrackBySlug(trackId);
    if (!track)
        notFound();
    const allCourses = getAllCourses();
    const trackCourses = allCourses.filter((c) => c.level === track.level);
    const { prev, next } = getAdjacentTracks(track.slug);
    const cmdItems = buildHubCommandItems(allCourses);
    return (<>
      <SiteHeader cmdItems={cmdItems} />
      <div className="relative z-10 mx-auto max-w-[880px] px-4 sm:px-6">
        <TrackRoadmap track={track} courses={trackCourses} prevTrack={prev} nextTrack={next}/>
        <SiteFooter />
      </div>
    </>);
}
