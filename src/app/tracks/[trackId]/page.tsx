import Link from "next/link";
import { notFound } from "next/navigation";
import { assetUrl } from "@/lib/assets";
import { getAllCourses } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import {
  TRACK_SPECS,
  getAdjacentTracks,
  getTrackBySlug,
} from "@/lib/tracks";
import { CommandPaletteButton } from "@/components/Topbar";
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

  return (
    <div className="relative z-10 mx-auto max-w-[880px] px-4 pt-6 sm:px-6 sm:pt-8">
      {/* Lightweight Inline Header Row (Replaces Sticky Navbar) */}
      <div className="mb-1 flex items-center justify-between gap-3">
        <Link
          href="/"
          className="inline-flex items-center gap-2 font-mono-tech text-sm font-bold text-[var(--ink-900)] hover:no-underline"
        >
          <img
            className="h-5 w-5 shrink-0"
            src={assetUrl("/images/logo-mark.svg")}
            alt=""
            aria-hidden="true"
          />
          <span>chess.courses</span>
        </Link>

        <CommandPaletteButton
          cmdItems={cmdItems}
          cmdPlaceholder="Jump to any track, course, or chapter..."
          label="Search"
          ariaLabel="Open quick search palette"
        />
      </div>

      <TrackRoadmap
        track={track}
        courses={trackCourses}
        prevTrack={prev}
        nextTrack={next}
      />
    </div>
  );
}
