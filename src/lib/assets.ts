export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH || "";

export function assetUrl(path: string): string {
  const normalized = path.startsWith("/") ? path : `/${path}`;
  return `${BASE_PATH}${normalized}`;
}

const TOPIC_IMAGE_MAP: Record<string, string> = {
  beginner: "/images/editorial/beginner_kids.webp",
  "core-tactical-motifs": "/images/editorial/tactics_battery.webp",
  "essential-endgame-studies": "/images/editorial/endgame_clock.webp",
  "move-by-move-master-games": "/images/editorial/master_games_1914.webp",
  "structured-fundamentals-1": "/images/editorial/fundamentals_simul.webp",
  "structured-fundamentals-2": "/images/editorial/knights_dubrovnik.webp",
  "white-1d4-bf4-system": "/images/editorial/openings_hall.webp",
  "black-1d6-defense": "/images/editorial/knights_duel_1871.webp",
  "deep-calculation-training": "/images/editorial/calculation_street.webp",
};

export function getTopicImageUrl(courseOrTopicId: string): string {
  return assetUrl(TOPIC_IMAGE_MAP[courseOrTopicId] || "/images/editorial/tactics_battery.webp");
}
