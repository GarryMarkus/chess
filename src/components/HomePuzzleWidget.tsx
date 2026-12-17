"use client";

import React, { useMemo, useState } from "react";
import Link from "next/link";
import { Chess } from "chess.js";
import { Lightbulb, RotateCcw, Sparkles } from "lucide-react";
import { ChessBoard } from "./ChessBoard";

interface WarmupPuzzle {
  id: string;
  tag: string;
  title: string;
  fen: string;
  solutionSan: string;
  hintSquare: string;
  explanation: string;
  moduleHref: string;
}

const WARMUP_PUZZLES: WarmupPuzzle[] = [
  {
    id: "fork",
    tag: "INTERMEDIATE · TACTICS",
    title: "Royal Knight Fork",
    fen: "r3k2r/pp1q1ppp/2n5/3N4/2B5/8/PPP2PPP/4R1K1 w kq - 0 1",
    solutionSan: "Nc7+",
    hintSquare: "d5",
    explanation: "Nc7+ forks the Black King on e8 and the Rook on a8 while the Queen cannot safely capture.",
    moduleHref: "/courses/core-tactical-motifs/Chapter05_Forks",
  },
  {
    id: "opposition",
    tag: "INTERMEDIATE · ENDGAMES",
    title: "Seize the Opposition",
    fen: "8/8/3k4/8/3PK3/8/8/8 w - - 0 1",
    solutionSan: "Kf5",
    hintSquare: "e4",
    explanation: "White outflanks with Kf5 to secure key squares ahead of the d4-pawn.",
    moduleHref: "/courses/essential-endgame-studies/Essential_Endgame_Positions",
  },
  {
    id: "backrank",
    tag: "UPPER INTERMEDIATE · COMBINATIONS",
    title: "Back-Rank Strike",
    fen: "6k1/5ppp/8/8/8/8/1Q3PPP/4R1K1 w - - 0 1",
    solutionSan: "Qb8#",
    hintSquare: "b2",
    explanation: "Qb8# delivers an instant back-rank mate with Black's f7-g7-h7 pawns blocking escape.",
    moduleHref: "/courses/structured-fundamentals-1/Chapter01_Mating_motifs",
  },
];

function stripCheck(san: string): string {
  return san.replace(/[+#!?]+$/g, "");
}

export function HomePuzzleWidget() {
  const [idx, setIdx] = useState(0);
  const puzzle = WARMUP_PUZZLES[idx];

  const [fen, setFen] = useState(puzzle.fen);
  const [status, setStatus] = useState<"neutral" | "correct" | "wrong">("neutral");
  const [message, setMessage] = useState("Play the winning move directly on the board.");
  const [hintOn, setHintOn] = useState(false);
  const [lastMove, setLastMove] = useState<{ from: string; to: string } | null>(null);

  const selectPuzzle = (nextIdx: number) => {
    const p = WARMUP_PUZZLES[nextIdx];
    setIdx(nextIdx);
    setFen(p.fen);
    setStatus("neutral");
    setMessage("Play the winning move directly on the board.");
    setHintOn(false);
    setLastMove(null);
  };

  const handleMove = (move: { from: string; to: string; promotion?: string; san: string }) => {
    if (status === "correct") return;
    if (stripCheck(move.san) === stripCheck(puzzle.solutionSan)) {
      try {
        const b = new Chess(fen);
        const res = b.move({
          from: move.from,
          to: move.to,
          promotion: move.promotion as "q" | "r" | "b" | "n" | undefined,
        });
        if (res) {
          setFen(b.fen());
          setLastMove({ from: res.from, to: res.to });
        }
      } catch {
        // ignore
      }
      setStatus("correct");
      setHintOn(false);
      setMessage(`Solved! ${puzzle.explanation}`);
    } else {
      setStatus("wrong");
      setMessage(`Not ${move.san} — look for checks, forks, or decisive threats.`);
    }
  };

  const orientation = useMemo<"w" | "b">(
    () => (puzzle.fen.split(" ")[1] === "b" ? "b" : "w"),
    [puzzle.fen]
  );

  return (
    <div
      className="rounded-2xl border p-3.5 shadow-[var(--shadow-md)] sm:p-4"
      style={{
        backgroundColor: "var(--surface)",
        borderColor: "var(--border)",
      }}
    >
      <div className="mb-2.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5">
          <Sparkles className="h-3.5 w-3.5 text-[var(--blue)]" />
          <span className="font-mono-tech text-[11px] font-bold uppercase tracking-wider text-[var(--ink-900)]">
            Board Warm-Up
          </span>
        </div>

        <div className="flex items-center gap-1">
          {WARMUP_PUZZLES.map((p, i) => (
            <button
              key={p.id}
              type="button"
              onClick={() => selectPuzzle(i)}
              className={`font-mono-tech rounded border px-2 py-0.5 text-[10px] font-bold transition-colors ${
                i === idx
                  ? "border-[var(--ink-900)] bg-[var(--ink-900)] text-[var(--fg-inv)]"
                  : "border-[var(--border)] bg-[var(--elevated)] text-[var(--fg2)] hover:bg-[var(--hover)]"
              }`}
            >
              0{i + 1}
            </button>
          ))}
        </div>
      </div>

      <div className="mb-2 flex items-center justify-between gap-2">
        <span className="font-mono-tech text-xs font-bold text-[var(--ink-900)]">
          {puzzle.title}
        </span>
        <span className="meta-chip blue">{puzzle.tag.split("·")[0].trim()}</span>
      </div>

      <ChessBoard
        fen={fen}
        orientation={orientation}
        interactive={status !== "correct"}
        onMove={handleMove}
        lastMove={lastMove}
        csl={hintOn ? [{ square: puzzle.hintSquare, color: "Y" }] : []}
        feedbackState={status}
        maxSizePx={340}
      />

      <div
        className="mt-2.5 rounded-lg border px-2.5 py-2 text-[11.5px] leading-snug"
        style={{
          borderColor:
            status === "correct"
              ? "var(--green)"
              : status === "wrong"
                ? "var(--red)"
                : "var(--divider)",
          backgroundColor:
            status === "correct"
              ? "var(--green-soft)"
              : status === "wrong"
                ? "var(--red-soft)"
                : "var(--elevated)",
          color:
            status === "correct"
              ? "var(--green)"
              : status === "wrong"
                ? "var(--red)"
                : "var(--fg2)",
        }}
      >
        {message}
      </div>

      <div className="mt-2.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5">
          <button
            type="button"
            disabled={status === "correct"}
            onClick={() => setHintOn(true)}
            className="btn-secondary h-7 px-2 text-[11px] disabled:opacity-45"
          >
            <Lightbulb className="h-3 w-3" />
            Hint
          </button>
          <button
            type="button"
            onClick={() => selectPuzzle(idx)}
            className="btn-secondary h-7 px-2 text-[11px]"
          >
            <RotateCcw className="h-3 w-3" />
            Reset
          </button>
        </div>

        <Link
          href={puzzle.moduleHref}
          className="font-mono-tech text-[11px] font-bold text-[var(--blue)]"
        >
          Open Module -&gt;
        </Link>
      </div>
    </div>
  );
}
