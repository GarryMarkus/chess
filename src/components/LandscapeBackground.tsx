"use client";

import React, { useEffect, useRef } from "react";

interface GalaxyPixel {
  r: number;
  baseAngle: number;
  zOffset: number;
  shade: string;
  size: number;
  phase: number;
}

interface PixelStar {
  xFrac: number;
  yFrac: number;
  layer: number; // 0 = far, 1 = mid, 2 = near
  isCross: boolean;
  shade: string;
  phase: number;
}

interface ShootingStar {
  x: number;
  y: number;
  vx: number;
  vy: number;
  life: number;
  maxLife: number;
}

function hash01(n: number): number {
  let x = (n * 1664525 + 1013904223) | 0;
  x = ((x ^ (x >> 13)) * 1274126177) | 0;
  return ((x ^ (x >> 16)) >>> 0) / 4294967295;
}

const GALAXY_SHADES = ["#ffffff", "#e5e5e5", "#bdbdbd", "#8a8a8a", "#525252"];

function buildSpiralGalaxyPixels(): GalaxyPixel[] {
  const list: GalaxyPixel[] = [];
  const arms = 2;
  const totalParticles = 540;

  for (let i = 0; i < totalParticles; i++) {
    const h1 = hash01(i * 7 + 1);
    const h2 = hash01(i * 13 + 3);
    const h3 = hash01(i * 19 + 5);

    const arm = i % arms;
    const t = Math.pow(h1, 0.85); // bias slightly denser toward bright galactic core
    const radius = 0.04 + t * 0.96;

    // Logarithmic spiral twist + scatter widest toward outer rims
    const scatter = (h2 - 0.5) * (0.28 + t * 0.72);
    const baseAngle =
      (arm / arms) * Math.PI * 2 + radius * 4.4 + scatter;
    const zOffset = (h3 - 0.5) * (0.14 * (1 - t * 0.6));

    // Brightest core pixels near center, silver/ash dust at arms
    let shadeIdx = Math.min(4, Math.floor(t * 3.8 + h3 * 1.4));
    if (radius < 0.16) shadeIdx = 0;

    list.push({
      r: radius,
      baseAngle,
      zOffset,
      shade: GALAXY_SHADES[shadeIdx],
      size: radius < 0.25 ? 2 : h3 > 0.6 ? 2 : 1,
      phase: Math.floor(h2 * 16),
    });
  }
  return list;
}

function buildStarfield(): PixelStar[] {
  const stars: PixelStar[] = [];
  for (let i = 0; i < 165; i++) {
    const h1 = hash01(i * 23 + 11);
    const h2 = hash01(i * 31 + 17);
    const h3 = hash01(i * 41 + 29);
    const layer = i < 95 ? 0 : i < 142 ? 1 : 2;
    const isCross = layer === 2 && h3 > 0.58;
    const shades = ["#525252", "#8c8c8c", "#d4d4d4", "#ffffff"];
    stars.push({
      xFrac: h1,
      yFrac: h2,
      layer,
      isCross,
      shade: shades[Math.min(3, layer + (h3 > 0.65 ? 1 : 0))],
      phase: Math.floor(h3 * 24),
    });
  }
  return stars;
}

const GALAXY_PIXELS = buildSpiralGalaxyPixels();
const STARFIELD = buildStarfield();

/**
 * Fullscreen pure monochrome Black & White 8-bit Galaxy background.
 * Renders a quantized spiral galaxy vortex, twinkling 8-bit cross stars,
 * dithered crescent moon, and occasional stepped pixel shooting stars.
 */
