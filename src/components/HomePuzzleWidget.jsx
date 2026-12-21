"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { ArrowRight, ChevronLeft, ChevronRight, Lightbulb, RotateCcw } from "lucide-react";
import { Chess } from "chess.js";
import { ChessBoard } from "./ChessBoard";
import { ThemedSelect } from "./ThemedSelect";

function positionTitle(position) {
  return position.moduleTitle.replace(/^Chapter\s+\d+:\s*/i, "");
}

export function HomePuzzleWidget({ positions }) {
  const [index, setIndex] = useState(0);
  const puzzle = positions[index];
  if (!puzzle) return null;

  function changePosition(delta) {
    setIndex((i) => (i + delta + positions.length) % positions.length);
  }

  return (
    <section className="home-puzzle" aria-label="Practice puzzles">
      <div className="position-list">
        <h2 className="puzzle-label">Practice positions</h2>
        {positions.map((position, i) => (
          <button
            type="button"
            key={position.id}
            aria-pressed={i === index}
            onClick={() => setIndex(i)}
          >
            <span className="position-number">{String(i + 1).padStart(2, "0")}</span>
            <span>
              {positionTitle(position)}
              <small className="turn-label">
                <span className={`turn-dot ${position.sideToMove === "w" ? "is-white" : "is-black"}`} aria-hidden="true" />
                {position.sideToMove === "w" ? "White" : "Black"} to move
              </small>
            </span>
            {i === index && <ChevronRight size={16} aria-hidden="true" />}
          </button>
        ))}
      </div>

      <div className="position-picker">
        <ThemedSelect label="Select puzzle" value={index} onChange={setIndex}
          options={positions.map((position, i) => ({ value: i, label: `${i + 1}. ${positionTitle(position)}` }))} />
        <button type="button" aria-label="Previous puzzle" onClick={() => changePosition(-1)}>
          <ChevronLeft size={18} />
        </button>
        <button type="button" aria-label="Next puzzle" onClick={() => changePosition(1)}>
          <ChevronRight size={18} />
        </button>
      </div>
      <PuzzleBoard key={puzzle.id} puzzle={puzzle} onNext={() => changePosition(1)} />
    </section>
  );
}

function PuzzleBoard({ puzzle, onNext }) {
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
      <div className="practice-board">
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
      </div>
      <div className="puzzle-notes">
        <h2 className="puzzle-label">Scoresheet</h2>
        <h3>{puzzle.moduleTitle}</h3>
        <div className="puzzle-feedback" role="status" data-status={status}>
          <strong className="turn-label">
            <span className={`turn-dot ${puzzle.sideToMove === "w" ? "is-white" : "is-black"}`} aria-hidden="true" />
            {message}
          </strong>
          <p>{hint ? `Move the piece on ${hint}.` : solved ? "Well played." : puzzle.prompt}</p>
        </div>
        <div className="puzzle-line">
          <span>Moves</span>
          {ply ? line.slice(0, ply).join("  ") : "—"}
        </div>
        <div className="puzzle-tools">
          {solved ? (
            <button type="button" onClick={onNext} className="puzzle-next-btn">
              Next <ChevronRight size={15} aria-hidden="true" />
            </button>
          ) : (
            <button type="button" disabled={waiting} onClick={showHint}>
              <Lightbulb size={15} aria-hidden="true" /> Hint
            </button>
          )}
          <button type="button" onClick={reset}>
            <RotateCcw size={14} aria-hidden="true" /> Reset
          </button>
          <Link href={puzzle.lessonHref}>
            Open lesson <ArrowRight size={15} aria-hidden="true" />
          </Link>
        </div>
      </div>
    </>
  );
}
