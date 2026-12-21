"use client";
import React, { useEffect, useRef } from "react";
import { CornerDownRight } from "lucide-react";

function splitParagraphs(text) {
  return text
    .split(/\n+/)
    .map((p) => p.trim())
    .filter(Boolean);
}

function nagColor(nag) {
  if (nag.includes("!")) {
    return nag.includes("?") ? "var(--gold)" : "var(--green)";
  }
  if (nag.includes("?")) {
    return "var(--red)";
  }
  return "var(--blue)";
}

/**
 * Renders structured chess notation: bare moves flow compactly inline while
 * annotated moves get a clear visual header (turn swatch, move pill, NAG tint)
 * and readable explanation prose below. Variations sit in indented cards.
 */
export function MoveTree({ moves, activeNodeId, onSelectNode, depth = 0 }) {
  const activeBtnRef = useRef(null);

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

  const runs = [];
  if (!hasAnyAnnotations) {
    runs.push({
      kind: "inline",
      items: moves.map((node, idx) => ({ node, idx })),
    });
  } else {
    let buffer = [];
    moves.forEach((node, idx) => {
      const annotated = Boolean(node.comment?.trim()) || node.alternatives.length > 0;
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

  const renderMoveBtn = (node, idx, featured = false) => {
    const isActive = node.id === activeNodeId;
    const showNum = node.turn === "w" || idx === 0 || featured;
    const numPrefix = node.turn === "w" ? `${node.moveNumber}.` : `${node.moveNumber}...`;

    return (
      <button
        key={node.id}
        ref={isActive ? activeBtnRef : undefined}
        type="button"
        onClick={() => onSelectNode(node)}
        className={`font-mono-tech inline-flex items-baseline rounded-md px-2 py-0.5 text-left transition-colors ${
          depth === 0 ? "text-[13px] font-bold" : "text-[12px] font-bold"
        } ${
          isActive
            ? "cb-move-active bg-[var(--ink-900)] text-[var(--fg-inv)] shadow-sm ring-1 ring-[var(--blue)]/70"
            : "bg-white/[0.05] text-[var(--ga-fg1)] hover:bg-[var(--ga-hover)]"
        }`}
      >
        {showNum && (
          <span
            className={`mr-1 text-[11px] font-normal ${
              isActive ? "opacity-70" : "text-[var(--ga-fg3)]"
            }`}
          >
            {numPrefix}
          </span>
        )}
        <span>{node.san}</span>
        {node.nags.length > 0 && (
          <span
            className="ml-0.5 text-[11px] font-bold"
            style={{ color: isActive ? "var(--fg-inv)" : nagColor(node.nags.join("")) }}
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
          ? "flex flex-col gap-2.5"
          : "mt-1.5 flex flex-col gap-2 rounded-lg border px-2.5 py-2"
      }
      style={
        depth > 0
          ? {
              borderColor: "rgba(255, 255, 255, 0.08)",
              backgroundColor: "rgba(255, 255, 255, 0.025)",
            }
          : undefined
      }
    >
      {runs.map((run, rIdx) => {
        if (run.kind === "inline") {
          return (
            <div
              key={`run-inline-${rIdx}`}
              className="flex flex-wrap items-center gap-1 leading-relaxed"
            >
              {run.items.map(({ node, idx }) => renderMoveBtn(node, idx))}
            </div>
          );
        }

        const { node, idx } = run;
        const paragraphs = node.comment ? splitParagraphs(node.comment) : [];
        const isActive = node.id === activeNodeId;

        return (
          <div
            key={`run-ann-${node.id}`}
            className="flex flex-col gap-2 rounded-lg border p-2.5 transition-colors"
            style={{
              borderColor: isActive
                ? "rgba(251, 191, 36, 0.4)"
                : depth > 0
                  ? "rgba(255, 255, 255, 0.06)"
                  : "rgba(255, 255, 255, 0.08)",
              backgroundColor: isActive
                ? "rgba(251, 191, 36, 0.06)"
                : depth > 0
                  ? "transparent"
                  : "rgba(255, 255, 255, 0.02)",
            }}
          >
            <div className="flex items-center justify-between gap-2">
              <div className="flex items-center gap-2">
                <span
                  className={`turn-dot ${node.turn === "w" ? "is-white" : "is-black"}`}
                  aria-hidden="true"
                />
                {renderMoveBtn(node, idx, true)}
              </div>
              {node.alternatives.length > 0 && (
                <span
                  className="inline-flex items-center gap-1 font-mono-tech text-[10px] text-[var(--fg3)]"
                  title={`${node.alternatives.length} side ${node.alternatives.length === 1 ? "line" : "lines"}`}
                >
                  <CornerDownRight className="h-3 w-3" aria-hidden="true" />
                  {node.alternatives.length}
                </span>
              )}
            </div>

            {paragraphs.length > 0 && (
              <div className="flex flex-col gap-1.5 text-[15px] leading-[1.68] text-[var(--fg-body)]">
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
