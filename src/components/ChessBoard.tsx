"use client";

import React, { useMemo, useState } from "react";
import { Chess, Square } from "chess.js";
import type { ArrowAnnotation, AnnotationColor, SquareHighlight } from "@/lib/types";
import { ChessPiece } from "./ChessPieces";

const FILES = ["a", "b", "c", "d", "e", "f", "g", "h"] as const;
const RANKS = ["8", "7", "6", "5", "4", "3", "2", "1"] as const;

const HIGHLIGHT_FILL: Record<AnnotationColor, string> = {
  G: "rgba(34, 197, 94, 0.34)",
  R: "rgba(239, 68, 68, 0.34)",
  Y: "rgba(234, 179, 8, 0.36)",
  B: "rgba(59, 130, 246, 0.34)",
};

const ARROW_STROKE: Record<AnnotationColor, string> = {
  G: "rgba(22, 163, 74, 0.84)",
  R: "rgba(220, 38, 38, 0.84)",
  Y: "rgba(202, 138, 4, 0.88)",
  B: "rgba(37, 99, 235, 0.84)",
};

interface ChessBoardProps {
  fen: string;
  orientation?: "w" | "b";
  interactive?: boolean;
  onMove?: (move: { from: string; to: string; promotion?: string; san: string }) => void;
  lastMove?: { from: string; to: string } | null;
  csl?: SquareHighlight[];
  cal?: ArrowAnnotation[];
  feedbackState?: "neutral" | "correct" | "wrong";
}

function squareToViewCoords(sq: string, orientation: "w" | "b"): { x: number; y: number } {
  const fileIdx = FILES.indexOf(sq[0] as (typeof FILES)[number]);
  const rankIdx = RANKS.indexOf(sq[1] as (typeof RANKS)[number]);
  const col = orientation === "w" ? fileIdx : 7 - fileIdx;
  const row = orientation === "w" ? rankIdx : 7 - rankIdx;
  return { x: col * 100 + 50, y: row * 100 + 50 };
}

