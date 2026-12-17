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
  const [showOverviewDrawer, setShowOverviewDrawer] = useState(false);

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

  // Reset theory position when switching study game
  useEffect(() => {
    setActiveNode(null);
    if (activeStudyGame) {
      setStudyOrientation(activeStudyGame.sideToMove);
    }
  }, [selectedTheoryIdx, activeStudyGame]);

  // Reset puzzle board when switching exercise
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

  // Study navigation helpers
  const goStart = useCallback(() => setActiveNode(null), []);
  const goEnd = useCallback(() => {
    if (mainline.length > 0) setActiveNode(mainline[mainline.length - 1]);
  }, [mainline]);

  const stepPrev = useCallback(() => {
    if (!activeNode) return;
    // Find current node index in mainline
    const mainIdx = mainline.findIndex((m) => m.id === activeNode.id);
    if (mainIdx > 0) {
      setActiveNode(mainline[mainIdx - 1]);
      return;
    }
    if (mainIdx === 0) {
      setActiveNode(null);
      return;
    }
    // Otherwise locate parent in tree by FEN match or fallback to start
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
    // If inside an alternative branch, step forward inside that branch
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

  // Keyboard shortcuts in study mode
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

  // Jump to diagram in Chernev / game collections
  const jumpToFen = (targetFen: string) => {
    const core = targetFen.split(" ").slice(0, 4).join(" ");
    if (activeStudyGame && activeStudyGame.initialFen.startsWith(core)) {
      setActiveNode(null);
      return;
    }
    const found = mainline.find((m) => m.fenAfter.startsWith(core));
    if (found) setActiveNode(found);
  };

  // Interactive Exercise move handler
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

    // Play user's correct move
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
    // Check if complete!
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

    // Auto-play opponent's next response move after short delay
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
        // Ignore if user already switched exercises
      }
    }, 260);
  };

  // Toggle completed state manually (especially useful for Theory-only / Chernev Game collections)
  const toggleModuleCompleted = () => {
    const nextProg: ModuleProgress = {
      ...progress,
      completed: !progress.completed,
      updatedAt: Date.now(),
    };
    setProgress(nextProg);
    saveModuleProgress(course.id, module.moduleId, nextProg);
  };

  // Compute hint highlight square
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

  // Unique endgame sections for basic_endings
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

  return (
    <div className="mx-auto max-w-6xl space-y-6 px-4 py-6 sm:px-6 sm:py-8">
      {/* Breadcrumb & Header */}
      <div className="fanout-card rounded-xl p-4 sm:p-5">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div className="space-y-1">
            <div className="font-mono-tech flex flex-wrap items-center gap-1.5 text-xs text-[var(--ga-fg2)]">
              <Link href="/" className="hover:text-[var(--ga-fg1)] hover:underline">
                Catalog
              </Link>
              <span>/</span>
              <Link
                href={`/courses/${course.id}`}
                className="hover:text-[var(--ga-fg1)] hover:underline"
              >
                {course.title}
              </Link>
              <span>/</span>
              <span className="text-[var(--ga-fg1)]">{module.moduleId}</span>
            </div>
            <h1 className="text-xl font-semibold tracking-tight text-[var(--ga-fg1)] sm:text-2xl">
              {module.title}
            </h1>
          </div>

          <div className="flex flex-wrap items-center gap-2">
            {module.hasLatexPdf && (
              <span
                className="font-mono-tech rounded-md border px-2.5 py-1 text-[11px] text-[var(--ga-fg2)]"
                style={{
                  borderColor: "var(--ga-border)",
                  backgroundColor: "var(--ga-chip)",
                }}
              >
                LaTeX PDF kept in latex/
              </span>
            )}
            <button
              type="button"
              onClick={toggleModuleCompleted}
              className={`font-mono-tech inline-flex items-center gap-1.5 rounded-md px-3 py-1.5 text-xs font-medium ${
                progress.completed
                  ? "border border-[var(--ga-success)] bg-[var(--ga-success-bg)] text-[var(--ga-success)]"
                  : "fanout-btn-secondary"
              }`}
            >
              <CheckCircle2 className="h-3.5 w-3.5" />
              {progress.completed ? "Completed" : "Mark Complete"}
            </button>
          </div>
        </div>

        {/* Mode Switcher & Stats Strip */}
        <div
          className="mt-4 flex flex-wrap items-center justify-between gap-3 border-t pt-3.5"
          style={{ borderColor: "var(--ga-divider)" }}
        >
          <div className="flex flex-wrap items-center gap-2">
            {hasTheory && (
              <button
                type="button"
                onClick={() => setTab("theory")}
                className={`font-mono-tech inline-flex items-center gap-1.5 rounded-md px-3 py-1.5 text-xs font-medium transition-colors ${
                  tab === "theory"
                    ? "fanout-btn-primary"
                    : "fanout-btn-secondary"
                }`}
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
                className={`font-mono-tech inline-flex items-center gap-1.5 rounded-md px-3 py-1.5 text-xs font-medium transition-colors ${
                  tab === "exercises"
                    ? "fanout-btn-primary"
                    : "fanout-btn-secondary"
                }`}
              >
                <Swords className="h-3.5 w-3.5" />
                Exercises ({totalSolved}/{exerciseGames.length})
              </button>
            )}
            {(overview.length > 0 || themes.length > 0) && (
              <button
                type="button"
                onClick={() => setShowOverviewDrawer((v) => !v)}
                className="fanout-btn-secondary font-mono-tech inline-flex items-center gap-1.5 rounded-md px-3 py-1.5 text-xs"
              >
                <Award className="h-3.5 w-3.5" />
                {showOverviewDrawer ? "Hide Overview" : "Module Overview"}
              </button>
            )}
          </div>

          {scoring && scoring.maxPoints > 0 && (
            <div className="font-mono-tech flex items-center gap-2 text-xs">
              <span className="text-[var(--ga-fg2)]">Score:</span>
              <span
                className="rounded px-2 py-0.5 font-semibold"
                style={{
                  backgroundColor: "var(--ga-accent-bg)",
                  color: "var(--ga-accent)",
                }}
              >
                {progress.earnedPoints} / {scoring.maxPoints} pts
              </span>
            </div>
          )}
        </div>

        {/* Collapsible Overview & Pedagogical Themes */}
        {showOverviewDrawer && (overview.length > 0 || themes.length > 0) && (
          <div
            className="mt-4 space-y-3 rounded-lg border p-4"
            style={{
              backgroundColor: "var(--ga-sidebar)",
              borderColor: "var(--ga-border)",
            }}
          >
            {overview.map((p, idx) => (
              <p key={idx} className="text-sm leading-relaxed text-[var(--ga-fg1)]">
                {p}
              </p>
            ))}
            {themes.length > 0 && (
              <div className="grid gap-2.5 pt-1 sm:grid-cols-2">
                {themes.map((t, idx) => (
                  <div
                    key={idx}
                    className="rounded-md border p-3"
                    style={{
                      backgroundColor: "var(--ga-surface)",
                      borderColor: "var(--ga-divider)",
                    }}
                  >
                    <div className="font-mono-tech text-xs font-semibold text-[var(--ga-fg1)]">
                      {t.title}
                    </div>
                    <p className="mt-1 text-xs leading-relaxed text-[var(--ga-fg2)]">
                      {t.body}
                    </p>
                  </div>
                ))}
              </div>
            )}
          </div>
        )}
      </div>

      {/* =================================================================== */}
      {/* TAB 1: THEORY / ANNOTATED GAME / ENDGAME STUDIES                    */}
      {/* =================================================================== */}
      {tab === "theory" && activeStudyGame && (
        <div className="grid gap-6 lg:grid-cols-[460px_1fr]">
          {/* Left Column: Board + Playback Controls */}
          <div className="space-y-3">
            <div className="fanout-card rounded-xl p-4">
              <div className="mb-2.5 flex items-center justify-between">
                <div className="font-mono-tech text-xs font-medium text-[var(--ga-fg2)]">
                  {studyFen.split(" ")[1] === "b"
                    ? "Black to move"
                    : "White to move"}
                </div>
                <div className="font-mono-tech text-[11px] text-[var(--ga-fg3)]">
                  {activeNode
                    ? `Move ${activeNode.moveNumber}${activeNode.turn === "b" ? "..." : "."} ${activeNode.san}`
                    : "Starting Position"}
                </div>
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
                    className="fanout-btn-secondary flex h-9 w-9 items-center justify-center rounded-md"
                  >
                    <ChevronFirst className="h-4 w-4" />
                  </button>
                  <button
                    type="button"
                    onClick={stepPrev}
                    aria-label="Previous move"
                    className="fanout-btn-secondary flex h-9 w-9 items-center justify-center rounded-md"
                  >
                    <ChevronLeft className="h-4 w-4" />
                  </button>
                  <button
                    type="button"
                    onClick={stepNext}
                    aria-label="Next move"
                    className="fanout-btn-primary flex h-9 px-3.5 items-center justify-center gap-1 rounded-md text-xs font-medium font-mono-tech"
                  >
                    Next
                    <ChevronRight className="h-4 w-4" />
                  </button>
                  <button
                    type="button"
                    onClick={goEnd}
                    aria-label="Final position"
                    className="fanout-btn-secondary flex h-9 w-9 items-center justify-center rounded-md"
                  >
                    <ChevronLast className="h-4 w-4" />
                  </button>
                </div>

                <button
                  type="button"
                  onClick={() =>
                    setStudyOrientation((o) => (o === "w" ? "b" : "w"))
                  }
                  className="fanout-btn-secondary font-mono-tech inline-flex h-9 items-center gap-1.5 rounded-md px-3 text-xs"
                >
                  <RefreshCw className="h-3.5 w-3.5" />
                  Flip
                </button>
              </div>
              <p className="font-mono-tech mt-2 text-[11px] text-[var(--ga-fg3)]">
                Tip: Use ← / → arrow keys to step through moves.
              </p>
            </div>

            {/* Chernev / Game Collection Critical Diagrams Quick Jump */}
            {module.kind === "game" && diagrams.length > 0 && (
              <div className="fanout-card rounded-xl p-4">
                <div className="font-mono-tech mb-2 text-xs font-semibold uppercase tracking-wider text-[var(--ga-fg2)]">
                  Key Diagrams ({diagrams.length})
                </div>
                <div className="flex flex-wrap gap-1.5">
                  {diagrams.map((d, idx) => (
                    <button
                      key={d.key}
                      type="button"
                      onClick={() => jumpToFen(d.fen)}
                      className="fanout-btn-secondary font-mono-tech rounded px-2.5 py-1 text-[11px]"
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
            {/* Multi-study picker (Yusupov theory examples, Basic Endings, Ramesh) */}
            {theoryGames.length > 1 && (
              <div className="fanout-card rounded-xl p-4">
                {module.kind === "endgames" && sections.length > 2 && (
                  <div className="mb-3 flex flex-wrap gap-1.5">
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
                        className={`font-mono-tech rounded px-2.5 py-1 text-[11px] ${
                          sectionFilter === sec
                            ? "fanout-btn-primary"
                            : "fanout-btn-secondary"
                        }`}
                      >
                        {sec}
                      </button>
                    ))}
                  </div>
                )}

                <div className="font-mono-tech mb-2 text-xs font-semibold uppercase tracking-wider text-[var(--ga-fg2)]">
                  {module.kind === "endgames"
                    ? `Select Study (${filteredTheoryIndices.length})`
                    : `Examples & Studies (${theoryGames.length})`}
                </div>
                <div className="flex max-h-40 flex-wrap gap-1.5 overflow-y-auto pr-1">
                  {filteredTheoryIndices.map(({ g, idx }) => {
                    const isSel = idx === selectedTheoryIdx;
                    return (
                      <button
                        key={g.id}
                        type="button"
                        onClick={() => setSelectedTheoryIdx(idx)}
                        className={`font-mono-tech rounded-md px-2.5 py-1.5 text-xs ${
                          isSel
                            ? "fanout-btn-primary font-medium"
                            : "fanout-btn-secondary"
                        }`}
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

            {/* Game Metadata + Active Commentary */}
            <div className="fanout-card rounded-xl p-5 space-y-4">
              <div
                className="flex flex-wrap items-start justify-between gap-2 border-b pb-3"
                style={{ borderColor: "var(--ga-divider)" }}
              >
                <div>
                  <h2 className="text-base font-semibold text-[var(--ga-fg1)]">
                    {activeStudyGame.white !== "White" || activeStudyGame.black !== "Black"
                      ? `${activeStudyGame.white} vs. ${activeStudyGame.black}`
                      : activeStudyGame.event}
                  </h2>
                  <div className="font-mono-tech mt-0.5 text-xs text-[var(--ga-fg2)]">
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
                  <span
                    className="font-mono-tech rounded px-2 py-0.5 text-xs font-semibold"
                    style={{
                      backgroundColor: "var(--ga-chip)",
                      color: "var(--ga-fg1)",
                    }}
                  >
                    {activeStudyGame.result}
                  </span>
                )}
              </div>

              {/* Active move commentary callout */}
              <div
                className="rounded-lg border p-3.5"
                style={{
                  backgroundColor: "var(--ga-sidebar)",
                  borderColor: "var(--ga-border)",
                }}
              >
                <div className="font-mono-tech mb-1 text-[11px] font-semibold uppercase tracking-wider text-[var(--ga-fg3)]">
                  {activeNode ? `Commentary (${activeNode.san})` : "Position Introduction"}
                </div>
                <p className="whitespace-pre-line text-sm leading-relaxed text-[var(--ga-fg1)]">
                  {studyComment || "Step through the moves below to inspect every line and sideline."}
                </p>
              </div>

              {/* Full Interactive Move Tree */}
              {activeStudyGame.moves.length > 0 && (
                <div className="space-y-2">
                  <div className="font-mono-tech text-[11px] font-semibold uppercase tracking-wider text-[var(--ga-fg3)]">
                    Notation & Variations
                  </div>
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

      {/* =================================================================== */}
      {/* TAB 2: INTERACTIVE EXERCISE / TACTICAL TRAINER                      */}
      {/* =================================================================== */}
      {tab === "exercises" && activeExGame && (
        <div className="grid gap-6 lg:grid-cols-[460px_1fr]">
          {/* Left Column: Interactive Board */}
          <div className="space-y-3">
            <div className="fanout-card rounded-xl p-4">
              <div className="mb-2.5 flex items-center justify-between">
                <div className="flex items-center gap-2">
                  <span className="font-mono-tech text-xs font-semibold text-[var(--ga-fg1)]">
                    Exercise {selectedExIdx + 1} / {exerciseGames.length}
                  </span>
                  <span
                    className="font-mono-tech rounded px-2 py-0.5 text-[11px]"
                    style={{
                      backgroundColor: "var(--ga-chip)",
                      color: "var(--ga-fg2)",
                    }}
                  >
                    {"★".repeat(Math.max(1, parseInt(activeExGame.stars || "1", 10)))} ·{" "}
                    {activeExGame.points} pt{activeExGame.points === 1 ? "" : "s"}
                  </span>
                </div>
                <span className="font-mono-tech text-xs text-[var(--ga-fg2)]">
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

              {/* Puzzle action bar */}
              <div className="mt-3.5 flex flex-wrap items-center justify-between gap-2">
                <div className="flex flex-wrap items-center gap-1.5">
                  <button
                    type="button"
                    onClick={() => setHintActive(true)}
                    disabled={puzzleFeedback === "correct"}
                    className="fanout-btn-secondary font-mono-tech inline-flex h-9 items-center gap-1.5 rounded-md px-3 text-xs disabled:opacity-45"
                  >
                    <Lightbulb className="h-3.5 w-3.5" />
                    Hint
                  </button>
                  <button
                    type="button"
                    onClick={() => setSolutionRevealed((v) => !v)}
                    className="fanout-btn-secondary font-mono-tech inline-flex h-9 items-center gap-1.5 rounded-md px-3 text-xs"
                  >
                    <Eye className="h-3.5 w-3.5" />
                    {solutionRevealed ? "Hide Solution" : "Solution"}
                  </button>
                  <button
                    type="button"
                    onClick={resetCurrentExercise}
                    className="fanout-btn-secondary font-mono-tech inline-flex h-9 items-center gap-1.5 rounded-md px-3 text-xs"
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
                  className="fanout-btn-secondary font-mono-tech inline-flex h-9 items-center gap-1.5 rounded-md px-3 text-xs"
                >
                  <RefreshCw className="h-3.5 w-3.5" />
                  Flip
                </button>
              </div>
            </div>
          </div>

          {/* Right Column: Exercise Selector Grid, Prompt, Feedback & Scoring */}
          <div className="space-y-4">
            {/* Exercise Grid Selector */}
            <div className="fanout-card rounded-xl p-4">
              <div className="mb-2.5 flex items-center justify-between">
                <span className="font-mono-tech text-xs font-semibold uppercase tracking-wider text-[var(--ga-fg2)]">
                  Exercise Map ({totalSolved}/{exerciseGames.length} Solved)
                </span>
              </div>
              <div className="grid grid-cols-5 gap-1.5 sm:grid-cols-6 md:grid-cols-10">
                {exerciseGames.map((ex, idx) => {
                  const isSolved = Boolean(progress.solvedExercises[ex.id]);
                  const isCurr = idx === selectedExIdx;
                  return (
                    <button
                      key={ex.id}
                      type="button"
                      onClick={() => setSelectedExIdx(idx)}
                      className={`font-mono-tech flex h-8 items-center justify-center rounded-md border text-xs font-medium transition-colors ${
                        isCurr
                          ? "border-[var(--ga-ink-strong)] bg-[var(--ga-ink-strong)] text-[var(--ga-fg-inv)]"
                          : isSolved
                            ? "border-[var(--ga-success)] bg-[var(--ga-success-bg)] text-[var(--ga-success)]"
                            : "border-[var(--ga-border)] bg-[var(--ga-surface)] text-[var(--ga-fg1)] hover:bg-[var(--ga-hover)]"
                      }`}
                    >
                      {idx + 1}
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Active Exercise Details & Feedback */}
            <div className="fanout-card rounded-xl p-5 space-y-4">
              <div className="flex items-start justify-between gap-2">
                <div>
                  <h2 className="text-base font-semibold text-[var(--ga-fg1)]">
                    {activeExGame.event}
                  </h2>
                  <p className="font-mono-tech text-xs text-[var(--ga-fg2)]">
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
                  <span className="font-mono-tech inline-flex items-center gap-1 rounded-full bg-[var(--ga-success-bg)] px-2.5 py-1 text-[11px] font-medium text-[var(--ga-success)]">
                    <CheckCircle2 className="h-3.5 w-3.5" />
                    Solved
                  </span>
                )}
              </div>

              <div
                className="rounded-lg border p-3.5 text-sm leading-relaxed text-[var(--ga-fg1)]"
                style={{
                  backgroundColor: "var(--ga-sidebar)",
                  borderColor: "var(--ga-border)",
                }}
              >
                {activeExGame.initialComment ||
                  `Find the winning continuation for ${
                    activeExGame.sideToMove === "w" ? "White" : "Black"
                  }.`}
              </div>

              {/* Feedback Banner */}
              {puzzleMessage && (
                <div
                  className="font-mono-tech rounded-lg border px-3.5 py-2.5 text-xs font-medium"
                  style={{
                    borderColor:
                      puzzleFeedback === "correct"
                        ? "var(--ga-success)"
                        : puzzleFeedback === "wrong"
                          ? "var(--ga-danger)"
                          : "var(--ga-border-strong)",
                    backgroundColor:
                      puzzleFeedback === "correct"
                        ? "var(--ga-success-bg)"
                        : "var(--ga-chip)",
                    color:
                      puzzleFeedback === "correct"
                        ? "var(--ga-success)"
                        : puzzleFeedback === "wrong"
                          ? "var(--ga-danger)"
                          : "var(--ga-fg1)",
                  }}
                >
                  {puzzleMessage}
                </div>
              )}

              {/* Played Moves Progress */}
              {puzzlePlayedSans.length > 0 && (
                <div className="font-mono-tech text-xs text-[var(--ga-fg2)]">
                  Played: <strong className="text-[var(--ga-fg1)]">{puzzlePlayedSans.join(" ")}</strong>
                </div>
              )}

              {/* Revealed Solution Tree */}
              {(solutionRevealed || puzzleFeedback === "correct") && (
                <div
                  className="space-y-2 rounded-lg border p-3.5"
                  style={{
                    borderColor: "var(--ga-divider)",
                    backgroundColor: "var(--ga-surface)",
                  }}
                >
                  <div className="font-mono-tech text-[11px] font-semibold uppercase tracking-wider text-[var(--ga-fg3)]">
                    Author Solution & Variations
                  </div>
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

              {/* Next / Prev Exercise Footer */}
              <div
                className="flex items-center justify-between border-t pt-3"
                style={{ borderColor: "var(--ga-divider)" }}
              >
                <button
                  type="button"
                  disabled={selectedExIdx === 0}
                  onClick={() => setSelectedExIdx((i) => Math.max(0, i - 1))}
                  className="fanout-btn-secondary font-mono-tech inline-flex h-8 items-center gap-1 rounded-md px-3 text-xs disabled:opacity-40"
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
                  className="fanout-btn-primary font-mono-tech inline-flex h-8 items-center gap-1 rounded-md px-3 text-xs disabled:opacity-40"
                >
                  Next Exercise
                  <ArrowRight className="h-3.5 w-3.5" />
                </button>
              </div>
            </div>

            {/* Scoring Rubric Card */}
            {scoring && scoring.tiers.length > 0 && (
              <div className="fanout-card rounded-xl p-4">
                <div className="mb-2 flex items-center justify-between">
                  <span className="font-mono-tech text-xs font-semibold uppercase tracking-wider text-[var(--ga-fg2)]">
                    Scoring Rubric
                  </span>
                  <span className="font-mono-tech text-xs text-[var(--ga-fg3)]">
                    Max {scoring.maxPoints} pts
                  </span>
                </div>
                <div className="space-y-1.5">
                  {scoring.tiers.map((tier, idx) => (
                    <div
                      key={idx}
                      className="flex items-baseline justify-between gap-3 rounded-md border px-3 py-2 text-xs"
                      style={{
                        borderColor: "var(--ga-divider)",
                        backgroundColor:
                          tier.minPoints !== null &&
                          progress.earnedPoints >= tier.minPoints
                            ? "var(--ga-success-bg)"
                            : "var(--ga-sidebar)",
                      }}
                    >
                      <span className="font-mono-tech font-medium text-[var(--ga-fg1)]">
                        {tier.scoreText}
                      </span>
                      <span className="font-mono-tech font-semibold text-[var(--ga-fg1)]">
                        {tier.classification}
                      </span>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}

      {/* Bottom Module Navigation */}
      <div className="flex flex-wrap items-center justify-between gap-3 pt-2">
        {prevModule ? (
          <Link
            href={`/courses/${course.id}/${prevModule.moduleId}`}
            className="fanout-btn-secondary font-mono-tech inline-flex items-center gap-2 rounded-lg px-4 py-2.5 text-xs"
          >
            <ArrowLeft className="h-3.5 w-3.5" />
            <span>Prev: {prevModule.title}</span>
          </Link>
        ) : (
          <div />
        )}

        {nextModule ? (
          <Link
            href={`/courses/${course.id}/${nextModule.moduleId}`}
            className="fanout-btn-primary font-mono-tech inline-flex items-center gap-2 rounded-lg px-4 py-2.5 text-xs font-medium"
          >
            <span>Next: {nextModule.title}</span>
            <ArrowRight className="h-3.5 w-3.5" />
          </Link>
        ) : (
          <Link
            href={`/courses/${course.id}`}
            className="fanout-btn-secondary font-mono-tech inline-flex items-center gap-2 rounded-lg px-4 py-2.5 text-xs"
          >
            Back to Syllabus
          </Link>
        )}
      </div>
    </div>
  );
}
