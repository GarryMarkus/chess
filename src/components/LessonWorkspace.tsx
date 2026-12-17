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
  Lightbulb,
  RefreshCw,
  RotateCcw,
  Swords,
} from "lucide-react";
import { assetUrl } from "@/lib/assets";
import type {
  ChessMoveNode,
  ModuleDetail,
  ParsedGame,
  SquareHighlight,
} from "@/lib/types";
import {
  loadModuleProgress,
  saveModuleProgress,
  type ModuleProgress,
} from "@/lib/progress";
import { Topbar } from "./Topbar";
import { SidebarModuleCheckpoint } from "./CheckpointMeter";
import { ChessBoard } from "./ChessBoard";
import { MoveTree } from "./MoveTree";

interface LessonWorkspaceProps {
  detail: ModuleDetail;
  prevModule: { moduleId: string; title: string } | null;
  nextModule: { moduleId: string; title: string } | null;
}

function flattenMainline(moves: ChessMoveNode[]): ChessMoveNode[] {
  return moves;
}

function normalizeSanCompare(san: string): string {
  return san.replace(/[+#!?]+$/g, "");
}

export function LessonWorkspace({
  detail,
  prevModule,
  nextModule,
}: LessonWorkspaceProps) {
  const { course, module, overview, themes, theoryGames, exerciseGames, diagrams, scoring } =
    detail;

  const hasTheory = theoryGames.length > 0;
  const hasExercises = exerciseGames.length > 0;
  const readyCourseModules = useMemo(
    () => course.modules.filter((m) => m.isReady),
    [course.modules]
  );

  const [tab, setTab] = useState<"theory" | "exercises">(
    hasTheory ? "theory" : "exercises"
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
    activeExGame?.initialFen || "rnbqkbnr/pppppppp/8/8/8/8/PPPPPPPP/RNBQKBNR w KQkq - 0 1"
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

  // Endgame section filter (for basic_endings 123-study catalog)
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

  useEffect(() => {
    setActiveNode(null);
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
    if (tab !== "theory") return;
    const onKey = (e: KeyboardEvent) => {
      if (
        e.target instanceof HTMLInputElement ||
        e.target instanceof HTMLTextAreaElement
      ) {
        return;
      }
      if (e.key === "ArrowLeft") {
        e.preventDefault();
        stepPrev();
      } else if (e.key === "ArrowRight") {
        e.preventDefault();
        stepNext();
      } else if (e.key === "Home") {
        e.preventDefault();
        goStart();
      } else if (e.key === "End") {
        e.preventDefault();
        goEnd();
      }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [tab, stepPrev, stepNext, goStart, goEnd]);

  const jumpToFen = (targetFen: string) => {
    const core = targetFen.split(" ").slice(0, 4).join(" ");
    if (activeStudyGame && activeStudyGame.initialFen.startsWith(core)) {
      setActiveNode(null);
      return;
    }
    const found = mainline.find((m) => m.fenAfter.startsWith(core));
    if (found) setActiveNode(found);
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
      setPuzzleMessage(`Not quite (${move.san}). Look closely at the tactical motif and try again.`);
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
          setPuzzleMessage(`Your turn (${replyBoard.turn() === "w" ? "White" : "Black"} to move).`);
        }
      } catch {
        // Ignore if user switched exercises
      }
    }, 260);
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

  const filteredTheoryIndices = useMemo(() => {
    return theoryGames
      .map((g, idx) => ({ g, idx }))
      .filter(({ g }) => sectionFilter === "All" || g.section === sectionFilter);
  }, [theoryGames, sectionFilter]);

  const studyFen = activeNode
    ? activeNode.fenAfter
    : activeStudyGame?.initialFen || "8/8/8/8/8/8/8/8 w - - 0 1";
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

  const totalSolved = Object.keys(progress.solvedExercises).length;
  const modLabel = `M${String(module.order + 1).padStart(2, "0")}`;

  const cmdItems = useMemo(
    () => [
      { href: "/", tag: "Hub", title: "All Chess Courses" },
      { href: `/courses/${course.id}`, tag: "Course", title: `${course.title} Syllabus` },
      { href: "#workspace", tag: "Section", title: "Interactive Chessboard & Move Tree" },
      ...(overview.length > 0 || themes.length > 0
        ? [{ href: "#overview", tag: "Section", title: "Module Overview & Key Themes" }]
        : []),
      ...(scoring && scoring.tiers.length > 0
        ? [{ href: "#rubric", tag: "Section", title: "Scoring Rubric & Mastery Tiers" }]
        : []),
      ...readyCourseModules.map((m) => ({
        href: `/courses/${course.id}/${m.moduleId}`,
        tag: `Mod ${String(m.order + 1).padStart(2, "0")}`,
        title: m.title,
      })),
    ],
    [course.id, course.title, overview.length, themes.length, scoring, readyCourseModules]
  );

  return (
    <>
      <Topbar
        pillText={modLabel}
        brandHref="/"
        navAriaLabel="Module"
        navItems={[
          { label: "All Courses", href: "/" },
          { label: "Syllabus", href: `/courses/${course.id}` },
          { label: "Board", href: "#workspace" },
          ...(overview.length > 0 || themes.length > 0
            ? [{ label: "Themes", href: "#overview" }]
            : []),
        ]}
        searchLabel="Jump"
        searchAriaLabel="Open chapter navigation"
        cmdPlaceholder="Jump to any section or sibling module..."
        cmdItems={cmdItems}
      />

      <div className="lesson-shell">
        <aside className="lesson-sidebar" aria-label="Module Outline">
          <div className="side-group-title">{modLabel} // OUTLINE</div>
          <ul className="side-nav">
            <li>
              <a href="#header">01 · Module Brief</a>
            </li>
            <li>
              <a href="#workspace">02 · Interactive Board</a>
            </li>
            {(overview.length > 0 || themes.length > 0) && (
              <li>
                <a href="#overview">03 · Themes &amp; Ideas</a>
              </li>
            )}
            {scoring && scoring.tiers.length > 0 && (
              <li>
                <a href="#rubric">04 · Scoring Rubric</a>
              </li>
            )}
          </ul>

          <div className="side-group-title">CHECKPOINT</div>
          <SidebarModuleCheckpoint
            courseId={course.id}
            moduleId={module.moduleId}
            exerciseCount={exerciseGames.length}
            maxPoints={scoring?.maxPoints || 0}
          />

          <details className="side-track-details" open>
            <summary>{course.title.split(":")[0]}</summary>
            <ul className="side-track-list">
              {readyCourseModules.map((item) => (
                <li key={item.moduleId}>
                  <Link
                    href={`/courses/${course.id}/${item.moduleId}`}
                    className={item.moduleId === module.moduleId ? "current" : undefined}
                  >
                    {String(item.order + 1).padStart(2, "0")} · {item.title.replace(/^Chapter\s+\d+:\s*/i, "")}
                  </Link>
                </li>
              ))}
            </ul>
          </details>
        </aside>

        <main className="lesson-main">
          <nav className="pill-nav" aria-label="Jump to section">
            <Link href={`/courses/${course.id}`}>Syllabus</Link>
            <a href="#workspace">Board</a>
            {(overview.length > 0 || themes.length > 0) && (
              <a href="#overview">Themes</a>
            )}
            {scoring && scoring.tiers.length > 0 && (
              <a href="#rubric">Rubric</a>
            )}
          </nav>

          {/* Lesson Header Card */}
          <section id="header" className="lesson-header-card">
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div className="space-y-1.5">
                <div className="meta-row">
                  <span className="meta-chip blue">
                    {course.title.split(":")[0]}
                  </span>
                  <span className="meta-chip">{module.kind}</span>
                  {hasTheory && (
                    <span className="meta-chip">
                      {theoryGames.length} {module.kind === "game" ? "game" : "studies"}
                    </span>
                  )}
                  {hasExercises && (
                    <span className="meta-chip">
                      {exerciseGames.length} exercises
                    </span>
                  )}
                  {module.hasLatexPdf && (
                    <span className="meta-chip">LaTeX PDF</span>
                  )}
                  {progress.completed && (
                    <span className="meta-chip green">Completed</span>
                  )}
                </div>

                <h1>{module.title}</h1>
                <p className="font-mono-tech text-xs text-[var(--fg2)]">
                  {course.author} · Module ID: {module.moduleId}
                </p>
              </div>

              <button
                type="button"
                onClick={toggleModuleCompleted}
                className={progress.completed ? "btn-primary-dark" : "btn-secondary"}
                style={
                  progress.completed
                    ? {
                        background: "var(--green)",
                        borderColor: "var(--green)",
                      }
                    : undefined
                }
              >
                <CheckCircle2 className="h-3.5 w-3.5" />
                {progress.completed ? "Completed" : "Mark Complete"}
              </button>
            </div>

            {/* Mode Switcher & Score Strip */}
            <div
              className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t pt-3.5"
              style={{ borderColor: "var(--divider)" }}
            >
              <div className="flex flex-wrap items-center gap-2">
                {hasTheory && (
                  <button
                    type="button"
                    onClick={() => setTab("theory")}
                    className={tab === "theory" ? "btn-primary-dark" : "btn-secondary"}
                  >
                    <BookOpen className="h-3.5 w-3.5" />
                    {module.kind === "game"
                      ? "Annotated Game"
                      : module.kind === "endgames"
                        ? `Endgame Studies (${theoryGames.length})`
                        : `Study & Theory (${theoryGames.length})`}
                  </button>
                )}
                {hasExercises && (
                  <button
                    type="button"
                    onClick={() => setTab("exercises")}
                    className={tab === "exercises" ? "btn-primary-dark" : "btn-secondary"}
                  >
                    <Swords className="h-3.5 w-3.5" />
                    Exercises ({totalSolved}/{exerciseGames.length})
                  </button>
                )}
              </div>

              {scoring && scoring.maxPoints > 0 && (
                <div className="font-mono-tech flex items-center gap-2 text-xs">
                  <span className="text-[var(--fg2)]">Score:</span>
                  <span className="tag blue">
                    {progress.earnedPoints} / {scoring.maxPoints} pts
                  </span>
                </div>
              )}
            </div>
          </section>

          <div className="wavy-divider">
            {tab === "theory" ? "INTERACTIVE STUDY WORKSPACE" : "TACTICAL EXERCISE TRAINER"}
          </div>

          {/* Interactive Board + MoveTree / Puzzle Workspace */}
          <section id="workspace" className="scroll-mt-20">
            {tab === "theory" && activeStudyGame && (
              <div className="grid gap-5 lg:grid-cols-[440px_1fr]">
                {/* Left Column: Board + Playback Controls */}
                <div className="space-y-4">
                  <div className="note-section" style={{ marginBottom: 0 }}>
                    <div className="mb-2.5 flex items-center justify-between">
                      <span className="meta-chip blue">
                        {studyFen.split(" ")[1] === "b"
                          ? "Black to move"
                          : "White to move"}
                      </span>
                      <span className="font-mono-tech text-xs text-[var(--fg2)]">
                        {activeNode
                          ? `Move ${activeNode.moveNumber}${activeNode.turn === "b" ? "..." : "."} ${activeNode.san}`
                          : "Starting Position"}
                      </span>
                    </div>

                    <ChessBoard
                      fen={studyFen}
                      orientation={studyOrientation}
                      interactive={false}
                      lastMove={studyLastMove}
                      csl={studyCsl}
                      cal={studyCal}
                    />

                    {/* Playback Toolbar */}
                    <div className="mt-3.5 flex items-center justify-between gap-2">
                      <div className="flex items-center gap-1.5">
                        <button
                          type="button"
                          onClick={goStart}
                          aria-label="Start position"
                          className="fanout-btn-secondary h-9 w-9 p-0"
                        >
                          <ChevronFirst className="h-4 w-4" />
                        </button>
                        <button
                          type="button"
                          onClick={stepPrev}
                          aria-label="Previous move"
                          className="fanout-btn-secondary h-9 w-9 p-0"
                        >
                          <ChevronLeft className="h-4 w-4" />
                        </button>
                        <button
                          type="button"
                          onClick={stepNext}
                          aria-label="Next move"
                          className="fanout-btn-primary h-9 px-3.5"
                        >
                          Next
                          <ChevronRight className="h-4 w-4" />
                        </button>
                        <button
                          type="button"
                          onClick={goEnd}
                          aria-label="Final position"
                          className="fanout-btn-secondary h-9 w-9 p-0"
                        >
                          <ChevronLast className="h-4 w-4" />
                        </button>
                      </div>

                      <button
                        type="button"
                        onClick={() =>
                          setStudyOrientation((o) => (o === "w" ? "b" : "w"))
                        }
                        className="fanout-btn-secondary h-9 px-3"
                      >
                        <RefreshCw className="h-3.5 w-3.5" />
                        Flip
                      </button>
                    </div>
                    <p className="font-mono-tech mt-2.5 text-[11px] text-[var(--fg3)]">
                      Tip: Use Left / Right arrow keys to step through moves.
                    </p>
                  </div>

                  {module.kind === "game" && diagrams.length > 0 && (
                    <div className="note-section" style={{ marginBottom: 0 }}>
                      <div className="mini-label">KEY DIAGRAMS ({diagrams.length})</div>
                      <div className="flex flex-wrap gap-1.5">
                        {diagrams.map((d, idx) => (
                          <button
                            key={d.key}
                            type="button"
                            onClick={() => jumpToFen(d.fen)}
                            className="fanout-btn-secondary px-2.5 py-1 text-[11px]"
                            title={d.source}
                          >
                            D{idx + 1}: {d.source.replace(/^Position after\s+/i, "")}
                          </button>
                        ))}
                      </div>
                    </div>
                  )}
                </div>

                {/* Right Column: Study Selector + Annotation & Move Tree */}
                <div className="space-y-4">
                  {theoryGames.length > 1 && (
                    <div className="note-section" style={{ marginBottom: 0 }}>
                      {module.kind === "endgames" && sections.length > 2 && (
                        <div className="track-filter-row" style={{ marginBottom: "0.75rem" }}>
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
                              }}
                              className={`filter-tab${sectionFilter === sec ? " active" : ""}`}
                            >
                              {sec}
                            </button>
                          ))}
                        </div>
                      )}

                      <div className="mini-label">
                        {module.kind === "endgames"
                          ? `SELECT STUDY (${filteredTheoryIndices.length})`
                          : `EXAMPLES & STUDIES (${theoryGames.length})`}
                      </div>
                      <div className="flex max-h-40 flex-wrap gap-1.5 overflow-y-auto pr-1">
                        {filteredTheoryIndices.map(({ g, idx }) => {
                          const isSel = idx === selectedTheoryIdx;
                          return (
                            <button
                              key={g.id}
                              type="button"
                              onClick={() => setSelectedTheoryIdx(idx)}
                              className={`${isSel ? "fanout-btn-primary" : "fanout-btn-secondary"} px-2.5 py-1 text-xs`}
                            >
                              {module.kind === "endgames"
                                ? `#${g.round || idx + 1} ${g.topic || g.event}`
                                : `${idx + 1}. ${g.event.replace(/^[^-]+-\s*/, "")}`}
                            </button>
                          );
                        })}
                      </div>
                    </div>
                  )}

                  <div className="note-section space-y-4" style={{ marginBottom: 0 }}>
                    <div
                      className="flex flex-wrap items-start justify-between gap-2 border-b pb-3"
                      style={{ borderColor: "var(--divider)" }}
                    >
                      <div>
                        <h2 className="font-mono-tech text-base font-bold text-[var(--ink-900)]">
                          {activeStudyGame.white !== "White" || activeStudyGame.black !== "Black"
                            ? `${activeStudyGame.white} vs. ${activeStudyGame.black}`
                            : activeStudyGame.event}
                        </h2>
                        <div className="font-mono-tech mt-0.5 text-xs text-[var(--fg2)]">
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
                      {activeStudyGame.result && activeStudyGame.result !== "*" && (
                        <span className="meta-chip">{activeStudyGame.result}</span>
                      )}
                    </div>

                    <div className="callout-box blue">
                      <div className="callout-head">
                        {activeNode ? `Commentary (${activeNode.san})` : "Position Introduction"}
                      </div>
                      <p className="whitespace-pre-line text-sm leading-relaxed text-[var(--fg-body)]">
                        {studyComment || "Step through the moves below to inspect every line and sideline."}
                      </p>
                    </div>

                    {activeStudyGame.moves.length > 0 && (
                      <div className="space-y-2">
                        <div className="mini-label">NOTATION &amp; VARIATIONS</div>
                        <div className="max-h-[420px] overflow-y-auto pr-1">
                          <MoveTree
                            moves={activeStudyGame.moves}
                            activeNodeId={activeNode?.id || null}
                            onSelectNode={(n) => setActiveNode(n)}
                          />
                        </div>
                      </div>
                    )}
                  </div>
                </div>
              </div>
            )}

            {tab === "exercises" && activeExGame && (
              <div className="grid gap-5 lg:grid-cols-[440px_1fr]">
                <div className="space-y-4">
                  <div className="note-section" style={{ marginBottom: 0 }}>
                    <div className="mb-2.5 flex items-center justify-between gap-2">
                      <div className="flex items-center gap-2">
                        <span className="font-mono-tech text-xs font-bold text-[var(--ink-900)]">
                          Exercise {selectedExIdx + 1} / {exerciseGames.length}
                        </span>
                        <span className="meta-chip">
                          {"★".repeat(Math.max(1, parseInt(activeExGame.stars || "1", 10)))} ·{" "}
                          {activeExGame.points} pt{activeExGame.points === 1 ? "" : "s"}
                        </span>
                      </div>
                      <span className="meta-chip blue">
                        {puzzleFen.split(" ")[1] === "b" ? "Black to move" : "White to move"}
                      </span>
                    </div>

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
                    />

                    <div className="mt-3.5 flex flex-wrap items-center justify-between gap-2">
                      <div className="flex flex-wrap items-center gap-1.5">
                        <button
                          type="button"
                          onClick={() => setHintActive(true)}
                          disabled={puzzleFeedback === "correct"}
                          className="fanout-btn-secondary h-9 px-3 disabled:opacity-45"
                        >
                          <Lightbulb className="h-3.5 w-3.5" />
                          Hint
                        </button>
                        <button
                          type="button"
                          onClick={() => setSolutionRevealed((v) => !v)}
                          className="fanout-btn-secondary h-9 px-3"
                        >
                          <Eye className="h-3.5 w-3.5" />
                          {solutionRevealed ? "Hide" : "Solution"}
                        </button>
                        <button
                          type="button"
                          onClick={resetCurrentExercise}
                          className="fanout-btn-secondary h-9 px-3"
                        >
                          <RotateCcw className="h-3.5 w-3.5" />
                          Retry
                        </button>
                      </div>

                      <button
                        type="button"
                        onClick={() =>
                          setPuzzleOrientation((o) => (o === "w" ? "b" : "w"))
                        }
                        className="fanout-btn-secondary h-9 px-3"
                      >
                        <RefreshCw className="h-3.5 w-3.5" />
                        Flip
                      </button>
                    </div>
                  </div>
                </div>

                <div className="space-y-4">
                  <div className="note-section" style={{ marginBottom: 0 }}>
                    <div className="mini-label">
                      EXERCISE MAP ({totalSolved}/{exerciseGames.length} SOLVED)
                    </div>
                    <div className="grid grid-cols-5 gap-1.5 sm:grid-cols-6 md:grid-cols-9">
                      {exerciseGames.map((ex, idx) => {
                        const isSolved = Boolean(progress.solvedExercises[ex.id]);
                        const isCurr = idx === selectedExIdx;
                        return (
                          <button
                            key={ex.id}
                            type="button"
                            onClick={() => setSelectedExIdx(idx)}
                            className={`font-mono-tech flex h-8 items-center justify-center rounded-md border text-xs font-bold transition-colors ${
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
                  </div>

                  <div className="note-section space-y-4" style={{ marginBottom: 0 }}>
                    <div className="flex items-start justify-between gap-2">
                      <div>
                        <h2 className="font-mono-tech text-base font-bold text-[var(--ink-900)]">
                          {activeExGame.event}
                        </h2>
                        <p className="font-mono-tech text-xs text-[var(--fg2)]">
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

                    <div className="callout-box">
                      <div className="callout-head">Task Prompt</div>
                      <p className="text-sm leading-relaxed text-[var(--fg-body)]">
                        {activeExGame.initialComment ||
                          `Find the winning continuation for ${
                            activeExGame.sideToMove === "w" ? "White" : "Black"
                          }.`}
                      </p>
                    </div>

                    {puzzleMessage && (
                      <div
                        className="font-mono-tech rounded-lg border px-3.5 py-2.5 text-xs font-bold"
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
                      <div className="font-mono-tech text-xs text-[var(--fg2)]">
                        Played:{" "}
                        <strong className="text-[var(--fg1)]">
                          {puzzlePlayedSans.join(" ")}
                        </strong>
                      </div>
                    )}

                    {(solutionRevealed || puzzleFeedback === "correct") && (
                      <div
                        className="space-y-2 rounded-lg border p-3.5"
                        style={{
                          borderColor: "var(--divider)",
                          backgroundColor: "var(--elevated)",
                        }}
                      >
                        <div className="mini-label">AUTHOR SOLUTION &amp; VARIATIONS</div>
                        <MoveTree
                          moves={activeExGame.moves}
                          activeNodeId={null}
                          onSelectNode={(n) => {
                            setPuzzleFen(n.fenAfter);
                            setPuzzleLastMove({ from: n.from, to: n.to });
                          }}
                        />
                      </div>
                    )}

                    <div
                      className="flex items-center justify-between border-t pt-3"
                      style={{ borderColor: "var(--divider)" }}
                    >
                      <button
                        type="button"
                        disabled={selectedExIdx === 0}
                        onClick={() => setSelectedExIdx((i) => Math.max(0, i - 1))}
                        className="fanout-btn-secondary h-8 px-3 text-xs disabled:opacity-40"
                      >
                        <ArrowLeft className="h-3.5 w-3.5" />
                        Prev Exercise
                      </button>
                      <button
                        type="button"
                        disabled={selectedExIdx >= exerciseGames.length - 1}
                        onClick={() =>
                          setSelectedExIdx((i) =>
                            Math.min(exerciseGames.length - 1, i + 1)
                          )
                        }
                        className="fanout-btn-primary h-8 px-3 text-xs disabled:opacity-40"
                      >
                        Next Exercise
                        <ArrowRight className="h-3.5 w-3.5" />
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            )}
          </section>

          {/* Module Overview & Themes Card */}
          {(overview.length > 0 || themes.length > 0) && (
            <section id="overview" className="note-section mt-6">
              <div className="note-section-head">
                <span className="sec-num">03</span>
                <img
                  className="pixel-ico"
                  src={assetUrl("/images/pixel-icon-book.svg")}
                  alt=""
                  aria-hidden="true"
                />
                <span>Key Themes &amp; Study Notes</span>
              </div>

              {overview.length > 0 && (
                <div className="space-y-2.5">
                  {overview.map((p, idx) => (
                    <p key={idx} className="text-sm leading-relaxed text-[var(--fg-body)]">
                      {p}
                    </p>
                  ))}
                </div>
              )}

              {themes.length > 0 && (
                <div className="compare-grid mt-3">
                  {themes.map((t, idx) => (
                    <div key={idx} className="compare-card">
                      <h3 className="font-mono-tech text-xs font-bold text-[var(--ink-900)]">
                        {t.title}
                      </h3>
                      <p className="mt-1 text-xs leading-relaxed text-[var(--fg2)]">
                        {t.body}
                      </p>
                    </div>
                  ))}
                </div>
              )}
            </section>
          )}

          {/* Scoring Rubric Card */}
          {scoring && scoring.tiers.length > 0 && (
            <section id="rubric" className="note-section">
              <div className="note-section-head">
                <span className="sec-num">04</span>
                <img
                  className="pixel-ico"
                  src={assetUrl("/images/pixel-icon-spark.svg")}
                  alt=""
                  aria-hidden="true"
                />
                <span>Scoring Rubric (Max {scoring.maxPoints} pts)</span>
              </div>

              <div className="space-y-2">
                {scoring.tiers.map((tier, idx) => {
                  const achieved =
                    tier.minPoints !== null && progress.earnedPoints >= tier.minPoints;
                  return (
                    <div
                      key={idx}
                      className="flex flex-wrap items-baseline justify-between gap-3 rounded-lg border px-3.5 py-2.5 text-xs"
                      style={{
                        borderColor: achieved ? "var(--green)" : "var(--divider)",
                        backgroundColor: achieved ? "var(--green-soft)" : "var(--elevated)",
                      }}
                    >
                      <span className="font-mono-tech font-bold text-[var(--fg1)]">
                        {tier.scoreText}
                      </span>
                      <span className="font-mono-tech text-[var(--fg2)]">
                        <strong className="text-[var(--ink-900)]">{tier.classification}</strong>
                        {tier.guidance ? ` — ${tier.guidance}` : ""}
                      </span>
                    </div>
                  );
                })}
              </div>
            </section>
          )}

          {/* 3-Column Bottom Pager */}
          <nav className="lesson-pager" aria-label="Module navigation">
            {prevModule ? (
              <Link
                className="pager-card"
                href={`/courses/${course.id}/${prevModule.moduleId}`}
              >
                <span className="pager-dir">Previous</span>
                <span className="pager-title">{prevModule.title}</span>
              </Link>
            ) : (
              <div className="pager-card disabled">
                <span className="pager-dir">Previous</span>
                <span className="pager-title">Start of course</span>
              </div>
            )}

            <Link
              className="pager-card"
              href={`/courses/${course.id}`}
              style={{ justifyContent: "center", textAlign: "center" }}
            >
              <span className="pager-dir">Index</span>
              <span className="pager-title">Course Syllabus</span>
            </Link>

            {nextModule ? (
              <Link
                className="pager-card right"
                href={`/courses/${course.id}/${nextModule.moduleId}`}
              >
                <span className="pager-dir">Next</span>
                <span className="pager-title">{nextModule.title}</span>
              </Link>
            ) : (
              <div className="pager-card right disabled">
                <span className="pager-dir">Next</span>
                <span className="pager-title">End of built modules</span>
              </div>
            )}
          </nav>

          <footer className="footer">
            <span>
              <Link href="/">&lt;- Study Hub</Link> · {course.title}
            </span>
            <span className="footer-status">
              <Award className="h-3.5 w-3.5 text-[var(--green)]" />
              {totalSolved}/{exerciseGames.length} solved
            </span>
          </footer>
        </main>
      </div>
    </>
  );
}