export function LandscapeBackground() {
  const canvasRef = useRef<HTMLCanvasElement>(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    const prefersReduced =
      typeof window !== "undefined" &&
      window.matchMedia("(prefers-reduced-motion: reduce)").matches;

    let animId = 0;
    let width = 0;
    let height = 0;
    let dpr = 1;
    let mouseTiltX = 0;
    let mouseTiltY = 0;
    let nextMeteorSec = 2.5;
    const meteors: ShootingStar[] = [];

    const handleResize = () => {
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      width = window.innerWidth;
      height = window.innerHeight;
      canvas.width = Math.floor(width * dpr);
      canvas.height = Math.floor(height * dpr);
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    };

    const handleMouseMove = (e: MouseEvent) => {
      if (!width || !height) return;
      mouseTiltX = (e.clientX / width - 0.5) * 0.14;
      mouseTiltY = (e.clientY / height - 0.5) * 0.1;
    };

    handleResize();
    window.addEventListener("resize", handleResize);
    window.addEventListener("mousemove", handleMouseMove, { passive: true });

    const startMs = performance.now();

    const drawFrame = (nowMs: number) => {
      const timeSec = prefersReduced ? 6.0 : (nowMs - startMs) / 1000;
      const cell = Math.max(3, Math.min(5, Math.round(Math.min(width, height) / 210)));

      // 1. Deep Pitch-Black Space Void (#050505 -> #0f0f0f subtle cosmic center)
      ctx.fillStyle = "#050505";
      ctx.fillRect(0, 0, width, height);

      const gxCenter = width * 0.52;
      const gyCenter = height * 0.48;
      const nebulaRadius = Math.max(width, height) * 0.58;
      const glow = ctx.createRadialGradient(
        gxCenter,
        gyCenter,
        10,
        gxCenter,
        gyCenter,
        nebulaRadius
      );
      glow.addColorStop(0, "rgba(255, 255, 255, 0.08)");
      glow.addColorStop(0.35, "rgba(180, 180, 180, 0.035)");
      glow.addColorStop(1, "rgba(5, 5, 5, 0)");
      ctx.fillStyle = glow;
      ctx.fillRect(0, 0, width, height);

      // 2. Parallax Twinkling 8-Bit Starfield
      const twinkleStep = Math.floor(timeSec * 3.2);
      for (let i = 0; i < STARFIELD.length; i++) {
        const s = STARFIELD[i];
        const drift = timeSec * (2.5 + s.layer * 3.8);
        const rawX = ((s.xFrac * width - drift) % width + width) % width;
        const rawY = s.yFrac * height;
        const px = Math.floor(rawX / cell) * cell;
        const py = Math.floor(rawY / cell) * cell;

        const blink = (twinkleStep + s.phase) % 9;
        ctx.globalAlpha = blink === 0 ? 0.28 : blink === 1 ? 0.98 : 0.72;
        ctx.fillStyle = s.shade;

        if (s.isCross) {
          // 8-bit '+' star sparkle glint
          const armLen = blink % 4 === 0 ? cell * 2 : cell;
          ctx.fillRect(px, py, cell, cell);
          ctx.fillRect(px - armLen, py, armLen, cell);
          ctx.fillRect(px + cell, py, armLen, cell);
          ctx.fillRect(px, py - armLen, cell, armLen);
          ctx.fillRect(px, py + cell, cell, armLen);
        } else {
          ctx.fillRect(px, py, cell, cell);
        }
      }

      // 3. Dithered 8-Bit Monochrome Crescent Moon in upper right sky
      const moonPx = Math.floor((width * 0.86) / cell) * cell;
      const moonPy = Math.floor((height * 0.16) / cell) * cell;
      const moonR = 7;
      for (let dy = -moonR; dy <= moonR; dy++) {
        for (let dx = -moonR; dx <= moonR; dx++) {
          const d2 = dx * dx + dy * dy;
          if (d2 > moonR * moonR) continue;
          const shadowDist = (dx + 3) * (dx + 3) + (dy + 1) * (dy + 1);
          const inShadow = shadowDist < (moonR - 0.8) * (moonR - 0.8);
          if (inShadow && (dx + dy) % 2 === 0) continue; // crisp 8-bit checkerboard shade
          ctx.globalAlpha = inShadow ? 0.24 : 0.85;
          ctx.fillStyle = inShadow ? "#525252" : dx - dy > 2 ? "#ffffff" : "#d4d4d4";
          ctx.fillRect(moonPx + dx * cell, moonPy + dy * cell, cell, cell);
        }
      }

      // 4. Swirling Tilted 8-Bit Spiral Galaxy Vortex
      const galaxyScale = Math.min(width, height) * 0.44;
      const spin = timeSec * 0.085;
      const tilt = 0.62 + Math.sin(timeSec * 0.18) * 0.08 + mouseTiltY;
      const cosT = Math.cos(tilt);
      const sinT = Math.sin(tilt);
      const roll = -0.34 + mouseTiltX;
      const cosR = Math.cos(roll);
      const sinR = Math.sin(roll);

      const seenGalaxyCells = new Set<string>();
      for (let i = 0; i < GALAXY_PIXELS.length; i++) {
        const g = GALAXY_PIXELS[i];
        // Inner arms revolve slightly faster than outer dust
        const ang = g.baseAngle + spin * (1.28 - g.r * 0.45);
        const lx = Math.cos(ang) * g.r;
        const lz = Math.sin(ang) * g.r;
        const ly = g.zOffset;

        // Tilt plane in 3D + apply subtle roll
        const ty = ly * cosT - lz * sinT;
        const tz = ly * sinT + lz * cosT;
        const sx = lx * cosR - ty * sinR;
        const sy = lx * sinR + ty * cosR;

        const persp = 3.2 / (3.2 - tz);
        const screenX = gxCenter + sx * galaxyScale * persp;
        const screenY = gyCenter + sy * galaxyScale * persp;

        const qx = Math.round(screenX / cell);
        const qy = Math.round(screenY / cell);
        const key = `${qx},${qy}`;
        if (seenGalaxyCells.has(key)) continue;
        seenGalaxyCells.add(key);

        const shimmer = ((twinkleStep + g.phase) % 12) === 0 ? 0.95 : 0.78;
        ctx.globalAlpha = shimmer;
        ctx.fillStyle = g.shade;
        const block = g.size === 2 ? cell * 2 - 1 : cell;
        ctx.fillRect(qx * cell, qy * cell, block, block);
      }

      // 5. Stepped 8-Bit Monochrome Shooting Stars
      if (!prefersReduced) {
        if (timeSec >= nextMeteorSec) {
          const seed = Math.floor(timeSec * 10);
          meteors.push({
            x: width * (0.15 + hash01(seed) * 0.75),
            y: height * (0.04 + hash01(seed + 7) * 0.28),
            vx: (hash01(seed + 13) > 0.5 ? -1 : 1) * (420 + hash01(seed + 19) * 200),
            vy: 230 + hash01(seed + 23) * 140,
            life: 0,
            maxLife: 0.95,
          });
          nextMeteorSec = timeSec + 3.2 + hash01(seed + 31) * 3.8;
        }

        const dt = 0.016;
        for (let m = meteors.length - 1; m >= 0; m--) {
          const met = meteors[m];
          met.x += met.vx * dt;
          met.y += met.vy * dt;
          met.life += dt;
          if (met.life >= met.maxLife) {
            meteors.splice(m, 1);
            continue;
          }

          const trailSteps = 8;
          for (let t = 0; t < trailSteps; t++) {
            const tx = met.x - met.vx * t * 0.014;
            const ty = met.y - met.vy * t * 0.014;
            const px = Math.floor(tx / cell) * cell;
            const py = Math.floor(ty / cell) * cell;
            ctx.globalAlpha = Math.max(0, (1 - t / trailSteps) * (1 - met.life / met.maxLife));
            ctx.fillStyle = t === 0 ? "#ffffff" : t < 4 ? "#d4d4d4" : "#737373";
            ctx.fillRect(px, py, cell, cell);
          }
        }
      }

      ctx.globalAlpha = 1;

      if (!prefersReduced) {
        animId = window.requestAnimationFrame(drawFrame);
      }
    };

    animId = window.requestAnimationFrame(drawFrame);

    return () => {
      window.removeEventListener("resize", handleResize);
      window.removeEventListener("mousemove", handleMouseMove);
      if (animId) window.cancelAnimationFrame(animId);
    };
  }, []);

  return (
    <div
      aria-hidden="true"
      className="pixel-galaxy-backdrop pointer-events-none fixed inset-0 z-0 overflow-hidden select-none"
    >
      <canvas ref={canvasRef} className="block h-full w-full" />
    </div>
  );
}
