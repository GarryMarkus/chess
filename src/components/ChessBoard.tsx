"use client";

import React, { useMemo, useState } from "react";
import { Chess, Square } from "chess.js";
import { assetUrl } from "@/lib/assets";
import type { ArrowAnnotation, AnnotationColor, SquareHighlight } from "@/lib/types";
import { ChessPiece } from "./ChessPieces";

const FILES = ["a", "b", "c", "d", "e", "f", "g", "h"] as const;
const RANKS = ["8", "7", "6", "5", "4", "3", "2", "1"] as const;

const HIGHLIGHT_FILL: Record<AnnotationColor, string> = {
  G: "rgba(255, 255, 255, 0.34)",
  R: "rgba(18, 18, 18, 0.42)",
  Y: "rgba(212, 212, 212, 0.38)",
  B: "rgba(82, 82, 82, 0.38)",
};

const ARROW_STROKE: Record<AnnotationColor, string> = {
  G: "rgba(250, 250, 250, 0.9)",
  R: "rgba(23, 23, 23, 0.88)",
  Y: "rgba(212, 212, 212, 0.9)",
  B: "rgba(115, 115, 115, 0.9)",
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
  maxSizePx?: number;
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
  maxSizePx = 680,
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
      // ignore invalid square selection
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

  const frameRingClass =
    feedbackState === "correct"
      ? "ring-2 ring-white"
      : feedbackState === "wrong"
        ? "ring-2 ring-neutral-400"
        : "ring-1 ring-[#3d3d3d]";

  return (
    <div
      className="relative mx-auto w-full select-none"
      style={{ maxWidth: `${maxSizePx}px` }}
    >
      {/* Monochrome obsidian board frame matching board_grayscale_bordered.png (35/870 = 4.02% border) */}
      <div
        className={`relative aspect-square w-full overflow-hidden rounded-lg p-[4.2%] shadow-[var(--shadow-md)] transition-all ${frameRingClass}`}
        style={{ backgroundColor: "#141414" }}
      >
        {/* Rank coordinates on left charcoal border */}
        <div
          aria-hidden="true"
          className="font-mono-tech pointer-events-none absolute bottom-[4.2%] left-0 top-[4.2%] grid w-[4.2%] grid-rows-8 items-center text-center text-[10px] font-bold leading-none sm:text-[11px]"
          style={{ color: "#e5e5e5" }}
        >
          {orderedRanks.map((rank) => (
            <span key={rank}>{rank}</span>
          ))}
        </div>

        {/* File coordinates on bottom charcoal border */}
        <div
          aria-hidden="true"
          className="font-mono-tech pointer-events-none absolute bottom-0 left-[4.2%] right-[4.2%] grid h-[4.2%] grid-cols-8 items-center text-center text-[10px] font-bold leading-none sm:text-[11px]"
          style={{ color: "#e5e5e5" }}
        >
          {orderedFiles.map((file) => (
            <span key={file}>{file}</span>
          ))}
        </div>

        {/* Inner 800x800 monochrome playing surface from board_grayscale_bordered.png */}
        <div
          className="relative h-full w-full overflow-hidden bg-cover bg-center"
          style={{
            backgroundImage: `url("${assetUrl("/chess/board_grayscale_inner.png")}")`,
          }}
        >
          <div className="grid h-full w-full grid-cols-8 grid-rows-8">
            {orderedRanks.map((rank) =>
              orderedFiles.map((file) => {
                const sq = `${file}${rank}`;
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
                    className={`relative flex items-center justify-center bg-transparent p-0 focus:outline-none ${
                      interactive ? "cursor-pointer" : "cursor-default"
                    }`}
                  >
                    {/* Last move bright monochrome wash */}
                    {isLast && (
                      <span
                        className="pointer-events-none absolute inset-0"
                        style={{ backgroundColor: "rgba(255, 255, 255, 0.28)" }}
                      />
                    )}

                    {/* Selected square monochrome frame overlay */}
                    {isSelected && (
                      <span
                        className="pointer-events-none absolute inset-0 ring-2 ring-inset"
                        style={{
                          backgroundColor: "rgba(0, 0, 0, 0.34)",
                          borderColor: "#ffffff",
                        }}
                      />
                    )}

                    {/* PGN [%csl] highlight */}
                    {cslMark && (
                      <span
                        className="pointer-events-none absolute inset-0"
                        style={{ backgroundColor: HIGHLIGHT_FILL[cslMark.color] }}
                      />
                    )}

                    {/* Balanced midpoint piece-to-square coverage (95% container over sprite padding) */}
                    {piece && (
                      <div className="pointer-events-none relative z-10 h-[95%] w-[95%]">
                        <ChessPiece type={piece.type} color={piece.color} />
                      </div>
                    )}

                    {/* Legal move indicator harmonized with monochrome B&W board */}
                    {isLegalTarget && !isCaptureTarget && (
                      <span
                        className="pointer-events-none relative z-20 h-3 w-3 rounded-full ring-2 ring-white/80"
                        style={{ backgroundColor: "rgba(15, 15, 15, 0.72)" }}
                      />
                    )}
                    {isLegalTarget && isCaptureTarget && (
                      <span
                        className="pointer-events-none absolute inset-1 z-20 rounded-full border-[3px]"
                        style={{ borderColor: "rgba(15, 15, 15, 0.8)" }}
                      />
                    )}
                  </button>
                );
              })
            )}
          </div>

          {/* SVG Arrow Overlay aligned precisely to the inner 8x8 surface */}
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

          {/* Pawn Promotion Picker using repository piece sprites */}
          {pendingPromotion && (
            <div className="absolute inset-0 z-30 flex items-center justify-center bg-black/50 backdrop-blur-[1px]">
              <div
                className="flex gap-2 rounded-lg border p-3 shadow-lg"
                style={{
                  backgroundColor: "var(--surface)",
                  borderColor: "var(--border-strong)",
                }}
              >
                {(["q", "r", "b", "n"] as const).map((promo) => (
                  <button
                    key={promo}
                    type="button"
                    onClick={() => completePromotion(promo)}
                    className="btn-secondary h-14 w-14 rounded-md p-1.5"
                    style={{ backgroundColor: "#d4d4d4" }}
                  >
                    <ChessPiece type={promo} color={pendingPromotion.color} />
                  </button>
                ))}
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}
