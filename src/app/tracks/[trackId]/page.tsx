import { notFound } from "next/navigation";
import { getAllCourses } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import {
  TRACK_SPECS,
  getAdjacentTracks,
  getTrackBySlug,
} from "@/lib/tracks";
import { Topbar } from "@/components/Topbar";
import { TrackRoadmap } from "@/components/TrackRoadmap";

export const dynamic = "force-dynamic";

export function generateStaticParams() {
  return TRACK_SPECS.map((t) => ({ trackId: t.slug }));
}

export default async function TrackPage({
  params,
}: {
  params: Promise<{ trackId: string }>;
}) {
  const { trackId } = await params;
  const track = getTrackBySlug(trackId);
  if (!track) notFound();

  const allCourses = getAllCourses();
  const trackCourses = allCourses.filter((c) => c.level === track.level);
  const { prev, next } = getAdjacentTracks(track.slug);
  const cmdItems = buildHubCommandItems(allCourses);

  const firstLiveCourse =
    trackCourses.find((c) => c.modules.some((m) => m.isReady)) ||
    allCourses.find((c) => c.modules.some((m) => m.isReady)) ||
    allCourses[0];

  return (
    <>
      <Topbar
        pillText="ROADMAP"
        brandHref="/"
        navAriaLabel="Track navigation"
        navItems={[
          { label: "All Tracks", href: "/#tracks" },
          { label: "Practice", href: "/#practice" },
          { label: "Workbench", href: `/courses/${firstLiveCourse.id}` },
        ]}
        searchLabel="Search"
        searchAriaLabel="Open command palette"
        cmdPlaceholder="Jump to any track, course, or chapter..."
        cmdItems={cmdItems}
      />

      <TrackRoadmap
        track={track}
        courses={trackCourses}
        prevTrack={prev}
        nextTrack={next}
      />
    </>
  );
}
