"use client";

import React, { useCallback, useEffect, useMemo, useState } from "react";
import Link from "next/link";
import { Chess } from "chess.js";
import {
  ArrowLeft,
  ArrowRight,
  Award,
  BookOpen,
  CheckCircle2,
  ChevronFirst,
  ChevronLast,
  ChevronLeft,
  ChevronRight,
  Eye,
  FlaskConical,
  FolderTree,
  Layers,
  Lightbulb,
  PanelLeftClose,
  PanelLeftOpen,
  Pause,
  Play,
  RefreshCw,
  RotateCcw,
  Search,
  Swords,
  X,
} from "lucide-react";
import type {
  ChessMoveNode,
  CourseInfo,
  ModuleDetail,
  ParsedGame,
  SquareHighlight,
} from "@/lib/types";
import {
  loadAllProgress,
  loadModuleProgress,
  moduleStorageKey,
  saveModuleProgress,
  type ModuleProgress,
} from "@/lib/progress";
import { assetUrl } from "@/lib/assets";
import { getTrackByLevel } from "@/lib/tracks";
import { CommandPaletteButton } from "./Topbar";
import { SidebarModuleCheckpoint } from "./CheckpointMeter";
import { ChessBoard } from "./ChessBoard";
import { MoveTree } from "./MoveTree";

interface LessonWorkspaceProps {
  detail: ModuleDetail;
  allCourses?: CourseInfo[];
  prevModule: { moduleId: string; title: string } | null;
  nextModule: { moduleId: string; title: string } | null;
}

const STANDARD_FEN = "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1";

const LEVEL_GROUPS: { id: CourseInfo["level"]; label: string }[] = [
  { id: "beginner", label: "Level 01 · Beginner" },
  { id: "intermediate", label: "Level 02 · Intermediate" },
  { id: "upper_intermediate", label: "Level 03 · Upper Intermediate" },
  { id: "advanced", label: "Level 04 · Advanced" },
];

function flattenMainline(moves: ChessMoveNode[]): ChessMoveNode[] {
  return moves;
}

