import fs from "fs";
import path from "path";
import { parseCommentDirectives, parsePgnDatabase } from "./pgnParser";
import type {
  CourseInfo,
  CourseType,
  DiagramMeta,
  ModuleDetail,
  ModuleKind,
  ModuleSummary,
  ParsedGame,
  ScoringRubric,
  ScoringTier,
} from "./types";

const REPO_ROOT = process.cwd();
const COURSES_JSON = path.join(REPO_ROOT, "courses.json");
const CHAPTERS_ROOT = path.join(REPO_ROOT, "latex", "chapters");
const PGN_ROOT = path.join(REPO_ROOT, "My Courses PGN Database");

interface RawCourseConfig {
  id: string;
  title: string;
  author: string;
  series?: string;
  type: CourseType;
  color?: string;
  repertoire?: string;
  chapters_dir?: string;
  pgn_dir?: string;
  total_chapters?: number;
  completed_chapters?: number[];
  completed_modules?: string[];
  chapter_names?: string[];
  module_dirs?: string[];
}

function readCatalog(): Record<string, RawCourseConfig> {
  const raw = fs.readFileSync(COURSES_JSON, "utf-8");
  const parsed = JSON.parse(raw) as { courses: Record<string, RawCourseConfig> };
  return parsed.courses;
}

function resolveChaptersBase(cfg: RawCourseConfig): string {
  const leaf = (cfg.chapters_dir || "").replace(/^\/+|\/+$/g, "").split("/").pop() || cfg.id;
  return path.join(/*turbopackIgnore: true*/ CHAPTERS_ROOT, leaf);
}

function resolvePgnBase(cfg: RawCourseConfig): string {
  const leaf = (cfg.pgn_dir || "").replace(/^\/+|\/+$/g, "").split("/").pop() || cfg.id;
  return path.join(/*turbopackIgnore: true*/ PGN_ROOT, leaf);
}

function formatModuleTitle(moduleId: string, courseCfg: RawCourseConfig, index: number): string {
  if (courseCfg.module_dirs && courseCfg.chapter_names) {
    const pos = courseCfg.module_dirs.indexOf(moduleId);
    if (pos !== -1 && courseCfg.chapter_names[pos]) {
      return courseCfg.chapter_names[pos];
    }
  }
  if (courseCfg.chapter_names) {
    const chMatch = moduleId.match(/^Chapter(\d+)_/);
    if (chMatch) {
      const chNum = parseInt(chMatch[1], 10);
      const found = courseCfg.chapter_names.find((n) =>
        new RegExp(`^Chapter\\s+0?${chNum}\\b`, "i").test(n)
      );
      if (found) return found;
    }
  }
  if (courseCfg.chapter_names && courseCfg.chapter_names.length === 1 && index === 0) {
    return courseCfg.chapter_names[0];
  }
  return moduleId.replace(/_/g, " ");
}

function inferModuleKind(courseType: CourseType, moduleId: string): ModuleKind {
  if (courseType === "game_collection") {
    return /_00_Intro_/i.test(moduleId) ? "intro" : "game";
  }
  if (courseType === "endgames") return "endgames";
  if (courseType === "calculation") return "calculation";
  return "workbook";
}

function findModulePgnPath(pgnBase: string, moduleId: string): {
  mainPgn: string | null;
  theoryPgn: string | null;
  exercisesPgn: string | null;
} {
  const rootCandidate = path.join(pgnBase, `${moduleId}.pgn`);
  const modCandidate = path.join(pgnBase, "modules", `${moduleId}.pgn`);
  const prefix = moduleId.split("_")[0];
  const theoryCandidate = path.join(pgnBase, "modules", `${prefix}_Theory.pgn`);
  const exCandidate = path.join(pgnBase, "modules", `${prefix}_Book_Exercises.pgn`);

  return {
    mainPgn: fs.existsSync(modCandidate)
      ? modCandidate
      : fs.existsSync(rootCandidate)
        ? rootCandidate
        : null,
    theoryPgn: fs.existsSync(theoryCandidate) ? theoryCandidate : null,
    exercisesPgn: fs.existsSync(exCandidate) ? exCandidate : null,
  };
}

