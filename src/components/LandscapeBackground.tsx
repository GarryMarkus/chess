"use client";

import React from "react";

interface Span {
  x: number;
  y: number;
  w: number;
  h?: number;
  fill: string;
}

/** Generate stepped 8-bit mountain silhouette columns from crest heights (h = bottom-anchored height). */
function buildPixelMountainSpans(
  heights: number[],
  baseY: number,
  topHighlight: string,
  litFill: string,
  shadeFill: string,
  snowThreshold = 999
): Span[] {
  const spans: Span[] = [];
  for (let i = 0; i < heights.length; i++) {
    const h = heights[i];
    if (h <= 0) continue;
    const x = i * 4;
    const topY = baseY - h * 4;
    const prevH = i > 0 ? heights[i - 1] : h;
    const isRising = h >= prevH;

    // Main peak body column
    spans.push({
      x,
      y: topY,
      w: 4,
      h: h * 4,
      fill: isRising ? litFill : shadeFill,
    });
    // Sunlit crest rim
    spans.push({
      x,
      y: topY,
      w: 4,
      h: 4,
      fill: h >= snowThreshold ? "#ffffff" : topHighlight,
    });
    if (h >= snowThreshold + 2) {
      spans.push({ x, y: topY + 4, w: 4, h: 4, fill: "#eff6ff" });
    }
  }
  return spans;
}

function PixelCloud({ x, y, scale = 1 }: { x: number; y: number; scale?: number }) {
  const u = 4 * scale;
  return (
    <g transform={`translate(${x}, ${y})`}>
      {/* Soft sky-tint underside */}
      <rect x={u} y={u * 2} width={u * 10} height={u * 2} fill="#dbeafe" opacity="0.85" />
      <rect x={0} y={u * 2} width={u * 12} height={u} fill="#e0f2fe" />
      {/* Crisp white body */}
      <rect x={u} y={u} width={u * 9} height={u * 2} fill="#ffffff" />
      <rect x={u * 2} y={0} width={u * 4} height={u} fill="#ffffff" />
      <rect x={u * 7} y={u * 0.5} width={u * 2} height={u} fill="#ffffff" />
    </g>
  );
}

function PixelTree({ x, y, tall = false }: { x: number; y: number; tall?: boolean }) {
  return (
    <g transform={`translate(${x}, ${y})`}>
      <rect x={4} y={tall ? 20 : 16} width={4} height={8} fill="#5c2d16" />
      <rect x={0} y={tall ? 14 : 10} width={12} height={6} fill="#15803d" />
      <rect x={2} y={tall ? 8 : 6} width={8} height={6} fill="#22c55e" />
      <rect x={4} y={tall ? 2 : 2} width={4} height={6} fill="#4ade80" />
      {tall && <rect x={2} y={14} width={4} height={4} fill="#4ade80" opacity="0.65" />}
    </g>
  );
}

// 4px pixel mountain profiles (90 columns = 360px base tile, duplicated for seamless loop)
const FAR_PEAKS = [
  5, 6, 8, 9, 11, 13, 14, 15, 13, 11, 9, 8, 7, 8, 10, 12, 15, 17, 19, 18, 16, 14, 11, 9, 8,
  7, 6, 7, 9, 11, 13, 12, 10, 8, 7, 8, 10, 13, 16, 18, 20, 19, 16, 13, 10, 8, 7, 6, 7, 9,
  12, 14, 15, 13, 11, 9, 8, 10, 12, 14, 16, 17, 15, 13, 10, 8, 7, 6, 8, 10, 12, 14, 13, 11, 9,
  8, 9, 11, 14, 16, 15, 12, 10, 8, 7, 6, 6, 5, 5, 5,
];

const MID_HILLS = [
  4, 4, 5, 6, 7, 7, 8, 9, 9, 8, 7, 6, 5, 5, 6, 7, 9, 10, 11, 11, 10, 8, 7, 6, 5, 5, 6, 7, 8,
  8, 7, 6, 5, 4, 5, 6, 8, 9, 10, 11, 11, 10, 9, 8, 6, 5, 5, 6, 7, 8, 9, 9, 8, 7, 6, 5, 5, 6,
  8, 9, 10, 10, 9, 8, 7, 6, 5, 4, 5, 6, 7, 8, 9, 8, 7, 6, 5, 6, 7, 8, 9, 8, 7, 6, 5, 4, 4, 4,
  4, 4,
];

