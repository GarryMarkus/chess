"use client";

import React, { useCallback, useEffect, useId, useMemo, useRef, useState } from "react";
import { Chess, PieceSymbol, Square } from "chess.js";
import { assetUrl } from "@/lib/assets";
import type { ArrowAnnotation, AnnotationColor, SquareHighlight } from "@/lib/types";
import { ChessPiece } from "./ChessPieces";

const FILES = ["a", "b", "c", "d", "e", "f", "g", "h"] as const;
const RANKS = ["8", "7", "6", "5", "4", "3", "2", "1"] as const;

const HIGHLIGHT_FILL: Record<AnnotationColor, string> = {
  G: "rgba(34, 197, 94, 0.36)",
  R: "rgba(239, 68, 68, 0.38)",
  Y: "rgba(234, 179, 8, 0.4)",
  B: "rgba(59, 130, 246, 0.36)",
};

const ARROW_STROKE: Record<AnnotationColor, string> = {
  G: "rgba(34, 197, 94, 0.88)",
  R: "rgba(239, 68, 68, 0.88)",
  Y: "rgba(234, 179, 8, 0.9)",
  B: "rgba(59, 130, 246, 0.88)",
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
  wrongMoveCount?: number;
  maxSizePx?: number;
}

interface RawPiece {
  sq: string;
  type: PieceSymbol;
  color: "w" | "b";
}

interface TrackedPiece extends RawPiece {
  id: number;
}

function sqToColRow(sq: string, orientation: "w" | "b"): { col: number; row: number } {
  const fileIdx = FILES.indexOf(sq[0] as (typeof FILES)[number]);
  const rankIdx = RANKS.indexOf(sq[1] as (typeof RANKS)[number]);
  const col = orientation === "w" ? fileIdx : 7 - fileIdx;
  const row = orientation === "w" ? rankIdx : 7 - rankIdx;
  return { col, row };
}

function squareToViewCoords(sq: string, orientation: "w" | "b"): { x: number; y: number } {
  const { col, row } = sqToColRow(sq, orientation);
  return { x: col * 100 + 50, y: row * 100 + 50 };
}

function resolveDrawColor(e: {
  shiftKey: boolean;
  altKey: boolean;
  ctrlKey: boolean;
  metaKey: boolean;
}): AnnotationColor {
  if (e.shiftKey) return "R";
  if (e.altKey) return "B";
  if (e.ctrlKey || e.metaKey) return "Y";
  return "G";
}

function isKnightJump(from: string, to: string): boolean {
  const df = Math.abs(
    FILES.indexOf(from[0] as (typeof FILES)[number]) -
      FILES.indexOf(to[0] as (typeof FILES)[number])
  );
  const dr = Math.abs(
    RANKS.indexOf(from[1] as (typeof RANKS)[number]) -
      RANKS.indexOf(to[1] as (typeof RANKS)[number])
  );
  return (df === 1 && dr === 2) || (df === 2 && dr === 1);
}

function buildArrowShape(
  from: string,
  to: string,
  orientation: "w" | "b"
): { kind: "line"; x1: number; y1: number; x2: number; y2: number } | { kind: "path"; d: string } {
  const p1 = squareToViewCoords(from, orientation);
  const p2 = squareToViewCoords(to, orientation);

  if (isKnightJump(from, to)) {
    const dx = p2.x - p1.x;
    const dy = p2.y - p1.y;
    const horizFirst = Math.abs(dx) > Math.abs(dy);
    const cornerX = horizFirst ? p2.x : p1.x;
    const cornerY = horizFirst ? p1.y : p2.y;
    const endDirX = Math.sign(p2.x - cornerX);
    const endDirY = Math.sign(p2.y - cornerY);
    const endX = p2.x - endDirX * 22;
    const endY = p2.y - endDirY * 22;
    return {
      kind: "path",
      d: `M ${p1.x} ${p1.y} L ${cornerX} ${cornerY} L ${endX} ${endY}`,
    };
  }

  const dx = p2.x - p1.x;
  const dy = p2.y - p1.y;
  const len = Math.hypot(dx, dy) || 1;
  const ux = dx / len;
  const uy = dy / len;
  return {
    kind: "line",
    x1: p1.x + ux * 16,
    y1: p1.y + uy * 16,
    x2: p2.x - ux * 20,
    y2: p2.y - uy * 20,
  };
}