export function ChessBoard({
  fen,
  orientation = "w",
  interactive = false,
  onMove,
  lastMove = null,
  csl = [],
  cal = [],
  feedbackState = "neutral",
}: ChessBoardProps) {
  const [selectedSquare, setSelectedSquare] = useState<string | null>(null);
  const [pendingPromotion, setPendingPromotion] = useState<{
    from: string;
    to: string;
    color: "w" | "b";
  } | null>(null);

  const chess = useMemo(() => {
    try {
      return new Chess(fen);
    } catch {
      return new Chess();
    }
  }, [fen]);

  const legalTargets = useMemo(() => {
    if (!interactive || !selectedSquare) return new Map<string, boolean>();
    const map = new Map<string, boolean>();
    try {
      const moves = chess.moves({ square: selectedSquare as Square, verbose: true });
      for (const m of moves) {
        map.set(m.to, Boolean(m.captured));
      }
    } catch {
      // ignore
    }
    return map;
  }, [chess, interactive, selectedSquare]);

  const orderedRanks = orientation === "w" ? RANKS : [...RANKS].reverse();
  const orderedFiles = orientation === "w" ? FILES : [...FILES].reverse();

  const handleSquareClick = (sq: string) => {
    if (!interactive || !onMove) return;

    if (selectedSquare && selectedSquare !== sq) {
      const candidateMoves = chess
        .moves({ square: selectedSquare as Square, verbose: true })
        .filter((m) => m.to === sq);

      if (candidateMoves.length > 0) {
        const hasPromotion = candidateMoves.some((m) => Boolean(m.promotion));
        if (hasPromotion) {
          setPendingPromotion({
            from: selectedSquare,
            to: sq,
            color: chess.turn(),
          });
          setSelectedSquare(null);
          return;
        }
        const m = candidateMoves[0];
        setSelectedSquare(null);
        onMove({ from: m.from, to: m.to, san: m.san });
        return;
      }
    }

    const piece = chess.get(sq as Square);
    if (piece && piece.color === chess.turn()) {
      setSelectedSquare((prev) => (prev === sq ? null : sq));
    } else {
      setSelectedSquare(null);
    }
  };

  const completePromotion = (promo: "q" | "r" | "b" | "n") => {
    if (!pendingPromotion || !onMove) return;
    const { from, to } = pendingPromotion;
    const match = chess
      .moves({ square: from as Square, verbose: true })
      .find((m) => m.to === to && m.promotion === promo);
    setPendingPromotion(null);
    if (match) {
      onMove({ from: match.from, to: match.to, promotion: promo, san: match.san });
    }
  };

  const borderClass =
    feedbackState === "correct"
      ? "ring-2 ring-[var(--ga-success)] border-[var(--ga-success)]"
      : feedbackState === "wrong"
        ? "ring-2 ring-[var(--ga-danger)] border-[var(--ga-danger)]"
        : "border-[var(--ga-border-strong)]";

  return (
    <div className="relative w-full max-w-[460px] select-none">
      <div
        className={`relative aspect-square w-full overflow-hidden rounded-lg border shadow-sm transition-all ${borderClass}`}
      >
        <div className="grid h-full w-full grid-cols-8 grid-rows-8">
          {orderedRanks.map((rank, rIdx) =>
            orderedFiles.map((file, cIdx) => {
              const sq = `${file}${rank}`;
              const fileIdx = FILES.indexOf(file);
              const rankNum = parseInt(rank, 10);
              const isLight = (fileIdx + rankNum) % 2 === 1;
              const piece = chess.get(sq as Square);
              const isSelected = selectedSquare === sq;
              const isLast =
                lastMove && (lastMove.from === sq || lastMove.to === sq);
              const cslMark = csl.find((h) => h.square === sq);
              const isLegalTarget = legalTargets.has(sq);
              const isCaptureTarget = legalTargets.get(sq) === true;

              return (
                <button
                  key={sq}
                  type="button"
                  onClick={() => handleSquareClick(sq)}
                  aria-label={`Square ${sq}`}
                  className={`relative flex items-center justify-center p-0.5 focus:outline-none ${
                    interactive ? "cursor-pointer" : "cursor-default"
                  }`}
                  style={{
                    backgroundColor: isLight ? "#edeff2" : "#9aa4b2",
                  }}
                >
                  {/* Last move highlight */}
                  {isLast && (
                    <span
                      className="pointer-events-none absolute inset-0"
                      style={{ backgroundColor: "rgba(250, 204, 21, 0.34)" }}
                    />
                  )}

                  {/* Selected square highlight */}
                  {isSelected && (
                    <span
                      className="pointer-events-none absolute inset-0"
                      style={{ backgroundColor: "rgba(16, 98, 254, 0.36)" }}
                    />
                  )}

                  {/* PGN [%csl] highlight */}
                  {cslMark && (
                    <span
                      className="pointer-events-none absolute inset-0"
                      style={{ backgroundColor: HIGHLIGHT_FILL[cslMark.color] }}
                    />
                  )}

                  {/* Rank coordinate on left column */}
                  {cIdx === 0 && (
                    <span
                      className="font-mono-tech pointer-events-none absolute left-1 top-0.5 text-[9px] font-semibold leading-none opacity-75"
                      style={{ color: isLight ? "#4b5563" : "#f8fafc" }}
                    >
                      {rank}
                    </span>
                  )}

                  {/* File coordinate on bottom row */}
                  {rIdx === 7 && (
                    <span
                      className="font-mono-tech pointer-events-none absolute bottom-0.5 right-1 text-[9px] font-semibold leading-none opacity-75"
                      style={{ color: isLight ? "#4b5563" : "#f8fafc" }}
                    >
                      {file}
                    </span>
                  )}

                  {/* Chess piece SVG */}
                  {piece && (
                    <div className="relative z-10 h-[86%] w-[86%]">
                      <ChessPiece type={piece.type} color={piece.color} />
                    </div>
                  )}

                  {/* Legal move indicator */}
                  {isLegalTarget && !isCaptureTarget && (
                    <span
                      className="pointer-events-none relative z-20 h-3 w-3 rounded-full"
                      style={{ backgroundColor: "rgba(16, 98, 254, 0.45)" }}
                    />
                  )}
                  {isLegalTarget && isCaptureTarget && (
                    <span
                      className="pointer-events-none absolute inset-1 z-20 rounded-full border-[3px]"
                      style={{ borderColor: "rgba(16, 98, 254, 0.55)" }}
                    />
                  )}
                </button>
              );
            })
          )}
        </div>

        {/* SVG Arrow Overlay for [%cal ...] directives */}
        {cal.length > 0 && (
          <svg
            viewBox="0 0 800 800"
            className="pointer-events-none absolute inset-0 z-20 h-full w-full"
          >
            <defs>
              {(["G", "R", "Y", "B"] as AnnotationColor[]).map((c) => (
                <marker
                  key={c}
                  id={`arrow-${c}`}
                  markerWidth="4"
                  markerHeight="4"
                  refX="2.5"
                  refY="2"
                  orient="auto"
                >
                  <polygon points="0 0, 4 2, 0 4" fill={ARROW_STROKE[c]} />
                </marker>
              ))}
            </defs>
            {cal.map((arr, idx) => {
              const p1 = squareToViewCoords(arr.from, orientation);
              const p2 = squareToViewCoords(arr.to, orientation);
              const dx = p2.x - p1.x;
              const dy = p2.y - p1.y;
              const len = Math.hypot(dx, dy) || 1;
              const ux = dx / len;
              const uy = dy / len;
              const startX = p1.x + ux * 16;
              const startY = p1.y + uy * 16;
              const endX = p2.x - ux * 20;
              const endY = p2.y - uy * 20;
              return (
                <line
                  key={`${arr.from}-${arr.to}-${idx}`}
                  x1={startX}
                  y1={startY}
                  x2={endX}
                  y2={endY}
                  stroke={ARROW_STROKE[arr.color]}
                  strokeWidth="13"
                  strokeLinecap="round"
                  markerEnd={`url(#arrow-${arr.color})`}
                />
              );
            })}
          </svg>
        )}

        {/* Pawn Promotion Picker */}
        {pendingPromotion && (
          <div className="absolute inset-0 z-30 flex items-center justify-center bg-black/50 backdrop-blur-[1px]">
            <div
              className="fanout-card flex gap-2 rounded-lg p-3"
              style={{ backgroundColor: "var(--ga-surface)" }}
            >
              {(["q", "r", "b", "n"] as const).map((promo) => (
                <button
                  key={promo}
                  type="button"
                  onClick={() => completePromotion(promo)}
                  className="fanout-btn-secondary h-14 w-14 rounded-md p-2"
                >
                  <ChessPiece type={promo} color={pendingPromotion.color} />
                </button>
              ))}
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
