"use client";

import React, { useEffect, useRef } from "react";
import type { ChessMoveNode } from "@/lib/types";

interface MoveTreeProps {
  moves: ChessMoveNode[];
  activeNodeId: string | null;
  onSelectNode: (node: ChessMoveNode) => void;
  depth?: number;
}

function splitParagraphs(text: string): string[] {
  return text
    .split(/\n+/)
    .map((p) => p.trim())
    .filter(Boolean);
}

/**
 * Renders structured chess notation: consecutive bare moves flow compactly inline,
 * while annotated moves receive clean breathing space, paragraph formatting, and subtle dividers.
 */
export function MoveTree({
  moves,
  activeNodeId,
  onSelectNode,
  depth = 0,
}: MoveTreeProps) {
  const activeBtnRef = useRef<HTMLButtonElement | null>(null);

  useEffect(() => {
    if (activeBtnRef.current) {
      activeBtnRef.current.scrollIntoView({
        block: "nearest",
        behavior: "smooth",
      });
    }
  }, [activeNodeId]);

  if (moves.length === 0) return null;

  const hasAnyAnnotations = moves.some(
    (m) => Boolean(m.comment?.trim()) || m.alternatives.length > 0
  );

  // Build visual runs: inline runs for plain moves, standalone rows for annotated moves
  type Run =
    | { kind: "inline"; items: { node: ChessMoveNode; idx: number }[] }
    | { kind: "annotated"; node: ChessMoveNode; idx: number };

  const runs: Run[] = [];
  if (!hasAnyAnnotations) {
    runs.push({
      kind: "inline",
      items: moves.map((node, idx) => ({ node, idx })),
    });
  } else {
    let buffer: { node: ChessMoveNode; idx: number }[] = [];
    moves.forEach((node, idx) => {
      const annotated =
        Boolean(node.comment?.trim()) || node.alternatives.length > 0;
      if (annotated) {
        if (buffer.length > 0) {
          runs.push({ kind: "inline", items: buffer });
          buffer = [];
        }
        runs.push({ kind: "annotated", node, idx });
      } else {
        buffer.push({ node, idx });
      }
    });
    if (buffer.length > 0) {
      runs.push({ kind: "inline", items: buffer });
    }
  }

  const renderMoveBtn = (node: ChessMoveNode, idx: number) => {
    const isActive = node.id === activeNodeId;
    const showNum = node.turn === "w" || idx === 0;
    const numPrefix =
      node.turn === "w" ? `${node.moveNumber}.` : `${node.moveNumber}...`;

    return (
      <button
        key={node.id}
        ref={isActive ? activeBtnRef : undefined}
        type="button"
        onClick={() => onSelectNode(node)}
        className={`font-mono-tech inline-flex items-baseline rounded px-2 py-0.5 text-left transition-colors ${
          depth === 0 ? "text-[13px] font-bold" : "text-xs font-bold"
        } ${
          isActive
            ? "cb-move-active bg-[var(--ink-900)] text-[var(--fg-inv)] shadow-sm ring-1 ring-[var(--blue)]/65"
            : "bg-white/[0.04] text-[var(--ga-fg1)] hover:bg-[var(--ga-hover)]"
        }`}
      >
        {showNum && (
          <span
            className={`mr-1 text-[11px] font-normal ${
              isActive ? "opacity-75" : "text-[var(--ga-fg3)]"
            }`}
          >
            {numPrefix}
          </span>
        )}
        <span>{node.san}</span>
        {node.nags.length > 0 && (
          <span
            className={`ml-0.5 text-[11px] ${
              isActive ? "opacity-90" : "text-[var(--ga-accent)]"
            }`}
          >
            {node.nags.join("")}
          </span>
        )}
      </button>
    );
  };

  return (
    <div
      className={
        depth === 0
          ? "flex flex-col gap-3"
          : "mt-2 flex flex-col gap-2 border-l pl-3 text-xs"
      }
      style={depth > 0 ? { borderColor: "var(--ga-border)" } : undefined}
    >
      {runs.map((run, rIdx) => {
        const isLastRun = rIdx === runs.length - 1;

        if (run.kind === "inline") {
          return (
            <div
              key={`run-inline-${rIdx}`}
              className="flex flex-wrap items-center gap-1.5 leading-relaxed"
            >
              {run.items.map(({ node, idx }) => renderMoveBtn(node, idx))}
            </div>
          );
        }

        const { node, idx } = run;
        const paragraphs = node.comment ? splitParagraphs(node.comment) : [];

        return (
          <div
            key={`run-ann-${node.id}`}
            className={`flex flex-col gap-2${
              !isLastRun && depth === 0 ? " border-b pb-3.5" : ""
            }`}
            style={
              !isLastRun && depth === 0
                ? { borderColor: "rgba(255, 255, 255, 0.08)" }
                : undefined
            }
          >
            <div className="flex items-center gap-2">
              {renderMoveBtn(node, idx)}
            </div>

            {paragraphs.length > 0 && (
              <div className="flex flex-col gap-2 pl-0.5 text-[12.5px] leading-[1.62] text-[var(--fg2)]">
                {paragraphs.map((p, pIdx) => (
                  <p key={pIdx} className="m-0">
                    {p}
                  </p>
                ))}
              </div>
            )}

            {node.alternatives.length > 0 && (
              <div className="flex flex-col gap-1.5">
                {node.alternatives.map((altLine, vIdx) => (
                  <MoveTree
                    key={`${node.id}-alt-${vIdx}`}
                    moves={altLine}
                    activeNodeId={activeNodeId}
                    onSelectNode={onSelectNode}
                    depth={depth + 1}
                  />
                ))}
              </div>
            )}
          </div>
        );
      })}
    </div>
  );
}
