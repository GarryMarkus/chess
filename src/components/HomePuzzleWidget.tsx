"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import { Chess } from "chess.js";
import { ArrowRight, BookOpen, Lightbulb, RotateCcw } from "lucide-react";
import type { FeaturedLessonPosition } from "@/lib/types";
import { ChessBoard } from "./ChessBoard";

function stripCheck(san: string): string {
  return san.replace(/[+#!?]+$/g, "");
}

export function HomePuzzleWidget({
  positions,
}: {
  positions: FeaturedLessonPosition[];
}) {
  const [idx, setIdx] = useState(0);
  const puzzle = positions[idx];

  const [fen, setFen] = useState(puzzle?.fen || "");
  const [playedSans, setPlayedSans] = useState<string[]>([]);
  const [status, setStatus] = useState<"neutral" | "correct" | "wrong">("neutral");
  const [message, setMessage] = useState(
    puzzle?.prompt || "Play the winning move on the board."
  );
  const [hintOn, setHintOn] = useState(false);
  const [lastMove, setLastMove] = useState<{ from: string; to: string } | null>(
    null
  );
  const [wrongMoveCount, setWrongMoveCount] = useState(0);

  const selectPuzzle = (nextIdx: number) => {
    const p = positions[nextIdx];
    if (!p) return;
    setIdx(nextIdx);
    setFen(p.fen);
    setPlayedSans([]);
    setStatus("neutral");
    setMessage(p.prompt);
    setHintOn(false);
    setLastMove(null);
  };

  useEffect(() => {
    if (!puzzle) return;
    setFen(puzzle.fen);
    setPlayedSans([]);
    setStatus("neutral");
    setMessage(puzzle.prompt);
    setHintOn(false);
    setLastMove(null);
  }, [puzzle]);

  if (!puzzle) return null;

  const handleMove = (move: {
    from: string;
    to: string;
    promotion?: string;
    san: string;
  }) => {
    if (status === "correct") return;

    const stepIdx = playedSans.length;
    const matchingLines = puzzle.acceptedLines.filter((line) => {
      if (stepIdx >= line.length) return false;
      const prefixOk = playedSans.every(
        (prev, i) => stripCheck(line[i]) === stripCheck(prev)
      );
      return prefixOk && stripCheck(line[stepIdx]) === stripCheck(move.san);
    });

    if (matchingLines.length === 0) {
      setStatus("wrong");
      setWrongMoveCount((c) => c + 1);
      setMessage(`Not ${move.san} — inspect the tactical motif and try again.`);
      return;
    }

    const board = new Chess(fen);
    const played = board.move({
      from: move.from,
      to: move.to,
      promotion: move.promotion as "q" | "r" | "b" | "n" | undefined,
    });
    if (!played) return;

    const nextSans = [...playedSans, played.san];
    setFen(board.fen());
    setLastMove({ from: played.from, to: played.to });
    setHintOn(false);

    const chosenLine = matchingLines[0];
    if (nextSans.length >= chosenLine.length) {
      setPlayedSans(nextSans);
      setStatus("correct");
      setMessage(`Solved (${chosenLine.join(" ")})!`);
      return;
    }

    const replySan = chosenLine[nextSans.length];
    setPlayedSans(nextSans);
    setStatus("neutral");
    setMessage(`Good move (${played.san})! Opponent responds...`);

    window.setTimeout(() => {
      try {
        const replyBoard = new Chess(board.fen());
        const replyObj = replyBoard.move(replySan);
        if (!replyObj) return;
        const afterReply = [...nextSans, replyObj.san];
        setFen(replyBoard.fen());
        setLastMove({ from: replyObj.from, to: replyObj.to });
        setPlayedSans(afterReply);

        if (afterReply.length >= chosenLine.length) {
          setStatus("correct");
          setMessage(`Solved (${chosenLine.join(" ")})!`);
        } else {
          setMessage(
            `Continue for ${replyBoard.turn() === "w" ? "White" : "Black"}.`
          );
        }
      } catch {
        // ignore if switched away
      }
    }, 460);
  };

  let hintHighlight: { square: string; color: "Y" }[] = [];
  if (hintOn) {
    const line = puzzle.acceptedLines[0] || [];
    const nextSan = line[playedSans.length];
    if (nextSan) {
      try {
        const b = new Chess(fen);
        const mv = b.move(nextSan);
        if (mv) hintHighlight = [{ square: mv.from, color: "Y" }];
      } catch {
        // ignore
      }
    }
  }

  return (
    <div
      className="glass-panel mx-auto w-full max-w-[396px] overflow-hidden rounded-2xl border p-3.5 sm:p-4"
      style={{
        borderColor: "var(--border)",
      }}
    >
      {/* Clean Lesson Heading & Exercise Switcher (No Clutter Pills) */}
      <div className="mb-2.5 flex items-start justify-between gap-2">
        <div className="min-w-0">
          <h2 className="font-mono-tech truncate text-sm font-bold text-[var(--ink-900)]">
            <Link
              href={puzzle.lessonHref}
              className="text-[var(--ink-900)] hover:text-[var(--blue)] hover:underline"
            >
              {puzzle.moduleTitle}
            </Link>
          </h2>
          <p className="font-mono-tech truncate text-[11px] text-[var(--fg3)]">
            {puzzle.exerciseTitle}
          </p>
        </div>

        <div className="flex shrink-0 items-center gap-1">
          {positions.map((p, i) => (
            <button
              key={p.id}
              type="button"
              onClick={() => selectPuzzle(i)}
              aria-label={`Lesson preview ${i + 1}: ${p.moduleTitle}`}
              className={`font-mono-tech rounded border px-1.5 py-0.5 text-[10px] font-bold transition-colors ${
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

      {/* Interactive Walnut Chessboard */}
      <ChessBoard
        fen={fen}
        orientation={puzzle.sideToMove}
        interactive={status !== "correct"}
        onMove={handleMove}
        lastMove={lastMove}
        csl={hintHighlight}
        feedbackState={status}
        wrongMoveCount={wrongMoveCount}
        maxSizePx={364}
      />

      {/* Slim Feedback Line */}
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
          color: "var(--fg1)",
        }}
      >
        {message}
      </div>

      {/* Controls */}
      <div className="mt-2.5 flex items-center justify-between gap-2">
        <div className="flex items-center gap-1.5">
          <button
            type="button"
            disabled={status === "correct"}
            onClick={() => setHintOn(true)}
            className="btn-secondary h-8 px-2.5 text-xs disabled:opacity-45"
          >
            <Lightbulb className="h-3.5 w-3.5" />
            Hint
          </button>
          <button
            type="button"
            onClick={() => selectPuzzle(idx)}
            className="btn-secondary h-8 px-2.5 text-xs"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Reset
          </button>
        </div>

        <Link
          href={puzzle.lessonHref}
          className="btn-primary-dark h-8 px-3 text-xs"
        >
          <BookOpen className="h-3.5 w-3.5" />
          <span>Go to Lesson</span>
          <ArrowRight className="h-3.5 w-3.5" />
        </Link>
      </div>
    </div>
  );
}
