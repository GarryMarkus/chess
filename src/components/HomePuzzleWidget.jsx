"use client";

import Link from "next/link";
import { useEffect, useRef, useState } from "react";
import { Chess } from "chess.js";
import { ArrowDown, ArrowUpRight, ChevronLeft, ChevronRight, Lightbulb, Puzzle, RotateCcw, X } from "lucide-react";
import { ChessBoard } from "./ChessBoard";

function twoDigits(number) {
  return String(number).padStart(2, "0");
}

export function HomePuzzleWidget({ positions, children }) {
  const [playing, setPlaying] = useState(false);
  const toggleRef = useRef(null);
  const restoreFocus = useRef(false);
  const [index, setIndex] = useState(0);
  const puzzle = positions[index];
  useEffect(() => {
    if (!restoreFocus.current) return;
    toggleRef.current?.focus({ preventScroll: true });
    if (playing) window.scrollTo({ top: 0, behavior: "instant" });
  }, [playing]);

  function togglePuzzle() {
    restoreFocus.current = true;
    setPlaying((active) => !active);
  }

  if (!playing || !puzzle) {
    return (
      <div className="poster-intro">
        {children}
        <div className="poster-actions">
          <a href="#tracks">
            Explore tracks <ArrowDown size={16} aria-hidden="true" />
          </a>
          {puzzle && (
            <button type="button" ref={toggleRef} onClick={togglePuzzle}>
              <Puzzle size={16} aria-hidden="true" /> Play a puzzle
            </button>
          )}
        </div>
      </div>
    );
  }

  function changePosition(delta) {
    setIndex((i) => (i + delta + positions.length) % positions.length);
  }

  return (
    <section className="home-puzzle" aria-label="Practice puzzles" onKeyDown={(event) => {
      if (event.key === "Escape" && !event.defaultPrevented) togglePuzzle();
    }}>
      <div className="puzzle-picker">
        <Puzzle size={18} aria-hidden="true" />
        <h2>
          <select
            aria-label="Select puzzle"
            value={index}
            onChange={(event) => setIndex(Number(event.target.value))}
          >
            {positions.map((position, i) => (
              <option key={position.id} value={i}>
                {position.moduleTitle.replace(/^Chapter\s+\d+:\s*/i, "")}
              </option>
            ))}
          </select>
        </h2>
        <button type="button" aria-label="Previous puzzle" onClick={() => changePosition(-1)}>
          <ChevronLeft size={18} />
        </button>
        <span>{twoDigits(index + 1)} / {twoDigits(positions.length)}</span>
        <button type="button" aria-label="Next puzzle" onClick={() => changePosition(1)}>
          <ChevronRight size={18} />
        </button>
        <button type="button" ref={toggleRef} aria-label="Close puzzle" onClick={togglePuzzle}>
          <X size={18} />
        </button>
      </div>
      <PuzzleBoard key={puzzle.id} puzzle={puzzle} />
    </section>
  );
}

function PuzzleBoard({ puzzle }) {
  const [fen, setFen] = useState(puzzle.fen);
  const [ply, setPly] = useState(0);
  const [lastMove, setLastMove] = useState(null);
  const [hint, setHint] = useState(null);
  const [mistakes, setMistakes] = useState(0);
  const [wrong, setWrong] = useState(false);
  const { line } = puzzle;
  const solved = ply === line.length;
  const waiting = !solved && ply % 2 === 1;
  const side = puzzle.sideToMove === "w" ? "White" : "Black";

  function reset() {
    setFen(puzzle.fen);
    setPly(0);
    setLastMove(null);
    setHint(null);
    setWrong(false);
  }

  // Cancel the pending reply when the user resets or changes positions.
  useEffect(() => {
    if (!waiting) return;
    const timer = window.setTimeout(() => {
      const board = new Chess(fen);
      const reply = board.move(line[ply]);
      setFen(board.fen());
      setPly(ply + 1);
      setLastMove({ from: reply.from, to: reply.to });
    }, 700);
    return () => window.clearTimeout(timer);
  }, [fen, line, ply, waiting]);

  function handleMove(move) {
    if (waiting || solved) return;
    if (move.san !== line[ply]) {
      setWrong(true);
      setMistakes((count) => count + 1);
      return;
    }
    const board = new Chess(fen);
    board.move(move.san);
    setFen(board.fen());
    setPly(ply + 1);
    setLastMove({ from: move.from, to: move.to });
    setWrong(false);
    setHint(null);
  }

  function showHint() {
    const board = new Chess(fen);
    setHint(board.move(line[ply]).from);
    setWrong(false);
  }

  const status = solved ? "correct" : wrong ? "wrong" : "neutral";
  const message = solved ? "Solved!" : wrong ? "Try again" : waiting ? "Replying…" : `${side} to move`;

  return (
    <>
      <ChessBoard
        fen={fen}
        orientation={puzzle.sideToMove}
        interactive={!waiting && !solved}
        onMove={handleMove}
        lastMove={lastMove}
        csl={hint ? [{ square: hint, color: "Y" }] : []}
        feedbackState={status}
        wrongMoveCount={mistakes}
        maxSizePx={440}
      />
      <div className="puzzle-status" role="status" data-status={status}>
        <strong>{message}</strong>
        <span>{ply ? line.slice(0, ply).join("  ") : puzzle.prompt}</span>
      </div>
      <div className="puzzle-tools">
        <button type="button" disabled={waiting || solved} onClick={showHint}>
          <Lightbulb size={16} aria-hidden="true" /> Hint
        </button>
        <button type="button" onClick={reset}>
          <RotateCcw size={15} aria-hidden="true" /> Reset
        </button>
        <Link href={puzzle.lessonHref}>
          Open lesson <ArrowUpRight size={16} aria-hidden="true" />
        </Link>
      </div>
    </>
  );
}
