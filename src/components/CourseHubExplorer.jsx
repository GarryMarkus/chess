import Link from "next/link";
import { ArrowUpRight, Layers } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { LEVEL_METADATA } from "@/lib/curriculum";
import { TRACK_LADDER_ORDER, TRACK_SPECS } from "@/lib/tracks";

const topics = {
  intermediate: "Tactics, endgames and master games",
  upper_intermediate: "Positional play and opening principles",
  advanced: "Dynamic positions and deep calculation",
  beginner: "Piece movement, rules and basic mates",
};

export function CourseHubExplorer({ courses }) {
  const tracks = TRACK_LADDER_ORDER.map((slug) => {
    const track = TRACK_SPECS.find((item) => item.slug === slug);
    const modules = courses
      .filter((course) => course.level === track.level)
      .flatMap((course) => course.modules)
      .filter((mod) => mod.isReady);
    return { ...track, count: modules.length };
  });
  const total = tracks.reduce((sum, track) => sum + track.count, 0);

  return (
    <section id="tracks" aria-labelledby="tracks-title" className="home-tracks">
      <div className="tracks-heading">
        <Layers size={23} aria-hidden="true" />
        <h2 id="tracks-title">Learning tracks</h2>
        <span>{total} modules</span>
      </div>
      <div className="tracks-grid">
        {tracks.map(({ slug, level, title, count }) => {
          const { coverSrc, coverAlt } = LEVEL_METADATA[level];
          const difficulty = TRACK_LADDER_ORDER.indexOf(slug);
          return (
            <Link
              key={slug}
              href={`/tracks/${slug}`}
              className={`track-preview${count ? "" : " is-upcoming"}`}
              data-roadmap-track={slug}
            >
              <img src={assetUrl(coverSrc)} alt={coverAlt} />
              <div className="track-caption">
                <div className="track-meta">
                  <span className="track-difficulty" aria-hidden="true">
                    {TRACK_LADDER_ORDER.map((step, i) => (
                      <i key={step} className={i <= difficulty ? "filled" : undefined} />
                    ))}
                  </span>
                  {count ? `${count} ${count === 1 ? "module" : "modules"}` : "Coming soon"}
                </div>
                <h3>{title} <ArrowUpRight size={19} aria-hidden="true" /></h3>
                <p>{topics[level]}</p>
              </div>
            </Link>
          );
        })}
      </div>
    </section>
  );
}
