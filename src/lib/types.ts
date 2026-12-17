export type CourseLevel =
  | "beginner"
  | "intermediate"
  | "upper_intermediate"
  | "advanced";

export type CourseType =
  | "fundamentals"
  | "opening_repertoire"
  | "endgames"
  | "game_collection"
  | "calculation";

export type AnnotationColor = "G" | "R" | "Y" | "B";

export interface SquareHighlight {
  square: string;
  color: AnnotationColor;
}

export interface ArrowAnnotation {
  from: string;
  to: string;
  color: AnnotationColor;
}

export interface ChessMoveNode {
  id: string;
  ply: number;
  moveNumber: number;
  turn: "w" | "b";
  san: string;
  uci: string;
  from: string;
  to: string;
  fenBefore: string;
  fenAfter: string;
  comment: string;
  nags: string[];
  csl: SquareHighlight[];
  cal: ArrowAnnotation[];
  /** Variations branching from fenBefore (alternatives to this move) */
  alternatives: ChessMoveNode[][];
}

export interface ParsedGame {
  id: string;
  index: number;
  event: string;
  site: string;
  date: string;
  round: string;
  white: string;
  black: string;
  result: string;
  eco?: string;
  opening?: string;
  section: string;
  topic: string;
  initialFen: string;
  sideToMove: "w" | "b";
  initialComment: string;
  initialCsl: SquareHighlight[];
  initialCal: ArrowAnnotation[];
  moves: ChessMoveNode[];
  points: number;
  stars: string;
  acceptedLines: string[][];
}

export interface DiagramMeta {
  key: string;
  fen: string;
  toMove: "White" | "Black";
  source: string;
  title?: string;
  caption?: string;
  points: number;
  stars: string;
  lines: string[][];
  csl: SquareHighlight[];
  cal: ArrowAnnotation[];
}

export interface ScoringTier {
  scoreText: string;
  minPoints: number | null;
  classification: string;
  guidance: string;
}

export interface ScoringRubric {
  maxPoints: number;
  tiers: ScoringTier[];
}

export type ModuleKind =
  | "workbook"
  | "game"
  | "intro"
  | "endgames"
  | "calculation";

export interface ModuleSummary {
  courseId: string;
  moduleId: string;
  order: number;
  title: string;
  subtitle?: string;
  kind: ModuleKind;
  isReady: boolean;
  theoryCount: number;
  exerciseCount: number;
  diagramCount: number;
  maxPoints: number;
  hasLatexPdf: boolean;
}

export interface CourseInfo {
  id: string;
  level: CourseLevel;
  levelLabel: string;
  title: string;
  description: string;
  type: CourseType;
  color?: string;
  repertoire?: string;
  totalChapters: number;
  completedChapters: number[];
  isPlaceholder?: boolean;
  modules: ModuleSummary[];
}

export interface ModuleDetail {
  course: CourseInfo;
  module: ModuleSummary;
  overview: string[];
  themes: { title: string; body: string }[];
  theoryGames: ParsedGame[];
  exerciseGames: ParsedGame[];
  diagrams: DiagramMeta[];
  scoring: ScoringRubric | null;
}

export interface FeaturedLessonPosition {
  id: string;
  courseId: string;
  courseTitle: string;
  levelLabel: string;
  moduleId: string;
  moduleTitle: string;
  lessonHref: string;
  topicHref: string;
  exerciseTitle: string;
  fen: string;
  sideToMove: "w" | "b";
  acceptedLines: string[][];
  prompt: string;
  points: number;
}
