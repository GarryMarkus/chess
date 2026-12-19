import fs from "fs";
import path from "path";
import { parseCommentDirectives, parsePgnDatabase } from "./pgnParser";
const REPO_ROOT = process.cwd();
const COURSES_JSON = path.join(REPO_ROOT, "courses.json");
const CHAPTERS_ROOT = path.join(REPO_ROOT, "latex", "chapters");
const PGN_ROOT = path.join(REPO_ROOT, "My Courses PGN Database");
export const LEVEL_METADATA = {
    beginner: {
        id: "beginner",
        label: "Beginner",
        badge: "COMING SOON",
        summary: "Reserved for upcoming foundational lessons on rules, piece movement, and elementary checkmates.",
        coverSrc: "/images/editorial/beginner_kids.webp",
        coverAlt: "Young players practicing opening moves on a wooden chess set",
    },
    intermediate: {
        id: "intermediate",
        label: "Intermediate",
        badge: "LIVE",
        summary: "Core tactical patterns, essential endgame technique, and move-by-move instructive master games.",
        coverSrc: "/images/editorial/tactics_battery.webp",
        coverAlt: "Queen and knight attacking formation on a wooden chessboard",
    },
    upper_intermediate: {
        id: "upper_intermediate",
        label: "Upper Intermediate",
        badge: "LIVE",
        summary: "Structured positional & tactical mastery topics alongside complete White and Black opening systems.",
        coverSrc: "/images/editorial/fundamentals_simul.webp",
        coverAlt: "Master demonstrating strategic moves over a wooden tournament board",
    },
    advanced: {
        id: "advanced",
        label: "Advanced",
        badge: "LIVE",
        summary: "Dynamic vs. static evaluation, candidate move trees, and deep tournament calculation studies.",
        coverSrc: "/images/editorial/calculation_street.webp",
        coverAlt: "Players calculating a complex middlegame position over the board",
    },
};
/**
 * Ordered skill-level curriculum mapping.
 * Groups modules strictly by difficulty tier without exposing source book titles or authors,
 * preserving each source module sequence verbatim.
 */
