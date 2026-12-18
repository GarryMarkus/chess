import type { CourseLevel } from "@/lib/types";

export interface TrackSpec {
  slug: string;
  level: CourseLevel;
  step: string;
  title: string;
  shortTitle: string;
  description: string;
  recommended?: boolean;
}

/**
 * Canonical learning track metadata and URL slugs shared across the homepage,
 * dedicated /tracks/[trackId] roadmap pages, command palette, and lesson workbench.
 */
export const TRACK_SPECS: TrackSpec[] = [
  {
    slug: "intermediate",
    level: "intermediate",
    step: "TRACK 02",
    title: "Intermediate",
    shortTitle: "Intermediate",
    description:
      "Core tactical motifs, essential endgame precision, and classical games explained move by move.",
    recommended: true,
  },
  {
    slug: "upper-intermediate",
    level: "upper_intermediate",
    step: "TRACK 03",
    title: "Upper Intermediate",
    shortTitle: "Upper Intermediate",
    description:
      "Structured positional training, tactical combinations, and complete White and Black opening systems.",
  },
  {
    slug: "advanced",
    level: "advanced",
    step: "TRACK 04",
    title: "Advanced",
    shortTitle: "Advanced",
    description:
      "Dynamic vs. static evaluation, structured candidate-move trees, and deep tournament calculation.",
  },
  {
    slug: "beginner",
    level: "beginner",
    step: "TRACK 01",
    title: "Beginner",
    shortTitle: "Beginner",
    description:
      "Rules, piece movement, basic checkmates, and board fundamentals — upcoming foundation modules.",
  },
];

/** Ordered ladder progression for prev/next track navigation on roadmap pages. */
export const TRACK_LADDER_ORDER: TrackSpec["slug"][] = [
  "beginner",
  "intermediate",
  "upper-intermediate",
  "advanced",
];

export function getTrackBySlug(slug: string): TrackSpec | null {
  return TRACK_SPECS.find((t) => t.slug === slug) || null;
}

export function getTrackByLevel(level: CourseLevel): TrackSpec {
  return TRACK_SPECS.find((t) => t.level === level) || TRACK_SPECS[0];
}

export function getAdjacentTracks(slug: string): {
  prev: TrackSpec | null;
  next: TrackSpec | null;
} {
  const idx = TRACK_LADDER_ORDER.indexOf(slug);
  if (idx === -1) return { prev: null, next: null };
  return {
    prev: idx > 0 ? getTrackBySlug(TRACK_LADDER_ORDER[idx - 1]) : null,
    next:
      idx < TRACK_LADDER_ORDER.length - 1
        ? getTrackBySlug(TRACK_LADDER_ORDER[idx + 1])
        : null,
  };
}
