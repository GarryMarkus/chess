"use client";

import Link from "next/link";
import { useMemo } from "react";
import { assetUrl } from "@/lib/assets";
import { TRACK_SPECS } from "@/lib/tracks";
import type { CourseInfo, CourseLevel } from "@/lib/types";

const TRACK_COVERS: Record<CourseLevel, { src: string; alt: string }> = {
  beginner: {
    src: "/images/editorial/beginner_kids.webp",
    alt: "Young players practicing opening moves on a wooden chess set",
  },
  intermediate: {
    src: "/images/editorial/tactics_battery.webp",
    alt: "Queen and knight attacking formation on a wooden chessboard",
  },
  upper_intermediate: {
    src: "/images/editorial/fundamentals_simul.webp",
    alt: "Master demonstrating strategic moves over a wooden tournament board",
  },
  advanced: {
    src: "/images/editorial/calculation_street.webp",
    alt: "Players calculating a complex middlegame position over the board",
  },
};

export function CourseHubExplorer({ courses }: { courses: CourseInfo[] }) {
  const trackCards = useMemo(() => {
    return TRACK_SPECS.map((track, idx) => {
      const trackCourses = courses.filter((c) => c.level === track.level);
      const readyCount = trackCourses.reduce(
        (sum, c) => sum + c.modules.filter((m) => m.isReady).length,
        0
      );
      const isLive = readyCount > 0;
      const cover = TRACK_COVERS[track.level];

      const unit = readyCount === 1 ? "Module" : "Modules";
      const subMap: Record<CourseLevel, string> = {
        intermediate: `Tactics, endgames & master games · ${readyCount} ${unit} Live`,
        upper_intermediate: `Positional play & opening systems · ${readyCount} ${unit} Live`,
        advanced: `Dynamic eval & deep calculation · ${readyCount} ${unit} Live`,
        beginner: "Rules, movement & basic checkmates · Foundations",
      };

      return {
        track,
        num: String(idx + 1).padStart(2, "0"),
        sub: subMap[track.level],
        tag: isLive ? "LIVE" : "QUEUED",
        cover,
      };
    });
  }, [courses]);

  return (
    <>
      <div id="tracks" className="section-head">
        <h2>
          <svg className="ico" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M12 2 2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" />
          </svg>
          <span>Learning tracks</span>
        </h2>
        <span>OPEN TRACK ROADMAP</span>
      </div>

      <section className="roadmap-grid" aria-label="Learning Tracks">
        {trackCards.map(({ track, num, sub, tag, cover }) => (
          <Link
            key={track.slug}
            className="roadmap-card"
            href={`/tracks/${track.slug}`}
            data-roadmap-track={track.slug}
          >
            <div className="roadmap-cover">
              <img src={assetUrl(cover.src)} alt={cover.alt} />
            </div>
            <div className="roadmap-foot">
              <div>
                <h3 className="roadmap-title">
                  {num} · {track.title}
                </h3>
                <p className="roadmap-sub">{sub}</p>
              </div>
              <span className="tag">{tag}</span>
            </div>
          </Link>
        ))}
      </section>
    </>
  );
}