const FAR_MOUNTAIN_SPANS = buildPixelMountainSpans(
  FAR_PEAKS,
  104,
  "#dbeafe",
  "#93c5fd",
  "#60a5fa",
  15
);

const MID_HILL_SPANS = buildPixelMountainSpans(
  MID_HILLS,
  108,
  "#86efac",
  "#52b788",
  "#38886d"
);

/**
 * Fullscreen animated 8-bit pixelated chess valley scenery.
 * Crisp block-stepped mountains, clouds, windmill, chess rook bastion with waving banner,
 * shimmering river lake, soaring birds, sunlit glider balloon, and trotting knight silhouette.
 */
export function LandscapeBackground() {
  return (
    <div
      aria-hidden="true"
      className="pixel-scenery-root pointer-events-none fixed inset-0 -z-10 overflow-hidden select-none"
    >
      {/* 1. Bright Daylight Sky Gradient + Subtle Dither Texture */}
      <div
        className="absolute inset-0"
        style={{ background: "var(--landscape-sky)" }}
      />
      <div className="pixel-sky-dither absolute inset-x-0 top-0 h-[55%] opacity-35" />

      {/* 2. Pulsing 8-Bit Sun (top-right, clear of hero text) */}
      <svg
        className="pixel-art absolute right-[9%] top-[8%] h-28 w-28 sm:h-36 sm:w-36"
        viewBox="0 0 36 36"
        shapeRendering="crispEdges"
      >
        {/* Animated outer stepped sun corona */}
        <g className="pixel-sun-pulse">
          <rect x="14" y="2" width="8" height="2" fill="#fef08a" opacity="0.85" />
          <rect x="14" y="32" width="8" height="2" fill="#fef08a" opacity="0.85" />
          <rect x="2" y="14" width="2" height="8" fill="#fef08a" opacity="0.85" />
          <rect x="32" y="14" width="2" height="8" fill="#fef08a" opacity="0.85" />
          <rect x="6" y="6" width="3" height="3" fill="#fde047" opacity="0.8" />
          <rect x="27" y="6" width="3" height="3" fill="#fde047" opacity="0.8" />
          <rect x="6" y="27" width="3" height="3" fill="#fde047" opacity="0.8" />
          <rect x="27" y="27" width="3" height="3" fill="#fde047" opacity="0.8" />
        </g>
        {/* Warm golden sun halo */}
        <rect x="10" y="7" width="16" height="22" fill="#fde047" />
        <rect x="7" y="10" width="22" height="16" fill="#fde047" />
        {/* Crisp inner bright core */}
        <rect x="11" y="9" width="14" height="18" fill="#fef08a" />
        <rect x="9" y="11" width="18" height="14" fill="#fef08a" />
        <rect x="12" y="12" width="12" height="12" fill="#ffffff" opacity="0.92" />
      </svg>

      {/* 3. Drifting 8-Bit Cloud Strip + Floating Chess Hot-Air Balloon */}
      <div className="pixel-clouds-strip absolute inset-x-0 top-12 h-44">
        <svg
          className="pixel-art h-full w-full"
          viewBox="0 0 1440 176"
          preserveAspectRatio="xMidYMin slice"
          shapeRendering="crispEdges"
        >
          {[0, 720].map((offset) => (
            <g key={offset} transform={`translate(${offset}, 0)`}>
              <PixelCloud x={40} y={24} scale={2} />
              <PixelCloud x={290} y={64} scale={1.5} />
              <PixelCloud x={500} y={18} scale={2} />

              {/* Tiny 8-bit sky-floating terracotta/birch hot-air balloon */}
              <g className="pixel-bob" transform="translate(216, 26)">
                <rect x="8" y="0" width="16" height="4" fill="#e05a2b" />
                <rect x="4" y="4" width="24" height="8" fill="#ba6333" />
                <rect x="8" y="4" width="8" height="8" fill="#eec99d" />
                <rect x="20" y="4" width="4" height="8" fill="#facc15" />
                <rect x="8" y="12" width="16" height="4" fill="#7b3e21" />
                <rect x="12" y="16" width="8" height="4" fill="#422617" opacity="0.4" />
                <rect x="12" y="20" width="8" height="4" fill="#422617" />
              </g>
            </g>
          ))}
        </svg>
      </div>

      {/* 4. Animated Soaring 8-Bit Bird Flock */}
      <div className="pixel-birds-strip absolute inset-x-0 top-[23%] h-16">
        <svg
          className="pixel-art h-full w-full"
          viewBox="0 0 1440 64"
          preserveAspectRatio="xMidYMid slice"
          shapeRendering="crispEdges"
        >
          {[
            { x: 140, y: 20, delay: "0s" },
            { x: 172, y: 12, delay: "0.2s" },
            { x: 198, y: 26, delay: "0.45s" },
            { x: 860, y: 16, delay: "0.15s" },
            { x: 896, y: 28, delay: "0.35s" },
          ].map((b, i) => (
            <g
              key={i}
              className="pixel-bird-flap"
              style={{ animationDelay: b.delay }}
              transform={`translate(${b.x}, ${b.y})`}
            >
              <rect x="0" y="0" width="4" height="4" fill="#334155" />
              <rect x="4" y="4" width="8" height="4" fill="#1e293b" />
              <rect x="12" y="0" width="4" height="4" fill="#334155" />
            </g>
          ))}
        </svg>
      </div>

      {/* 5. Distant Scrolling 8-Bit Alpine Mountain Peaks */}
      <div className="pixel-mountains-strip absolute inset-x-0 bottom-[16%] h-64">
        <svg
          className="pixel-art h-full w-full"
          viewBox="0 0 720 104"
          preserveAspectRatio="none"
          shapeRendering="crispEdges"
        >
          {[0, 360].map((offset) => (
            <g key={offset} transform={`translate(${offset}, 0)`}>
              {FAR_MOUNTAIN_SPANS.map((s, idx) => (
                <rect
                  key={idx}
                  x={s.x}
                  y={s.y}
                  width={s.w}
                  height={s.h}
                  fill={s.fill}
                />
              ))}
            </g>
          ))}
        </svg>
      </div>

      {/* 6. Midground Emerald Highlands, Animated Windmill & Rook Bastion */}
      <div className="pixel-midground-strip absolute inset-x-0 bottom-[11%] h-64">
        <svg
          className="pixel-art h-full w-full"
          viewBox="0 0 720 112"
          preserveAspectRatio="none"
          shapeRendering="crispEdges"
        >
          {[0, 360].map((offset) => (
            <g key={offset} transform={`translate(${offset}, 0)`}>
              {MID_HILL_SPANS.map((s, idx) => (
                <rect
                  key={idx}
                  x={s.x}
                  y={s.y}
                  width={s.w}
                  height={s.h}
                  fill={s.fill}
                />
              ))}

              {/* Cascading stepped pixel waterfall down highland cliff */}
              <g>
                <rect x="156" y="72" width="12" height="36" fill="#38bdf8" />
                <rect x="160" y="72" width="4" height="36" fill="#bae6fd" />
                <g className="pixel-waterfall-foam">
                  <rect x="156" y="76" width="4" height="6" fill="#ffffff" />
                  <rect x="164" y="88" width="4" height="6" fill="#ffffff" />
                  <rect x="152" y="102" width="20" height="4" fill="#e0f2fe" />
                </g>
              </g>

              {/* Left Hill Wooden Windmill with Rotating Sails */}
              <g transform="translate(72, 48)">
                <rect x="0" y="12" width="16" height="24" fill="#eec99d" />
                <rect x="2" y="4" width="12" height="8" fill="#ba6333" />
                <rect x="6" y="0" width="4" height="4" fill="#7b3e21" />
                <rect x="6" y="24" width="4" height="12" fill="#422617" />
                {/* Rotating 8-bit windmill cross blades */}
                <g className="pixel-windmill-spin" style={{ transformOrigin: "8px 12px" }}>
                  <rect x="7" y="-2" width="2" height="28" fill="#422617" />
                  <rect x="-6" y="11" width="28" height="2" fill="#422617" />
                  <rect x="9" y="0" width="4" height="9" fill="#fffaf3" />
                  <rect x="3" y="15" width="4" height="9" fill="#fffaf3" />
                  <rect x="11" y="7" width="9" height="4" fill="#fffaf3" />
                  <rect x="-4" y="13" width="9" height="4" fill="#fffaf3" />
                </g>
              </g>

              {/* Right Hill Chess Rook Bastion + Fluttering Terracotta Flag */}
              <g transform="translate(268, 40)">
                {/* Crenellations */}
                <rect x="0" y="0" width="6" height="6" fill="#eec99d" />
                <rect x="10" y="0" width="6" height="6" fill="#eec99d" />
                <rect x="20" y="0" width="6" height="6" fill="#eec99d" />
                <rect x="0" y="6" width="26" height="6" fill="#d9b382" />
                {/* Rook tower body */}
                <rect x="3" y="12" width="20" height="26" fill="#eec99d" />
                <rect x="17" y="12" width="6" height="26" fill="#cca272" />
                <rect x="11" y="18" width="4" height="6" fill="#422617" />
                <rect x="9" y="28" width="8" height="10" fill="#422617" />
                {/* Flagpole + Animated Waving Banner */}
                <rect x="12" y="-12" width="2" height="12" fill="#422617" />
                <g className="pixel-flag-wave">
                  <rect x="14" y="-12" width="12" height="6" fill="#e05a2b" />
                  <rect x="18" y="-10" width="4" height="2" fill="#facc15" />
                </g>
              </g>
            </g>
          ))}
        </svg>
      </div>

      {/* 7. Foreground Sunlit Lake, Terraced Valley, Pine Silhouettes & Trotting Knight */}
      <div className="absolute inset-x-0 bottom-0 h-36 sm:h-40">
        <svg
          className="pixel-art h-full w-full"
          viewBox="0 0 720 64"
          preserveAspectRatio="none"
          shapeRendering="crispEdges"
        >
          {/* Bright azure sunlit valley lake band */}
          <rect x="0" y="0" width="720" height="20" fill="#38bdf8" />
          <rect x="0" y="0" width="720" height="6" fill="#7dd3fc" />

          {/* Animated stepped water shimmer */}
          <g className="pixel-water-shimmer">
            {[28, 116, 212, 310, 424, 520, 618].map((wx, idx) => (
              <g key={wx} transform={`translate(${wx}, ${4 + (idx % 2) * 4})`}>
                <rect x="0" y="0" width="18" height="2" fill="#ffffff" opacity="0.9" />
                <rect x="10" y="6" width="12" height="2" fill="#fef08a" opacity="0.75" />
              </g>
            ))}
          </g>

          {/* Birch & Terracotta Chessboard Terraced Banks */}
          <rect x="0" y="18" width="720" height="10" fill="#eec99d" />
          {[0, 32, 64, 96, 128, 160, 192, 224, 256, 288, 320, 352, 384, 416, 448, 480, 512, 544, 576, 608, 640, 672, 704].map(
            (tx, i) => (
              <rect
                key={tx}
                x={tx}
                y={i % 2 === 0 ? 18 : 23}
                width="16"
                height="5"
                fill="#ba6333"
                opacity="0.82"
              />
            )
          )}

          {/* Deep Walnut Ground & Emerald Meadow Foreground Ridge */}
          <rect x="0" y="28" width="720" height="8" fill="#62b798" />
          <rect x="0" y="34" width="720" height="30" fill="#422617" />
          <rect x="0" y="34" width="720" height="6" fill="#7b3e21" />

          {/* Tiny 8-bit meadow trees & bright wildflowers */}
          {[22, 92, 184, 278, 396, 488, 592, 668].map((px, i) => (
            <PixelTree key={px} x={px} y={8} tall={i % 2 === 0} />
          ))}
          {[56, 144, 240, 344, 452, 550, 636].map((fx, i) => (
            <g key={fx} transform={`translate(${fx}, 30)`}>
              <rect x="0" y="0" width="4" height="4" fill={i % 2 === 0 ? "#fde047" : "#fb7185"} />
              <rect x="10" y="2" width="4" height="4" fill="#ffffff" />
            </g>
          ))}

          {/* Animated 8-bit golden Chess Knight gliding smoothly across the foreground road */}
          <g className="pixel-knight-patrol">
            <g transform="translate(0, 12)">
              {/* Knight head, crest & base in sunlit birch gold */}
              <rect x="6" y="0" width="8" height="4" fill="#fef08a" />
              <rect x="2" y="4" width="14" height="4" fill="#fde047" />
              <rect x="6" y="5" width="2" height="2" fill="#422617" />
              <rect x="8" y="8" width="10" height="6" fill="#eec99d" />
              <rect x="4" y="14" width="16" height="4" fill="#facc15" />
              <rect x="2" y="18" width="20" height="4" fill="#ba6333" />
            </g>
          </g>
        </svg>
      </div>

      {/* 8. Soft Top Reading Veil so Foreground Text & Cards Stay Effortless to Read */}
      <div
        className="absolute inset-0"
        style={{ background: "var(--landscape-veil)" }}
      />
    </div>
  );
}
