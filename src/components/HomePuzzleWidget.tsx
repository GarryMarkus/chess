"use client";

import React, { useEffect, useState } from "react";
import Link from "next/link";
import { Chess } from "chess.js";
import { ArrowRight, ChevronRight } from "lucide-react";
import type { FeaturedLessonPosition } from "@/lib/types";
import { ChessBoard } from "./ChessBoard";

function stripCheck(san: string): string {
  return san.replace(/[+#!?]+$/g, "");
}

function shortChapterLabel(title: string): string {
  return title.replace(/^Chapter\s+\d+\s*:\s*/i, "").trim() || title;
}

function formatMovePairs(sans: string[], startTurn: "w" | "b"): string {
  if (sans.length === 0) return startTurn === "w" ? "1. ..." : "1... ...";
  const parts: string[] = [];
  let moveNum = 1;
  let i = 0;

  if (startTurn === "b") {
    parts.push(`${moveNum}... ${sans[0]}`);
    i = 1;
    moveNum += 1;
  }

  while (i < sans.length) {
    const white = sans[i];
    const black = sans[i + 1];
    parts.push(black ? `${moveNum}. ${white} ${black}` : `${moveNum}. ${white}`);
    i += 2;
    moveNum += 1;
  }

  return parts.join("  ");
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
      setMessage(`Solved — ${chosenLine.join(" ")}.`);
      return;
    }

    const replySan = chosenLine[nextSans.length];
    setPlayedSans(nextSans);
    setStatus("neutral");
    setMessage(`Good move (${played.san})! Waiting for reply...`);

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
          setMessage(`Solved — ${chosenLine.join(" ")}.`);
        } else {
          setMessage(
            `Continue for ${replyBoard.turn() === "w" ? "White" : "Black"}.`
          );
        }
      } catch {
        // ignore if switched away
      }
    }, 700);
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

  const sideLabel = puzzle.sideToMove === "w" ? "White to move" : "Black to move";
  const displayMessage = message.replace(/\b(White|Black)\s+to\s+move\.\s*/gi, "").trim();
  const promptColor =
    status === "correct"
      ? "var(--green)"
      : status === "wrong"
        ? "var(--red)"
        : "var(--fg-body)";

  return (
    <section className="hero-triptych" aria-label="Interactive chess puzzle preview">
      {/* Left Wing: 01 / Positions (matches py-aiml 01 / LESSONS) */}
      <aside className="hero-triptych-wing" aria-label="Featured lesson positions">
        <div className="hero-wing-label">
          <span className="hero-wing-num">01</span>
          <span className="hero-wing-sep">/</span>
          <span>POSITIONS</span>
        </div>

        <div className="hero-index-list" role="tablist" aria-label="Preview positions">
          {positions.map((p, i) => {
            const active = i === idx;
            return (
              <button
                key={p.id}
                type="button"
                role="tab"
                aria-selected={active}
                onClick={() => selectPuzzle(i)}
                className={`hero-index-row${active ? " is-active" : ""}`}
              >
                <span className="hero-index-num">{String(i + 1).padStart(2, "0")}</span>
                <span className="hero-index-body">
                  <span className="hero-index-title">
                    {shortChapterLabel(p.moduleTitle)}
                  </span>
                  <span className="hero-index-meta">
                    <span
                      className={`hero-turn-swatch${p.sideToMove === "w" ? " is-white" : " is-black"}`}
                      aria-hidden="true"
                    />
                    {p.sideToMove === "w" ? "White" : "Black"} to move
                  </span>
                </span>
                {active && (
                  <ChevronRight className="hero-index-arrow" aria-hidden="true" />
                )}
              </button>
            );
          })}
        </div>

        <p className="hero-index-tip">
          Select any position to move pieces directly on the board and verify tactics.
        </p>
      </aside>

      {/* Center Stage: Sculpted Gallery Chessboard (matches py-aiml wb-stage) */}
      <div className="hero-triptych-board">
        <div className="hero-stage-card">
          <div className="hero-board-frame">
            <div className="hero-board-inner">
              <ChessBoard
                fen={fen}
                orientation={puzzle.sideToMove}
                interactive={status !== "correct"}
                onMove={handleMove}
                lastMove={lastMove}
                csl={hintHighlight}
                feedbackState={status}
                wrongMoveCount={wrongMoveCount}
                maxSizePx={416}
              />
            </div>
          </div>
        </div>
      </div>

      {/* Right Wing: 02 / Scoresheet & Actions (matches py-aiml 02 / QUICK CHECK) */}
      <aside className="hero-triptych-wing" aria-label="Active position details">
        <div className="hero-wing-label">
          <span className="hero-wing-num">02</span>
          <span className="hero-wing-sep">/</span>
          <span>SCORESHEET</span>
        </div>

        <div className="hero-right-body">
          <div className="hero-ledger-head">
            <h2>
              <Link href={puzzle.lessonHref}>{puzzle.moduleTitle}</Link>
            </h2>
            <p className="hero-ledger-side">
              <span
                className={`hero-turn-swatch${puzzle.sideToMove === "w" ? " is-white" : " is-black"}`}
                aria-hidden="true"
              />
              <span>{sideLabel}</span>
            </p>
          </div>

          <p className="hero-ledger-prompt" style={{ color: promptColor }}>
            {displayMessage}
          </p>

          <div className="hero-scoresheet-line" aria-live="polite">
            <span className="hero-scoresheet-tag">LINE</span>
            <span className="hero-scoresheet-moves">
              {formatMovePairs(playedSans, puzzle.sideToMove)}
            </span>
          </div>
        </div>

        <div className="hero-ledger-actions">
          <div className="hero-btn-pair">
            <button
              type="button"
              disabled={status === "correct"}
              onClick={() => setHintOn(true)}
              className="hero-ctrl-btn"
            >
              Hint
            </button>
            <button
              type="button"
              onClick={() => selectPuzzle(idx)}
              className="hero-ctrl-btn"
            >
              Reset
            </button>
          </div>

          <Link href={puzzle.lessonHref} className="hero-lesson-btn">
            <span>Open Lesson</span>
            <ArrowRight className="hero-lesson-arrow h-3.5 w-3.5 shrink-0" />
          </Link>
        </div>
      </aside>
    </section>
  );
}