function cleanLatexText(texFragment: string): string {
  return texFragment
    .replace(/\\mbox\{([^}]*)\}/g, "$1")
    .replace(/\\textbf\{([^}]*)\}/g, "$1")
    .replace(/\\textit\{([^}]*)\}/g, "$1")
    .replace(/\\emph\{([^}]*)\}/g, "$1")
    .replace(/\\textbullet\\/g, "·")
    .replace(/\\dots/g, "...")
    .replace(/\\&/g, "&")
    .replace(/\\_/g, "_")
    .replace(/\\#/g, "#")
    .replace(/---/g, "—")
    .replace(/--/g, "–")
    .replace(/\\[,~]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function parseScoringFromTex(texPath: string): ScoringRubric | null {
  if (!fs.existsSync(texPath)) return null;
  const content = fs.readFileSync(texPath, "utf-8");
  const maxMatch = content.match(/Maximum score:\s*(\d+)\s*points/i);
  const scoringIdx = content.indexOf("\\bfseries Scoring");
  if (scoringIdx === -1) return null;

  const snippet = content.slice(scoringIdx, scoringIdx + 1800);
  const tiers: ScoringTier[] = [];
  const rowRegex =
    /^([^\n\\%]+?)\s*&\s*\\textbf\{([^}]+)\}\s*&\s*([^\\\n]+?)\\\\/gm;
  let m: RegExpExecArray | null;
  while ((m = rowRegex.exec(snippet)) !== null) {
    const scoreText = cleanLatexText(m[1]);
    const minM = scoreText.match(/(\d+)/);
    tiers.push({
      scoreText,
      minPoints: minM ? parseInt(minM[1], 10) : null,
      classification: cleanLatexText(m[2]),
      guidance: cleanLatexText(m[3]),
    });
  }

  if (tiers.length === 0 && !maxMatch) return null;
  return {
    maxPoints: maxMatch ? parseInt(maxMatch[1], 10) : 0,
    tiers,
  };
}

function parseThemesAndOverviewFromTex(texPath: string): {
  overview: string[];
  themes: { title: string; body: string }[];
} {
  if (!fs.existsSync(texPath)) return { overview: [], themes: [] };
  const content = fs.readFileSync(texPath, "utf-8");
  const overview: string[] = [];
  const themes: { title: string; body: string }[] = [];

  // Extract section overview (Chernev games/intros or Yusupov intro prose)
  const overviewMatch = content.match(
    /\\section\*\{(?:Game Overview[^}]*|Overview[^}]*|[^}]+)\}[\s\S]*?\\addcontentsline\{toc\}\{section\}\{[^}]+\}\s*([\s\S]*?)(?:\\begin\{itemize\}|\\clearpage|\\subsection\*)/
  );
  if (overviewMatch) {
    const paras = overviewMatch[1]
      .split(/\n\s*\n/)
      .map((p) => cleanLatexText(p))
      .filter((p) => p.length > 20 && !p.startsWith("\\"));
    overview.push(...paras.slice(0, 3));
  }

  const itemRegex = /\\item\s+\\textbf\{([^}]+)\}\s*([^\n]+)/g;
  let im: RegExpExecArray | null;
  while ((im = itemRegex.exec(content)) !== null && themes.length < 6) {
    themes.push({
      title: cleanLatexText(im[1]).replace(/:$/, ""),
      body: cleanLatexText(im[2]),
    });
  }

  return { overview, themes };
}

function loadDiagramsJson(diagPath: string): DiagramMeta[] {
  if (!fs.existsSync(diagPath)) return [];
  const raw = JSON.parse(fs.readFileSync(diagPath, "utf-8")) as Record<
    string,
    unknown
  >;
  const list: DiagramMeta[] = [];

  for (const [key, val] of Object.entries(raw)) {
    if (key === "meta" || key === "scoring" || key === "metadata") continue;
    if (!val || typeof val !== "object") continue;
    const obj = val as Record<string, unknown>;
    if (typeof obj.fen !== "string") continue;

    const toMoveRaw = String(obj.to_move || obj.side_to_move || "").toLowerCase();
    const fenTurn = obj.fen.split(/\s+/)[1];
    const toMove: "White" | "Black" =
      toMoveRaw === "black" || (!toMoveRaw && fenTurn === "b") ? "Black" : "White";

    const csl = Array.isArray(obj.csl)
      ? parseCommentDirectives(`[%csl ${(obj.csl as string[]).join(",")}]`).csl
      : [];
    const cal = Array.isArray(obj.cal)
      ? parseCommentDirectives(`[%cal ${(obj.cal as string[]).join(",")}]`).cal
      : [];

    list.push({
      key,
      fen: obj.fen,
      toMove,
      source: String(obj.source || obj.game || key),
      title: obj.title ? String(obj.title) : undefined,
      caption: obj.caption ? String(obj.caption) : undefined,
      points: typeof obj.points === "number" ? obj.points : 1,
      stars: obj.stars ? String(obj.stars) : "1",
      lines: Array.isArray(obj.lines)
        ? (obj.lines as string[][]).filter((l) => Array.isArray(l) && l.length > 0)
        : [],
      csl,
      cal,
    });
  }
  return list;
}

