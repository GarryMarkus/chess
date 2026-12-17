export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH || "";

export function assetUrl(path: string): string {
  const normalized = path.startsWith("/") ? path : `/${path}`;
  return `${BASE_PATH}${normalized}`;
}

const TOPIC_IMAGE_MAP: Record<string, string> = {
  beginner: "/images/topics/topic-beginner.webp",
  "core-tactical-motifs": "/images/topics/topic-tactics.webp",
  "essential-endgame-studies": "/images/topics/topic-endgames.webp",
  "move-by-move-master-games": "/images/topics/topic-master-games.webp",
  "structured-fundamentals-1": "/images/topics/topic-fundamentals.webp",
  "structured-fundamentals-2": "/images/topics/topic-tactics.webp",
  "white-1d4-bf4-system": "/images/topics/topic-openings.webp",
  "black-1d6-defense": "/images/topics/topic-openings.webp",
  "deep-calculation-training": "/images/topics/topic-calculation.webp",
};

export function getTopicImageUrl(courseOrTopicId: string): string {
  return assetUrl(TOPIC_IMAGE_MAP[courseOrTopicId] || "/images/topics/topic-tactics.webp");
}