function normalizeSanCompare(san: string): string {
  return san.replace(/[+#!?]+$/g, "");
}

export function LessonWorkspace({
  detail,
  allCourses = [],
  prevModule,
  nextModule,
}: LessonWorkspaceProps) {
  const { course, module, overview, themes, theoryGames, exerciseGames, diagrams, scoring } =
    detail;

  const hasTheory = theoryGames.length > 0;
  const hasExercises = exerciseGames.length > 0;
  const hasAnyContent = hasTheory || hasExercises;

  const readyCourseModules = useMemo(
    () => course.modules.filter((m) => m.isReady),
    [course.modules]
  );

  // Primary mode: Study | Exercises | Sandbox (when topic is empty/upcoming)
  const [tab, setTab] = useState<"theory" | "exercises" | "sandbox">(
    hasTheory ? "theory" : hasExercises ? "exercises" : "sandbox"
  );
  const [leftPaneTab, setLeftPaneTab] = useState<"navigator" | "topics">("navigator");
  const [rightPaneTab, setRightPaneTab] = useState<"notation" | "themes" | "rubric">(
    hasAnyContent ? "notation" : "themes"
  );
  const [sidebarOpenDesktop, setSidebarOpenDesktop] = useState(true);
  const [mobileDrawerOpen, setMobileDrawerOpen] = useState(false);
  const [navSearch, setNavSearch] = useState("");
  const [allCompletedMap, setAllCompletedMap] = useState<Record<string, boolean>>({});
  const [isAutoPlaying, setIsAutoPlaying] = useState(false);
  const [wrongMoveCount, setWrongMoveCount] = useState(0);
  const [sandboxReturnTab, setSandboxReturnTab] = useState<"theory" | "exercises" | null>(
    null
  );

  const [selectedTheoryIdx, setSelectedTheoryIdx] = useState(0);
  const [selectedExIdx, setSelectedExIdx] = useState(0);

  // Study / Theory navigation state
  const activeStudyGame: ParsedGame | undefined = theoryGames[selectedTheoryIdx];
  const [activeNode, setActiveNode] = useState<ChessMoveNode | null>(null);
  const [studyOrientation, setStudyOrientation] = useState<"w" | "b">("w");

  // Exercise / Puzzle trainer state
  const activeExGame: ParsedGame | undefined = exerciseGames[selectedExIdx];
  const [puzzleFen, setPuzzleFen] = useState<string>(
    activeExGame?.initialFen || STANDARD_FEN
  );
  const [puzzlePlayedSans, setPuzzlePlayedSans] = useState<string[]>([]);
  const [puzzleLastMove, setPuzzleLastMove] = useState<{
    from: string;
    to: string;
  } | null>(null);
  const [puzzleFeedback, setPuzzleFeedback] = useState<
    "neutral" | "correct" | "wrong"
  >("neutral");
  const [puzzleMessage, setPuzzleMessage] = useState<string>("");
  const [hintActive, setHintActive] = useState(false);
  const [solutionRevealed, setSolutionRevealed] = useState(false);
  const [puzzleOrientation, setPuzzleOrientation] = useState<"w" | "b">("w");

  // Sandbox free-play state (used when viewing empty/upcoming topics or exploring freely)
  const [sandboxHistory, setSandboxHistory] = useState<
    { fen: string; san: string; from: string; to: string }[]
  >([{ fen: STANDARD_FEN, san: "", from: "", to: "" }]);
  const [sandboxStep, setSandboxStep] = useState(0);
  const [sandboxOrientation, setSandboxOrientation] = useState<"w" | "b">("w");

  // Endgame section filter (for 123-study catalog)
  const [sectionFilter, setSectionFilter] = useState<string>("All");

  // Persistent user progress
  const [progress, setProgress] = useState<ModuleProgress>({
    completed: false,
    solvedExercises: {},
    earnedPoints: 0,
    updatedAt: 0,
  });

  useEffect(() => {
    setProgress(loadModuleProgress(course.id, module.moduleId));
  }, [course.id, module.moduleId]);

  // Keep course-wide completion checkmarks synced across sidebar and ribbon
  useEffect(() => {
    const syncAll = () => {
      const all = loadAllProgress();
      const map: Record<string, boolean> = {};
      for (const [k, v] of Object.entries(all)) {
        if (v.completed) map[k] = true;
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
    if (!activeExGame) return;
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

  const mainline = useMemo(
    () => (activeStudyGame ? flattenMainline(activeStudyGame.moves) : []),
    [activeStudyGame]
  );

  const goStart = useCallback(() => setActiveNode(null), []);
  const goEnd = useCallback(() => {
    if (mainline.length > 0) setActiveNode(mainline[mainline.length - 1]);
  }, [mainline]);

  const stepPrev = useCallback(() => {
    if (!activeNode) return;
    const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
    if (mainIdx > 0) {
      setActiveNode(mainline[mainIdx - 1]);
      return;
    }
    if (mainIdx === 0) {
      setActiveNode(null);
      return;
    }
    const findPrevInList = (list: ChessMoveNode[]): ChessMoveNode | null | undefined => {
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
    if (mainline.length === 0) return;
    if (!activeNode) {
      setActiveNode(mainline[0]);
      return;
    }
    const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
    if (mainIdx !== -1 && mainIdx < mainline.length - 1) {
      setActiveNode(mainline[mainIdx + 1]);
      return;
    }
    const findNextInList = (list: ChessMoveNode[]): ChessMoveNode | undefined => {
      for (let i = 0; i < list.length; i++) {
        if (list[i].id === activeNode.id) {
          return i + 1 < list.length ? list[i + 1] : list[i];
        }
        for (const alt of list[i].alternatives) {
          const found = findNextInList(alt);
          if (found) return found;
        }
      }
      return undefined;
    };
    const nxt = findNextInList(mainline);
    if (nxt) setActiveNode(nxt);
  }, [activeNode, mainline]);

  useEffect(() => {
    if (!isAutoPlaying || tab !== "theory" || mainline.length === 0) return;
    const isAtMainlineEnd =
      activeNode !== null && activeNode.id === mainline[mainline.length - 1].id;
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
    const onKey = (e: KeyboardEvent) => {
      if (
        e.target instanceof HTMLInputElement ||
        e.target instanceof HTMLTextAreaElement
      ) {
        return;
      }
      if (e.key.toLowerCase() === "f" && !e.ctrlKey && !e.metaKey && !e.altKey) {
        e.preventDefault();
        if (tab === "theory") setStudyOrientation((o) => (o === "w" ? "b" : "w"));
        else if (tab === "exercises") setPuzzleOrientation((o) => (o === "w" ? "b" : "w"));
        else setSandboxOrientation((o) => (o === "w" ? "b" : "w"));
        return;
      }
      if (tab === "theory") {
        if (e.key === "ArrowLeft") {
          e.preventDefault();
          setIsAutoPlaying(false);
          stepPrev();
        } else if (e.key === "ArrowRight") {
          e.preventDefault();
          setIsAutoPlaying(false);
          stepNext();
        } else if (e.key === "Home") {
          e.preventDefault();
          setIsAutoPlaying(false);
          goStart();
        } else if (e.key === "End") {
          e.preventDefault();
          setIsAutoPlaying(false);
          goEnd();
        } else if (e.key === " ") {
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
      } else if (tab === "sandbox") {
        if (e.key === "ArrowLeft") {
          e.preventDefault();
          setSandboxStep((s) => Math.max(0, s - 1));
        } else if (e.key === "ArrowRight") {
          e.preventDefault();
          setSandboxStep((s) => Math.min(sandboxHistory.length - 1, s + 1));
        }
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [tab, activeNode, mainline, stepPrev, stepNext, goStart, goEnd, sandboxHistory.length]);

  const jumpToFen = (targetFen: string) => {
    const core = targetFen.split(" ").slice(0, 4).join(" ");
    if (activeStudyGame && activeStudyGame.initialFen.startsWith(core)) {
      setActiveNode(null);
      return;
    }
    const found = mainline.find((m) => m.fenAfter.startsWith(core));
    if (found) setActiveNode(found);
  };

  const handleSandboxMove = (move: {
    from: string;
    to: string;
    promotion?: string;
    san: string;
  }) => {
    const current = sandboxHistory[sandboxStep];
    const b = new Chess(current.fen);
    const played = b.move({
      from: move.from,
      to: move.to,
      promotion: move.promotion as "q" | "r" | "b" | "n" | undefined,
    });
    if (!played) return;
    const truncated = sandboxHistory.slice(0, sandboxStep + 1);
    const next = [
      ...truncated,
      { fen: b.fen(), san: played.san, from: played.from, to: played.to },
    ];
    setSandboxHistory(next);
    setSandboxStep(next.length - 1);
  };

  const handleStudyBoardMove = (move: {
    from: string;
    to: string;
    promotion?: string;
    san: string;
  }) => {
    if (!activeStudyGame) return;
    setIsAutoPlaying(false);

    const targetSan = normalizeSanCompare(move.san);
    const findMatchingNextNode = (): ChessMoveNode | null => {
      if (!activeNode) {
        const first = mainline[0];
        if (!first) return null;
        if (normalizeSanCompare(first.san) === targetSan) return first;
        for (const alt of first.alternatives) {
          if (alt[0] && normalizeSanCompare(alt[0].san) === targetSan) return alt[0];
        }
        return null;
      }

      const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
      if (mainIdx !== -1 && mainIdx < mainline.length - 1) {
        const nextMain = mainline[mainIdx + 1];
        if (normalizeSanCompare(nextMain.san) === targetSan) return nextMain;
        for (const alt of nextMain.alternatives) {
          if (alt[0] && normalizeSanCompare(alt[0].san) === targetSan) return alt[0];
        }
      }

      const findInList = (list: ChessMoveNode[]): ChessMoveNode | null => {
        for (let i = 0; i < list.length; i++) {
          if (list[i].id === activeNode.id) {
            const nxt = list[i + 1];
            if (nxt && normalizeSanCompare(nxt.san) === targetSan) return nxt;
            if (nxt) {
              for (const alt of nxt.alternatives) {
                if (alt[0] && normalizeSanCompare(alt[0].san) === targetSan) return alt[0];
              }
            }
            return null;
          }
          for (const alt of list[i].alternatives) {
            const found = findInList(alt);
            if (found) return found;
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
        promotion: move.promotion as "q" | "r" | "b" | "n" | undefined,
      });
      if (!played) return;
      setSandboxReturnTab("theory");
      setSandboxHistory([
        { fen: studyFen, san: "", from: "", to: "" },
        { fen: b.fen(), san: played.san, from: played.from, to: played.to },
      ]);
      setSandboxStep(1);
      setSandboxOrientation(studyOrientation);
      setTab("sandbox");
      setRightPaneTab("notation");
    } catch {
      // ignore invalid move
    }
  };

  const handlePuzzleMove = (move: {
    from: string;
    to: string;
    promotion?: string;
    san: string;
  }) => {
    if (!activeExGame || puzzleFeedback === "correct") return;

    const lines =
      activeExGame.acceptedLines.length > 0
        ? activeExGame.acceptedLines
        : [activeExGame.moves.map((m) => m.san)];

    const stepIdx = puzzlePlayedSans.length;
    const matchingLines = lines.filter((line) => {
      if (stepIdx >= line.length) return false;
      const prefixOk = puzzlePlayedSans.every(
        (prevSan, idx) => normalizeSanCompare(line[idx]) === normalizeSanCompare(prevSan)
      );
      return (
        prefixOk &&
        normalizeSanCompare(line[stepIdx]) === normalizeSanCompare(move.san)
      );
    });

    if (matchingLines.length === 0) {
      setPuzzleFeedback("wrong");
      setWrongMoveCount((c) => c + 1);
      setPuzzleMessage(
        `Not quite (${move.san}). Inspect the tactical motif and try again.`
      );
      return;
    }

    const board = new Chess(puzzleFen);
    const played = board.move({
      from: move.from,
      to: move.to,
      promotion: move.promotion as "q" | "r" | "b" | "n" | undefined,
    });
    if (!played) return;

    const nextSans = [...puzzlePlayedSans, played.san];
    setPuzzleFen(board.fen());
    setPuzzleLastMove({ from: played.from, to: played.to });
    setHintActive(false);

    const chosenLine = matchingLines[0];
    if (nextSans.length >= chosenLine.length) {
      setPuzzlePlayedSans(nextSans);
      setPuzzleFeedback("correct");
      const pts = solutionRevealed ? 0 : activeExGame.points;
      setPuzzleMessage(
        solutionRevealed
          ? `Line completed (${chosenLine.join(" ")}).`
          : `Solved! +${pts} ${pts === 1 ? "point" : "points"}.`
      );

      if (!solutionRevealed && !progress.solvedExercises[activeExGame.id]) {
        const nextSolved = {
          ...progress.solvedExercises,
          [activeExGame.id]: true,
        };
        const nextEarned = exerciseGames.reduce(
          (sum, g) => sum + (nextSolved[g.id] ? g.points : 0),
          0
        );
        const allDone = Object.keys(nextSolved).length >= exerciseGames.length;
        const nextProg: ModuleProgress = {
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
        if (!replyObj) return;
        const afterReplySans = [...nextSans, replyObj.san];
        setPuzzleFen(replyBoard.fen());
        setPuzzleLastMove({ from: replyObj.from, to: replyObj.to });
        setPuzzlePlayedSans(afterReplySans);

        if (afterReplySans.length >= chosenLine.length) {
          setPuzzleFeedback("correct");
          const pts = solutionRevealed ? 0 : activeExGame.points;
          setPuzzleMessage(
            solutionRevealed
              ? `Line completed.`
              : `Solved! +${pts} ${pts === 1 ? "point" : "points"}.`
          );
          if (!solutionRevealed && !progress.solvedExercises[activeExGame.id]) {
            const nextSolved = {
              ...progress.solvedExercises,
              [activeExGame.id]: true,
            };
            const nextEarned = exerciseGames.reduce(
              (sum, g) => sum + (nextSolved[g.id] ? g.points : 0),
              0
            );
            const nextProg: ModuleProgress = {
              ...progress,
              solvedExercises: nextSolved,
              earnedPoints: nextEarned,
              completed:
                progress.completed ||
                Object.keys(nextSolved).length >= exerciseGames.length,
              updatedAt: Date.now(),
            };
            setProgress(nextProg);
            saveModuleProgress(course.id, module.moduleId, nextProg);
          }
        } else {
          setPuzzleMessage(
            `Your turn (${replyBoard.turn() === "w" ? "White" : "Black"} to move).`
          );
        }
      } catch {
        // Ignore if user switched exercises
      }
    }, 700);
  };

  const toggleModuleCompleted = () => {
    const nextProg: ModuleProgress = {
      ...progress,
      completed: !progress.completed,
      updatedAt: Date.now(),
    };
    setProgress(nextProg);
    saveModuleProgress(course.id, module.moduleId, nextProg);
  };

  const hintHighlights: SquareHighlight[] = useMemo(() => {
    if (!hintActive || !activeExGame) return [];
    const stepIdx = puzzlePlayedSans.length;
    const line = activeExGame.acceptedLines[0] || [];
    const targetSan = line[stepIdx];
    if (!targetSan) return [];
    try {
      const b = new Chess(puzzleFen);
      const mv = b.move(targetSan);
      if (mv) {
        return [{ square: mv.from, color: "Y" }];
      }
    } catch {
      // ignore
    }
    return [];
  }, [hintActive, activeExGame, puzzlePlayedSans.length, puzzleFen]);

  const sections = useMemo(() => {
    const set = new Set<string>();
    for (const g of theoryGames) {
      if (g.section) set.add(g.section);
    }
    return ["All", ...Array.from(set)];
  }, [theoryGames]);

  const navQ = navSearch.trim().toLowerCase();

  const filteredTheoryIndices = useMemo(() => {
    return theoryGames
      .map((g, idx) => ({ g, idx }))
      .filter(({ g }) => {
        const matchesSec = sectionFilter === "All" || g.section === sectionFilter;
        if (!matchesSec) return false;
        if (!navQ) return true;
        return `${g.event} ${g.topic || ""} ${g.white} ${g.black} ${g.opening || ""} ${g.section || ""}`
          .toLowerCase()
          .includes(navQ);
      });
  }, [theoryGames, sectionFilter, navQ]);

  const filteredCourseModules = useMemo(() => {
    if (!navQ) return course.modules;
    return course.modules.filter((item) =>
      `${item.title} ${item.moduleId}`.toLowerCase().includes(navQ)
    );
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
  const activeBoardTitle =
    tab === "theory" && activeStudyGame
      ? activeStudyGame.white !== "White" || activeStudyGame.black !== "Black"
        ? `${activeStudyGame.white} vs. ${activeStudyGame.black}`
        : activeStudyGame.event
      : tab === "exercises" && activeExGame
        ? `Exercise ${selectedExIdx + 1}/${exerciseGames.length} · ${activeExGame.event}`
        : `${course.title} · Free Analysis Board`;

  const activeBoardFen =
    tab === "theory" && activeStudyGame
      ? studyFen
      : tab === "exercises" && activeExGame
        ? puzzleFen
        : sandboxEntry.fen;

  const openSandboxFromCurrent = () => {
    const seedFen =
      tab === "theory" && activeStudyGame
        ? studyFen
        : tab === "exercises" && activeExGame
          ? puzzleFen
          : STANDARD_FEN;
    const seedOrientation =
      tab === "theory"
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
  const studyProgressPct =
    mainline.length > 0 && activeMainlineIdx >= 0
      ? Math.round(((activeMainlineIdx + 1) / mainline.length) * 100)
      : 0;
  const exProgressPct =
    exerciseGames.length > 0
      ? Math.round((totalSolved / exerciseGames.length) * 100)
      : 0;

  const sideToMoveLabel =
    activeBoardFen.split(" ")[1] === "b" ? "Black to move" : "White to move";

  const showExercisesNext = tab === "theory" && hasExercises;
  const showBackToStudy = tab === "exercises" && hasTheory;

  const moduleNavFooter = (prevModule || nextModule || showExercisesNext || showBackToStudy) && (
    <div
      className="mt-3 grid shrink-0 grid-cols-2 gap-2.5 border-t pt-3"
      style={{ borderColor: "var(--divider)" }}
    >
      {showBackToStudy ? (
        <button
          type="button"
          onClick={() => {
            setIsAutoPlaying(false);
            setTab("theory");
            setSandboxReturnTab(null);
            setRightPaneTab("notation");
          }}
          className="btn-secondary justify-center whitespace-nowrap px-2.5 py-2 text-[11px]"
          title="Back to chapter study"
        >
          <ArrowLeft className="h-3.5 w-3.5 shrink-0" />
          <span>Study</span>
        </button>
      ) : prevModule ? (
        <Link
          href={`/courses/${course.id}/${prevModule.moduleId}`}
          className="btn-secondary justify-start truncate px-2.5 py-2 text-[11px]"
          title={`Previous: ${prevModule.title}`}
        >
          <ArrowLeft className="h-3.5 w-3.5 shrink-0" />
          <span className="truncate">{prevModule.title}</span>
        </Link>
      ) : (
        <div />
      )}
      {showExercisesNext ? (
        <button
          type="button"
          onClick={() => {
            setIsAutoPlaying(false);
            setTab("exercises");
            setSandboxReturnTab(null);
            setRightPaneTab("notation");
          }}
          className="btn-primary-dark justify-center whitespace-nowrap px-2.5 py-2 text-[11px]"
          title={`Practice exercises (${totalSolved}/${exerciseGames.length} solved)`}
        >
          <Swords className="h-3.5 w-3.5 shrink-0" />
          <span>Exercises</span>
          <ArrowRight className="h-3.5 w-3.5 shrink-0" />
        </button>
      ) : nextModule ? (
        <Link
          href={`/courses/${course.id}/${nextModule.moduleId}`}
          className="btn-primary-dark justify-end truncate px-2.5 py-2 text-[11px]"
          title={`Next: ${nextModule.title}`}
        >
          <span className="truncate">{nextModule.title}</span>
          <ArrowRight className="h-3.5 w-3.5 shrink-0" />
        </Link>
      ) : null}
    </div>
  );

  const currentTrack = getTrackByLevel(course.level);

  return (
    <>
      <div className="cb-workbench">
        {/* Unified Full-Height ChessBase Toolbar Ribbon (Replaces Sticky Topbar) */}
        <div className="cb-ribbon">
          <div className="flex min-w-0 flex-wrap items-center gap-2">
            {/* Compact Brand Mark Home Link */}
            <Link
              href="/"
              title="chess.courses Home"
              aria-label="chess.courses Home"
              className="flex h-8 w-8 shrink-0 items-center justify-center rounded-md border transition-colors hover:border-[var(--border-strong)] hover:bg-[var(--hover)]"
              style={{ borderColor: "var(--border)" }}
            >
              <img
                src={assetUrl("/images/logo-mark.svg")}
                alt=""
                aria-hidden="true"
                className="h-4 w-4"
              />
            </Link>

            {/* Mobile drawer button */}
            <button
              type="button"
              onClick={() => setMobileDrawerOpen(true)}
              aria-label="Open chapters and topics navigator"
              className="btn-secondary cb-mobile-toggle h-8 px-2.5 text-xs"
            >
              <PanelLeftOpen className="h-3.5 w-3.5" />
              <span>Chapters</span>
            </button>

            {/* Desktop sidebar collapse toggle */}
            <button
              type="button"
              onClick={() => setSidebarOpenDesktop((v) => !v)}
              aria-label={sidebarOpenDesktop ? "Hide sidebar" : "Show sidebar"}
              title={sidebarOpenDesktop ? "Hide sidebar (focus mode)" : "Show sidebar"}
              className="btn-secondary cb-desktop-toggle cb-icon-btn h-8 w-8 text-xs"
            >
              {sidebarOpenDesktop ? (
                <PanelLeftClose className="h-3.5 w-3.5" />
              ) : (
                <PanelLeftOpen className="h-3.5 w-3.5" />
              )}
            </button>

            <Link
              href={`/tracks/${currentTrack.slug}`}
              className="meta-chip blue hidden hover:no-underline sm:inline-flex"
              title={`View ${course.levelLabel} Roadmap`}
            >
              {course.levelLabel}
            </Link>
            <Link
              href={`/courses/${course.id}`}
              className="font-mono-tech hidden truncate text-xs font-bold text-[var(--fg2)] hover:text-[var(--ink-900)] sm:inline"
            >
              {course.title}
            </Link>
            <span className="font-mono-tech hidden text-xs text-[var(--fg3)] sm:inline">/</span>
            <span className="font-mono-tech max-w-[200px] truncate text-xs font-bold text-[var(--ink-900)] sm:max-w-[280px]">
              {module.title}
            </span>

            {/* Quick Prev / Next Module arrows right in the ribbon */}
            {(prevModule || nextModule) && (
              <div className="flex items-center gap-1 pl-1">
                {prevModule ? (
                  <Link
                    href={`/courses/${course.id}/${prevModule.moduleId}`}
                    className="btn-secondary cb-icon-btn h-7 w-7"
                    title={`Previous: ${prevModule.title}`}
                    aria-label={`Previous module: ${prevModule.title}`}
                  >
                    <ChevronLeft className="h-3.5 w-3.5" />
                  </Link>
                ) : (
                  <span className="btn-secondary cb-icon-btn h-7 w-7 opacity-35" aria-hidden="true">
                    <ChevronLeft className="h-3.5 w-3.5" />
                  </span>
                )}
                {nextModule ? (
                  <Link
                    href={`/courses/${course.id}/${nextModule.moduleId}`}
                    className="btn-secondary cb-icon-btn h-7 w-7"
                    title={`Next: ${nextModule.title}`}
                    aria-label={`Next module: ${nextModule.title}`}
                  >
                    <ChevronRight className="h-3.5 w-3.5" />
                  </Link>
                ) : (
                  <span className="btn-secondary cb-icon-btn h-7 w-7 opacity-35" aria-hidden="true">
                    <ChevronRight className="h-3.5 w-3.5" />
                  </span>
                )}
              </div>
            )}
          </div>

          <div className="flex flex-wrap items-center gap-1.5">
            {hasTheory && (
              <button
                type="button"
                onClick={() => {
                  setTab("theory");
                  setSandboxReturnTab(null);
                  setRightPaneTab("notation");
                }}
                className={tab === "theory" ? "btn-primary-dark h-8 px-2.5 text-xs" : "btn-secondary h-8 px-2.5 text-xs"}
              >
                <BookOpen className="h-3.5 w-3.5" />
                {module.kind === "game"
                  ? "Annotated Game"
                  : module.kind === "endgames"
                    ? `Studies (${theoryGames.length})`
                    : `Study (${theoryGames.length})`}
              </button>
            )}

            {hasExercises && (
              <button
                type="button"
                onClick={() => {
                  setIsAutoPlaying(false);
                  setTab("exercises");
                  setSandboxReturnTab(null);
                  setRightPaneTab("notation");
                }}
                className={tab === "exercises" ? "btn-primary-dark h-8 px-2.5 text-xs" : "btn-secondary h-8 px-2.5 text-xs"}
              >
                <Swords className="h-3.5 w-3.5" />
                Exercises ({totalSolved}/{exerciseGames.length})
              </button>
            )}

            {hasAnyContent ? (
              <button
                type="button"
                onClick={openSandboxFromCurrent}
                className={tab === "sandbox" ? "btn-primary-dark h-8 px-2.5 text-xs" : "btn-secondary h-8 px-2.5 text-xs"}
                title="Open free analysis board from current position"
              >
                <FlaskConical className="h-3.5 w-3.5" />
                Analyze
              </button>
            ) : (
              <button
                type="button"
                onClick={() => setTab("sandbox")}
                className="btn-primary-dark h-8 px-2.5 text-xs"
              >
                <Layers className="h-3.5 w-3.5" />
                Analysis Board
              </button>
            )}

            {scoring && scoring.maxPoints > 0 && (
              <span className="meta-chip">
                {progress.earnedPoints}/{scoring.maxPoints} pts
              </span>
            )}

            {hasAnyContent && (
              <button
                type="button"
                onClick={toggleModuleCompleted}
                className={progress.completed ? "btn-primary-dark h-8 px-2.5 text-xs" : "btn-secondary h-8 px-2.5 text-xs"}
                style={
                  progress.completed
                    ? { background: "var(--green)", borderColor: "var(--green)" }
                    : undefined
                }
              >
                <CheckCircle2 className="h-3.5 w-3.5" />
                {progress.completed ? "Completed" : "Mark Done"}
              </button>
            )}

            <CommandPaletteButton
              cmdItems={cmdItems}
              cmdPlaceholder="Jump to any track, chapter, or module..."
              label="Jump"
              ariaLabel="Open quick jump palette"
              iconOnly
              className="btn-secondary cb-icon-btn h-8 w-8"
            />
          </div>
        </div>

        {/* 3-Pane ChessBase Docked Layout: Left Pane | Full Board Center | Right Pane */}
        <div className={`cb-grid${sidebarOpenDesktop ? "" : " sidebar-collapsed"}`}>
          {/* Mobile Drawer Backdrop */}
          {mobileDrawerOpen && (
            <div
              className="cb-drawer-backdrop"
              aria-hidden="true"
              onClick={() => setMobileDrawerOpen(false)}
            />
          )}

          {/* LEFT PANE: Persistent Topic, Chapter & Study/Exercise Navigator */}
          <aside
            className={`cb-pane-left${mobileDrawerOpen ? " mobile-open" : ""}`}
            aria-label="Curriculum Navigator"
          >
            {/* Mobile drawer header */}
            <div className="mb-2.5 flex items-center justify-between lg:hidden">
              <span className="font-mono-tech text-xs font-bold uppercase tracking-wider text-[var(--ink-900)]">
                Course Navigator
              </span>
              <button
                type="button"
                onClick={() => setMobileDrawerOpen(false)}
                aria-label="Close navigator"
                className="btn-secondary cb-icon-btn h-7 w-7"
              >
                <X className="h-3.5 w-3.5" />
              </button>
            </div>

            <div className="mb-2.5 grid grid-cols-2 gap-1 rounded-lg border p-1" style={{ borderColor: "var(--border)", backgroundColor: "var(--surface)" }}>
              <button
                type="button"
                onClick={() => setLeftPaneTab("navigator")}
                className={`font-mono-tech flex items-center justify-center gap-1.5 rounded px-2 py-1.5 text-[11px] font-bold transition-colors ${
                  leftPaneTab === "navigator"
                    ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                    : "text-[var(--fg2)] hover:bg-[var(--hover)]"
                }`}
              >
                <Layers className="h-3 w-3" />
                This Topic
              </button>
              <button
                type="button"
                onClick={() => setLeftPaneTab("topics")}
                className={`font-mono-tech flex items-center justify-center gap-1.5 rounded px-2 py-1.5 text-[11px] font-bold transition-colors ${
                  leftPaneTab === "topics"
                    ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                    : "text-[var(--fg2)] hover:bg-[var(--hover)]"
                }`}
              >
                <FolderTree className="h-3 w-3" />
                All Topics
              </button>
            </div>

            {/* Quick Search Filter inside Left Pane */}
            <div className="relative mb-3">
              <Search
                aria-hidden="true"
                className="pointer-events-none absolute left-2.5 top-1/2 h-3.5 w-3.5 -translate-y-1/2 text-[var(--fg3)]"
              />
              <input
                type="search"
                value={navSearch}
                onChange={(e) => setNavSearch(e.target.value)}
                placeholder={
                  leftPaneTab === "topics"
                    ? "Filter topics..."
                    : "Filter studies or chapters..."
                }
                aria-label="Filter navigator items"
                className="search-input h-8 text-xs"
                style={{ paddingLeft: "1.9rem", fontSize: "0.74rem" }}
              />
            </div>

            {leftPaneTab === "navigator" ? (
              <div className="space-y-4">
                {/* Current Chapter Contents — Always clearly separated from Course Chapters */}
                {hasAnyContent && (
                  <div
                    className="space-y-3 rounded-lg border p-2.5"
                    style={{
                      borderColor: "var(--border-strong)",
                      backgroundColor: "rgba(24, 28, 42, 0.55)",
                    }}
                  >
                    <div className="flex items-center justify-between gap-2 px-0.5">
                      <span className="font-mono-tech text-[10px] font-bold uppercase tracking-wider text-[var(--blue)]">
                        In This Chapter
                      </span>
                      <span className="font-mono-tech text-[10px] text-[var(--fg3)]">
                        {[
                          hasTheory
                            ? `${theoryGames.length} ${module.kind === "game" ? "game" : theoryGames.length === 1 ? "study" : "studies"}`
                            : null,
                          hasExercises ? `${exerciseGames.length} ex` : null,
                        ]
                          .filter(Boolean)
                          .join(" · ")}
                      </span>
                    </div>

                    <SidebarModuleCheckpoint
                      courseId={course.id}
                      moduleId={module.moduleId}
                      exerciseCount={exerciseGames.length}
                      maxPoints={scoring?.maxPoints || 0}
                    />

                    {/* Studies / Annotated Games list — Always shown even when there is only 1 */}
                    {hasTheory && (
                      <div className="space-y-1.5">
                        <div className="side-group-title" style={{ marginLeft: 0 }}>
                          {module.kind === "game"
                            ? `ANNOTATED GAME (${theoryGames.length})`
                            : module.kind === "endgames"
                              ? `ENDGAME STUDIES (${filteredTheoryIndices.length})`
                              : `${theoryGames.length === 1 ? "STUDY" : "STUDIES"} (${filteredTheoryIndices.length})`}
                        </div>

                        {module.kind === "endgames" && sections.length > 2 && (
                          <div className="mb-1.5 flex flex-wrap gap-1">
                            {sections.map((sec) => (
                              <button
                                key={sec}
                                type="button"
                                onClick={() => {
                                  setSectionFilter(sec);
                                  const firstMatch = theoryGames.findIndex(
                                    (g) => sec === "All" || g.section === sec
                                  );
                                  if (firstMatch !== -1) setSelectedTheoryIdx(firstMatch);
                                  setTab("theory");
                                  setSandboxReturnTab(null);
                                }}
                                className={`font-mono-tech rounded border px-2 py-0.5 text-[10px] font-bold ${
                                  sectionFilter === sec
                                    ? "border-[var(--ink-900)] bg-[var(--ink-900)] text-[var(--fg-inv)]"
                                    : "border-[var(--border)] bg-[var(--surface)] text-[var(--fg2)] hover:bg-[var(--hover)]"
                                }`}
                              >
                                {sec}
                              </button>
                            ))}
                          </div>
                        )}

                        <div className="max-h-56 space-y-0.5 overflow-y-auto pr-0.5">
                          {filteredTheoryIndices.length === 0 ? (
                            <div className="px-2 py-2 font-mono-tech text-[11px] text-[var(--fg3)]">
                              No matching studies.
                            </div>
                          ) : (
                            filteredTheoryIndices.map(({ g, idx }) => {
                              const isActiveStudy =
                                tab === "theory" && idx === selectedTheoryIdx;
                              const label =
                                module.kind === "endgames"
                                  ? `#${g.round || idx + 1} ${g.topic || g.event}`
                                  : module.kind === "game" &&
                                      (g.white !== "White" || g.black !== "Black")
                                    ? `${g.white} vs. ${g.black}`
                                    : `${idx + 1}. ${g.event.replace(/^[^-]+-\s*/, "")}`;
                              return (
                                <button
                                  key={g.id}
                                  type="button"
                                  onClick={() => {
                                    setSelectedTheoryIdx(idx);
                                    setTab("theory");
                                    setSandboxReturnTab(null);
                                    setRightPaneTab("notation");
                                    setMobileDrawerOpen(false);
                                  }}
                                  className={`cb-list-item${isActiveStudy ? " active" : ""}`}
                                >
                                  <span className="truncate">{label}</span>
                                  <span
                                    className="shrink-0 text-[10px]"
                                    style={{
                                      color: isActiveStudy
                                        ? "var(--blue)"
                                        : "var(--fg3)",
                                    }}
                                  >
                                    {isActiveStudy ? "OPEN" : "VIEW"}
                                  </span>
                                </button>
                              );
                            })
                          )}
                        </div>
                      </div>
                    )}

                    {/* Exercises section — Grid when active, clear 1-click launcher otherwise */}
                    {hasExercises && (
                      <div className="space-y-1.5">
                        <div className="side-group-title" style={{ marginLeft: 0 }}>
                          EXERCISES ({totalSolved}/{exerciseGames.length} SOLVED)
                        </div>

                        {tab === "exercises" ? (
                          <div className="grid grid-cols-5 gap-1">
                            {exerciseGames.map((ex, idx) => {
                              const isSolved = Boolean(progress.solvedExercises[ex.id]);
                              const isCurr = idx === selectedExIdx;
                              return (
                                <button
                                  key={ex.id}
                                  type="button"
                                  onClick={() => {
                                    setSelectedExIdx(idx);
                                    setMobileDrawerOpen(false);
                                  }}
                                  className={`font-mono-tech flex h-8 items-center justify-center rounded border text-xs font-bold transition-colors ${
                                    isCurr
                                      ? "border-[var(--ink-900)] bg-[var(--ink-900)] text-[var(--fg-inv)]"
                                      : isSolved
                                        ? "border-[var(--green)] bg-[var(--green-soft)] text-[var(--green)]"
                                        : "border-[var(--border)] bg-[var(--surface)] text-[var(--fg1)] hover:bg-[var(--hover)]"
                                  }`}
                                >
                                  {idx + 1}
                                </button>
                              );
                            })}
                          </div>
                        ) : (
                          <button
                            type="button"
                            onClick={() => {
                              setIsAutoPlaying(false);
                              setTab("exercises");
                              setSandboxReturnTab(null);
                              setRightPaneTab("notation");
                              setMobileDrawerOpen(false);
                            }}
                            className="cb-list-item"
                            style={{
                              borderColor: "var(--border)",
                              backgroundColor: "var(--surface)",
                            }}
                          >
                            <span className="flex min-w-0 items-center gap-1.5">
                              <Swords className="h-3 w-3 shrink-0 text-[var(--blue)]" />
                              <span className="truncate">
                                Solve {exerciseGames.length} Exercises
                              </span>
                            </span>
                            <span className="shrink-0 text-[10px] text-[var(--blue)]">
                              {totalSolved}/{exerciseGames.length} -&gt;
                            </span>
                          </button>
                        )}
                      </div>
                    )}
                  </div>
                )}

                {/* Chapters / Sections within current Topic */}
                <div className="space-y-1.5">
                  <div className="side-group-title" style={{ marginLeft: 0 }}>
                    COURSE CHAPTERS ({readyCourseModules.length}/{course.modules.length || 0})
                  </div>

                  {course.modules.length === 0 ? (
                    <div
                      className="rounded-lg border p-3 text-xs text-[var(--fg2)]"
                      style={{ borderColor: "var(--border)", backgroundColor: "var(--surface)" }}
                    >
                      <div className="font-mono-tech font-bold text-[var(--ink-900)]">
                        Empty Category
                      </div>
                      <p className="mt-1 leading-relaxed">
                        {course.description}
                      </p>
                    </div>
                  ) : (
                    <div className="space-y-0.5">
                      {filteredCourseModules.length === 0 ? (
                        <div className="px-2 py-2 font-mono-tech text-[11px] text-[var(--fg3)]">
                          No matching chapters.
                        </div>
                      ) : (
                        filteredCourseModules.map((item) => {
                          const isCurr = item.moduleId === module.moduleId;
                          const isDone = Boolean(
                            allCompletedMap[moduleStorageKey(course.id, item.moduleId)]
                          );
                          if (!item.isReady) {
                            return (
                              <div key={item.moduleId} className="cb-list-item queued">
                                <span className="truncate">
                                  {String(item.order + 1).padStart(2, "0")} ·{" "}
                                  {item.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                </span>
                                <span className="shrink-0 text-[10px] text-[var(--fg3)]">
                                  QUEUED
                                </span>
                              </div>
                            );
                          }
                          return (
                            <Link
                              key={item.moduleId}
                              href={`/courses/${course.id}/${item.moduleId}`}
                              onClick={() => setMobileDrawerOpen(false)}
                              className={`cb-list-item${isCurr ? " active" : ""}`}
                            >
                              <span className="flex min-w-0 items-center gap-1.5">
                                {isDone && (
                                  <CheckCircle2
                                    aria-label="Completed"
                                    className="h-3 w-3 shrink-0 text-[var(--green)]"
                                  />
                                )}
                                <span className="truncate">
                                  {String(item.order + 1).padStart(2, "0")} ·{" "}
                                  {item.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                                </span>
                              </span>
                              <span
                                className="shrink-0 text-[10px]"
                                style={{
                                  color: isDone
                                    ? "var(--green)"
                                    : isCurr
                                      ? "var(--blue)"
                                      : "var(--fg3)",
                                }}
                              >
                                {isCurr ? "OPEN" : isDone ? "DONE" : "GO"}
                              </span>
                            </Link>
                          );
                        })
                      )}
                    </div>
                  )}
                </div>
              </div>
            ) : (
              /* Cross-level Topic Switcher */
              <div className="space-y-4">
                {LEVEL_GROUPS.map((grp) => {
                  const grpCourses = allCourses.filter((c) => {
                    if (c.level !== grp.id) return false;
                    if (!navQ) return true;
                    return `${c.title} ${c.levelLabel} ${c.description}`
                      .toLowerCase()
                      .includes(navQ);
                  });
                  if (grpCourses.length === 0) return null;
                  return (
                    <div key={grp.id} className="space-y-1">
                      <div className="side-group-title" style={{ marginLeft: 0 }}>
                        {grp.label}
                      </div>
                      {grpCourses.map((c) => {
                        const readyCount = c.modules.filter((m) => m.isReady).length;
                        return (
                          <Link
                            key={c.id}
                            href={`/courses/${c.id}`}
                            onClick={() => setMobileDrawerOpen(false)}
                            className={`cb-list-item${c.id === course.id ? " active" : ""}`}
                          >
                            <span className="truncate">{c.title}</span>
                            <span className="shrink-0 text-[10px] text-[var(--fg3)]">
                              {c.isPlaceholder
                                ? "EMPTY"
                                : `${readyCount}/${c.totalChapters}`}
                            </span>
                          </Link>
                        );
                      })}
                    </div>
                  );
                })}
              </div>
            )}
          </aside>

          {/* CENTER PANE: Full-Viewport Wooden Chessboard + Transport Bar */}
          <section className="cb-pane-center" aria-label="Full Chessboard View">
            <div className="cb-board-stage">
              {/* Fixed-Height Board Header Bar (Static Across All Modes) */}
              <div
                className="glass-panel flex h-[52px] flex-nowrap items-center justify-between gap-2 rounded-lg border px-3"
                style={{
                  borderColor: "var(--border)",
                }}
              >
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
                  {tab === "theory" && theoryGames.length > 1 && (
                    <div className="flex items-center gap-1">
                      <button
                        type="button"
                        disabled={selectedTheoryIdx === 0}
                        onClick={() => setSelectedTheoryIdx((i) => Math.max(0, i - 1))}
                        className="fanout-btn-secondary cb-icon-btn h-7 w-7 disabled:opacity-35"
                        aria-label="Previous study"
                        title="Previous study"
                      >
                        <ChevronLeft className="h-3.5 w-3.5" />
                      </button>
                      <span className="font-mono-tech min-w-[38px] text-center text-[10.5px] font-bold text-[var(--fg2)]">
                        {selectedTheoryIdx + 1}/{theoryGames.length}
                      </span>
                      <button
                        type="button"
                        disabled={selectedTheoryIdx >= theoryGames.length - 1}
                        onClick={() =>
                          setSelectedTheoryIdx((i) =>
                            Math.min(theoryGames.length - 1, i + 1)
                          )
                        }
                        className="fanout-btn-secondary cb-icon-btn h-7 w-7 disabled:opacity-35"
                        aria-label="Next study"
                        title="Next study"
                      >
                        <ChevronRight className="h-3.5 w-3.5" />
                      </button>
                    </div>
                  )}

                  {tab === "exercises" && exerciseGames.length > 1 && (
                    <div className="flex items-center gap-1">
                      <button
                        type="button"
                        disabled={selectedExIdx === 0}
                        onClick={() => setSelectedExIdx((i) => Math.max(0, i - 1))}
                        className="fanout-btn-secondary cb-icon-btn h-7 w-7 disabled:opacity-35"
                        aria-label="Previous exercise"
                        title="Previous exercise"
                      >
                        <ChevronLeft className="h-3.5 w-3.5" />
                      </button>
                      <span className="font-mono-tech min-w-[38px] text-center text-[10.5px] font-bold text-[var(--fg2)]">
                        {selectedExIdx + 1}/{exerciseGames.length}
                      </span>
                      <button
                        type="button"
                        disabled={selectedExIdx >= exerciseGames.length - 1}
                        onClick={() =>
                          setSelectedExIdx((i) =>
                            Math.min(exerciseGames.length - 1, i + 1)
                          )
                        }
                        className="fanout-btn-secondary cb-icon-btn h-7 w-7 disabled:opacity-35"
                        aria-label="Next exercise"
                        title="Next exercise"
                      >
                        <ChevronRight className="h-3.5 w-3.5" />
                      </button>
                    </div>
                  )}

                  <span className="meta-chip blue shrink-0">{sideToMoveLabel}</span>
                </div>
              </div>

              {/* Full Chessboard using Repo Wood & Piece Sprites (Static Slot) */}
              {tab === "theory" && activeStudyGame && (
                <ChessBoard
                  fen={studyFen}
                  orientation={studyOrientation}
                  interactive={true}
                  onMove={handleStudyBoardMove}
                  lastMove={studyLastMove}
                  csl={studyCsl}
                  cal={studyCal}
                  maxSizePx={680}
                />
              )}

              {tab === "exercises" && activeExGame && (
                <ChessBoard
                  fen={puzzleFen}
                  orientation={puzzleOrientation}
                  interactive={puzzleFeedback !== "correct"}
                  onMove={handlePuzzleMove}
                  lastMove={puzzleLastMove}
                  csl={[
                    ...hintHighlights,
                    ...(puzzlePlayedSans.length === 0 ? activeExGame.initialCsl : []),
                  ]}
                  cal={
                    puzzlePlayedSans.length === 0 && solutionRevealed
                      ? activeExGame.initialCal
                      : []
                  }
                  feedbackState={puzzleFeedback}
                  wrongMoveCount={wrongMoveCount}
                  maxSizePx={680}
                />
              )}

              {tab === "sandbox" && (
                <ChessBoard
                  fen={sandboxEntry.fen}
                  orientation={sandboxOrientation}
                  interactive={true}
                  onMove={handleSandboxMove}
                  lastMove={
                    sandboxEntry.from
                      ? { from: sandboxEntry.from, to: sandboxEntry.to }
                      : null
                  }
                  maxSizePx={680}
                />
              )}

              {/* Fixed-Height Unified Status / Feedback Strip (Static Across All Modes) */}
              <div
                className="flex h-[36px] flex-nowrap items-center justify-between gap-2 rounded-lg border px-3 font-mono-tech text-[11.5px]"
                style={{
                  borderColor:
                    tab === "exercises" && puzzleFeedback === "correct"
                      ? "var(--green)"
                      : tab === "exercises" && puzzleFeedback === "wrong"
                        ? "var(--red)"
                        : "var(--divider)",
                  backgroundColor:
                    tab === "exercises" && puzzleFeedback === "correct"
                      ? "var(--green-soft)"
                      : tab === "exercises" && puzzleFeedback === "wrong"
                        ? "var(--red-soft)"
                        : "var(--elevated)",
                  color:
                    tab === "exercises" && puzzleFeedback === "correct"
                      ? "var(--green)"
                      : tab === "exercises" && puzzleFeedback === "wrong"
                        ? "var(--red)"
                        : "var(--fg2)",
                }}
              >
                <span className="min-w-0 flex-1 truncate font-bold">
                  {tab === "exercises" && activeExGame
                    ? puzzleMessage ||
                      activeExGame.initialComment ||
                      `Find the strongest move for ${activeExGame.sideToMove === "w" ? "White" : "Black"}.`
                    : tab === "theory" && activeStudyGame
                      ? activeNode
                        ? activeNode.comment?.split("\n")[0] ||
                          `Played ${activeNode.moveNumber}${activeNode.turn === "b" ? "..." : "."} ${activeNode.san} · Use ← / → or Space`
                        : activeStudyGame.initialComment?.split("\n")[0] ||
                          "Press Next, Space to auto-play, or ← / → to step moves."
                      : "Click a piece and target square to explore side variations."}
                </span>

                {tab === "exercises" &&
                  puzzleFeedback === "correct" &&
                  selectedExIdx < exerciseGames.length - 1 && (
                    <button
                      type="button"
                      onClick={() => setSelectedExIdx((i) => i + 1)}
                      className="btn-primary-dark h-6 shrink-0 px-2.5 text-[10.5px]"
                      style={{
                        background: "var(--green)",
                        borderColor: "var(--green)",
                      }}
                    >
                      Next Ex -&gt;
                    </button>
                  )}

                {tab === "sandbox" && sandboxReturnTab && (
                  <button
                    type="button"
                    onClick={() => {
                      setTab(sandboxReturnTab);
                      setSandboxReturnTab(null);
                    }}
                    className="btn-secondary h-6 shrink-0 px-2 text-[10.5px]"
                  >
                    <ArrowLeft className="h-3 w-3" />
                    Back to {sandboxReturnTab === "theory" ? "Study" : "Exercise"}
                  </button>
                )}
              </div>

              {/* ChessBase Transport Controls Bar */}
              <div
                className="cb-transport glass-panel flex min-h-[46px] flex-wrap items-center justify-between gap-2 rounded-lg border px-3 py-1.5"
                style={{
                  borderColor: "var(--border)",
                }}
              >
                {tab === "theory" && activeStudyGame && (
                  <>
                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        onClick={() => {
                          setIsAutoPlaying(false);
                          goStart();
                        }}
                        aria-label="Start position"
                        className="fanout-btn-secondary cb-icon-btn h-8 w-8"
                      >
                        <ChevronFirst className="h-4 w-4" />
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          setIsAutoPlaying(false);
                          stepPrev();
                        }}
                        aria-label="Previous move"
                        className="fanout-btn-secondary cb-icon-btn h-8 w-8"
                      >
                        <ChevronLeft className="h-4 w-4" />
                      </button>
                      <button
                        type="button"
                        disabled={mainline.length === 0}
                        onClick={() => {
                          if (!isAutoPlaying && activeNode?.id === mainline[mainline.length - 1]?.id) {
                            setActiveNode(null);
                          }
                          setIsAutoPlaying((p) => !p);
                        }}
                        aria-label={isAutoPlaying ? "Pause auto-play" : "Play moves automatically"}
                        title={isAutoPlaying ? "Pause (Space)" : "Auto-play (Space)"}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-40"
                      >
                        {isAutoPlaying ? (
                          <Pause className="h-3.5 w-3.5" />
                        ) : (
                          <Play className="h-3.5 w-3.5" />
                        )}
                        <span className="hidden sm:inline">
                          {isAutoPlaying ? "Pause" : "Play"}
                        </span>
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          setIsAutoPlaying(false);
                          stepNext();
                        }}
                        aria-label="Next move"
                        className="fanout-btn-primary h-8 px-3 text-xs"
                      >
                        Next
                        <ChevronRight className="h-4 w-4" />
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          setIsAutoPlaying(false);
                          goEnd();
                        }}
                        aria-label="Final position"
                        className="fanout-btn-secondary cb-icon-btn h-8 w-8"
                      >
                        <ChevronLast className="h-4 w-4" />
                      </button>
                    </div>

                    <div className="flex items-center gap-1.5">
                      <span className="font-mono-tech hidden text-[10.5px] text-[var(--fg3)] sm:inline" title="Right-click square to highlight, right-drag for arrow (Shift=Red, Alt=Blue, Ctrl=Yellow)">
                        ←/→ · Space · F
                      </span>
                      <button
                        type="button"
                        onClick={() =>
                          setStudyOrientation((o) => (o === "w" ? "b" : "w"))
                        }
                        className="fanout-btn-secondary h-8 px-2.5 text-xs"
                        title="Flip board (F)"
                      >
                        <RefreshCw className="h-3.5 w-3.5" />
                        Flip
                      </button>
                    </div>
                  </>
                )}

                {tab === "exercises" && activeExGame && (
                  <>
                    <div className="flex flex-wrap items-center gap-1.5">
                      <button
                        type="button"
                        onClick={() => setHintActive(true)}
                        disabled={puzzleFeedback === "correct"}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-45"
                      >
                        <Lightbulb className="h-3.5 w-3.5" />
                        Hint
                      </button>
                      <button
                        type="button"
                        onClick={() => setSolutionRevealed((v) => !v)}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs"
                      >
                        <Eye className="h-3.5 w-3.5" />
                        {solutionRevealed ? "Hide" : "Solution"}
                      </button>
                      <button
                        type="button"
                        onClick={resetCurrentExercise}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs"
                      >
                        <RotateCcw className="h-3.5 w-3.5" />
                        Retry
                      </button>
                    </div>

                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        disabled={selectedExIdx === 0}
                        onClick={() => setSelectedExIdx((i) => Math.max(0, i - 1))}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs whitespace-nowrap disabled:opacity-40"
                        aria-label="Previous exercise"
                      >
                        <ArrowLeft className="h-3.5 w-3.5" />
                        <span className="hidden sm:inline">Prev</span>
                      </button>
                      <button
                        type="button"
                        disabled={selectedExIdx >= exerciseGames.length - 1}
                        onClick={() =>
                          setSelectedExIdx((i) =>
                            Math.min(exerciseGames.length - 1, i + 1)
                          )
                        }
                        className="fanout-btn-primary h-8 px-2.5 text-xs whitespace-nowrap disabled:opacity-40"
                        aria-label="Next exercise"
                      >
                        <span>Next Ex</span>
                        <ArrowRight className="h-3.5 w-3.5" />
                      </button>
                      <button
                        type="button"
                        onClick={() =>
                          setPuzzleOrientation((o) => (o === "w" ? "b" : "w"))
                        }
                        className="fanout-btn-secondary h-8 px-2.5 text-xs whitespace-nowrap"
                        aria-label="Flip board"
                        title="Flip board (F)"
                      >
                        <RefreshCw className="h-3.5 w-3.5" />
                        <span className="hidden sm:inline">Flip</span>
                      </button>
                    </div>
                  </>
                )}

                {tab === "sandbox" && (
                  <>
                    <div className="flex items-center gap-1.5">
                      <button
                        type="button"
                        disabled={sandboxStep === 0}
                        onClick={() => setSandboxStep((s) => Math.max(0, s - 1))}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-40"
                      >
                        <ChevronLeft className="h-4 w-4" />
                        Back
                      </button>
                      <button
                        type="button"
                        disabled={sandboxStep >= sandboxHistory.length - 1}
                        onClick={() =>
                          setSandboxStep((s) =>
                            Math.min(sandboxHistory.length - 1, s + 1)
                          )
                        }
                        className="fanout-btn-secondary h-8 px-2.5 text-xs disabled:opacity-40"
                      >
                        Forward
                        <ChevronRight className="h-4 w-4" />
                      </button>
                      <button
                        type="button"
                        onClick={() => {
                          setSandboxHistory([
                            { fen: STANDARD_FEN, san: "", from: "", to: "" },
                          ]);
                          setSandboxStep(0);
                        }}
                        className="fanout-btn-secondary h-8 px-2.5 text-xs"
                      >
                        <RotateCcw className="h-3.5 w-3.5" />
                        Reset
                      </button>
                    </div>
                    <button
                      type="button"
                      onClick={() =>
                        setSandboxOrientation((o) => (o === "w" ? "b" : "w"))
                      }
                      className="fanout-btn-secondary h-8 px-2.5 text-xs"
                    >
                      <RefreshCw className="h-3.5 w-3.5" />
                      Flip
                    </button>
                  </>
                )}
              </div>

              {/* Slim Progress Rail (Always Rendered to Prevent Vertical Shift) */}
              <div className="cb-progress-rail" aria-hidden="true">
                <div
                  className={`cb-progress-fill${
                    tab === "exercises" && exProgressPct === 100 ? " solved" : ""
                  }`}
                  style={{
                    width: `${
                      tab === "theory"
                        ? studyProgressPct
                        : tab === "exercises"
                          ? exProgressPct
                          : sandboxHistory.length > 1
                            ? Math.round(
                                (sandboxStep / (sandboxHistory.length - 1)) * 100
                              )
                            : 0
                    }%`,
                  }}
                />
              </div>
            </div>
          </section>

          {/* RIGHT PANE: Notation Sheet, Commentary, Themes & Scoring Rubric */}
          <aside className="cb-pane-right" aria-label="Notation and Study Commentary">
            {/* Right-Pane Inspector Tabs */}
            <div
              className="mb-3 grid shrink-0 grid-cols-3 gap-1 rounded-lg border p-1"
              style={{ borderColor: "var(--border)", backgroundColor: "var(--elevated)" }}
            >
              <button
                type="button"
                onClick={() => setRightPaneTab("notation")}
                className={`font-mono-tech rounded px-2 py-1.5 text-[11px] font-bold transition-colors ${
                  rightPaneTab === "notation"
                    ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                    : "text-[var(--fg2)] hover:bg-[var(--hover)]"
                }`}
              >
                Notation
              </button>
              <button
                type="button"
                onClick={() => setRightPaneTab("themes")}
                className={`font-mono-tech rounded px-2 py-1.5 text-[11px] font-bold transition-colors ${
                  rightPaneTab === "themes"
                    ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                    : "text-[var(--fg2)] hover:bg-[var(--hover)]"
                }`}
              >
                Themes
              </button>
              <button
                type="button"
                onClick={() => setRightPaneTab("rubric")}
                className={`font-mono-tech rounded px-2 py-1.5 text-[11px] font-bold transition-colors ${
                  rightPaneTab === "rubric"
                    ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                    : "text-[var(--fg2)] hover:bg-[var(--hover)]"
                }`}
              >
                Rubric
              </button>
            </div>

            {rightPaneTab === "notation" && (
              <div className="flex min-h-0 flex-1 flex-col gap-3.5">
                {tab === "theory" && activeStudyGame && (
                  <>
                    {/* Metadata strip */}
                    <div
                      className="shrink-0 border-b pb-2.5"
                      style={{ borderColor: "var(--divider)" }}
                    >
                      <div className="flex items-start justify-between gap-2">
                        <h2 className="font-mono-tech text-sm font-bold text-[var(--ink-900)]">
                          {activeBoardTitle}
                        </h2>
                        {activeStudyGame.result && activeStudyGame.result !== "*" && (
                          <span className="meta-chip shrink-0">{activeStudyGame.result}</span>
                        )}
                      </div>
                      <div className="font-mono-tech mt-1 text-[11px] text-[var(--fg2)]">
                        {[
                          activeStudyGame.topic,
                          activeStudyGame.opening,
                          activeStudyGame.eco,
                          activeStudyGame.site,
                          activeStudyGame.date?.replace(".??.??", ""),
                        ]
                          .filter(Boolean)
                          .join(" · ")}
                      </div>
                    </div>

                    {/* Commentary Callout (Full text, no inner scrollbar) */}
                    <div className="callout-box blue flex shrink-0 flex-col gap-2">
                      <div className="callout-head" style={{ marginBottom: 0 }}>
                        {activeNode ? `Move ${activeNode.san} Commentary` : "Position Notes"}
                      </div>
                      <div className="flex flex-col gap-2 text-[12.5px] leading-[1.6] text-[var(--fg-body)]">
                        {(studyComment || "Step through moves below, click any move in the notation sheet, or drag a piece on the board.")
                          .split(/\n+/)
                          .map((p) => p.trim())
                          .filter(Boolean)
                          .map((p, idx) => (
                            <p key={idx} className="m-0">
                              {p}
                            </p>
                          ))}
                      </div>
                    </div>

                    {/* Key Diagrams jump chips */}
                    {module.kind === "game" && diagrams.length > 0 && (
                      <div className="flex shrink-0 flex-col gap-1.5">
                        <div className="mini-label">KEY DIAGRAMS ({diagrams.length})</div>
                        <div className="flex flex-wrap gap-1.5">
                          {diagrams.map((d, idx) => (
                            <button
                              key={d.key}
                              type="button"
                              onClick={() => jumpToFen(d.fen)}
                              className="fanout-btn-secondary px-2 py-1 text-[10px]"
                              title={d.source}
                            >
                              D{idx + 1}: {d.source.replace(/^Position after\s+/i, "")}
                            </button>
                          ))}
                        </div>
                      </div>
                    )}

                    {/* Scrollable Game Notation & Variations (ONLY scrollable section in right pane) */}
                    {activeStudyGame.moves.length > 0 && (
                      <div
                        className="flex min-h-0 flex-1 flex-col gap-2.5 rounded-lg border p-3.5"
                        style={{
                          borderColor: "var(--divider)",
                          backgroundColor: "var(--surface)",
                        }}
                      >
                        <div className="mini-label shrink-0 border-b pb-2" style={{ borderColor: "rgba(255, 255, 255, 0.08)" }}>
                          GAME NOTATION &amp; VARIATIONS
                        </div>
                        <div className="cb-explain-scroll max-h-[340px] min-h-0 flex-1 overflow-y-auto pr-1.5 lg:max-h-none">
                          <MoveTree
                            moves={activeStudyGame.moves}
                            activeNodeId={activeNode?.id || null}
                            onSelectNode={(n) => setActiveNode(n)}
                          />
                        </div>
                      </div>
                    )}
                  </>
                )}

                {tab === "exercises" && activeExGame && (
                  <>
                    <div
                      className="flex shrink-0 items-start justify-between gap-2 border-b pb-2.5"
                      style={{ borderColor: "var(--divider)" }}
                    >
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
                      {progress.solvedExercises[activeExGame.id] && (
                        <span className="tag live">SOLVED</span>
                      )}
                    </div>

                    <div className="callout-box flex shrink-0 flex-col gap-2">
                      <div className="callout-head" style={{ marginBottom: 0 }}>Task Prompt</div>
                      <div className="flex flex-col gap-2 text-[12.5px] leading-[1.6] text-[var(--fg-body)]">
                        <p className="m-0">
                          {activeExGame.initialComment ||
                            `Find the strongest continuation for ${
                              activeExGame.sideToMove === "w" ? "White" : "Black"
                            }.`}
                        </p>
                      </div>
                    </div>

                    {puzzleMessage && (
                      <div
                        className="font-mono-tech shrink-0 rounded-lg border px-3 py-2.5 text-xs font-bold leading-relaxed"
                        style={{
                          borderColor:
                            puzzleFeedback === "correct"
                              ? "var(--green)"
                              : puzzleFeedback === "wrong"
                                ? "var(--red)"
                                : "var(--border-strong)",
                          backgroundColor:
                            puzzleFeedback === "correct"
                              ? "var(--green-soft)"
                              : puzzleFeedback === "wrong"
                                ? "var(--red-soft)"
                                : "var(--chip)",
                          color:
                            puzzleFeedback === "correct"
                              ? "var(--green)"
                              : puzzleFeedback === "wrong"
                                ? "var(--red)"
                                : "var(--fg1)",
                        }}
                      >
                        {puzzleMessage}
                      </div>
                    )}

                    {puzzlePlayedSans.length > 0 && (
                      <div className="font-mono-tech shrink-0 rounded-md border px-3 py-2 text-xs text-[var(--fg2)]" style={{ borderColor: "var(--divider)", backgroundColor: "rgba(255,255,255,0.03)" }}>
                        Played:{" "}
                        <strong className="text-[var(--fg1)]">
                          {puzzlePlayedSans.join(" ")}
                        </strong>
                      </div>
                    )}

                    {(solutionRevealed || puzzleFeedback === "correct") && (
                      <div
                        className="flex min-h-0 flex-1 flex-col gap-2.5 rounded-lg border p-3.5"
                        style={{
                          borderColor: "var(--divider)",
                          backgroundColor: "var(--elevated)",
                        }}
                      >
                        <div className="mini-label shrink-0 border-b pb-2" style={{ borderColor: "rgba(255, 255, 255, 0.08)" }}>
                          SOLUTION &amp; VARIATIONS
                        </div>
                        <div className="cb-explain-scroll max-h-[300px] min-h-0 flex-1 overflow-y-auto pr-1.5 lg:max-h-none">
                          <MoveTree
                            moves={activeExGame.moves}
                            activeNodeId={null}
                            onSelectNode={(n) => {
                              setPuzzleFen(n.fenAfter);
                              setPuzzleLastMove({ from: n.from, to: n.to });
                            }}
                          />
                        </div>
                      </div>
                    )}
                  </>
                )}

                {tab === "sandbox" && (
                  <>
                    <div className="callout-box blue flex shrink-0 flex-col gap-2">
                      <div className="callout-head" style={{ marginBottom: 0 }}>
                        {course.levelLabel} · {course.title}
                      </div>
                      <p className="m-0 text-[12.5px] leading-[1.6] text-[var(--fg-body)]">
                        {course.description}
                      </p>
                    </div>

                    <div
                      className="flex min-h-0 flex-1 flex-col gap-2.5 rounded-lg border p-3.5"
                      style={{
                        borderColor: "var(--divider)",
                        backgroundColor: "var(--surface)",
                      }}
                    >
                      <div className="mini-label shrink-0 border-b pb-2" style={{ borderColor: "rgba(255, 255, 255, 0.08)" }}>
                        ANALYSIS MOVES
                      </div>
                      {sandboxHistory.length <= 1 ? (
                        <p className="m-0 font-mono-tech text-xs text-[var(--fg3)]">
                          Click or drag pieces directly on the center board to inspect variations.
                        </p>
                      ) : (
                        <div className="cb-explain-scroll flex max-h-[260px] min-h-0 flex-1 flex-wrap content-start gap-1.5 overflow-y-auto pr-1.5 lg:max-h-none">
                          {sandboxHistory.slice(1).map((item, i) => {
                            const ply = i + 1;
                            const moveNum = Math.ceil(ply / 2);
                            const isWhite = ply % 2 === 1;
                            return (
                              <button
                                key={ply}
                                type="button"
                                onClick={() => setSandboxStep(ply)}
                                className={`font-mono-tech rounded px-2 py-0.5 text-xs font-bold ${
                                  sandboxStep === ply
                                    ? "bg-[var(--ink-900)] text-[var(--fg-inv)]"
                                    : "bg-white/[0.04] text-[var(--fg1)] hover:bg-[var(--hover)]"
                                }`}
                              >
                                {isWhite ? `${moveNum}. ` : ""}
                                {item.san}
                              </button>
                            );
                          })}
                        </div>
                      )}
                    </div>
                  </>
                )}
              </div>
            )}

            {rightPaneTab === "themes" && (
              <div className="cb-explain-scroll flex min-h-0 flex-1 flex-col gap-4 overflow-y-auto pr-1">
                <div
                  className="shrink-0 rounded-lg border p-3.5"
                  style={{ borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }}
                >
                  <div className="mini-label">TOPIC OVERVIEW</div>
                  <p className="mt-1.5 text-[12.5px] leading-[1.6] text-[var(--fg-body)]">
                    {course.description}
                  </p>
                </div>

                {overview.length > 0 && (
                  <div className="flex shrink-0 flex-col gap-2">
                    <div className="mini-label">STUDY BRIEF</div>
                    <div className="flex flex-col gap-2">
                      {overview.map((p, idx) => (
                        <p key={idx} className="m-0 text-[12.5px] leading-[1.6] text-[var(--fg-body)]">
                          {p}
                        </p>
                      ))}
                    </div>
                  </div>
                )}

                {themes.length > 0 && (
                  <div className="flex shrink-0 flex-col gap-2.5">
                    <div className="mini-label">KEY PATTERNS &amp; IDEAS</div>
                    <div className="flex flex-col gap-2.5">
                      {themes.map((t, idx) => (
                        <div key={idx} className="compare-card">
                          <h3 className="font-mono-tech text-xs font-bold text-[var(--ink-900)]">
                            {t.title}
                          </h3>
                          <p className="mt-1.5 text-[12.5px] leading-[1.6] text-[var(--fg2)]">
                            {t.body}
                          </p>
                        </div>
                      ))}
                    </div>
                  </div>
                )}

                {overview.length === 0 && themes.length === 0 && (
                  <div className="font-mono-tech text-xs text-[var(--fg3)]">
                    {course.isPlaceholder
                      ? "Beginner modules will appear here as lessons are uploaded."
                      : "Browse chapters in the left navigator pane to step through each position."}
                  </div>
                )}
              </div>
            )}

            {rightPaneTab === "rubric" && (
              <div className="cb-explain-scroll flex min-h-0 flex-1 flex-col gap-3 overflow-y-auto pr-1">
                {scoring && scoring.tiers.length > 0 ? (
                  <>
                    <div className="mini-label">
                      MASTERY RUBRIC (MAX {scoring.maxPoints} PTS)
                    </div>
                    <div className="space-y-1.5">
                      {scoring.tiers.map((tier, idx) => {
                        const achieved =
                          tier.minPoints !== null && progress.earnedPoints >= tier.minPoints;
                        return (
                          <div
                            key={idx}
                            className="rounded-lg border px-3 py-2 text-xs"
                            style={{
                              borderColor: achieved ? "var(--green)" : "var(--divider)",
                              backgroundColor: achieved ? "var(--green-soft)" : "var(--elevated)",
                            }}
                          >
                            <div className="flex items-center justify-between gap-2">
                              <span className="font-mono-tech font-bold text-[var(--ink-900)]">
                                {tier.classification}
                              </span>
                              <span className="font-mono-tech font-bold text-[var(--fg1)]">
                                {tier.scoreText}
                              </span>
                            </div>
                            {tier.guidance && (
                              <p className="mt-0.5 text-[11px] text-[var(--fg2)]">
                                {tier.guidance}
                              </p>
                            )}
                          </div>
                        );
                      })}
                    </div>
                  </>
                ) : (
                  <div className="rounded-lg border p-3 text-xs text-[var(--fg2)]" style={{ borderColor: "var(--divider)", backgroundColor: "var(--elevated)" }}>
                    <div className="flex items-center gap-1.5 font-mono-tech font-bold text-[var(--ink-900)]">
                      <Award className="h-3.5 w-3.5 text-[var(--blue)]" />
                      Study Module Status
                    </div>
                    <p className="mt-1">
                      Complete the interactive moves and tactical ideas across the module, then mark it done in the top toolbar.
                    </p>
                  </div>
                )}
              </div>
            )}

            {/* Always-Visible Docked Footer Buttons (Never Pushed Below the Fold) */}
            {moduleNavFooter}
          </aside>
        </div>
      </div>
    </>
  );
}