const CURRICULUM_BLUEPRINT = [
    {
        id: "beginner",
        rawCatalogId: null,
        level: "beginner",
        levelLabel: "Beginner",
        title: "Beginner Foundations",
        description: "Empty for now — introductory lessons on piece movement, check, basic checkmates, and board fundamentals will be uploaded here later.",
        type: "fundamentals",
        isPlaceholder: true,
    },
    {
        id: "core-tactical-motifs",
        rawCatalogId: "giannatos_workbook",
        level: "intermediate",
        levelLabel: "Intermediate",
        title: "Core Tactical Motifs & Checkmates",
        description: "Progressive pattern recognition from hanging pieces and checkmates in one through pins, skewers, decoys, overload, x-rays, and combinations.",
        type: "fundamentals",
    },
    {
        id: "essential-endgame-studies",
        rawCatalogId: "basic_endings",
        level: "intermediate",
        levelLabel: "Intermediate",
        title: "Essential Endgame Studies",
        description: "123 foundational studies covering King & Pawn opposition, Queen, Rook, and minor-piece endings.",
        type: "endgames",
    },
    {
        id: "move-by-move-master-games",
        rawCatalogId: "chernev_logical_chess",
        level: "intermediate",
        levelLabel: "Intermediate",
        title: "Move-by-Move Instructive Games",
        description: "Every move explained across Kingside Attacks, Queen's Pawn Openings, and classical strategic master plans.",
        type: "game_collection",
    },
    {
        id: "structured-fundamentals-1",
        rawCatalogId: "yusupov_fundamentals_1",
        level: "upper_intermediate",
        levelLabel: "Upper Intermediate",
        title: "Structured Chess Fundamentals I",
        description: "Progressive club-level training uniting mating motifs, opening principles, simple pawn endings, centralization, pins, outposts, and combinations.",
        type: "fundamentals",
    },
    {
        id: "structured-fundamentals-2",
        rawCatalogId: "yusupov_boost_1",
        level: "upper_intermediate",
        levelLabel: "Upper Intermediate",
        title: "Structured Chess Fundamentals II",
        description: "Next-stage club training: windmills, pawn weaknesses, back-rank combinations, 7th rank, fortresses, outposts, diagonal combos, and zugzwang.",
        type: "fundamentals",
    },
    {
        id: "white-1d4-bf4-system",
        rawCatalogId: "lakdawala_london_system",
        level: "upper_intermediate",
        levelLabel: "Upper Intermediate",
        title: "White Opening System (1.d4 & Bf4)",
        description: "Cohesive White opening structure against d5 setups, Queen's Indian, Grunfeld, King's Indian, Dutch, and Benoni formations.",
        type: "opening_repertoire",
        color: "White",
        repertoire: "1.d4, 2.Bf4 / 2.Nf3 & 3.Bf4 System",
    },
    {
        id: "black-1d6-defense",
        rawCatalogId: "lakdawala_1_d6",
        level: "upper_intermediate",
        levelLabel: "Upper Intermediate",
        title: "Universal Black Defense (1...d6)",
        description: "Coordinated Black defensive framework handling Austrian Attack Pawn Storms, 1.d4 d6, Wade systems, and flank openings.",
        type: "opening_repertoire",
        color: "Black",
        repertoire: "Universal 1...d6 Setup",
    },
    {
        id: "deep-calculation-training",
        rawCatalogId: "ramesh_improve_your_chess",
        level: "advanced",
        levelLabel: "Advanced",
        title: "Calculation & Analytical Method",
        description: "Dynamic vs. static evaluation, structured candidate-move trees, forcing sequences, calculation pitfalls, and study positions.",
        type: "calculation",
    },
];
function toPublicModuleId(rawCatalogId, diskModuleId) {
    if (rawCatalogId === "basic_endings" && diskModuleId === "Basic_Endings_For_Beginners") {
        return "Essential_Endgame_Positions";
    }
    return diskModuleId;
}
function toDiskModuleId(rawCatalogId, publicModuleId) {
    if (rawCatalogId === "basic_endings" && publicModuleId === "Essential_Endgame_Positions") {
        return "Basic_Endings_For_Beginners";
    }
    return publicModuleId;
}
function sanitizeReferenceText(text) {
    if (!text)
        return "";
    return text
        .replace(/\s*\(\s*Book\s+Ex\.?\s*[^)]*\)/gi, "")
        .replace(/\bBook\s+Ex\.?\s*\d+\b/gi, "")
        .replace(/Basic Endings For Beginners/gi, "Essential Endgame Studies")
        .replace(/Basic_Endings_For_Beginners/gi, "Essential_Endgame_Positions")
        .replace(/Peter Giannatos,?\s*/gi, "")
        .replace(/Artur Yusupov,?\s*/gi, "")
        .replace(/Irving Chernev,?\s*/gi, "")
        .replace(/Cyrus Lakdawala,?\s*/gi, "")
        .replace(/R\.?B\.?\s*Ramesh,?\s*/gi, "")
        .replace(/Jeremy Silman,?\s*/gi, "")
        .replace(/ChessBase/gi, "Endgame Study")
        .replace(/New In Chess Rapid Preliminaries/gi, "Rapid Tournament")
        .replace(/New In Chess/gi, "Study Archive")
        .replace(/Quality Chess/gi, "Training Curriculum")
        .replace(/\b2021\b/g, "")
        .replace(/\s{2,}/g, " ")
        .replace(/^[\s,·:-]+|[\s,·:-]+$/g, "")
        .trim();
}
function resolveBlueprintSpec(courseIdOrRawId) {
    return CURRICULUM_BLUEPRINT.find((spec) => spec.id === courseIdOrRawId || spec.rawCatalogId === courseIdOrRawId);
}
function readCatalog() {
    const raw = fs.readFileSync(COURSES_JSON, "utf-8");
    const parsed = JSON.parse(raw);
    return parsed.courses;
}
function resolveChaptersBase(cfg) {
    const leaf = (cfg.chapters_dir || "").replace(/^\/+|\/+$/g, "").split("/").pop() || cfg.id;
    return path.join(/*turbopackIgnore: true*/ CHAPTERS_ROOT, leaf);
}
function resolvePgnBase(cfg) {
    const leaf = (cfg.pgn_dir || "").replace(/^\/+|\/+$/g, "").split("/").pop() || cfg.id;
    return path.join(/*turbopackIgnore: true*/ PGN_ROOT, leaf);
}
function formatModuleTitle(moduleId, courseCfg, index) {
    if (courseCfg.id === "basic_endings") {
        return "123 Essential Endgame Positions";
    }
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
            const found = courseCfg.chapter_names.find((n) => new RegExp(`^Chapter\\s+0?${chNum}\\b`, "i").test(n));
            if (found)
                return found;
        }
    }
    if (courseCfg.chapter_names && courseCfg.chapter_names.length === 1 && index === 0) {
        return courseCfg.chapter_names[0];
    }
    return moduleId.replace(/_/g, " ");
}
function inferModuleKind(courseType, moduleId) {
    if (courseType === "game_collection") {
        return /_00_Intro_/i.test(moduleId) ? "intro" : "game";
    }
    if (courseType === "endgames")
        return "endgames";
    if (courseType === "calculation")
        return "calculation";
    return "workbook";
}
function findModulePgnPath(pgnBase, moduleId) {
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
function cleanLatexText(texFragment) {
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
function parseScoringFromTex(texPath) {
    if (!fs.existsSync(texPath))
        return null;
    const content = fs.readFileSync(texPath, "utf-8");
    const maxMatch = content.match(/Maximum score:\s*(\d+)\s*points/i);
    const scoringIdx = content.indexOf("\\bfseries Scoring");
    if (scoringIdx === -1)
        return null;
    const snippet = content.slice(scoringIdx, scoringIdx + 1800);
    const tiers = [];
    const rowRegex = /^([^\n\\%]+?)\s*&\s*\\textbf\{([^}]+)\}\s*&\s*([^\\\n]+?)\\\\/gm;
    let m;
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
    if (tiers.length === 0 && !maxMatch)
        return null;
    return {
        maxPoints: maxMatch ? parseInt(maxMatch[1], 10) : 0,
        tiers,
    };
}
function parseThemesAndOverviewFromTex(texPath) {
    if (!fs.existsSync(texPath))
        return { overview: [], themes: [] };
    const content = fs.readFileSync(texPath, "utf-8");
    const overview = [];
    const themes = [];
    const overviewMatch = content.match(/\\section\*\{(?:Game Overview[^}]*|Overview[^}]*|[^}]+)\}[\s\S]*?\\addcontentsline\{toc\}\{section\}\{[^}]+\}\s*([\s\S]*?)(?:\\begin\{itemize\}|\\clearpage|\\subsection\*)/);
    if (overviewMatch) {
        const paras = overviewMatch[1]
            .split(/\n\s*\n/)
            .map((p) => sanitizeReferenceText(cleanLatexText(p)))
            .filter((p) => p.length > 20 && !p.startsWith("\\"));
        overview.push(...paras.slice(0, 3));
    }
    const itemRegex = /\\item\s+\\textbf\{([^}]+)\}\s*([^\n]+)/g;
    let im;
    while ((im = itemRegex.exec(content)) !== null && themes.length < 6) {
        themes.push({
            title: cleanLatexText(im[1]).replace(/:$/, ""),
            body: sanitizeReferenceText(cleanLatexText(im[2])),
        });
    }
    return { overview, themes };
}
function loadDiagramsJson(diagPath) {
    if (!fs.existsSync(diagPath))
        return [];
    const raw = JSON.parse(fs.readFileSync(diagPath, "utf-8"));
    const list = [];
    for (const [key, val] of Object.entries(raw)) {
        if (key === "meta" || key === "scoring" || key === "metadata")
            continue;
        if (!val || typeof val !== "object")
            continue;
        const obj = val;
        if (typeof obj.fen !== "string")
            continue;
        const toMoveRaw = String(obj.to_move || obj.side_to_move || "").toLowerCase();
        const fenTurn = obj.fen.split(/\s+/)[1];
        const toMove = toMoveRaw === "black" || (!toMoveRaw && fenTurn === "b") ? "Black" : "White";
        const csl = Array.isArray(obj.csl)
            ? parseCommentDirectives(`[%csl ${obj.csl.join(",")}]`).csl
            : [];
        const cal = Array.isArray(obj.cal)
            ? parseCommentDirectives(`[%cal ${obj.cal.join(",")}]`).cal
            : [];
        const cleanedSource = sanitizeReferenceText(String(obj.source || obj.game || key));
        list.push({
            key,
            fen: obj.fen,
            toMove,
            source: cleanedSource || key,
            title: obj.title ? sanitizeReferenceText(String(obj.title)) : undefined,
            caption: obj.caption ? sanitizeReferenceText(String(obj.caption)) : undefined,
            points: typeof obj.points === "number" ? obj.points : 1,
            stars: obj.stars ? String(obj.stars) : "1",
            lines: Array.isArray(obj.lines)
                ? obj.lines.filter((l) => Array.isArray(l) && l.length > 0)
                : [],
            csl,
            cal,
        });
    }
    return list;
}
function buildModuleSummary(publicCourseId, cfg, moduleId, order) {
    const chaptersBase = resolveChaptersBase(cfg);
    const modDir = path.join(chaptersBase, moduleId);
    const isReady = fs.existsSync(modDir);
    const kind = inferModuleKind(cfg.type, moduleId);
    const diagrams = isReady
        ? loadDiagramsJson(path.join(modDir, "diagrams.json"))
        : [];
    const pdfExists = isReady &&
        fs.existsSync(path.join(modDir, `${moduleId}_grayscale.pdf`));
    let theoryCount = 0;
    let exerciseCount = 0;
    let maxPoints = 0;
    if (isReady) {
        if (kind === "workbook") {
            const exDiags = diagrams.filter((d) => /^ex/i.test(d.key));
            const thDiags = diagrams.filter((d) => !/^ex/i.test(d.key));
            theoryCount = thDiags.length;
            exerciseCount = exDiags.length;
            maxPoints = exDiags.reduce((acc, d) => acc + d.points, 0);
        }
        else if (kind === "game") {
            theoryCount = 1;
        }
        else if (kind === "intro") {
            theoryCount = diagrams.length || 1;
        }
        else if (kind === "endgames") {
            theoryCount = diagrams.length;
        }
        else if (kind === "calculation") {
            const exDiags = diagrams.filter((d) => d.lines.length > 0);
            theoryCount = diagrams.length;
            exerciseCount = exDiags.length;
            maxPoints = exDiags.reduce((acc, d) => acc + d.points, 0);
        }
    }
    return {
        courseId: publicCourseId,
        moduleId: toPublicModuleId(cfg.id, moduleId),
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
function sanitizeParsedGames(games) {
    return games.map((g) => ({
        ...g,
        event: sanitizeReferenceText(g.event) || g.topic,
        site: sanitizeReferenceText(g.site),
        initialComment: sanitizeReferenceText(g.initialComment),
    }));
}
export function getAllCourses() {
    const catalog = readCatalog();
    const courses = [];
    for (const spec of CURRICULUM_BLUEPRINT) {
        if (spec.isPlaceholder || !spec.rawCatalogId) {
            courses.push({
                id: spec.id,
                level: spec.level,
                levelLabel: spec.levelLabel,
                title: spec.title,
                description: spec.description,
                type: spec.type,
                totalChapters: 0,
                completedChapters: [],
                isPlaceholder: true,
                modules: [],
            });
            continue;
        }
        const cfg = catalog[spec.rawCatalogId];
        if (!cfg)
            continue;
        const chaptersBase = resolveChaptersBase(cfg);
        const existingDirs = fs.existsSync(chaptersBase)
            ? fs
                .readdirSync(/*turbopackIgnore: true*/ chaptersBase, { withFileTypes: true })
                .filter((e) => e.isDirectory())
                .map((e) => e.name)
                .sort()
            : [];
        const moduleIds = [];
        if (cfg.module_dirs && cfg.module_dirs.length > 0) {
            for (const dir of cfg.module_dirs) {
                moduleIds.push(dir);
            }
        }
        else if (existingDirs.length > 0) {
            for (const d of existingDirs) {
                moduleIds.push(d);
            }
            if (cfg.chapter_names && cfg.chapter_names.length > existingDirs.length) {
                for (let i = existingDirs.length; i < cfg.chapter_names.length; i++) {
                    const chName = cfg.chapter_names[i];
                    const slug = chName
                        .replace(/[^a-zA-Z0-9]+/g, "_")
                        .replace(/^_|_$/g, "");
                    moduleIds.push(`planned_${slug}`);
                }
            }
        }
        else if (cfg.chapter_names) {
            for (const chName of cfg.chapter_names) {
                const slug = chName
                    .replace(/[^a-zA-Z0-9]+/g, "_")
                    .replace(/^_|_$/g, "");
                moduleIds.push(`planned_${slug}`);
            }
        }
        const modules = moduleIds.map((mid, idx) => buildModuleSummary(spec.id, cfg, mid, idx));
        courses.push({
            id: spec.id,
            level: spec.level,
            levelLabel: spec.levelLabel,
            title: spec.title,
            description: spec.description,
            type: spec.type,
            color: spec.color ?? cfg.color,
            repertoire: spec.repertoire ?? cfg.repertoire,
            totalChapters: cfg.total_chapters || modules.length,
            completedChapters: cfg.completed_chapters || [],
            modules,
        });
    }
    return courses;
}
export function getCourseById(courseId) {
    const spec = resolveBlueprintSpec(courseId);
    const targetId = spec ? spec.id : courseId;
    return getAllCourses().find((c) => c.id === targetId) || null;
}
export function getModuleDetail(courseId, moduleId) {
    const spec = resolveBlueprintSpec(courseId);
    if (!spec || !spec.rawCatalogId)
        return null;
    const catalog = readCatalog();
    const cfg = catalog[spec.rawCatalogId];
    if (!cfg)
        return null;
    const course = getCourseById(spec.id);
    if (!course)
        return null;
    const modSummary = course.modules.find((m) => m.moduleId === moduleId || m.moduleId === toPublicModuleId(cfg.id, moduleId));
    if (!modSummary || !modSummary.isReady)
        return null;
    const diskModuleId = toDiskModuleId(cfg.id, modSummary.moduleId);
    const chaptersBase = resolveChaptersBase(cfg);
    const pgnBase = resolvePgnBase(cfg);
    const modDir = path.join(/*turbopackIgnore: true*/ chaptersBase, diskModuleId);
    const diagrams = loadDiagramsJson(path.join(modDir, "diagrams.json"));
    const pgnPaths = findModulePgnPath(pgnBase, diskModuleId);
    const texPath = path.join(modDir, `${diskModuleId}.tex`);
    const { overview, themes } = parseThemesAndOverviewFromTex(texPath);
    const scoringFromTex = parseScoringFromTex(texPath);
    let theoryGames = [];
    let exerciseGames = [];
    if (modSummary.kind === "workbook") {
        if (pgnPaths.theoryPgn) {
            theoryGames = sanitizeParsedGames(parsePgnDatabase(fs.readFileSync(pgnPaths.theoryPgn, "utf-8"), "th"));
        }
        if (pgnPaths.exercisesPgn) {
            exerciseGames = sanitizeParsedGames(parsePgnDatabase(fs.readFileSync(pgnPaths.exercisesPgn, "utf-8"), "ex"));
        }
        if (theoryGames.length === 0 && exerciseGames.length === 0 && pgnPaths.mainPgn) {
            const all = sanitizeParsedGames(parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "gm"));
            theoryGames = all.filter((g) => /theory/i.test(g.section));
            exerciseGames = all.filter((g) => !/theory/i.test(g.section));
        }
        const exDiags = diagrams.filter((d) => /^ex/i.test(d.key));
        exerciseGames = exerciseGames.map((exGame, idx) => {
            const meta = exDiags[idx];
            if (!meta)
                return exGame;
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
    }
    else if (modSummary.kind === "game") {
        if (pgnPaths.mainPgn) {
            theoryGames = sanitizeParsedGames(parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "gm"));
        }
    }
    else if (modSummary.kind === "endgames") {
        if (pgnPaths.mainPgn) {
            theoryGames = sanitizeParsedGames(parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "end"));
        }
    }
    else if (modSummary.kind === "calculation") {
        if (pgnPaths.mainPgn) {
            const all = sanitizeParsedGames(parsePgnDatabase(fs.readFileSync(pgnPaths.mainPgn, "utf-8"), "calc"));
            theoryGames = all.filter((g) => !/exercise/i.test(g.section));
            exerciseGames = all.filter((g) => /exercise/i.test(g.section));
            if (exerciseGames.length === 0) {
                exerciseGames = all;
            }
        }
    }
    else if (modSummary.kind === "intro") {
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
    const totalExPts = exerciseGames.reduce((acc, g) => acc + g.points, 0);
    const scoring = scoringFromTex ||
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
/**
 * Selects verified, interactive lesson exercises directly from ready curriculum modules
 * for the homepage showcase widget (never hardcoded or fabricated positions).
 */
export function getFeaturedLessonPositions() {
    const targets = [
        { courseId: "core-tactical-motifs", moduleId: "Chapter05_Forks", exerciseIdx: 0 },
        { courseId: "structured-fundamentals-1", moduleId: "Chapter01_Mating_motifs", exerciseIdx: 1 },
        { courseId: "deep-calculation-training", moduleId: "Chapter01_Dynamic_and_Static_Positions", exerciseIdx: 0 },
        { courseId: "core-tactical-motifs", moduleId: "Chapter06_Pins", exerciseIdx: 0 },
        { courseId: "core-tactical-motifs", moduleId: "Chapter07_Skewer", exerciseIdx: 0 },
    ];
    const featured = [];
    for (const t of targets) {
        if (featured.length >= 4)
            break;
        const detail = getModuleDetail(t.courseId, t.moduleId);
        if (!detail)
            continue;
        const ex = detail.exerciseGames[t.exerciseIdx]?.moves.length
            ? detail.exerciseGames[t.exerciseIdx]
            : detail.exerciseGames.find((g) => g.moves.length > 0);
        if (!ex)
            continue;
        // Preview the PGN mainline. Workbook diagrams can include unrelated examples
        // and annotated variations can demonstrate losing moves.
        const lines = [ex.moves.map((m) => m.san)];
        featured.push({
            id: `${detail.course.id}-${detail.module.moduleId}-${ex.id}`,
            courseId: detail.course.id,
            courseTitle: detail.course.title,
            levelLabel: detail.course.levelLabel,
            moduleId: detail.module.moduleId,
            moduleTitle: detail.module.title,
            lessonHref: `/courses/${detail.course.id}/${detail.module.moduleId}`,
            topicHref: `/courses/${detail.course.id}`,
            exerciseTitle: ex.event || `${detail.module.title} · Exercise`,
            fen: ex.initialFen,
            sideToMove: ex.sideToMove,
            acceptedLines: lines,
            prompt: ex.initialComment ||
                `Find the winning continuation for ${ex.sideToMove === "w" ? "White" : "Black"}.`,
            points: ex.points,
        });
    }
    return featured;
}
