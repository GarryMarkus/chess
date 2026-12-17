export const BASE_PATH = process.env.NEXT_PUBLIC_BASE_PATH || "";

export function assetUrl(path: string): string {
  const normalized = path.startsWith("/") ? path : `/${path}`;
  return `${BASE_PATH}${normalized}`;
}

const COURSE_COVER_MAP: Record<string, string> = {
  yusupov_fundamentals_1: "/images/books/yusupov_fundamentals_1.webp",
  giannatos_workbook: "/images/books/giannatos_workbook.webp",
  chernev_logical_chess: "/images/books/chernev_logical_chess.webp",
  basic_endings: "/images/books/basic_endings.webp",
  yusupov_boost_1: "/images/books/yusupov_boost_1.webp",
  ramesh_improve_your_chess: "/images/books/yusupov_evolution_1.webp",
  lakdawala_london_system: "/images/books/art_wood_tactics.webp",
  lakdawala_1_d6: "/images/books/art_knights.webp",
};

export function getCourseCoverUrl(courseId: string): string {
  return assetUrl(COURSE_COVER_MAP[courseId] || "/images/books/art_knights.webp");
}
