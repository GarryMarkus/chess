"use client";

import React, { useEffect, useRef } from "react";
import { useTheme } from "./ThemeProvider";

// 8x8 pixel-art chess silhouettes rendered cleanly on an integer pixel grid
const PIXEL_SPRITES: Record<string, string[]> = {
  king: [
    "...##...",
    "..####..",
    "...##...",
    ".######.",
    ".######.",
    "..####..",
    ".######.",
    "########",
  ],
  rook: [
    ".#.##.#.",
    ".######.",
    ".######.",
    "..####..",
    "..####..",
    "..####..",
    ".######.",
    "########",
  ],
  knight: [
    "..####..",
    ".######.",
    "###..##.",
    "..#####.",
    ".#####..",
    "..####..",
    ".######.",
    "########",
  ],
  bishop: [
    "...##...",
    "..####..",
    "..##.#..",
    "..####..",
    "...##...",
    "..####..",
    ".######.",
    "########",
  ],
  pawn: [
    "........",
    "...##...",
    "..####..",
    "..####..",
    "...##...",
    "..####..",
    ".######.",
    "########",
  ],
};

interface SpriteParticle {
  x: number;
  y: number;
  vx: number;
  vy: number;
  spriteKey: string;
  scale: number;
  alpha: number;
}

export function PixelBackground() {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const { theme } = useTheme();

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let animId = 0;
    const PIXEL = 12; // Crisp 12px 8-bit macro-grid
    const keys = Object.keys(PIXEL_SPRITES);

    let particles: SpriteParticle[] = [];

    const resize = () => {
      const w = window.innerWidth;
      const h = window.innerHeight;
      canvas.width = w;
      canvas.height = h;
      ctx.imageSmoothingEnabled = false;

      const count = Math.max(10, Math.min(24, Math.floor((w * h) / 75000)));
      particles = Array.from({ length: count }, (_, idx) => ({
        x: Math.floor(Math.random() * (w / PIXEL)) * PIXEL,
        y: Math.floor(Math.random() * (h / PIXEL)) * PIXEL,
        vx: (idx % 2 === 0 ? 1 : -1) * (0.08 + (idx % 3) * 0.04),
        vy: -0.06 - (idx % 4) * 0.03,
        spriteKey: keys[idx % keys.length],
        scale: idx % 3 === 0 ? 6 : 4,
        alpha: 0.045 + (idx % 4) * 0.014,
      }));
    };

    resize();
    window.addEventListener("resize", resize);

    let frame = 0;
    const render = () => {
      frame++;
      const w = canvas.width;
      const h = canvas.height;
      const isDark = theme === "dark";

      // Base background
      ctx.fillStyle = isDark ? "#111213" : "#f7f7f8";
      ctx.fillRect(0, 0, w, h);

      // Subtle 8-bit dithered checkerboard micro-tiles along quantized pixel cells
      const tile = PIXEL * 2;
      const cols = Math.ceil(w / tile);
      const rows = Math.ceil(h / tile);

      for (let r = 0; r < rows; r++) {
        for (let c = 0; c < cols; c++) {
          // Sparse deterministic dither clusters + soft edge checkerboard vignette
          const hash = ((c * 73856093) ^ (r * 19349663)) >>> 0;
          const isChecker = (r + c) % 2 === 0;
          if (isChecker && hash % 7 === 0) {
            ctx.fillStyle = isDark
              ? "rgba(255, 255, 255, 0.022)"
              : "rgba(29, 29, 29, 0.026)";
            ctx.fillRect(c * tile, r * tile, PIXEL, PIXEL);
          } else if (!isChecker && hash % 19 === 0) {
            ctx.fillStyle = isDark
              ? "rgba(127, 169, 255, 0.028)"
              : "rgba(16, 98, 254, 0.024)";
            ctx.fillRect(c * tile, r * tile, PIXEL, PIXEL);
          }
        }
      }

      // Faint pixelated grid lines every 48px
      const gridStep = PIXEL * 4;
      ctx.fillStyle = isDark
        ? "rgba(255, 255, 255, 0.018)"
        : "rgba(0, 0, 0, 0.022)";
      for (let x = 0; x < w; x += gridStep) {
        ctx.fillRect(x, 0, 1, h);
      }
      for (let y = 0; y < h; y += gridStep) {
        ctx.fillRect(0, y, w, 1);
      }

      // Slow drifting 8-bit chess piece sprites snapped to pixel coordinates
      for (let i = 0; i < particles.length; i++) {
        const p = particles[i];
        p.x += p.vx;
        p.y += p.vy;

        const size = p.scale * 8;
        if (p.y < -size) p.y = h + size;
        if (p.x < -size) p.x = w + size;
        if (p.x > w + size) p.x = -size;

        // Quantize render coordinates to 4px steps for crisp 8-bit step motion
        const qx = Math.round(p.x / 4) * 4;
        const qy = Math.round(p.y / 4) * 4;
        const twinkle =
          p.alpha + Math.sin(frame * 0.018 + i) * 0.012;

        ctx.fillStyle = isDark
          ? `rgba(210, 224, 245, ${twinkle.toFixed(3)})`
          : `rgba(39, 39, 39, ${twinkle.toFixed(3)})`;

        const sprite = PIXEL_SPRITES[p.spriteKey];
        for (let sr = 0; sr < 8; sr++) {
          const rowStr = sprite[sr];
          for (let sc = 0; sc < 8; sc++) {
            if (rowStr[sc] === "#") {
              ctx.fillRect(
                qx + sc * p.scale,
                qy + sr * p.scale,
                p.scale,
                p.scale
              );
            }
          }
        }
      }

      animId = window.requestAnimationFrame(render);
    };

    animId = window.requestAnimationFrame(render);

    return () => {
      window.removeEventListener("resize", resize);
      window.cancelAnimationFrame(animId);
    };
  }, [theme]);

  return (
    <div
      aria-hidden="true"
      className="pointer-events-none fixed inset-0 -z-10 overflow-hidden"
    >
      <canvas
        ref={canvasRef}
        className="block h-full w-full"
        style={{ imageRendering: "pixelated" }}
      />
    </div>
  );
}
