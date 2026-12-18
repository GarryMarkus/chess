"use client";

import React, { useEffect, useRef } from "react";
import type { ChessMoveNode } from "@/lib/types";

interface MoveTreeProps {
  moves: ChessMoveNode[];
  activeNodeId: string | null;
  onSelectNode: (node: ChessMoveNode) => void;
  depth?: number;
}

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

  return (
    <div
      className={depth === 0 ? "space-y-1.5" : "my-1 ml-3 border-l pl-2.5 text-xs"}
      style={depth > 0 ? { borderColor: "var(--ga-border)" } : undefined}
    >
      <div className="flex flex-wrap items-baseline gap-x-1 gap-y-1 leading-relaxed">
        {moves.map((node, idx) => {
          const isActive = node.id === activeNodeId;
          const showNum = node.turn === "w" || idx === 0;
          const numPrefix =
            node.turn === "w" ? `${node.moveNumber}.` : `${node.moveNumber}...`;

          return (
            <React.Fragment key={node.id}>
              <button
                ref={isActive ? activeBtnRef : undefined}
                type="button"
                onClick={() => onSelectNode(node)}
                className={`font-mono-tech inline-flex items-baseline rounded px-1.5 py-0.5 text-left transition-all ${
                  depth === 0 ? "text-[13px] font-medium" : "text-xs"
                } ${
                  isActive
                    ? "cb-move-active bg-[var(--ink-900)] font-bold text-[var(--fg-inv)] shadow-sm ring-1 ring-[var(--blue)]/60"
                    : "text-[var(--ga-fg1)] hover:bg-[var(--ga-hover)]"
                }`}
              >
                {showNum && (
                  <span
                    className={`mr-1 text-[11px] ${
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

              {node.comment && (
                <span
                  className="mx-1 text-[12.5px] leading-snug text-[var(--ga-fg2)]"
                >
                  {node.comment}
                </span>
              )}

              {node.alternatives.length > 0 && (
                <div className="basis-full">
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
            </React.Fragment>
          );
        })}
      </div>
    </div>
  );
}
