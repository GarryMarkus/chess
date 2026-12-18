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
    }, 240);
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
      className="glass-panel rounded-2xl border p-3 sm:p-3.5"
      style={{
        borderColor: "var(--border)",
      }}
    >
      {/* Lesson Topic Heading & Exercise Switcher */}
      <div className="mb-1.5 flex items-start justify-between gap-2">
        <div className="min-w-0">
          <div className="flex flex-wrap items-center gap-1.5">
            <span className="meta-chip blue">{puzzle.levelLabel}</span>
            <Link
              href={puzzle.topicHref}
              className="font-mono-tech truncate text-[10.5px] font-bold uppercase tracking-wider text-[var(--fg2)] hover:text-[var(--ink-900)]"
            >
              {puzzle.courseTitle}
            </Link>
          </div>
          <h2 className="font-mono-tech mt-0.5 truncate text-sm font-bold text-[var(--ink-900)]">
            <Link
              href={puzzle.lessonHref}
              className="text-[var(--ink-900)] hover:underline"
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

      <ChessBoard
        fen={fen}
        orientation={puzzle.sideToMove}
        interactive={status !== "correct"}
        onMove={handleMove}
        lastMove={lastMove}
        csl={hintHighlight}
        feedbackState={status}
        maxSizePx={308}
      />

      <div
        className="mt-2 rounded-lg border px-2.5 py-1.5 text-[11px] leading-snug"
        style={{
          borderColor:
            status === "correct"
              ? "var(--border-strong)"
              : status === "wrong"
                ? "var(--border-strong)"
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

      <div className="mt-2 flex flex-wrap items-center justify-between gap-2">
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
          href={puzzle.lessonHref}
          className="btn-primary-dark h-7 px-2.5 text-[11px]"
        >
          <BookOpen className="h-3 w-3" />
          <span>Go to Lesson</span>
          <ArrowRight className="h-3 w-3" />
        </Link>
      </div>
    </div>
  );
}