function manhattanDist(sqA: string, sqB: string): number {
  const fa = FILES.indexOf(sqA[0] as (typeof FILES)[number]);
  const ra = RANKS.indexOf(sqA[1] as (typeof RANKS)[number]);
  const fb = FILES.indexOf(sqB[0] as (typeof FILES)[number]);
  const rb = RANKS.indexOf(sqB[1] as (typeof RANKS)[number]);
  return Math.abs(fa - fb) + Math.abs(ra - rb);
}

function extractPieces(fen: string): RawPiece[] {
  let chess: Chess;
  try {
    chess = new Chess(fen);
  } catch {
    chess = new Chess();
  }
  const out: RawPiece[] = [];
  for (const rank of RANKS) {
    for (const file of FILES) {
      const sq = `${file}${rank}` as Square;
      const piece = chess.get(sq);
      if (piece) {
        out.push({ sq, type: piece.type, color: piece.color });
      }
    }
  }
  return out;
}

/**
 * Matches pieces from the previous position to the next position so moving pieces
 * retain stable React keys and glide smoothly across the board via CSS transform.
 */
function reconcilePieces(
  prev: TrackedPiece[],
  nextRaw: RawPiece[],
  lastMove: { from: string; to: string } | null,
  nextIdRef: React.MutableRefObject<number>
): { pieces: TrackedPiece[]; captured: TrackedPiece[]; isJump: boolean } {
  const matchedPrev = new Set<number>();
  const matchedNext = new Set<number>();
  const result: TrackedPiece[] = new Array(nextRaw.length);

  // 1. Keep stationary pieces in place
  for (let ni = 0; ni < nextRaw.length; ni++) {
    const n = nextRaw[ni];
    const pi = prev.findIndex(
      (p, idx) =>
        !matchedPrev.has(idx) &&
        p.sq === n.sq &&
        p.type === n.type &&
        p.color === n.color
    );
    if (pi !== -1) {
      matchedPrev.add(pi);
      matchedNext.add(ni);
      result[ni] = { ...n, id: prev[pi].id };
    }
  }

  const unmatchedPrevIdxs = prev
    .map((_, idx) => idx)
    .filter((idx) => !matchedPrev.has(idx));
  const unmatchedNextIdxs = nextRaw
    .map((_, idx) => idx)
    .filter((idx) => !matchedNext.has(idx));

  // Large diffs (reset / new game / jumping multiple moves) snap without flying pieces
  const isJump = unmatchedPrevIdxs.length > 3 || unmatchedNextIdxs.length > 2;

  if (!isJump) {
    // 2. Honor explicit lastMove (covers standard moves, captures, and promotions)
    if (lastMove) {
      const pi = unmatchedPrevIdxs.find((idx) => prev[idx].sq === lastMove.from);
      const ni = unmatchedNextIdxs.find((idx) => nextRaw[idx].sq === lastMove.to);
      if (
        pi !== undefined &&
        ni !== undefined &&
        prev[pi].color === nextRaw[ni].color
      ) {
        matchedPrev.add(pi);
        matchedNext.add(ni);
        result[ni] = { ...nextRaw[ni], id: prev[pi].id };
      }
    }

    // 3. Match remaining identical pieces by closest distance (castling rook, backward step)
    for (const ni of unmatchedNextIdxs) {
      if (matchedNext.has(ni)) continue;
      const n = nextRaw[ni];
      let bestPi = -1;
      let bestDist = Infinity;
      for (const pi of unmatchedPrevIdxs) {
        if (matchedPrev.has(pi)) continue;
        const p = prev[pi];
        if (p.color !== n.color || p.type !== n.type) continue;
        const d = manhattanDist(p.sq, n.sq);
        if (d < bestDist) {
          bestDist = d;
          bestPi = pi;
        }
      }
      if (bestPi !== -1) {
        matchedPrev.add(bestPi);
        matchedNext.add(ni);
        result[ni] = { ...n, id: prev[bestPi].id };
      }
    }

    // 4. Match same-color promotion / un-promotion if stepping backward
    for (const ni of unmatchedNextIdxs) {
      if (matchedNext.has(ni)) continue;
      const n = nextRaw[ni];
      const pi = unmatchedPrevIdxs.find(
        (idx) => !matchedPrev.has(idx) && prev[idx].color === n.color
      );
      if (pi !== undefined) {
        matchedPrev.add(pi);
        matchedNext.add(ni);
        result[ni] = { ...n, id: prev[pi].id };
      }
    }
  }

  // Assign fresh IDs to any remaining newly appearing pieces
  for (let ni = 0; ni < nextRaw.length; ni++) {
    if (!matchedNext.has(ni)) {
      result[ni] = { ...nextRaw[ni], id: nextIdRef.current++ };
    }
  }

  const captured = isJump
    ? []
    : unmatchedPrevIdxs
        .filter((idx) => !matchedPrev.has(idx))
        .map((idx) => prev[idx]);

  return { pieces: result, captured, isJump };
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
  wrongMoveCount = 0,
  maxSizePx = 680,
}: ChessBoardProps) {
  const [selectedSquare, setSelectedSquare] = useState<string | null>(null);
  const [pendingPromotion, setPendingPromotion] = useState<{
    from: string;
    to: string;
    color: "w" | "b";
  } | null>(null);

  const nextIdRef = useRef(1);
  const prevOrientationRef = useRef(orientation);
  const lastFenRef = useRef(fen);
  const lastOrientationFenRef = useRef(fen);
  const lastMoveRef = useRef(lastMove);
  const ghostTimersRef = useRef<number[]>([]);
  const flipTimersRef = useRef<number[]>([]);
  const skipNextSlideRef = useRef(false);
  const suppressClickRef = useRef(false);
  lastMoveRef.current = lastMove;

  const [trackedPieces, setTrackedPieces] = useState<TrackedPiece[]>(() =>
    extractPieces(fen).map((p, idx) => ({ ...p, id: idx + 1 }))
  );
  const trackedPiecesRef = useRef<TrackedPiece[]>(trackedPieces);
  const [captureGhosts, setCaptureGhosts] = useState<TrackedPiece[]>([]);
  const [skipAnim, setSkipAnim] = useState(true);
  const [animNonce, setAnimNonce] = useState(0);
  const [shakeClass, setShakeClass] = useState(false);
  const [displayOrientation, setDisplayOrientation] = useState<"w" | "b">(orientation);
  const [flipPhase, setFlipPhase] = useState<"idle" | "out" | "prep" | "in">("idle");

  // User right-click drawn highlights and arrows (separate from PGN annotations)
  const arrowIdPrefix = useId().replace(/:/g, "");
  const surfaceRef = useRef<HTMLDivElement | null>(null);
  const [userHighlights, setUserHighlights] = useState<SquareHighlight[]>([]);
  const [userArrows, setUserArrows] = useState<ArrowAnnotation[]>([]);
  const [dragArrow, setDragArrow] = useState<{
    from: string;
    to: string;
    color: AnnotationColor;
  } | null>(null);
  const dragArrowRef = useRef<{
    from: string;
    to: string;
    color: AnnotationColor;
  } | null>(null);
  dragArrowRef.current = dragArrow;

  // Pointer drag-and-drop state for holding & moving pieces (works on mouse & touch)
  const [dragPiece, setDragPiece] = useState<{
    from: string;
    type: PieceSymbol;
    color: "w" | "b";
    x: number;
    y: number;
    overSq: string | null;
    active: boolean;
  } | null>(null);
  const dragPieceRef = useRef<{
    from: string;
    type: PieceSymbol;
    color: "w" | "b";
    startX: number;
    startY: number;
    x: number;
    y: number;
    overSq: string | null;
    active: boolean;
  } | null>(null);
  const interactiveRef = useRef(interactive);
  const onMoveRef = useRef(onMove);
  interactiveRef.current = interactive;
  onMoveRef.current = onMove;

  const getSquareAtPoint = useCallback(
    (clientX: number, clientY: number): string | null => {
      const el = surfaceRef.current;
      if (!el) return null;
      const rect = el.getBoundingClientRect();
      if (
        clientX < rect.left ||
        clientX >= rect.right ||
        clientY < rect.top ||
        clientY >= rect.bottom
      ) {
        return null;
      }
      const col = Math.floor(((clientX - rect.left) / rect.width) * 8);
      const row = Math.floor(((clientY - rect.top) / rect.height) * 8);
      const files = displayOrientation === "w" ? FILES : [...FILES].reverse();
      const ranks = displayOrientation === "w" ? RANKS : [...RANKS].reverse();
      if (col < 0 || col > 7 || row < 0 || row > 7) return null;
      return `${files[col]}${ranks[row]}`;
    },
    [displayOrientation]
  );

  const chess = useMemo(() => {
    try {
      return new Chess(fen);
    } catch {
      return new Chess();
    }
  }, [fen]);
  const chessRef = useRef(chess);
  chessRef.current = chess;

  // Finish or cancel right-click arrows AND left-pointer piece drags even outside the board
  useEffect(() => {
    const onPointerMove = (e: PointerEvent) => {
      if (dragArrowRef.current) {
        const sq = getSquareAtPoint(e.clientX, e.clientY);
        if (sq && sq !== dragArrowRef.current.to) {
          setDragArrow((prev) => (prev ? { ...prev, to: sq } : null));
        }
      }

      const dp = dragPieceRef.current;
      if (!dp) return;

      const el = surfaceRef.current;
      if (!el) return;
      const rect = el.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const dist = Math.hypot(e.clientX - dp.startX, e.clientY - dp.startY);
      const active = dp.active || dist > 5;
      const overSq = getSquareAtPoint(e.clientX, e.clientY);

      dp.x = x;
      dp.y = y;
      dp.active = active;
      dp.overSq = overSq;

      if (active) {
        setSelectedSquare(dp.from);
        setDragPiece({
          from: dp.from,
          type: dp.type,
          color: dp.color,
          x,
          y,
          overSq,
          active: true,
        });
      }
    };

    const onPointerUp = (e: PointerEvent) => {
      const dp = dragPieceRef.current;
      if (dp && e.button === 0) {
        dragPieceRef.current = null;
        if (dp.active) {
          const dropSq = getSquareAtPoint(e.clientX, e.clientY);
          setDragPiece(null);
          // Prevent the trailing synthetic click event from re-toggling the square
          suppressClickRef.current = true;
          window.setTimeout(() => {
            suppressClickRef.current = false;
          }, 0);

          if (dropSq && dropSq !== dp.from && interactiveRef.current && onMoveRef.current) {
            const currentChess = chessRef.current;
            const candidateMoves = currentChess
              .moves({ square: dp.from as Square, verbose: true })
              .filter((m) => m.to === dropSq);

            if (candidateMoves.length > 0) {
              const hasPromotion = candidateMoves.some((m) => Boolean(m.promotion));
              if (hasPromotion) {
                setPendingPromotion({
                  from: dp.from,
                  to: dropSq,
                  color: currentChess.turn(),
                });
                setSelectedSquare(null);
              } else {
                const m = candidateMoves[0];
                skipNextSlideRef.current = true;
                setSelectedSquare(null);
                onMoveRef.current({ from: m.from, to: m.to, san: m.san });
              }
            }
          }
          return;
        }
        setDragPiece(null);
      }

      const active = dragArrowRef.current;
      if (!active) return;
      const dropSq = getSquareAtPoint(e.clientX, e.clientY) || active.to;
      setDragArrow(null);

      if (e.button !== 2) return;

      if (dropSq === active.from) {
        // Toggle square highlight
        setUserHighlights((prev) => {
          const existing = prev.find((h) => h.square === dropSq);
          if (existing && existing.color === active.color) {
            return prev.filter((h) => h.square !== dropSq);
          }
          return [
            ...prev.filter((h) => h.square !== dropSq),
            { square: dropSq, color: active.color },
          ];
        });
      } else {
        // Toggle arrow from -> to
        setUserArrows((prev) => {
          const existing = prev.find(
            (a) => a.from === active.from && a.to === dropSq
          );
          if (existing && existing.color === active.color) {
            return prev.filter(
              (a) => !(a.from === active.from && a.to === dropSq)
            );
          }
          return [
            ...prev.filter((a) => !(a.from === active.from && a.to === dropSq)),
            { from: active.from, to: dropSq, color: active.color },
          ];
        });
      }
    };

    const onPointerCancel = () => {
      dragPieceRef.current = null;
      setDragPiece(null);
      setDragArrow(null);
    };

    window.addEventListener("pointermove", onPointerMove);
    window.addEventListener("pointerup", onPointerUp);
    window.addEventListener("pointercancel", onPointerCancel);
    return () => {
      window.removeEventListener("pointermove", onPointerMove);
      window.removeEventListener("pointerup", onPointerUp);
      window.removeEventListener("pointercancel", onPointerCancel);
    };
  }, [getSquareAtPoint]);

  // Clear square selection, drag state, and user drawings whenever position changes
  useEffect(() => {
    setSelectedSquare(null);
    setPendingPromotion(null);
    setUserHighlights([]);
    setUserArrows([]);
    setDragArrow(null);
    dragPieceRef.current = null;
    setDragPiece(null);
  }, [fen]);

  // Sync deterministic ID counter past initial render pieces
  useEffect(() => {
    if (nextIdRef.current === 1) {
      nextIdRef.current = trackedPiecesRef.current.length + 100;
    }
  }, []);

  // Clean up any pending capture ghost and flip timers on unmount
  useEffect(() => {
    const ghostTimers = ghostTimersRef.current;
    const flipTimers = flipTimersRef.current;
    return () => {
      for (const id of ghostTimers) window.clearTimeout(id);
      for (const id of flipTimers) window.clearTimeout(id);
    };
  }, []);

  // Reconcile piece positions smoothly on every FEN change
  useEffect(() => {
    if (fen === lastFenRef.current) return;
    lastFenRef.current = fen;

    const nextRaw = extractPieces(fen);
    const { pieces, captured, isJump } = reconcilePieces(
      trackedPiecesRef.current,
      nextRaw,
      lastMoveRef.current,
      nextIdRef
    );

    trackedPiecesRef.current = pieces;
    setTrackedPieces(pieces);
    const skipForDrop = skipNextSlideRef.current;
    skipNextSlideRef.current = false;
    setSkipAnim(isJump || skipForDrop);
    setAnimNonce((n) => n + 1);

    if (captured.length > 0) {
      const ghostBatch = captured.map((g) => ({
        ...g,
        id: nextIdRef.current++,
      }));
      setCaptureGhosts((prev) => [...prev, ...ghostBatch]);
      const batchIds = new Set(ghostBatch.map((g) => g.id));
      const timer = window.setTimeout(() => {
        setCaptureGhosts((prev) => prev.filter((g) => !batchIds.has(g.id)));
        ghostTimersRef.current = ghostTimersRef.current.filter((t) => t !== timer);
      }, 540);
      ghostTimersRef.current.push(timer);
    }
  }, [fen]);

  // Minimal opacity fade on pieces and coordinates while keeping the wood board still
  useEffect(() => {
    if (prevOrientationRef.current === orientation) {
      lastOrientationFenRef.current = fen;
      return;
    }

    const prevFenForOrient = lastOrientationFenRef.current;
    prevOrientationRef.current = orientation;
    lastOrientationFenRef.current = fen;

    for (const id of flipTimersRef.current) window.clearTimeout(id);
    flipTimersRef.current = [];

    const reducedMotion =
      typeof window !== "undefined" &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const isPositionChange = fen !== prevFenForOrient;

    if (reducedMotion || isPositionChange) {
      setSkipAnim(true);
      setDisplayOrientation(orientation);
      setFlipPhase("idle");
      const raf = window.requestAnimationFrame(() => setSkipAnim(false));
      return () => window.cancelAnimationFrame(raf);
    }

    setFlipPhase("out");

    const swapTimer = window.setTimeout(() => {
      setSkipAnim(true);
      setDisplayOrientation(orientation);
      setFlipPhase("prep");

      const enterTimer = window.setTimeout(() => {
        setFlipPhase("in");
        const settleTimer = window.setTimeout(() => {
          setFlipPhase("idle");
          setSkipAnim(false);
        }, 190);
        flipTimersRef.current.push(settleTimer);
      }, 16);
      flipTimersRef.current.push(enterTimer);
    }, 105);

    flipTimersRef.current.push(swapTimer);
  }, [orientation, fen]);

  // Brief shake animation on wrong move attempts
  useEffect(() => {
    if (feedbackState !== "wrong") {
      setShakeClass(false);
      return;
    }
    setShakeClass(false);
    const raf = window.requestAnimationFrame(() => {
      setShakeClass(true);
    });
    const timer = window.setTimeout(() => setShakeClass(false), 360);
    return () => {
      window.cancelAnimationFrame(raf);
      window.clearTimeout(timer);
    };
  }, [feedbackState, wrongMoveCount]);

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

  const orderedRanks = displayOrientation === "w" ? RANKS : [...RANKS].reverse();
  const orderedFiles = displayOrientation === "w" ? FILES : [...FILES].reverse();

  const handleSquareClick = (sq: string) => {
    if (suppressClickRef.current) return;

    // Left-clicking clears user-drawn scratchpad arrows and highlights (PGN annotations remain)
    if (userHighlights.length > 0 || userArrows.length > 0) {
      setUserHighlights([]);
      setUserArrows([]);
    }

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
      ? "ring-2 ring-[var(--green)] cb-solved-pulse"
      : feedbackState === "wrong"
        ? `ring-2 ring-[var(--red)]${shakeClass ? " cb-shake" : ""}`
        : "ring-1 ring-[#7a4b30]/75";

  const handleSurfacePointerDown = (e: React.PointerEvent<HTMLDivElement>) => {
    const sq = getSquareAtPoint(e.clientX, e.clientY);
    if (!sq) return;

    if (e.button === 2) {
      e.preventDefault();
      const color = resolveDrawColor(e);
      setDragArrow({ from: sq, to: sq, color });
      return;
    }

    if (e.button === 0 && interactive && onMove && !pendingPromotion) {
      const piece = chess.get(sq as Square);
      if (piece && piece.color === chess.turn()) {
        if (userHighlights.length > 0 || userArrows.length > 0) {
          setUserHighlights([]);
          setUserArrows([]);
        }
        const rect = surfaceRef.current?.getBoundingClientRect();
        if (!rect) return;
        dragPieceRef.current = {
          from: sq,
          type: piece.type,
          color: piece.color,
          startX: e.clientX,
          startY: e.clientY,
          x: e.clientX - rect.left,
          y: e.clientY - rect.top,
          overSq: sq,
          active: false,
        };
      }
    }
  };

  const mergedArrows: (ArrowAnnotation & { isPreview?: boolean })[] = [
    ...cal,
    ...userArrows,
    ...(dragArrow && dragArrow.from !== dragArrow.to
      ? [{ ...dragArrow, isPreview: true }]
      : []),
  ];

  const flipContentClass = flipPhase === "idle" ? "" : ` flip-${flipPhase}`;

  return (
    <div
      className="relative mx-auto w-full select-none"
      style={{ maxWidth: `${maxSizePx}px` }}
      title="Right-click to highlight square · Right-drag for arrow (Shift=Red, Alt=Blue, Ctrl=Yellow)"
    >
      {/* Authentic dark walnut board frame matching board_dark_bordered.png (35/870 = 4.02% border) */}
      <div
        className={`relative aspect-square w-full overflow-hidden rounded-lg p-[4.2%] shadow-[var(--shadow-md)] transition-shadow ${frameRingClass}`}
        style={{ backgroundColor: "#422617" }}
      >
        {/* Rank coordinates on left walnut border */}
        <div
          aria-hidden="true"
          className={`cb-flip-content${flipContentClass} font-mono-tech pointer-events-none absolute bottom-[4.2%] left-0 top-[4.2%] grid w-[4.2%] grid-rows-8 items-center text-center text-[10px] font-bold leading-none sm:text-[11px]`}
          style={{ color: "#eec99d" }}
        >
          {orderedRanks.map((rank) => (
            <span key={rank}>{rank}</span>
          ))}
        </div>

        {/* File coordinates on bottom walnut border */}
        <div
          aria-hidden="true"
          className={`cb-flip-content${flipContentClass} font-mono-tech pointer-events-none absolute bottom-0 left-[4.2%] right-[4.2%] grid h-[4.2%] grid-cols-8 items-center text-center text-[10px] font-bold leading-none sm:text-[11px]`}
          style={{ color: "#eec99d" }}
        >
          {orderedFiles.map((file) => (
            <span key={file}>{file}</span>
          ))}
        </div>

        {/* Inner 800x800 wood square playing surface from board_dark_bordered.png */}
        <div
          ref={surfaceRef}
          onContextMenu={(e) => e.preventDefault()}
          onPointerDown={handleSurfacePointerDown}
          className={`relative h-full w-full overflow-hidden bg-cover bg-center${
            interactive ? " touch-none" : ""
          }${dragPiece?.active ? " cursor-grabbing" : ""}`}
          style={{
            backgroundImage: `url("${assetUrl("/chess/board_wood_inner.png")}")`,
          }}
        >
          {/* Interactive square click & highlight layer */}
          <div className={`cb-flip-content${flipContentClass} grid h-full w-full grid-cols-8 grid-rows-8`}>
            {orderedRanks.map((rank) =>
              orderedFiles.map((file) => {
                const sq = `${file}${rank}`;
                const isSelected = selectedSquare === sq;
                const isLast =
                  lastMove && (lastMove.from === sq || lastMove.to === sq);
                const cslMark = csl.find((h) => h.square === sq);
                const userMark = userHighlights.find((h) => h.square === sq);
                const isLegalTarget = legalTargets.has(sq);
                const isCaptureTarget = legalTargets.get(sq) === true;

                return (
                  <button
                    key={sq}
                    type="button"
                    onClick={() => handleSquareClick(sq)}
                    aria-label={`Square ${sq}`}
                    className={`relative flex items-center justify-center bg-transparent p-0 focus:outline-none ${
                      interactive
                        ? "cursor-pointer hover:bg-[#eec99d]/12"
                        : "cursor-default"
                    }`}
                  >
                    {/* Last move warm gold wash */}
                    {isLast && (
                      <span
                        key={`last-${sq}-${animNonce}`}
                        className="cb-last-move pointer-events-none absolute inset-0"
                        style={{ backgroundColor: "rgba(255, 226, 130, 0.38)" }}
                      />
                    )}

                    {/* Selected square deep walnut frame overlay */}
                    {isSelected && (
                      <span
                        className="pointer-events-none absolute inset-0 ring-2 ring-inset"
                        style={{
                          backgroundColor: "rgba(66, 38, 23, 0.34)",
                          borderColor: "#eec99d",
                        }}
                      />
                    )}

                    {/* Drag-over target highlight */}
                    {dragPiece?.active && dragPiece.overSq === sq && (
                      <span
                        className="pointer-events-none absolute inset-0 ring-2 ring-inset"
                        style={{
                          backgroundColor: "rgba(238, 201, 157, 0.24)",
                          borderColor: "rgba(255, 240, 205, 0.9)",
                        }}
                      />
                    )}

                    {/* PGN [%csl] highlight */}
                    {cslMark && (
                      <span
                        className="cb-last-move pointer-events-none absolute inset-0"
                        style={{ backgroundColor: HIGHLIGHT_FILL[cslMark.color] }}
                      />
                    )}

                    {/* User right-click square highlight */}
                    {userMark && (
                      <span
                        data-user-highlight={userMark.color}
                        className="cb-last-move pointer-events-none absolute inset-0"
                        style={{ backgroundColor: HIGHLIGHT_FILL[userMark.color] }}
                      />
                    )}

                    {/* Legal move indicator harmonized with walnut/birch wood board */}
                    {isLegalTarget && !isCaptureTarget && (
                      <span
                        className="cb-dot-in pointer-events-none relative z-20 h-3 w-3 rounded-full ring-2 ring-[#eec99d]/85"
                        style={{ backgroundColor: "rgba(66, 38, 23, 0.65)" }}
                      />
                    )}
                    {isLegalTarget && isCaptureTarget && (
                      <span
                        className="cb-dot-in pointer-events-none absolute inset-1 z-20 rounded-full border-[3px]"
                        style={{ borderColor: "rgba(66, 38, 23, 0.78)" }}
                      />
                    )}
                  </button>
                );
              })
            )}
          </div>

          {/* Capture Ghost Exit Layer */}
          <div className="pointer-events-none absolute inset-0 z-10 overflow-hidden">
            {captureGhosts.map((ghost) => {
              const { col, row } = sqToColRow(ghost.sq, displayOrientation);
              return (
                <div
                  key={`ghost-${ghost.id}`}
                  className="absolute left-0 top-0 flex h-[12.5%] w-[12.5%] items-center justify-center"
                  style={{
                    transform: `translate3d(${col * 100}%, ${row * 100}%, 0)`,
                  }}
                >
                  <div className="cb-capture-ghost h-[95%] w-[95%]">
                    <ChessPiece type={ghost.type} color={ghost.color} />
                  </div>
                </div>
              );
            })}
          </div>

          {/* GPU-Accelerated Sliding Piece Layer */}
          <div className={`cb-flip-content${flipContentClass} pointer-events-none absolute inset-0 z-10 overflow-hidden`}>
            {trackedPieces.map((piece) => {
              const { col, row } = sqToColRow(piece.sq, displayOrientation);
              const isSelectedPiece = selectedSquare === piece.sq;
              const isDraggingOrigin =
                Boolean(dragPiece?.active) && dragPiece?.from === piece.sq;
              return (
                <div
                  key={piece.id}
                  className={`cb-piece-slide absolute left-0 top-0 flex h-[12.5%] w-[12.5%] items-center justify-center${
                    skipAnim ? " no-anim" : ""
                  }`}
                  style={{
                    transform: `translate3d(${col * 100}%, ${row * 100}%, 0)`,
                    opacity: isDraggingOrigin ? 0.28 : 1,
                  }}
                >
                  <div
                    className={`h-[95%] w-[95%] ${
                      isSelectedPiece && !isDraggingOrigin
                        ? "cb-piece-selected"
                        : "cb-piece-inner"
                    }`}
                  >
                    <ChessPiece type={piece.type} color={piece.color} />
                  </div>
                </div>
              );
            })}
          </div>

          {/* Floating Pointer-Dragged Piece Layer (1:1 tracking under mouse / touch) */}
          {dragPiece?.active && (
            <div
              className="pointer-events-none absolute left-0 top-0 z-30 flex h-[12.5%] w-[12.5%] items-center justify-center"
              style={{
                left: `${dragPiece.x}px`,
                top: `${dragPiece.y}px`,
                transform: "translate(-50%, -50%) scale(1.12)",
                filter: "drop-shadow(0 10px 18px rgba(0, 0, 0, 0.58))",
              }}
            >
              <div className="h-[95%] w-[95%]">
                <ChessPiece type={dragPiece.type} color={dragPiece.color} />
              </div>
            </div>
          )}

          {/* SVG Arrow Overlay (PGN [%cal] + User right-drag arrows + live preview) */}
          {mergedArrows.length > 0 && (
            <svg
              viewBox="0 0 800 800"
              className={`cb-flip-content${flipContentClass} pointer-events-none absolute inset-0 z-20 h-full w-full`}
            >
              <defs>
                {(["G", "R", "Y", "B"] as AnnotationColor[]).map((c) => (
                  <marker
                    key={c}
                    id={`${arrowIdPrefix}-arrow-${c}`}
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
              {mergedArrows.map((arr, idx) => {
                const shape = buildArrowShape(arr.from, arr.to, displayOrientation);
                const opacity = arr.isPreview ? 0.62 : 1;
                const key = arr.isPreview
                  ? `preview-${arr.from}-${arr.to}-${arr.color}`
                  : `${arr.from}-${arr.to}-${arr.color}-${idx}`;
                const markerEnd = `url(#${arrowIdPrefix}-arrow-${arr.color})`;

                return shape.kind === "path" ? (
                  <path
                    key={key}
                    d={shape.d}
                    fill="none"
                    stroke={ARROW_STROKE[arr.color]}
                    strokeWidth="13"
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    opacity={opacity}
                    markerEnd={markerEnd}
                    data-user-arrow={arr.isPreview ? undefined : `${arr.from}-${arr.to}`}
                  />
                ) : (
                  <line
                    key={key}
                    x1={shape.x1}
                    y1={shape.y1}
                    x2={shape.x2}
                    y2={shape.y2}
                    stroke={ARROW_STROKE[arr.color]}
                    strokeWidth="13"
                    strokeLinecap="round"
                    opacity={opacity}
                    markerEnd={markerEnd}
                    data-user-arrow={arr.isPreview ? undefined : `${arr.from}-${arr.to}`}
                  />
                );
              })}
            </svg>
          )}

          {/* Pawn Promotion Picker using repository piece sprites */}
          {pendingPromotion && (
            <div className="cb-last-move absolute inset-0 z-30 flex items-center justify-center bg-black/50 backdrop-blur-[1px]">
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
                    style={{ backgroundColor: "#eec99d" }}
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
