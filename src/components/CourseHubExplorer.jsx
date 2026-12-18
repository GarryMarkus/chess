"use client";
import Link from "next/link";
import { useMemo } from "react";
import { assetUrl } from "@/lib/assets";
import { TRACK_SPECS } from "@/lib/tracks";
const TRACK_COVERS = {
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
export function CourseHubExplorer({ courses }) {
    const { liveTracks, queuedTracks } = useMemo(() => {
        const subMap = (level, readyCount) => {
            const unit = readyCount === 1 ? "Module" : "Modules";
            const map = {
                intermediate: `Tactics, endgames & master games · ${readyCount} ${unit}`,
                upper_intermediate: `Positional play & openings · ${readyCount} ${unit}`,
                advanced: `Dynamic eval & calculation · ${readyCount} ${unit}`,
                beginner: "Rules, movement & basic checkmates · Foundations",
            };
            return map[level];
        };
        const live = [];
        const queued = [];
        for (const track of TRACK_SPECS) {
            const trackCourses = courses.filter((c) => c.level === track.level);
            const readyCount = trackCourses.reduce((sum, c) => sum + c.modules.filter((m) => m.isReady).length, 0);
            const isLive = readyCount > 0;
            const entry = {
                track,
                sub: subMap(track.level, readyCount),
                cover: TRACK_COVERS[track.level],
                isLive,
            };
            if (isLive) {
                live.push({ ...entry, num: String(live.length + 1).padStart(2, "0") });
            }
            else {
                queued.push(entry);
            }
        }
        return { liveTracks: live, queuedTracks: queued };
    }, [courses]);
    return (<>
      <div id="tracks" className="section-head">
        <h2>
          <img className="pixel-ico" src={assetUrl("/images/pixel-icon-map.svg")} alt="" aria-hidden="true"/>
          <span>Learning tracks</span>
        </h2>
        <span>OPEN TRACK ROADMAP</span>
      </div>

      <section className="roadmap-grid" aria-label="Live Learning Tracks">
        {liveTracks.map(({ track, num, sub, cover }) => (<Link key={track.slug} className="roadmap-card" href={`/tracks/${track.slug}`} data-roadmap-track={track.slug}>
            <div className="roadmap-cover">
              <img src={assetUrl(cover.src)} alt={cover.alt}/>
            </div>
            <div className="roadmap-foot">
              <div>
                <h3 className="roadmap-title">
                  {num} · {track.title}
                </h3>
                <p className="roadmap-sub">{sub}</p>
              </div>
              <span className="tag live">LIVE</span>
            </div>
          </Link>))}
      </section>

      {queuedTracks.length > 0 && (<section className="queued-tracks-band" aria-label="Queued Learning Tracks">
          <div className="queued-tracks-head">
            <span>QUEUED</span>
            <span>UPCOMING FOUNDATIONS</span>
          </div>
          <div className="queued-tracks-list">
            {queuedTracks.map(({ track, sub, cover }) => (<Link key={track.slug} className="queued-track-row" href={`/tracks/${track.slug}`} data-roadmap-track={track.slug}>
                <div className="queued-track-thumb">
                  <img src={assetUrl(cover.src)} alt={cover.alt}/>
                </div>
                <div className="queued-track-body">
                  <h3 className="queued-track-title">{track.title}</h3>
                  <p className="queued-track-sub">{sub}</p>
                </div>
                <span className="tag">QUEUED</span>
              </Link>))}
          </div>
        </section>)}
    </>);
}