function buildModuleSummary(
  cfg: RawCourseConfig,
  moduleId: string,
  order: number
): ModuleSummary {
  const chaptersBase = resolveChaptersBase(cfg);
  const pgnBase = resolvePgnBase(cfg);
  const modDir = path.join(chaptersBase, moduleId);
  const isReady = fs.existsSync(modDir);
  const kind = inferModuleKind(cfg.type, moduleId);
  const diagrams = isReady
    ? loadDiagramsJson(path.join(modDir, "diagrams.json"))
    : [];
  const pdfExists =
    isReady &&
    fs.existsSync(path.join(modDir, `${moduleId}_grayscale.pdf`));

  let theoryCount = 0;
  let exerciseCount = 0;
  let maxPoints = 0;

  if (isReady) {
    if (kind === "workbook") {
      const exDiags = diagrams.filter((d) =>
        /^ex/i.test(d.key)
      );
      const thDiags = diagrams.filter((d) => !/^ex/i.test(d.key));
      theoryCount = thDiags.length;
      exerciseCount = exDiags.length;
      maxPoints = exDiags.reduce((acc, d) => acc + d.points, 0);
    } else if (kind === "game") {
      theoryCount = 1;
    } else if (kind === "intro") {
      theoryCount = diagrams.length || 1;
    } else if (kind === "endgames") {
      theoryCount = diagrams.length;
    } else if (kind === "calculation") {
      const exDiags = diagrams.filter((d) => d.lines.length > 0);
      theoryCount = diagrams.length;
      exerciseCount = exDiags.length;
      maxPoints = exDiags.reduce((acc, d) => acc + d.points, 0);
    }
  }

  return {
    courseId: cfg.id,
    moduleId,
    order,
    title: formatModuleTitle(moduleId, cfg, order),
    kind,
    isReady,
    theoryCount,
    exerciseCount,
    diagramCount: diagrams.length,
    maxPoints,
    hasLatexPdf: pdfExists,
  };
}

export function getAllCourses(): CourseInfo[] {
  const catalog = readCatalog();
  const courses: CourseInfo[] = [];

  for (const cfg of Object.values(catalog)) {
    const chaptersBase = resolveChaptersBase(cfg);
    const existingDirs = fs.existsSync(chaptersBase)
      ? fs
          .readdirSync(/*turbopackIgnore: true*/ chaptersBase, { withFileTypes: true })
          .filter((e) => e.isDirectory())
          .map((e) => e.name)
          .sort()
      : [];

    const moduleIds: string[] = [];
    if (cfg.module_dirs && cfg.module_dirs.length > 0) {
      for (const dir of cfg.module_dirs) {
        moduleIds.push(dir);
      }
    } else if (existingDirs.length > 0) {
      for (const d of existingDirs) {
        moduleIds.push(d);
      }
      // Append planned placeholders if chapter_names has more chapters
      if (cfg.chapter_names && cfg.chapter_names.length > existingDirs.length) {
        for (let i = existingDirs.length; i < cfg.chapter_names.length; i++) {
          const chName = cfg.chapter_names[i];
          const slug = chName
            .replace(/[^a-zA-Z0-9]+/g, "_")
            .replace(/^_|_$/g, "");
          moduleIds.push(`planned_${slug}`);
        }
      }
    } else if (cfg.chapter_names) {
      for (const chName of cfg.chapter_names) {
        const slug = chName
          .replace(/[^a-zA-Z0-9]+/g, "_")
          .replace(/^_|_$/g, "");
        moduleIds.push(`planned_${slug}`);
      }
    }

    const modules = moduleIds.map((mid, idx) =>
      buildModuleSummary(cfg, mid, idx)
    );

    courses.push({
      id: cfg.id,
      title: cfg.title,
      author: cfg.author,
      series: cfg.series,
      type: cfg.type,
      color: cfg.color,
      repertoire: cfg.repertoire,
      totalChapters: cfg.total_chapters || modules.length,
      completedChapters: cfg.completed_chapters || [],
      modules,
    });
  }

  return courses;
}

export function getCourseById(courseId: string): CourseInfo | null {
  return getAllCourses().find((c) => c.id === courseId) || null;
}

