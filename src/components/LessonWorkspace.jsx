"use client";
import React, { useCallback, useEffect, useMemo, useRef, useState } from "react";
import Link from "next/link";
import { Chess } from "chess.js";
import { ArrowLeft, ArrowRight, Award, BookOpen, CheckCircle2, ChevronFirst, ChevronLast, ChevronLeft, ChevronRight, Download, Eye, FileText, FlaskConical, FolderTree, Layers, Lightbulb, Lock, PanelLeftClose, PanelLeftOpen, Pause, Play, RefreshCw, RotateCcw, Search, Swords, X, } from "lucide-react";
import { loadAllProgress, loadModuleProgress, moduleStorageKey, saveModuleProgress, } from "@/lib/progress";
import { assetUrl } from "@/lib/assets";
import { getTrackByLevel } from "@/lib/tracks";
import { CommandPaletteButton } from "./Topbar";
import { SidebarModuleCheckpoint } from "./CheckpointMeter";
import { ChessBoard } from "./ChessBoard";
import { MoveTree } from "./MoveTree";
const STANDARD_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1";
const LEVEL_GROUPS = [
    { id: "beginner", label: "Level 01 · Beginner" },
    { id: "intermediate", label: "Level 02 · Intermediate" },
    { id: "upper_intermediate", label: "Level 03 · Upper Intermediate" },
    { id: "advanced", label: "Level 04 · Advanced" },
];
function formatPdfBytes(bytes) {
    if (!bytes || bytes <= 0)
        return null;
    if (bytes >= 1024 * 1024)
        return `${(bytes / (1024 * 1024)).toFixed(1)} MB`;
    return `${Math.round(bytes / 1024)} KB`;
}
function flattenMainline(moves) {
    return moves;
}
function normalizeSanCompare(san) {
    return san.replace(/[+#!?]+$/g, "");
}
export function LessonWorkspace({ detail, allCourses = [], prevModule, nextModule, }) {
    const { course, module, overview, themes, theoryGames, exerciseGames, diagrams, scoring } = detail;
    const hasTheory = theoryGames.length > 0;
    const hasExercises = exerciseGames.length > 0;
    const hasAnyContent = hasTheory || hasExercises;
    const readyCourseModules = useMemo(() => course.modules.filter((m) => m.isReady), [course.modules]);
    // Primary mode: Study | Exercises | Sandbox (when topic is empty/upcoming)
    const [tab, setTab] = useState(hasTheory ? "theory" : hasExercises ? "exercises" : "sandbox");
    const [leftPaneTab, setLeftPaneTab] = useState("navigator");
    const [rightPaneTab, setRightPaneTab] = useState(hasAnyContent ? "notation" : "themes");
    const [sidebarOpenDesktop, setSidebarOpenDesktop] = useState(true);
    const [mobileDrawerOpen, setMobileDrawerOpen] = useState(false);
    const [navSearch, setNavSearch] = useState("");
    const [allCompletedMap, setAllCompletedMap] = useState({});
    const [isAutoPlaying, setIsAutoPlaying] = useState(false);
    const [wrongMoveCount, setWrongMoveCount] = useState(0);
    const [sandboxReturnTab, setSandboxReturnTab] = useState(null);
    const moreMenuRef = useRef(null);
    const boardMenuRef = useRef(null);
    const closeStudyMenus = useCallback(() => {
        if (moreMenuRef.current)
            moreMenuRef.current.open = false;
        if (boardMenuRef.current)
            boardMenuRef.current.open = false;
    }, []);
    useEffect(() => {
        const onPointerDown = (e) => {
            if (moreMenuRef.current?.open && !moreMenuRef.current.contains(e.target)) {
                moreMenuRef.current.open = false;
            }
            if (boardMenuRef.current?.open && !boardMenuRef.current.contains(e.target)) {
                boardMenuRef.current.open = false;
            }
        };
        const onMenuEscape = (e) => {
            if (e.key !== "Escape")
                return;
            if (moreMenuRef.current?.open) {
                moreMenuRef.current.open = false;
                moreMenuRef.current.querySelector("summary")?.focus();
            }
            if (boardMenuRef.current?.open) {
                boardMenuRef.current.open = false;
                boardMenuRef.current.querySelector("summary")?.focus();
            }
        };
        document.addEventListener("pointerdown", onPointerDown);
        document.addEventListener("keydown", onMenuEscape);
        return () => {
            document.removeEventListener("pointerdown", onPointerDown);
            document.removeEventListener("keydown", onMenuEscape);
        };
    }, []);
    const [selectedTheoryIdx, setSelectedTheoryIdx] = useState(0);
    const [selectedExIdx, setSelectedExIdx] = useState(0);
    // Study / Theory navigation state
    const activeStudyGame = theoryGames[selectedTheoryIdx];
    const [activeNode, setActiveNode] = useState(null);
    const [studyOrientation, setStudyOrientation] = useState("w");
    // Exercise / Puzzle trainer state
    const activeExGame = exerciseGames[selectedExIdx];
    const [puzzleFen, setPuzzleFen] = useState(activeExGame?.initialFen || STANDARD_FEN);
    const [puzzlePlayedSans, setPuzzlePlayedSans] = useState([]);
    const [puzzleLastMove, setPuzzleLastMove] = useState(null);
    const [puzzleFeedback, setPuzzleFeedback] = useState("neutral");
    const [puzzleMessage, setPuzzleMessage] = useState("");
    const [hintActive, setHintActive] = useState(false);
    const [solutionRevealed, setSolutionRevealed] = useState(false);
    const [puzzleOrientation, setPuzzleOrientation] = useState("w");
    // Sandbox free-play state (used when viewing empty/upcoming topics or exploring freely)
    const [sandboxHistory, setSandboxHistory] = useState([{ fen: STANDARD_FEN, san: "", from: "", to: "" }]);
    const [sandboxStep, setSandboxStep] = useState(0);
    const [sandboxOrientation, setSandboxOrientation] = useState("w");
    // Endgame section filter (for 123-study catalog)
    const [sectionFilter, setSectionFilter] = useState("All");
    const currentModuleKey = moduleStorageKey(course.id, module.moduleId);
    const [progressLoadedKey, setProgressLoadedKey] = useState(null);
    // Persistent user progress
    const [progress, setProgress] = useState({
        completed: false,
        completedStudies: {},
        solvedExercises: {},
        earnedPoints: 0,
        updatedAt: 0,
    });
    useEffect(() => {
        setProgress(loadModuleProgress(course.id, module.moduleId));
        setProgressLoadedKey(currentModuleKey);
    }, [course.id, module.moduleId, currentModuleKey]);
    // Keep course-wide completion checkmarks synced across sidebar and ribbon
    useEffect(() => {
        const syncAll = () => {
            const all = loadAllProgress();
            const map = {};
            for (const [k, v] of Object.entries(all)) {
                if (v.completed)
                    map[k] = true;
            }
            setAllCompletedMap(map);
        };
        syncAll();
        window.addEventListener("chess-courses:progress", syncAll);
        window.addEventListener("storage", syncAll);
        return () => {
            window.removeEventListener("chess-courses:progress", syncAll);
            window.removeEventListener("storage", syncAll);
        };
    }, []);
    useEffect(() => {
        setActiveNode(null);
        setIsAutoPlaying(false);
        if (activeStudyGame) {
            setStudyOrientation(activeStudyGame.sideToMove);
        }
    }, [selectedTheoryIdx, activeStudyGame]);
    const resetCurrentExercise = useCallback(() => {
        if (!activeExGame)
            return;
        setPuzzleFen(activeExGame.initialFen);
        setPuzzlePlayedSans([]);
        setPuzzleLastMove(null);
        setPuzzleFeedback("neutral");
        setPuzzleMessage("");
        setHintActive(false);
        setSolutionRevealed(false);
        setPuzzleOrientation(activeExGame.sideToMove);
    }, [activeExGame]);
    useEffect(() => {
        resetCurrentExercise();
    }, [selectedExIdx, resetCurrentExercise]);
    const mainline = useMemo(() => (activeStudyGame ? flattenMainline(activeStudyGame.moves) : []), [activeStudyGame]);
    // Track finished studies (static 0-move studies on view; animated studies on reaching final move)
    useEffect(() => {
        if (progressLoadedKey !== currentModuleKey || tab !== "theory" || !activeStudyGame)
            return;
        const reachedEnd = mainline.length === 0 || (activeNode !== null && activeNode.id === mainline[mainline.length - 1].id);
        if (!reachedEnd)
            return;
        setProgress((prev) => {
            const existing = prev.completedStudies || {};
            if (existing[activeStudyGame.id])
                return prev;
            const nextProg = {
                ...prev,
                completedStudies: { ...existing, [activeStudyGame.id]: true },
                updatedAt: Date.now(),
            };
            saveModuleProgress(course.id, module.moduleId, nextProg);
            return nextProg;
        });
    }, [progressLoadedKey, currentModuleKey, tab, activeStudyGame, mainline, activeNode, course.id, module.moduleId]);
    const completedStudiesMap = progress.completedStudies || {};
    const completedStudiesCount = theoryGames.filter((g) => Boolean(completedStudiesMap[g.id])).length;
    const exercisesUnlocked = !hasTheory || completedStudiesCount >= theoryGames.length || progress.completed;
    const exercisesLockHint = `Finish all ${theoryGames.length} ${theoryGames.length === 1 ? "study" : "studies"} to unlock exercises (${completedStudiesCount}/${theoryGames.length})`;
    const goStart = useCallback(() => setActiveNode(null), []);
    const goEnd = useCallback(() => {
        if (mainline.length > 0)
            setActiveNode(mainline[mainline.length - 1]);
    }, [mainline]);
    const stepPrev = useCallback(() => {
        if (!activeNode)
            return;
        const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
        if (mainIdx > 0) {
            setActiveNode(mainline[mainIdx - 1]);
            return;
        }
        if (mainIdx === 0) {
            setActiveNode(null);
            return;
        }
        const findPrevInList = (list) => {
            for (let i = 0; i < list.length; i++) {
                if (list[i].id === activeNode.id) {
                    return i > 0 ? list[i - 1] : null;
                }
                for (const alt of list[i].alternatives) {
                    const found = findPrevInList(alt);
                    if (found !== undefined) {
                        return found === null ? (i > 0 ? list[i - 1] : null) : found;
                    }
                }
            }
            return undefined;
        };
        const prev = findPrevInList(mainline);
        setActiveNode(prev === undefined ? null : prev);
    }, [activeNode, mainline]);
    const stepNext = useCallback(() => {
        if (mainline.length === 0)
            return;
        if (!activeNode) {
            setActiveNode(mainline[0]);
            return;
        }
        const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
        if (mainIdx !== -1 && mainIdx < mainline.length - 1) {
            setActiveNode(mainline[mainIdx + 1]);
            return;
        }
        const findNextInList = (list) => {
            for (let i = 0; i < list.length; i++) {
                if (list[i].id === activeNode.id) {
                    return i + 1 < list.length ? list[i + 1] : list[i];
                }
                for (const alt of list[i].alternatives) {
                    const found = findNextInList(alt);
                    if (found)
                        return found;
                }
            }
            return undefined;
        };
        const nxt = findNextInList(mainline);
        if (nxt)
            setActiveNode(nxt);
    }, [activeNode, mainline]);
    useEffect(() => {
        if (!isAutoPlaying || tab !== "theory" || mainline.length === 0)
            return;
        const isAtMainlineEnd = activeNode !== null && activeNode.id === mainline[mainline.length - 1].id;
        if (isAtMainlineEnd) {
            setIsAutoPlaying(false);
            return;
        }
        const timer = window.setTimeout(() => {
            stepNext();
        }, 1650);
        return () => window.clearTimeout(timer);
    }, [isAutoPlaying, tab, activeNode, mainline, stepNext]);
    useEffect(() => {
        const onKey = (e) => {
            if (e.target instanceof HTMLInputElement ||
                e.target instanceof HTMLTextAreaElement ||
                e.target?.closest("select, [contenteditable='true']")) {
                return;
            }
            if (e.key === " " && e.target?.closest("button, summary, a")) {
                return;
            }
            if (e.key.toLowerCase() === "f" && !e.ctrlKey && !e.metaKey && !e.altKey) {
                e.preventDefault();
                if (tab === "theory")
                    setStudyOrientation((o) => (o === "w" ? "b" : "w"));
                else if (tab === "exercises")
                    setPuzzleOrientation((o) => (o === "w" ? "b" : "w"));
                else
                    setSandboxOrientation((o) => (o === "w" ? "b" : "w"));
                return;
            }
            if (tab === "theory") {
                if (e.key === "ArrowLeft") {
                    e.preventDefault();
                    setIsAutoPlaying(false);
                    stepPrev();
                }
                else if (e.key === "ArrowRight") {
                    e.preventDefault();
                    setIsAutoPlaying(false);
                    stepNext();
                }
                else if (e.key === "Home") {
                    e.preventDefault();
                    setIsAutoPlaying(false);
                    goStart();
                }
                else if (e.key === "End") {
                    e.preventDefault();
                    setIsAutoPlaying(false);
                    goEnd();
                }
                else if (e.key === " ") {
                    e.preventDefault();
                    if (mainline.length > 0) {
                        setIsAutoPlaying((playing) => {
                            if (!playing && activeNode?.id === mainline[mainline.length - 1].id) {
                                setActiveNode(null);
                            }
                            return !playing;
                        });
                    }
                }
            }
            else if (tab === "sandbox") {
                if (e.key === "ArrowLeft") {
                    e.preventDefault();
                    setSandboxStep((s) => Math.max(0, s - 1));
                }
                else if (e.key === "ArrowRight") {
                    e.preventDefault();
                    setSandboxStep((s) => Math.min(sandboxHistory.length - 1, s + 1));
                }
            }
        };
        window.addEventListener("keydown", onKey);
        return () => window.removeEventListener("keydown", onKey);
    }, [tab, activeNode, mainline, stepPrev, stepNext, goStart, goEnd, sandboxHistory.length]);
    const jumpToFen = (targetFen) => {
        const core = targetFen.split(" ").slice(0, 4).join(" ");
        if (activeStudyGame && activeStudyGame.initialFen.startsWith(core)) {
            setActiveNode(null);
            return;
        }
        const found = mainline.find((m) => m.fenAfter.startsWith(core));
        if (found)
            setActiveNode(found);
    };
    const handleSandboxMove = (move) => {
        const current = sandboxHistory[sandboxStep];
        const b = new Chess(current.fen);
        const played = b.move({
            from: move.from,
            to: move.to,
            promotion: move.promotion,
        });
        if (!played)
            return;
        const truncated = sandboxHistory.slice(0, sandboxStep + 1);
        const next = [
            ...truncated,
            { fen: b.fen(), san: played.san, from: played.from, to: played.to },
        ];
        setSandboxHistory(next);
        setSandboxStep(next.length - 1);
    };
    const handleStudyBoardMove = (move) => {
        if (!activeStudyGame)
            return;
        setIsAutoPlaying(false);
        const targetSan = normalizeSanCompare(move.san);
        const findMatchingNextNode = () => {
            if (!activeNode) {
                const first = mainline[0];
                if (!first)
                    return null;
                if (normalizeSanCompare(first.san) === targetSan)
                    return first;
                for (const alt of first.alternatives) {
                    if (alt[0] && normalizeSanCompare(alt[0].san) === targetSan)
                        return alt[0];
                }
                return null;
            }
            const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
            if (mainIdx !== -1 && mainIdx < mainline.length - 1) {
                const nextMain = mainline[mainIdx + 1];
                if (normalizeSanCompare(nextMain.san) === targetSan)
                    return nextMain;
                for (const alt of nextMain.alternatives) {
                    if (alt[0] && normalizeSanCompare(alt[0].san) === targetSan)
                        return alt[0];
                }
            }
            const findInList = (list) => {
                for (let i = 0; i < list.length; i++) {
                    if (list[i].id === activeNode.id) {
                        const nxt = list[i + 1];
                        if (nxt && normalizeSanCompare(nxt.san) === targetSan)
                            return nxt;
                        if (nxt) {
                            for (const alt of nxt.alternatives) {
                                if (alt[0] && normalizeSanCompare(alt[0].san) === targetSan)
                                    return alt[0];
                            }
                        }
                        return null;
                    }
                    for (const alt of list[i].alternatives) {
                        const found = findInList(alt);
                        if (found)
                            return found;
                    }
                }
                return null;
            };
            return findInList(mainline);
        };
        const matched = findMatchingNextNode();
        if (matched) {
            setActiveNode(matched);
            return;
        }
        // Legal alternative outside the book line -> open Analyze seeded with that move
        try {
            const b = new Chess(studyFen);
            const played = b.move({
                from: move.from,
                to: move.to,
                promotion: move.promotion,
            });
            if (!played)
                return;
            setSandboxReturnTab("theory");
            setSandboxHistory([
                { fen: studyFen, san: "", from: "", to: "" },
                { fen: b.fen(), san: played.san, from: played.from, to: played.to },
            ]);
            setSandboxStep(1);
            setSandboxOrientation(studyOrientation);
            setTab("sandbox");
            setRightPaneTab("notation");
        }
        catch {
            // ignore invalid move
        }
    };
    const handlePuzzleMove = (move) => {
        if (!activeExGame || puzzleFeedback === "correct")
            return;
        const lines = activeExGame.acceptedLines.length > 0
            ? activeExGame.acceptedLines
            : [activeExGame.moves.map((m) => m.san)];
        const stepIdx = puzzlePlayedSans.length;
        const matchingLines = lines.filter((line) => {
            if (stepIdx >= line.length)
                return false;
            const prefixOk = puzzlePlayedSans.every((prevSan, idx) => normalizeSanCompare(line[idx]) === normalizeSanCompare(prevSan));
            return (prefixOk &&
                normalizeSanCompare(line[stepIdx]) === normalizeSanCompare(move.san));
        });
        if (matchingLines.length === 0) {
            setPuzzleFeedback("wrong");
            setWrongMoveCount((c) => c + 1);
            setPuzzleMessage(`Not quite (${move.san}). Inspect the tactical motif and try again.`);
            return;
        }
        const board = new Chess(puzzleFen);
        const played = board.move({
            from: move.from,
            to: move.to,
            promotion: move.promotion,
        });
        if (!played)
            return;
        const nextSans = [...puzzlePlayedSans, played.san];
        setPuzzleFen(board.fen());
        setPuzzleLastMove({ from: played.from, to: played.to });
        setHintActive(false);
        const chosenLine = matchingLines[0];
        if (nextSans.length >= chosenLine.length) {
            setPuzzlePlayedSans(nextSans);
            setPuzzleFeedback("correct");
            const pts = solutionRevealed ? 0 : activeExGame.points;
            setPuzzleMessage(solutionRevealed
                ? `Line completed (${chosenLine.join(" ")}).`
                : `Solved! +${pts} ${pts === 1 ? "point" : "points"}.`);
            if (!solutionRevealed && !progress.solvedExercises[activeExGame.id]) {
                const nextSolved = {
                    ...progress.solvedExercises,
                    [activeExGame.id]: true,
                };
                const nextEarned = exerciseGames.reduce((sum, g) => sum + (nextSolved[g.id] ? g.points : 0), 0);
                const allDone = Object.keys(nextSolved).length >= exerciseGames.length;
                const nextProg = {
                    ...progress,
                    solvedExercises: nextSolved,
                    earnedPoints: nextEarned,
                    completed: progress.completed || allDone,
                    updatedAt: Date.now(),
                };
                setProgress(nextProg);
                saveModuleProgress(course.id, module.moduleId, nextProg);
            }
            return;
        }
        const replySan = chosenLine[nextSans.length];
        setPuzzlePlayedSans(nextSans);
        setPuzzleFeedback("neutral");
        setPuzzleMessage(`Good move (${played.san})! Opponent responds...`);
        window.setTimeout(() => {
            try {
                const replyBoard = new Chess(board.fen());
                const replyObj = replyBoard.move(replySan);
                if (!replyObj)
                    return;
                const afterReplySans = [...nextSans, replyObj.san];
                setPuzzleFen(replyBoard.fen());
                setPuzzleLastMove({ from: replyObj.from, to: replyObj.to });
                setPuzzlePlayedSans(afterReplySans);
                if (afterReplySans.length >= chosenLine.length) {
                    setPuzzleFeedback("correct");
                    const pts = solutionRevealed ? 0 : activeExGame.points;
                    setPuzzleMessage(solutionRevealed
                        ? `Line completed.`
                        : `Solved! +${pts} ${pts === 1 ? "point" : "points"}.`);
                    if (!solutionRevealed && !progress.solvedExercises[activeExGame.id]) {
                        const nextSolved = {
                            ...progress.solvedExercises,
                            [activeExGame.id]: true,
                        };
                        const nextEarned = exerciseGames.reduce((sum, g) => sum + (nextSolved[g.id] ? g.points : 0), 0);
                        const nextProg = {
                            ...progress,
                            solvedExercises: nextSolved,
                            earnedPoints: nextEarned,
                            completed: progress.completed ||
                                Object.keys(nextSolved).length >= exerciseGames.length,
                            updatedAt: Date.now(),
                        };
                        setProgress(nextProg);
                        saveModuleProgress(course.id, module.moduleId, nextProg);
                    }
                }
                else {
                    setPuzzleMessage(`Your turn (${replyBoard.turn() === "w" ? "White" : "Black"} to move).`);
                }
            }
            catch {
                // Ignore if user switched exercises
            }
        }, 700);
    };
    const toggleModuleCompleted = () => {
        const nextProg = {
            ...progress,
            completed: !progress.completed,
            updatedAt: Date.now(),
        };
        setProgress(nextProg);
        saveModuleProgress(course.id, module.moduleId, nextProg);
    };
    const hintHighlights = useMemo(() => {
        if (!hintActive || !activeExGame)
            return [];
        const stepIdx = puzzlePlayedSans.length;
        const line = activeExGame.acceptedLines[0] || [];
        const targetSan = line[stepIdx];
        if (!targetSan)
            return [];
        try {
            const b = new Chess(puzzleFen);
            const mv = b.move(targetSan);
            if (mv) {
                return [{ square: mv.from, color: "Y" }];
            }
        }
        catch {
            // ignore
        }
        return [];
    }, [hintActive, activeExGame, puzzlePlayedSans.length, puzzleFen]);
    const sections = useMemo(() => {
        const set = new Set();
        for (const g of theoryGames) {
            if (g.section)
                set.add(g.section);
        }
        return ["All", ...Array.from(set)];
    }, [theoryGames]);
    const navQ = navSearch.trim().toLowerCase();
    const filteredTheoryIndices = useMemo(() => {
        return theoryGames
            .map((g, idx) => ({ g, idx }))
            .filter(({ g }) => {
            const matchesSec = sectionFilter === "All" || g.section === sectionFilter;
            if (!matchesSec)
                return false;
            if (!navQ)
                return true;
            return `${g.event} ${g.topic || ""} ${g.white} ${g.black} ${g.opening || ""} ${g.section || ""}`
                .toLowerCase()
                .includes(navQ);
        });
    }, [theoryGames, sectionFilter, navQ]);
    const filteredCourseModules = useMemo(() => {
        if (!navQ)
            return course.modules;
        return course.modules.filter((item) => `${item.title} ${item.moduleId}`.toLowerCase().includes(navQ));
    }, [course.modules, navQ]);
    const studyFen = activeNode
        ? activeNode.fenAfter
        : activeStudyGame?.initialFen || STANDARD_FEN;
    const studyLastMove = activeNode
        ? { from: activeNode.from, to: activeNode.to }
        : null;
    const studyCsl = activeNode
        ? activeNode.csl
        : activeStudyGame?.initialCsl || [];
    const studyCal = activeNode
        ? activeNode.cal
        : activeStudyGame?.initialCal || [];
    const studyComment = activeNode
        ? activeNode.comment
        : activeStudyGame?.initialComment || "";
    const sandboxEntry = sandboxHistory[sandboxStep] || sandboxHistory[0];
    const totalSolved = Object.keys(progress.solvedExercises).length;
    const cmdItems = useMemo(() => {
        const base = [
            { href: "/", tag: "Hub", title: "All Skill Levels & Topics" },
            ...(allCourses.length > 0
                ? allCourses.map((c) => ({
                    href: `/courses/${c.id}`,
                    tag: c.levelLabel,
                    title: c.title,
                }))
                : [{ href: `/courses/${course.id}`, tag: course.levelLabel, title: course.title }]),
            ...readyCourseModules.map((m) => ({
                href: `/courses/${course.id}/${m.moduleId}`,
                tag: `Mod ${String(m.order + 1).padStart(2, "0")}`,
                title: m.title,
            })),
        ];
        return base;
    }, [allCourses, course.id, course.levelLabel, course.title, readyCourseModules]);
    // Board-level title & turn derived consistently from current mode
    const activeBoardTitle = tab === "theory" && activeStudyGame
        ? activeStudyGame.white !== "White" || activeStudyGame.black !== "Black"
            ? `${activeStudyGame.white} vs. ${activeStudyGame.black}`
            : activeStudyGame.event
        : tab === "exercises" && activeExGame
            ? `Exercise ${selectedExIdx + 1}/${exerciseGames.length} · ${activeExGame.event}`
            : `${course.title} · Free Analysis Board`;
    const activeBoardFen = tab === "theory" && activeStudyGame
        ? studyFen
        : tab === "exercises" && activeExGame
            ? puzzleFen
            : sandboxEntry.fen;
    const openSandboxFromCurrent = () => {
        const seedFen = tab === "theory" && activeStudyGame
            ? studyFen
            : tab === "exercises" && activeExGame
                ? puzzleFen
                : STANDARD_FEN;
        const seedOrientation = tab === "theory"
            ? studyOrientation
            : tab === "exercises"
                ? puzzleOrientation
                : "w";
        if (tab !== "sandbox") {
            setSandboxReturnTab(tab);
        }
        setIsAutoPlaying(false);
        setSandboxHistory([{ fen: seedFen, san: "", from: "", to: "" }]);
        setSandboxStep(0);
        setSandboxOrientation(seedOrientation);
        setTab("sandbox");
        setRightPaneTab("notation");
    };
    const activeMainlineIdx = activeNode
        ? mainline.findIndex((m) => m.id === activeNode.id)
        : -1;
    const studyProgressPct = mainline.length > 0 && activeMainlineIdx >= 0
        ? Math.round(((activeMainlineIdx + 1) / mainline.length) * 100)
        : 0;
    const exProgressPct = exerciseGames.length > 0
        ? Math.round((totalSolved / exerciseGames.length) * 100)
        : 0;
    const sideToMoveLabel = activeBoardFen.split(" ")[1] === "b" ? "Black to move" : "White to move";
    const showExercisesNext = tab === "theory" && hasExercises;
    const nextUnreadStudyIdx = theoryGames.findIndex((g, idx) => idx > selectedTheoryIdx && !completedStudiesMap[g.id]);
    const fallbackUnreadStudyIdx = theoryGames.findIndex((g, idx) => idx !== selectedTheoryIdx && !completedStudiesMap[g.id]);
    const nextStudyTargetIdx = nextUnreadStudyIdx !== -1
        ? nextUnreadStudyIdx
        : fallbackUnreadStudyIdx;
    const showNextStudyBtn = showExercisesNext && !exercisesUnlocked && theoryGames.length > 1 && nextStudyTargetIdx !== -1;
    const showBackToStudy = tab === "exercises" && hasTheory;
    const moduleNavFooter = (prevModule || nextModule || showExercisesNext || showBackToStudy) && (<div className="mt-3 grid shrink-0 grid-cols-2 gap-2 border-t pt-3" style={{ borderColor: "var(--divider)" }}>
      {showBackToStudy ? (<button type="button" onClick={() => {
                setIsAutoPlaying(false);
                setTab("theory");
                setSandboxReturnTab(null);
                setRightPaneTab("notation");
            }} className="btn-secondary justify-center gap-1.5 whitespace-nowrap px-3 py-2 text-xs" title="Back to chapter study">
          <ArrowLeft className="h-3.5 w-3.5 shrink-0"/>
          <span>Study</span>
        </button>) : prevModule ? (<Link href={`/courses/${course.id}/${prevModule.moduleId}`} className="btn-secondary justify-center gap-1.5 whitespace-nowrap px-3 py-2 text-xs" title={`Previous: ${prevModule.title}`}>
          <ArrowLeft className="h-3.5 w-3.5 shrink-0"/>
          <span>Prev</span>
        </Link>) : (<div />)}
      {showNextStudyBtn ? (<button type="button" onClick={() => {
                setIsAutoPlaying(false);
                setSelectedTheoryIdx(nextStudyTargetIdx);
                setTab("theory");
                setSandboxReturnTab(null);
                setRightPaneTab("notation");
            }} className="btn-primary-dark justify-center gap-1.5 whitespace-nowrap px-3 py-2 text-xs" title={`Next study: ${theoryGames[nextStudyTargetIdx]?.event || `#${nextStudyTargetIdx + 1}`} (${completedStudiesCount}/${theoryGames.length} done)`}>
          <BookOpen className="h-3.5 w-3.5 shrink-0"/>
          <span>Next Study</span>
          <span className="font-mono-tech text-[10.5px] opacity-75">{completedStudiesCount}/{theoryGames.length}</span>
          <ArrowRight className="h-3.5 w-3.5 shrink-0"/>
        </button>) : showExercisesNext ? (<button type="button" disabled={!exercisesUnlocked} onClick={() => {
                if (!exercisesUnlocked)
                    return;
                setIsAutoPlaying(false);
                setTab("exercises");
                setSandboxReturnTab(null);
                setRightPaneTab("notation");
            }} className={exercisesUnlocked ? "btn-primary-dark justify-center gap-1.5 whitespace-nowrap px-3 py-2 text-xs" : "btn-secondary justify-center gap-1.5 whitespace-nowrap px-3 py-2 text-xs opacity-50 cursor-not-allowed"} title={exercisesUnlocked ? `Practice exercises (${totalSolved}/${exerciseGames.length} solved)` : exercisesLockHint}>
          {exercisesUnlocked ? <Swords className="h-3.5 w-3.5 shrink-0"/> : <Lock className="h-3.5 w-3.5 shrink-0"/>}
          <span>Exercises</span>
          {exercisesUnlocked ? <ArrowRight className="h-3.5 w-3.5 shrink-0"/> : <span className="font-mono-tech text-[10.5px]">{completedStudiesCount}/{theoryGames.length}</span>}
        </button>) : nextModule ? (<Link href={`/courses/${course.id}/${nextModule.moduleId}`} className="btn-primary-dark justify-center gap-1.5 whitespace-nowrap px-3 py-2 text-xs" title={`Next: ${nextModule.title}`}>
          <span>Next</span>
          <ArrowRight className="h-3.5 w-3.5 shrink-0"/>
        </Link>) : null}
    </div>);
    const currentTrack = getTrackByLevel(course.level);
    return (<>
      <div className="cb-workbench">
        {/* Unified Full-Height ChessBase Toolbar Ribbon (Replaces Sticky Topbar) */}
        <div className="cb-ribbon">
          <div className="flex min-w-0 flex-wrap items-center gap-2">
            {/* Compact Brand Mark Home Link */}
            <Link href="/" title="chess Home" aria-label="chess Home" className="flex h-8 w-8 shrink-0 items-center justify-center rounded-md border transition-colors hover:border-[var(--border-strong)] hover:bg-[var(--hover)]" style={{ borderColor: "var(--border)" }}>
              <img src={assetUrl("/images/logo-mark.svg")} alt="" aria-hidden="true" className="h-4 w-4"/>
            </Link>

            {/* Mobile drawer button */}
            <button type="button" onClick={() => setMobileDrawerOpen(true)} aria-label="Open chapters and topics navigator" className="btn-secondary cb-mobile-toggle h-8 px-2.5 text-xs">
              <PanelLeftOpen className="h-3.5 w-3.5"/>
              <span>Chapters</span>
            </button>

            {/* Desktop sidebar collapse toggle */}
            <button type="button" onClick={() => setSidebarOpenDesktop((v) => !v)} aria-label={sidebarOpenDesktop ? "Hide sidebar" : "Show sidebar"} title={sidebarOpenDesktop ? "Hide sidebar (focus mode)" : "Show sidebar"} className="btn-secondary cb-desktop-toggle cb-icon-btn h-8 w-8 text-xs">
              {sidebarOpenDesktop ? (<PanelLeftClose className="h-3.5 w-3.5"/>) : (<PanelLeftOpen className="h-3.5 w-3.5"/>)}
            </button>

            <Link href={`/tracks/${currentTrack.slug}`} className="meta-chip blue hidden hover:no-underline sm:inline-flex" title={`View ${course.levelLabel} Roadmap`}>
              {course.levelLabel}
            </Link>
            <span className="font-mono-tech max-w-[180px] truncate text-xs font-bold text-[var(--ink-900)] sm:max-w-[300px]" title={`${course.title} — ${module.title}`}>
              {module.title.replace(/^Chapter\s+\d+:\s*/i, "")}
            </span>


          </div>

          <div className="flex flex-wrap items-center gap-1.5">
            {hasTheory && (<button type="button" onClick={() => {
                setTab("theory");
                setSandboxReturnTab(null);
                setRightPaneTab("notation");
            }} className={tab === "theory" ? "btn-primary-dark h-8 gap-1.5 px-2.5 text-xs" : "btn-secondary h-8 gap-1.5 px-2.5 text-xs"} title={module.kind === "game" ? "Annotated Game" : "Study"}>
                <BookOpen className="h-3.5 w-3.5"/>
                <span>Study</span>
                {theoryGames.length > 1 && <span className="opacity-70">{theoryGames.length}</span>}
              </button>)}

            {hasExercises && (<button type="button" disabled={!exercisesUnlocked} onClick={() => {
                if (!exercisesUnlocked)
                    return;
                setIsAutoPlaying(false);
                setTab("exercises");
                setSandboxReturnTab(null);
                setRightPaneTab("notation");
            }} className={tab === "exercises" ? "btn-primary-dark h-8 gap-1.5 px-2.5 text-xs" : exercisesUnlocked ? "btn-secondary h-8 gap-1.5 px-2.5 text-xs" : "btn-secondary h-8 gap-1.5 px-2.5 text-xs opacity-50 cursor-not-allowed"} title={exercisesUnlocked ? "Practice exercises" : exercisesLockHint}>
                {exercisesUnlocked ? <Swords className="h-3.5 w-3.5"/> : <Lock className="h-3.5 w-3.5"/>}
                <span>Drill</span>
                <span className="font-mono-tech text-[10.5px] opacity-80">
                  {exercisesUnlocked ? `${totalSolved}/${exerciseGames.length}` : `${completedStudiesCount}/${theoryGames.length}`}
                </span>
              </button>)}

            {module.pdfHref && (<div className="study-pdf-group">
                <a href={assetUrl(module.pdfHref)} target="_blank" rel="noopener noreferrer" className="study-pdf-btn" title="Open this module's PDF in a new tab">
                  <FileText className="h-3.5 w-3.5 shrink-0" aria-hidden="true"/>
                  <span className="hidden md:inline">
                    Open PDF{module.pdfSizeBytes ? ` (${formatPdfBytes(module.pdfSizeBytes)})` : ""}
                  </span>
                </a>
                <a href={assetUrl(module.pdfHref)} download className="study-pdf-dl" aria-label="Download module PDF" title="Download PDF">
                  <Download className="h-3.5 w-3.5" aria-hidden="true"/>
                </a>
              </div>)}

            <CommandPaletteButton cmdItems={cmdItems} cmdPlaceholder="Jump to any track, chapter, or module..." label="Jump" ariaLabel="Open quick jump palette" iconOnly className="btn-secondary cb-icon-btn h-8 w-8"/>

            <details className="study-menu" ref={moreMenuRef}>
              <summary title={progress.completed ? "More actions (module completed)" : "More actions"}>
                <span>More</span>
                {progress.completed && <span className="study-menu-done-dot" aria-label="Module completed"/>}
              </summary>
              <div className="study-menu-content">
            {hasAnyContent ? (<button type="button" onClick={() => { openSandboxFromCurrent(); closeStudyMenus(); }} className={tab === "sandbox" ? "btn-primary-dark h-8 px-2.5 text-xs" : "btn-secondary h-8 px-2.5 text-xs"} title="Open free analysis board from current position">
                <FlaskConical className="h-3.5 w-3.5"/>
                Analyze
              </button>) : (<button type="button" onClick={() => { setTab("sandbox"); closeStudyMenus(); }} className="btn-primary-dark h-8 px-2.5 text-xs">
                <Layers className="h-3.5 w-3.5"/>
                Analysis Board
              </button>)}

            {scoring && scoring.maxPoints > 0 && (<span className="meta-chip">
                {progress.earnedPoints}/{scoring.maxPoints} pts
              </span>)}

            {hasAnyContent && (<button type="button" onClick={() => { toggleModuleCompleted(); closeStudyMenus(); }} className={progress.completed ? "btn-primary-dark h-8 px-2.5 text-xs" : "btn-secondary h-8 px-2.5 text-xs"} style={progress.completed
                ? { background: "var(--green)", borderColor: "var(--green)" }
                : undefined}>
                <CheckCircle2 className="h-3.5 w-3.5"/>
                {progress.completed ? "Completed" : "Mark Done"}
              </button>)}
              </div>
            </details>
          </div>
        </div>

        {/* 3-Pane ChessBase Docked Layout: Left Pane | Full Board Center | Right Pane */}
        <div className={`cb-grid${sidebarOpenDesktop ? "" : " sidebar-collapsed"}`}>
          {/* Mobile Drawer Backdrop */}
          {mobileDrawerOpen && (<div className="cb-drawer-backdrop" aria-hidden="true" onClick={() => setMobileDrawerOpen(false)}/>)}

          {/* LEFT PANE: Persistent Topic, Chapter & Study/Exercise Navigator */}
          <aside className={`cb-pane-left${mobileDrawerOpen ? " mobile-open" : ""}`} aria-label="Curriculum Navigator">
            {/* Mobile drawer header */}
            <div className="mb-2.5 flex items-center justify-between lg:hidden">
              <span className="font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--ink-900)]">
                Course Navigator
              </span>
              <button type="button" onClick={() => setMobileDrawerOpen(false)} aria-label="Close navigator" className="btn-secondary cb-icon-btn h-7 w-7">
                <X className="h-3.5 w-3.5"/>
              </button>
            </div>

            <div className="mb-2.5 grid grid-cols-2 gap-1 rounded-lg border p-1" style={{ borderColor: "var(--border)", backgroundColor: "var(--surface)" }}>
              <button type="button" onClick={() => setLeftPaneTab("navigator")} className={`font-mono-tech flex items-center justify-center gap-1.5 rounded px-2 py-1.5 text-xs font-bold transition-colors ${leftPaneTab === "navigator"
            ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
            : "text-[var(--fg2)] hover:bg-[var(--hover)]"}`}>
                <Layers className="h-3.5 w-3.5"/>
                Chapter
              </button>
              <button type="button" onClick={() => setLeftPaneTab("topics")} className={`font-mono-tech flex items-center justify-center gap-1.5 rounded px-2 py-1.5 text-xs font-bold transition-colors ${leftPaneTab === "topics"
            ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
            : "text-[var(--fg2)] hover:bg-[var(--hover)]"}`}>
                <FolderTree className="h-3.5 w-3.5"/>
                Topics
              </button>
            </div>

            {/* Quick Search Filter inside Left Pane */}
            <div className="relative mb-3">
              <Search aria-hidden="true" className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-[var(--fg3)]"/>
              <input type="search" value={navSearch} onChange={(e) => setNavSearch(e.target.value)} placeholder={leftPaneTab === "topics"
            ? "Filter topics..."
            : "Filter studies or chapters..."} aria-label="Filter navigator items" className="search-input h-8 text-xs" style={{ paddingLeft: "1.9rem", fontSize: "0.74rem" }}/>
            </div>

            {leftPaneTab === "navigator" ? (<div className="space-y-4">
                {/* Current Chapter Contents */}
                {hasAnyContent && (<div className="space-y-3 rounded-lg border p-2.5" style={{
                    borderColor: "var(--border-strong)",
                    backgroundColor: "rgba(24, 28, 42, 0.55)",
                }}>
                    <SidebarModuleCheckpoint courseId={course.id} moduleId={module.moduleId} exerciseCount={exerciseGames.length} maxPoints={scoring?.maxPoints || 0}/>

                    {/* Studies / Annotated Games list */}
                    {hasTheory && (<div className="space-y-1.5">
                        <div className="side-group-title" style={{ marginLeft: 0 }}>
                          {module.kind === "game"
                        ? `GAME`
                        : module.kind === "endgames"
                            ? `STUDIES · ${filteredTheoryIndices.length}`
                            : `${theoryGames.length === 1 ? "STUDY" : `STUDIES · ${filteredTheoryIndices.length}`}`}
                        </div>

                        {module.kind === "endgames" && sections.length > 2 && (<div className="mb-1.5 flex flex-wrap gap-1">
                            {sections.map((sec) => (<button key={sec} type="button" onClick={() => {
                                setSectionFilter(sec);
                                const firstMatch = theoryGames.findIndex((g) => sec === "All" || g.section === sec);
                                if (firstMatch !== -1)
                                    setSelectedTheoryIdx(firstMatch);
                                setTab("theory");
                                setSandboxReturnTab(null);
                            }} className={`font-mono-tech rounded border px-2 py-0.5 text-[10px] font-bold ${sectionFilter === sec
                                ? "border-[var(--ink-900)] bg-[var(--ink-900)] text-[var(--fg-inv)]"
                                : "border-[var(--border)] bg-[var(--surface)] text-[var(--fg2)] hover:bg-[var(--hover)]"}`}>
                                {sec}
                              </button>))}
                          </div>)}

                        <div className="max-h-56 space-y-0.5 overflow-y-auto pr-0.5">
                          {filteredTheoryIndices.length === 0 ? (<div className="px-2 py-2 font-mono-tech text-[11px] text-[var(--fg3)]">
                              No matches
                            </div>) : (filteredTheoryIndices.map(({ g, idx }) => {
                        const isActiveStudy = tab === "theory" && idx === selectedTheoryIdx;
                        const isStudyDone = Boolean(completedStudiesMap[g.id]);
                        const label = module.kind === "endgames"
                            ? `#${g.round || idx + 1} ${g.topic || g.event}`
                            : module.kind === "game" &&
                                (g.white !== "White" || g.black !== "Black")
                                ? `${g.white} vs. ${g.black}`
                                : `${idx + 1}. ${g.event.replace(/^[^-]+-\s*/, "")}`;
                        return (<button key={g.id} type="button" onClick={() => {
                                setSelectedTheoryIdx(idx);
                                setTab("theory");
                                setSandboxReturnTab(null);
                                setRightPaneTab("notation");
                                setMobileDrawerOpen(false);
                            }} className={`cb-list-item${isActiveStudy ? " active" : ""}`}>
                                  <span className="flex min-w-0 items-center gap-1.5">
                                    {isStudyDone && <CheckCircle2 aria-label="Completed" className="h-3 w-3 shrink-0 text-[var(--green)]"/>}
                                    <span className="truncate">{label}</span>
                                  </span>
                                  {isActiveStudy ? (<span className="h-1.5 w-1.5 shrink-0 rounded-full" style={{ backgroundColor: "var(--blue)" }} aria-label="Open"/>) : !isStudyDone ? (<ChevronRight className="h-3 w-3 shrink-0 text-[var(--fg3)]" aria-hidden="true"/>) : null}
                                </button>);
                    }))}
                        </div>
                      </div>)}

                    {/* Exercises section */}
                    {hasExercises && (<div className="space-y-1.5">
                        <div className="side-group-title" style={{ marginLeft: 0 }}>
                          EXERCISES · {totalSolved}/{exerciseGames.length}
                        </div>

                        {tab === "exercises" ? (<div className="grid grid-cols-5 gap-1">
                            {exerciseGames.map((ex, idx) => {
                            const isSolved = Boolean(progress.solvedExercises[ex.id]);
                            const isCurr = idx === selectedExIdx;
                            return (<button key={ex.id} type="button" onClick={() => {
                                    setSelectedExIdx(idx);
                                    setMobileDrawerOpen(false);
                                }} className={`font-mono-tech flex h-8 items-center justify-center rounded border text-xs font-bold transition-colors ${isCurr
                                    ? "border-[var(--ink-900)] bg-[var(--ink-900)] text-[var(--fg-inv)]"
                                    : isSolved
                                        ? "border-[var(--green)] bg-[var(--green-soft)] text-[var(--green)]"
                                        : "border-[var(--border)] bg-[var(--surface)] text-[var(--fg1)] hover:bg-[var(--hover)]"}`}>
                                  {idx + 1}
                                </button>);
                        })}
                          </div>) : (<button type="button" disabled={!exercisesUnlocked} onClick={() => {
                            if (!exercisesUnlocked)
                                return;
                            setIsAutoPlaying(false);
                            setTab("exercises");
                            setSandboxReturnTab(null);
                            setRightPaneTab("notation");
                            setMobileDrawerOpen(false);
                        }} className={`cb-list-item${exercisesUnlocked ? "" : " opacity-50 cursor-not-allowed"}`} style={{
                            borderColor: "var(--border)",
                            backgroundColor: "var(--surface)",
                        }} title={exercisesUnlocked ? "Open exercises" : exercisesLockHint}>
                            <span className="flex min-w-0 items-center gap-1.5">
                              {exercisesUnlocked ? <Swords className="h-3.5 w-3.5 shrink-0 text-[var(--blue)]"/> : <Lock className="h-3.5 w-3.5 shrink-0 text-[var(--fg3)]"/>}
                              <span className="truncate">Exercises</span>
                            </span>
                            <span className="inline-flex shrink-0 items-center gap-1 text-[11px]" style={{ color: exercisesUnlocked ? "var(--blue)" : "var(--fg3)" }}>
                              {exercisesUnlocked ? (<>{totalSolved}/{exerciseGames.length}<ArrowRight className="h-3 w-3" aria-hidden="true"/></>) : (<>{completedStudiesCount}/{theoryGames.length}</>)}
                            </span>
                          </button>)}
                      </div>)}
                  </div>)}

                {/* Chapters / Sections within current Topic */}
                <div className="space-y-1.5">
                  <div className="side-group-title" style={{ marginLeft: 0 }}>
                    CHAPTERS · {readyCourseModules.length}/{course.modules.length || 0}
                  </div>

                  {course.modules.length === 0 ? (<div className="rounded-lg border p-3 font-mono-tech text-xs text-[var(--fg3)]" style={{ borderColor: "var(--border)", backgroundColor: "var(--surface)" }}>
                      Coming soon
                    </div>) : (<div className="space-y-0.5">
                      {filteredCourseModules.length === 0 ? (<div className="px-2 py-2 font-mono-tech text-[11px] text-[var(--fg3)]">
                          No matches
                        </div>) : (filteredCourseModules.map((item) => {
                    const isCurr = item.moduleId === module.moduleId;
                    const isDone = Boolean(allCompletedMap[moduleStorageKey(course.id, item.moduleId)]);
                    if (!item.isReady) {
                        return (<div key={item.moduleId} className="cb-list-item queued">
                                <span className="truncate">
                                  {String(item.order + 1).padStart(2, "0")} ·{" "}
                                  {item.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                </span>
                                <span className="h-1.5 w-1.5 shrink-0 rounded-full bg-white/15" aria-label="Queued"/>
                              </div>);
                    }
                    return (<Link key={item.moduleId} href={`/courses/${course.id}/${item.moduleId}`} onClick={() => setMobileDrawerOpen(false)} className={`cb-list-item${isCurr ? " active" : ""}`}>
                              <span className="flex min-w-0 items-center gap-1.5">
                                {isDone && (<CheckCircle2 aria-label="Completed" className="h-3 w-3 shrink-0 text-[var(--green)]"/>)}
                                <span className="truncate">
                                  {String(item.order + 1).padStart(2, "0")} ·{" "}
                                  {item.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                </span>
                              </span>
                              {isCurr ? (<span className="h-1.5 w-1.5 shrink-0 rounded-full" style={{ backgroundColor: "var(--blue)" }} aria-label="Open"/>) : !isDone ? (<ChevronRight className="h-3 w-3 shrink-0 text-[var(--fg3)]" aria-hidden="true"/>) : null}
                            </Link>);
                }))}
                    </div>)}
                </div>
              </div>) : (
        /* Cross-level Topic Switcher */
        <div className="space-y-4">
                {LEVEL_GROUPS.map((grp) => {
                const grpCourses = allCourses.filter((c) => {
                    if (c.level !== grp.id)
                        return false;
                    if (!navQ)
                        return true;
                    return `${c.title} ${c.levelLabel} ${c.description}`
                        .toLowerCase()
                        .includes(navQ);
                });
                if (grpCourses.length === 0)
                    return null;
                return (<div key={grp.id} className="space-y-1">
                      <div className="side-group-title" style={{ marginLeft: 0 }}>
                        {grp.label}
                      </div>
                      {grpCourses.map((c) => {
                        const readyCount = c.modules.filter((m) => m.isReady).length;
                        return (<Link key={c.id} href={`/courses/${c.id}`} onClick={() => setMobileDrawerOpen(false)} className={`cb-list-item${c.id === course.id ? " active" : ""}`}>
                            <span className="truncate">{c.title}</span>
                            <span className="shrink-0 text-[10px] text-[var(--fg3)]">
                              {c.isPlaceholder
                                ? "EMPTY"
                                : `${readyCount}/${c.totalChapters}`}
                            </span>
                          </Link>);
                    })}
                    </div>);
            })}
              </div>)}
          </aside>

          {/* CENTER PANE: Full-Viewport Wooden Chessboard + Transport Bar */}
          <section className="cb-pane-center" aria-label="Full Chessboard View">
            <div className="cb-board-stage">
              {/* Fixed-Height Board Header Bar (Static Across All Modes) */}
              <div className="glass-panel flex h-[52px] flex-nowrap items-center justify-between gap-2 rounded-lg border px-3" style={{
            borderColor: "var(--border)",
        }}>
                <div className="min-w-0 flex-1">
                  <div className="font-mono-tech truncate text-xs font-bold text-[var(--ink-900)]">
                    {activeBoardTitle}
                  </div>
                  <div className="font-mono-tech truncate text-[11px] text-[var(--fg2)]">
                    {tab === "theory" && activeStudyGame
            ? activeNode
                ? `Move ${activeNode.moveNumber}${activeNode.turn === "b" ? "..." : "."} ${activeNode.san} (${activeMainlineIdx >= 0 ? activeMainlineIdx + 1 : 0}/${mainline.length})`
                : `Starting Position (0/${mainline.length})`
            : tab === "exercises" && activeExGame
                ? `${"★".repeat(Math.max(1, parseInt(activeExGame.stars || "1", 10)))} · ${activeExGame.points} pt${activeExGame.points === 1 ? "" : "s"}`
                : `Step ${sandboxStep}/${Math.max(0, sandboxHistory.length - 1)} · Free Analysis`}
                  </div>
                </div>

                <div className="flex shrink-0 items-center gap-1.5">
                  <span className="meta-chip blue shrink-0 study-turn">{sideToMoveLabel}</span>
                </div>
              </div>

              {/* Full Chessboard using Repo Wood & Piece Sprites (Static Slot) */}
              {tab === "theory" && activeStudyGame && (<ChessBoard fen={studyFen} orientation={studyOrientation} interactive={true} onMove={handleStudyBoardMove} onWheelStep={(dir) => { setIsAutoPlaying(false); if (dir > 0) stepNext(); else stepPrev(); }} lastMove={studyLastMove} csl={studyCsl} cal={studyCal} maxSizePx={680}/>)}

              {tab === "exercises" && activeExGame && (<ChessBoard fen={puzzleFen} orientation={puzzleOrientation} interactive={puzzleFeedback !== "correct"} onMove={handlePuzzleMove} lastMove={puzzleLastMove} csl={[
                ...hintHighlights,
                ...(puzzlePlayedSans.length === 0 ? activeExGame.initialCsl : []),
            ]} cal={puzzlePlayedSans.length === 0 && solutionRevealed
                ? activeExGame.initialCal
                : []} feedbackState={puzzleFeedback} wrongMoveCount={wrongMoveCount} maxSizePx={680}/>)}

              {tab === "sandbox" && (<ChessBoard fen={sandboxEntry.fen} orientation={sandboxOrientation} interactive={true} onMove={handleSandboxMove} onWheelStep={(dir) => setSandboxStep((s) => dir > 0 ? Math.min(sandboxHistory.length - 1, s + 1) : Math.max(0, s - 1))} lastMove={sandboxEntry.from
                ? { from: sandboxEntry.from, to: sandboxEntry.to }
                : null} maxSizePx={680}/>)}

              {/* Fixed-Height Exercise Feedback Strip (Hidden in Theory & Sandbox to keep center layout stable) */}
              <div className={`study-board-status ${tab !== "exercises" ? "study-status-hidden" : ""} flex h-[36px] flex-nowrap items-center justify-between gap-2 rounded-lg border px-3 font-mono-tech text-[11.5px]`} style={{
            borderColor: tab === "exercises" && puzzleFeedback === "correct"
                ? "var(--green)"
                : tab === "exercises" && puzzleFeedback === "wrong"
                    ? "var(--red)"
                    : "var(--divider)",
            backgroundColor: tab === "exercises" && puzzleFeedback === "correct"
                ? "var(--green-soft)"
                : tab === "exercises" && puzzleFeedback === "wrong"
                    ? "var(--red-soft)"
                    : "var(--elevated)",
            color: tab === "exercises" && puzzleFeedback === "correct"
                ? "var(--green)"
                : tab === "exercises" && puzzleFeedback === "wrong"
                    ? "var(--red)"
                    : "var(--fg2)",
        }}>
                <span className="min-w-0 flex-1 truncate font-bold">
                  {tab === "exercises" && activeExGame
            ? puzzleMessage ||
                activeExGame.initialComment ||
                `Find the strongest move for ${activeExGame.sideToMove === "w" ? "White" : "Black"}.`
            : ""}
                </span>

                {tab === "exercises" &&
            puzzleFeedback === "correct" &&
            selectedExIdx < exerciseGames.length - 1 && (<button type="button" onClick={() => setSelectedExIdx((i) => i + 1)} className="btn-primary-dark h-6 shrink-0 px-2.5 text-[10.5px]" style={{
                background: "var(--green)",
                borderColor: "var(--green)",
            }}>
                      Next Ex -&gt;
                    </button>)}
              </div>

              {/* ChessBase Transport Controls Bar */}
              <div className="cb-transport glass-panel flex min-h-[46px] flex-wrap items-center justify-between gap-2 rounded-lg border px-3 py-1.5" style={{
            borderColor: "var(--border)",
        }}>
                {tab === "theory" && activeStudyGame && (<>
                    <div className="flex items-center gap-1.5">
                      <button type="button" onClick={() => {
                setIsAutoPlaying(false);
                stepPrev();
            }} aria-label="Previous move" className="fanout-btn-secondary cb-icon-btn h-8 w-8">
                        <ChevronLeft className="h-4 w-4"/>
                      </button>
                      <button type="button" disabled={mainline.length === 0} onClick={() => {
                if (!isAutoPlaying && activeNode?.id === mainline[mainline.length - 1]?.id) {
                    setActiveNode(null);
                }
                setIsAutoPlaying((p) => !p);
            }} aria-label={isAutoPlaying ? "Pause auto-play" : "Play moves automatically"} title={isAutoPlaying ? "Pause (Space)" : "Auto-play (Space)"} className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-40">
                        {isAutoPlaying ? (<Pause className="h-3.5 w-3.5"/>) : (<Play className="h-3.5 w-3.5"/>)}
                        <span className="hidden sm:inline">
                          {isAutoPlaying ? "Pause" : "Play"}
                        </span>
                      </button>
                      <button type="button" onClick={() => {
                setIsAutoPlaying(false);
                stepNext();
            }} aria-label="Next move" className="fanout-btn-primary h-8 px-3 text-xs">
                        <span className="hidden sm:inline">Next</span>
                        <ChevronRight className="h-4 w-4"/>
                      </button>
                    </div>

                    {theoryGames.length > 1 && (<div className="flex items-center gap-1" aria-label="Study example navigation">
                        <button type="button" disabled={selectedTheoryIdx === 0} onClick={() => setSelectedTheoryIdx((i) => Math.max(0, i - 1))} className="fanout-btn-secondary cb-icon-btn h-8 w-8 disabled:opacity-35" aria-label="Previous study" title="Previous example">
                          <ChevronLeft className="h-4 w-4"/>
                        </button>
                        <span className="font-mono-tech min-w-[42px] text-center text-[11px] font-bold text-[var(--fg2)]">
                          {selectedTheoryIdx + 1}/{theoryGames.length}
                        </span>
                        <button type="button" disabled={selectedTheoryIdx >= theoryGames.length - 1} onClick={() => setSelectedTheoryIdx((i) => Math.min(theoryGames.length - 1, i + 1))} className="fanout-btn-secondary cb-icon-btn h-8 w-8 disabled:opacity-35" aria-label="Next study" title="Next example">
                          <ChevronRight className="h-4 w-4"/>
                        </button>
                      </div>)}

                    <details className="study-menu board-menu" ref={boardMenuRef}><summary>Board</summary><div className="study-menu-content">
                      <button type="button" onClick={() => { setIsAutoPlaying(false); goStart(); closeStudyMenus(); }} className="fanout-btn-secondary">
                        <ChevronFirst className="h-4 w-4"/> Start position
                      </button>
                      <button type="button" onClick={() => { setIsAutoPlaying(false); goEnd(); closeStudyMenus(); }} className="fanout-btn-secondary">
                        <ChevronLast className="h-4 w-4"/> Final position
                      </button>
                      <span className="font-mono-tech hidden text-[10.5px] text-[var(--fg3)] sm:inline" title="Right-click square to highlight, right-drag for arrow (Shift=Red, Alt=Blue, Ctrl=Yellow)">
                        ←/→ · Space · F
                      </span>
                      <button type="button" onClick={() => { setStudyOrientation((o) => (o === "w" ? "b" : "w")); closeStudyMenus(); }} className="fanout-btn-secondary h-8 px-2.5 text-xs" title="Flip board (F)">
                        <RefreshCw className="h-3.5 w-3.5"/>
                        Flip
                      </button>
                    </div></details>
                  </>)}

                {tab === "exercises" && activeExGame && (<>
                    <div className="flex flex-wrap items-center gap-1.5">
                      <button type="button" onClick={() => setHintActive(true)} disabled={puzzleFeedback === "correct"} className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-45">
                        <Lightbulb className="h-3.5 w-3.5"/>
                        Hint
                      </button>
                      <button type="button" onClick={() => setSolutionRevealed((v) => !v)} className="fanout-btn-secondary h-8 px-2.5 text-xs">
                        <Eye className="h-3.5 w-3.5"/>
                        {solutionRevealed ? "Hide" : "Solution"}
                      </button>
                      <button type="button" onClick={resetCurrentExercise} className="fanout-btn-secondary h-8 px-2.5 text-xs">
                        <RotateCcw className="h-3.5 w-3.5"/>
                        Retry
                      </button>
                    </div>

                    <div className="flex items-center gap-1.5">
                      <button type="button" disabled={selectedExIdx === 0} onClick={() => setSelectedExIdx((i) => Math.max(0, i - 1))} className="fanout-btn-secondary cb-icon-btn h-8 w-8 disabled:opacity-40" aria-label="Previous exercise" title="Previous exercise">
                        <ChevronLeft className="h-4 w-4"/>
                      </button>
                      {exerciseGames.length > 1 && (
                        <span className="font-mono-tech min-w-[42px] text-center text-[11px] font-bold text-[var(--fg2)]">
                          {selectedExIdx + 1}/{exerciseGames.length}
                        </span>
                      )}
                      <button type="button" disabled={selectedExIdx >= exerciseGames.length - 1} onClick={() => setSelectedExIdx((i) => Math.min(exerciseGames.length - 1, i + 1))} className="fanout-btn-primary h-8 px-2.5 text-xs whitespace-nowrap disabled:opacity-40" aria-label="Next exercise">
                        <span>Next</span>
                        <ChevronRight className="h-4 w-4"/>
                      </button>
                      <button type="button" onClick={() => setPuzzleOrientation((o) => (o === "w" ? "b" : "w"))} className="fanout-btn-secondary cb-icon-btn h-8 w-8" aria-label="Flip board" title="Flip board (F)">
                        <RefreshCw className="h-3.5 w-3.5"/>
                      </button>
                    </div>
                  </>)}

                {tab === "sandbox" && (<>
                    <div className="flex items-center gap-1.5">
                      <button type="button" disabled={sandboxStep === 0} onClick={() => setSandboxStep((s) => Math.max(0, s - 1))} className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-40">
                        <ChevronLeft className="h-4 w-4"/>
                        Back
                      </button>
                      <button type="button" disabled={sandboxStep >= sandboxHistory.length - 1} onClick={() => setSandboxStep((s) => Math.min(sandboxHistory.length - 1, s + 1))} className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-40">
                        Forward
                        <ChevronRight className="h-4 w-4"/>
                      </button>
                      <button type="button" onClick={() => {
                setSandboxHistory([
                    { fen: STANDARD_FEN, san: "", from: "", to: "" },
                ]);
                setSandboxStep(0);
            }} className="fanout-btn-secondary h-8 px-2.5 text-xs">
                        <RotateCcw className="h-3.5 w-3.5"/>
                        Reset
                      </button>
                    </div>
                    <div className="flex items-center gap-1.5">
                      {sandboxReturnTab && (<button type="button" onClick={() => {
                setTab(sandboxReturnTab);
                setSandboxReturnTab(null);
            }} className="fanout-btn-secondary h-8 px-2.5 text-xs">
                          <ArrowLeft className="h-3.5 w-3.5"/>
                          <span className="hidden sm:inline">Back</span>
                        </button>)}
                      <button type="button" onClick={() => setSandboxOrientation((o) => (o === "w" ? "b" : "w"))} className="fanout-btn-secondary h-8 px-2.5 text-xs">
                        <RefreshCw className="h-3.5 w-3.5"/>
                        Flip
                      </button>
                    </div>
                  </>)}
              </div>

              {/* Interactive Move Scrubber (Theory) / Progress Rail (Exercises & Sandbox) */}
              {tab === "theory" && mainline.length > 0 ? (<div
                  className="cb-scrubber"
                  role="slider"
                  tabIndex={0}
                  aria-label="Jump to move"
                  aria-valuemin={0}
                  aria-valuemax={mainline.length}
                  aria-valuenow={activeMainlineIdx >= 0 ? activeMainlineIdx + 1 : 0}
                  title="Click to jump to any move · gold ticks mark explained moves"
                  onClick={(e) => {
                      const rect = e.currentTarget.getBoundingClientRect();
                      const ratio = Math.min(1, Math.max(0, (e.clientX - rect.left) / rect.width));
                      const target = Math.round(ratio * mainline.length);
                      setIsAutoPlaying(false);
                      setActiveNode(target === 0 ? null : mainline[target - 1]);
                  }}
                >
                  <div className="cb-progress-rail">
                    <div className="cb-progress-fill" style={{ width: `${studyProgressPct}%` }}/>
                  </div>
                  {mainline.map((m, idx) => (m.comment?.trim() || m.alternatives.length > 0) ? (
                    <span
                      key={m.id}
                      className="cb-scrubber-tick"
                      aria-hidden="true"
                      style={{ left: `${((idx + 1) / mainline.length) * 100}%` }}
                    />
                  ) : null)}
                </div>) : (<div className="cb-progress-rail" aria-hidden="true">
                <div className={`cb-progress-fill${tab === "exercises" && exProgressPct === 100 ? " solved" : ""}`} style={{
            width: `${tab === "exercises"
                ? exProgressPct
                : sandboxHistory.length > 1
                    ? Math.round((sandboxStep / (sandboxHistory.length - 1)) * 100)
                    : 0}%`,
        }}/>
              </div>)}

              {/* Compact Key Diagram Jump Chips (below board only) */}
              {tab === "theory" && module.kind === "game" && diagrams.length > 0 && (<div className="flex flex-wrap items-center justify-center gap-1.5 pt-0.5" aria-label="Key diagram positions">
                  {diagrams.map((d, idx) => {
                      const core = d.fen.split(" ").slice(0, 4).join(" ");
                      const isCurrent = studyFen.startsWith(core);
                      return (<button key={d.key} type="button" onClick={() => { setIsAutoPlaying(false); jumpToFen(d.fen); }} className={isCurrent ? "fanout-btn-primary h-7 px-2.5 text-[11px]" : "fanout-btn-secondary h-7 px-2.5 text-[11px]"} title={d.source}>
                        D{idx + 1}
                      </button>);
                  })}
                </div>)}

              {/* Prev/Next Module Navigation (below board only, kept out of reading pane) */}
              {moduleNavFooter}
            </div>
          </section>

          {/* RIGHT PANE: Notation Sheet, Commentary, Themes & Scoring Rubric */}
          <aside className="cb-pane-right" aria-label="Notation and Study Commentary">
            <div className="study-pane-tabs" role="tablist" aria-label="Reading section">
              <button type="button" role="tab" aria-selected={rightPaneTab === "notation"} onClick={() => setRightPaneTab("notation")} className={rightPaneTab === "notation" ? "is-active" : undefined}>
                <BookOpen className="h-3.5 w-3.5" aria-hidden="true"/>
                <span>Notes</span>
              </button>
              <button type="button" role="tab" aria-selected={rightPaneTab === "themes"} onClick={() => setRightPaneTab("themes")} className={rightPaneTab === "themes" ? "is-active" : undefined}>
                <Lightbulb className="h-3.5 w-3.5" aria-hidden="true"/>
                <span>Patterns</span>
              </button>
              <button type="button" role="tab" aria-selected={rightPaneTab === "rubric"} onClick={() => setRightPaneTab("rubric")} className={rightPaneTab === "rubric" ? "is-active" : undefined}>
                <Award className="h-3.5 w-3.5" aria-hidden="true"/>
                <span>Score</span>
              </button>
            </div>

            {rightPaneTab === "notation" && (<div className="flex min-h-0 flex-1 flex-col gap-3">
                {tab === "theory" && activeStudyGame && (<>
                    {/* Compact visual header */}
                    <div className="shrink-0 space-y-1.5 border-b pb-2.5" style={{ borderColor: "var(--divider)" }}>
                      <div className="flex items-start justify-between gap-2">
                        <h2 className="text-[18px] font-bold leading-snug text-[var(--ink-900)]" style={{ fontFamily: "var(--font-display)" }}>
                          {activeBoardTitle}
                        </h2>
                        {activeStudyGame.result && activeStudyGame.result !== "*" && (<span className="meta-chip shrink-0">{activeStudyGame.result}</span>)}
                      </div>
                      {(activeStudyGame.eco || activeStudyGame.opening || activeStudyGame.site || activeStudyGame.date) && (
                        <div className="flex flex-wrap items-center gap-1.5">
                          {activeStudyGame.eco && <span className="meta-chip blue">{activeStudyGame.eco}</span>}
                          {activeStudyGame.opening && <span className="rounded bg-white/[0.06] px-2 py-0.5 text-[11px] text-[var(--fg2)]">{activeStudyGame.opening}</span>}
                          {activeStudyGame.site && <span className="text-[11px] text-[var(--fg3)]">{activeStudyGame.site}</span>}
                          {activeStudyGame.date && <span className="font-mono-tech text-[11px] text-[var(--fg3)]">{activeStudyGame.date.replace(".??.??", "")}</span>}
                        </div>
                      )}
                    </div>

                    {/* Active Move Explanation Card (full commentary preserved verbatim) */}
                    <div className="callout-box blue flex shrink-0 flex-col gap-2">
                      <div className="flex items-center justify-between gap-2">
                        <div className="flex items-center gap-2">
                          <span className={`turn-dot ${(activeNode ? activeNode.turn : activeStudyGame.sideToMove) === "w" ? "is-white" : "is-black"}`} aria-hidden="true"/>
                          <span className="callout-head" style={{ marginBottom: 0 }}>
                            {activeNode ? `${activeNode.moveNumber}${activeNode.turn === "b" ? "..." : "."} ${activeNode.san}` : "Position"}
                          </span>
                        </div>
                        {mainline.length > 0 && (
                          <span className="font-mono-tech text-[11px] text-[var(--fg3)]">
                            {activeMainlineIdx >= 0 ? activeMainlineIdx + 1 : 0}/{mainline.length}
                          </span>
                        )}
                      </div>
                      <div className="flex flex-col gap-2 text-[15.5px] leading-[1.7] text-[var(--fg-body)]">
                        {(studyComment || "← → or click a move below.")
                    .split(/\n+/)
                    .map((p) => p.trim())
                    .filter(Boolean)
                    .map((p, idx) => (<p key={idx} className="m-0">
                              {p}
                            </p>))}
                      </div>
                    </div>

                    {/* Structured Move Tree & Explanations */}
                    {activeStudyGame.moves.length > 0 && (<div className="flex min-h-0 flex-1 flex-col gap-2 rounded-lg border p-3" style={{
                        borderColor: "var(--divider)",
                        backgroundColor: "var(--surface)",
                    }}>
                        <div className="flex shrink-0 items-center justify-between border-b pb-2" style={{ borderColor: "rgba(255, 255, 255, 0.08)" }}>
                          <span className="mini-label">MOVES</span>
                          <span className="font-mono-tech text-[10.5px] text-[var(--fg3)]">{mainline.length} ply</span>
                        </div>
                        <div className="cb-explain-scroll max-h-[340px] min-h-0 flex-1 overflow-y-auto pr-1 lg:max-h-none">
                          <MoveTree moves={activeStudyGame.moves} activeNodeId={activeNode?.id || null} onSelectNode={(n) => setActiveNode(n)}/>
                        </div>
                      </div>)}
                  </>)}

                {tab === "exercises" && activeExGame && (<>
                    <div className="flex shrink-0 items-start justify-between gap-2 border-b pb-2.5" style={{ borderColor: "var(--divider)" }}>
                      <div>
                        <h2 className="font-mono-tech text-sm font-bold text-[var(--ink-900)]">
                          {activeExGame.event}
                        </h2>
                        <p className="font-mono-tech mt-1 text-[11px] text-[var(--fg2)]">
                          {[
                    activeExGame.white !== "White" || activeExGame.black !== "Black"
                        ? `${activeExGame.white} vs. ${activeExGame.black}`
                        : null,
                    activeExGame.site,
                    activeExGame.topic,
                ]
                    .filter(Boolean)
                    .join(" · ")}
                        </p>
                      </div>
                      {progress.solvedExercises[activeExGame.id] && (<span className="tag live">SOLVED</span>)}
                    </div>

                    <div className="callout-box flex shrink-0 flex-col gap-2">
                      <div className="callout-head" style={{ marginBottom: 0 }}>Task Prompt</div>
                      <div className="flex flex-col gap-2 text-[16px] leading-[1.75] text-[var(--fg-body)]">
                        <p className="m-0">
                          {activeExGame.initialComment ||
                    `Find the strongest continuation for ${activeExGame.sideToMove === "w" ? "White" : "Black"}.`}
                        </p>
                      </div>
                    </div>

                    {puzzleMessage && (<div className="font-mono-tech shrink-0 rounded-lg border px-3 py-2.5 text-xs font-bold leading-relaxed" style={{
                        borderColor: puzzleFeedback === "correct"
                            ? "var(--green)"
                            : puzzleFeedback === "wrong"
                                ? "var(--red)"
                                : "var(--border-strong)",
                        backgroundColor: puzzleFeedback === "correct"
                            ? "var(--green-soft)"
                            : puzzleFeedback === "wrong"
                                ? "var(--red-soft)"
                                : "var(--chip)",
                        color: puzzleFeedback === "correct"
                            ? "var(--green)"
                            : puzzleFeedback === "wrong"
                                ? "var(--red)"
                                : "var(--fg1)",
                    }}>
                        {puzzleMessage}
                      </div>)}

                    {puzzlePlayedSans.length > 0 && (<div className="font-mono-tech shrink-0 rounded-md border px-3 py-2 text-xs text-[var(--fg2)]" style={{ borderColor: "var(--divider)", backgroundColor: "rgba(255,255,255,0.03)" }}>
                        Played:{" "}
                        <strong className="text-[var(--fg1)]">
                          {puzzlePlayedSans.join(" ")}
                        </strong>
                      </div>)}

                    {(solutionRevealed || puzzleFeedback === "correct") && (<div className="flex min-h-0 flex-1 flex-col gap-2.5 rounded-lg border p-3.5" style={{
                        borderColor: "var(--divider)",
                        backgroundColor: "var(--elevated)",
                    }}>
                        <div className="mini-label shrink-0 border-b pb-2" style={{ borderColor: "rgba(255, 255, 255, 0.08)" }}>
                          SOLUTION &amp; VARIATIONS
                        </div>
                        <div className="cb-explain-scroll max-h-[300px] min-h-0 flex-1 overflow-y-auto pr-1.5 lg:max-h-none">
                          <MoveTree moves={activeExGame.moves} activeNodeId={null} onSelectNode={(n) => {
                        setPuzzleFen(n.fenAfter);
                        setPuzzleLastMove({ from: n.from, to: n.to });
                    }}/>
                        </div>
                      </div>)}
                  </>)}

                {tab === "sandbox" && (<>
                    <div className="flex min-h-0 flex-1 flex-col gap-2.5 rounded-lg border p-3.5" style={{
                    borderColor: "var(--divider)",
                    backgroundColor: "var(--surface)",
                }}>
                      <div className="mini-label shrink-0 border-b pb-2" style={{ borderColor: "rgba(255, 255, 255, 0.08)" }}>
                        ANALYSIS
                      </div>
                      {sandboxHistory.length <= 1 ? (<p className="m-0 text-[14.5px] leading-[1.6] text-[var(--fg2)]">
                          Click a piece and target square, or drag directly on the board, to explore side variations.
                        </p>) : (<div className="cb-explain-scroll flex max-h-[260px] min-h-0 flex-1 flex-wrap content-start gap-1.5 overflow-y-auto pr-1.5 lg:max-h-none">
                          {sandboxHistory.slice(1).map((item, i) => {
                        const ply = i + 1;
                        const moveNum = Math.ceil(ply / 2);
                        const isWhite = ply % 2 === 1;
                        return (<button key={ply} type="button" onClick={() => setSandboxStep(ply)} className={`font-mono-tech rounded px-2 py-0.5 text-xs font-bold ${sandboxStep === ply
                                ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                                : "bg-white/[0.04] text-[var(--fg1)] hover:bg-[var(--hover)]"}`}>
                                {isWhite ? `${moveNum}. ` : ""}
                                {item.san}
                              </button>);
                    })}
                        </div>)}
                    </div>
                  </>)}
              </div>)}

            {rightPaneTab === "themes" && (<div className="cb-explain-scroll flex min-h-0 flex-1 flex-col gap-3 overflow-y-auto pr-1">
                {themes.length > 0 && (<div className="flex shrink-0 flex-col gap-2">
                    <div className="mini-label">KEY PATTERNS</div>
                    <div className="flex flex-col gap-1.5">
                      {themes.map((t, idx) => (<details key={idx} className="rounded-lg border px-3 py-2.5" style={{ borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }}>
                          <summary className="cursor-pointer font-mono-tech text-[13px] font-bold text-[var(--ink-900)]">
                            {t.title}
                          </summary>
                          <p className="mt-2 text-[14px] leading-[1.65] text-[var(--fg2)]">
                            {t.body}
                          </p>
                        </details>))}
                    </div>
                  </div>)}

                {overview.length > 0 && (<details className="shrink-0 rounded-lg border px-3 py-2.5" style={{ borderColor: "var(--divider)", backgroundColor: "var(--surface)" }}>
                    <summary className="cursor-pointer font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--fg2)]">
                      Overview
                    </summary>
                    <div className="mt-2 flex flex-col gap-2">
                      {overview.map((p, idx) => (<p key={idx} className="m-0 text-[14px] leading-[1.65] text-[var(--fg-body)]">
                          {p}
                        </p>))}
                    </div>
                  </details>)}

                {overview.length === 0 && themes.length === 0 && (<div className="rounded-lg border p-3 font-mono-tech text-xs text-[var(--fg3)]" style={{ borderColor: "var(--divider)", backgroundColor: "var(--surface)" }}>
                    {course.isPlaceholder ? "Coming soon." : course.title}
                  </div>)}
              </div>)}

            {rightPaneTab === "rubric" && (<div className="cb-explain-scroll flex min-h-0 flex-1 flex-col gap-3 overflow-y-auto pr-1">
                {scoring && scoring.tiers.length > 0 ? (<>
                    <div className="rounded-lg border p-3" style={{ borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }}>
                      <div className="flex items-baseline justify-between gap-2 font-mono-tech">
                        <span className="text-lg font-bold text-[var(--ink-900)]">
                          {progress.earnedPoints}<span className="text-xs font-normal text-[var(--fg3)]"> / {scoring.maxPoints} pts</span>
                        </span>
                        <span className="text-xs font-bold" style={{ color: progress.earnedPoints >= scoring.maxPoints ? "var(--green)" : "var(--blue)" }}>
                          {Math.round((progress.earnedPoints / Math.max(1, scoring.maxPoints)) * 100)}%
                        </span>
                      </div>
                      <div className="relative mt-2.5 h-2 w-full overflow-hidden rounded-full" style={{ backgroundColor: "rgba(255, 255, 255, 0.1)" }} aria-hidden="true">
                        <div className="h-full rounded-full transition-all duration-300" style={{
                            width: `${Math.min(100, Math.round((progress.earnedPoints / Math.max(1, scoring.maxPoints)) * 100))}%`,
                            backgroundColor: progress.earnedPoints >= scoring.maxPoints ? "var(--green)" : "var(--blue)",
                        }}/>
                      </div>
                    </div>
                    <div className="space-y-1.5">
                      {scoring.tiers.map((tier, idx) => {
                    const achieved = tier.minPoints !== null && progress.earnedPoints >= tier.minPoints;
                    return (<div key={idx} className="flex items-center justify-between gap-2 rounded-lg border px-3 py-2 font-mono-tech text-xs" style={{
                            borderColor: achieved ? "var(--green)" : "var(--divider)",
                            backgroundColor: achieved ? "var(--green-soft)" : "var(--elevated)",
                        }}>
                            <span className="flex min-w-0 items-center gap-2 font-bold text-[var(--ink-900)]">
                              {achieved && <CheckCircle2 className="h-3.5 w-3.5 shrink-0 text-[var(--green)]" aria-hidden="true"/>}
                              <span className="truncate">{tier.classification}</span>
                            </span>
                            <span className="shrink-0 font-bold text-[var(--fg2)]">
                              {tier.minPoints !== null ? `${tier.minPoints}+ pts` : tier.scoreText}
                            </span>
                          </div>);
                })}
                    </div>
                  </>) : (<div className="flex items-center justify-between gap-2 rounded-lg border p-3 font-mono-tech text-xs" style={{ borderColor: progress.completed ? "var(--green)" : "var(--divider)", backgroundColor: progress.completed ? "var(--green-soft)" : "var(--elevated)" }}>
                    <span className="flex items-center gap-2 font-bold text-[var(--ink-900)]">
                      <Award className="h-4 w-4" style={{ color: progress.completed ? "var(--green)" : "var(--blue)" }}/>
                      {progress.completed ? "Completed" : "In progress"}
                    </span>
                    <span className="text-[var(--fg3)]">{module.kind}</span>
                  </div>)}
              </div>)}

          </aside>
        </div>
      </div>
    </>);
}
