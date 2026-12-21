export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH || "";
export function assetUrl(path) {
    const normalized = path.startsWith("/") ? path : `/${path}`;
    return `${BASE_PATH}${normalized}`;
}
const TOPIC_IMAGE_MAP = {
    beginner: "/images/editorial/lesson_portrait_met.webp",
    "core-tactical-motifs": "/images/editorial/tactics_battery.webp",
    "essential-endgame-studies": "/images/editorial/endgame_clock.webp",
    "move-by-move-master-games": "/images/editorial/master_games_1914.webp",
    "structured-fundamentals-1": "/images/editorial/lesson_portrait_met.webp",
    "structured-fundamentals-2": "/images/editorial/master_games_1914.webp",
    "white-1d4-bf4-system": "/images/editorial/tactics_battery.webp",
    "black-1d6-defense": "/images/editorial/endgame_clock.webp",
    "deep-calculation-training": "/images/editorial/calculation_street.webp",
};
export function getTopicImageUrl(courseOrTopicId) {
    return assetUrl(TOPIC_IMAGE_MAP[courseOrTopicId] || "/images/editorial/tactics_battery.webp");
}