export function getModuleDetail(
  courseId: string,
  moduleId: string
): ModuleDetail | null {
  const catalog = readCatalog();
  const cfg = catalog[courseId];
  if (!cfg) return null;

  const course = getCourseById(courseId);
  if (!course) return null;

  const modSummary = course.modules.find((m) => m.moduleId === moduleId);
  if (!modSummary || !modSummary.isReady) return null;

  const chaptersBase = resolveChaptersBase(cfg);
  const pgnBase = resolvePgnBase(cfg);
  const modDir = path.join(chaptersBase, moduleId);

  const diagrams = loadDiagramsJson(path.join(modDir, "diagrams.json"));
  const pgnPaths = findModulePgnPath(pgnBase, moduleId);
  const texPath = path.join(modDir, `${moduleId}.tex`);

  const { overview, themes } = parseThemesAndOverviewFromTex(texPath);
  const scoringFromTex = parseScoringFromTex(texPath);

  let theoryGames: ParsedGame[] = [];
  let exerciseGames: ParsedGame[] = [];

  if (modSummary.kind === "workbook") {
    if (pgnPaths.theoryPgn) {
      theoryGames = parsePgnDatabase(
        fs.readFileSync(pgnPaths.theoryPgn, "utf-8"),
        "th"
      );
    }
    if (pgnPaths.exercisesPgn) {
      exerciseGames = parsePgnDatabase(
        fs.readFileSync(pgnPaths.exercisesPgn, "utf-8"),
        "ex"
      );
    }
    if (theoryGames.length === 0 && exerciseGames.length === 0 && pgnPaths.mainPgn) {
      const all = parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "gm");
      theoryGames = all.filter((g) => /theory/i.test(g.section));
      exerciseGames = all.filter((g) => !/theory/i.test(g.section));
    }

    // Enrich exercises with points/stars/acceptedLines from diagrams.json ex* entries
    const exDiags = diagrams.filter((d) => /^ex/i.test(d.key));
    exerciseGames = exerciseGames.map((exGame, idx) => {
      const meta = exDiags[idx];
      if (!meta) return exGame;
      const mergedLines = [...meta.lines];
      for (const l of exGame.acceptedLines) {
        if (!mergedLines.some((m) => m.join(" ") === l.join(" "))) {
          mergedLines.push(l);
        }
      }
      return {
        ...exGame,
        points: meta.points,
        stars: meta.stars,
        acceptedLines: mergedLines.length > 0 ? mergedLines : exGame.acceptedLines,
      };
    });
  } else if (modSummary.kind === "game") {
    if (pgnPaths.mainPgn) {
      theoryGames = parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "gm");
    }
  } else if (modSummary.kind === "endgames") {
    if (pgnPaths.mainPgn) {
      theoryGames = parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "end");
    }
  } else if (modSummary.kind === "calculation") {
    if (pgnPaths.mainPgn) {
      const all = parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "calc");
      theoryGames = all.filter((g) => !/exercise/i.test(g.section));
      exerciseGames = all.filter((g) => /exercise/i.test(g.section));
      if (exerciseGames.length === 0) {
        // Every calculation game also serves as an interactive training task!
        exerciseGames = all;
      }
    }
  } else if (modSummary.kind === "intro") {
    // Conceptual overview diagram(s)
    theoryGames = diagrams.map((d, idx) => ({
      id: `intro-${idx}`,
      index: idx + 1,
      event: d.title || d.source,
      site: "",
      date: "",
      round: String(idx + 1),
      white: "White",
      black: "Black",
      result: "*",
      section: "Conceptual Overview",
      topic: d.title || modSummary.title,
      initialFen: d.fen,
      sideToMove: d.toMove === "Black" ? "b" : "w",
      initialComment: d.caption || d.source,
      initialCsl: d.csl,
      initialCal: d.cal,
      moves: [],
      points: 1,
      stars: "1",
      acceptedLines: [],
    }));
  }

  // Fallback rubric if not parsed from LaTeX
  const totalExPts = exerciseGames.reduce((acc, g) => acc + g.points, 0);
  const scoring: ScoringRubric | null =
    scoringFromTex ||
    (totalExPts > 0
      ? {
          maxPoints: totalExPts,
          tiers: [
            {
              scoreText: `${Math.ceil(totalExPts * 0.85)} points and above`,
              minPoints: Math.ceil(totalExPts * 0.85),
              classification: "Excellent",
              guidance: "Strong mastery of all patterns and combinations in this module.",
            },
            {
              scoreText: `${Math.ceil(totalExPts * 0.7)} points and above`,
              minPoints: Math.ceil(totalExPts * 0.7),
              classification: "Good",
              guidance: "Solid tactical and positional understanding.",
            },
            {
              scoreText: `${Math.ceil(totalExPts * 0.55)} points`,
              minPoints: Math.ceil(totalExPts * 0.55),
              classification: "Pass mark",
              guidance: "Core curriculum standard achieved.",
            },
          ],
        }
      : null);

  return {
    course,
    module: {
      ...modSummary,
      theoryCount: theoryGames.length || modSummary.theoryCount,
      exerciseCount: exerciseGames.length || modSummary.exerciseCount,
      maxPoints: scoring?.maxPoints || totalExPts || modSummary.maxPoints,
    },
    overview,
    themes,
    theoryGames,
    exerciseGames,
    diagrams,
    scoring,
  };
}
