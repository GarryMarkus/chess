"use client";

import React, { useEffect, useRef } from "react";

interface GalaxyPixel {
  r: number;
  baseAngle: number;
  zOffset: number;
  shade: string;
  size: number;
  phase: number;
  isCluster?: boolean;
}

interface PixelStar {
  xFrac: number;
  yFrac: number;
  layer: number; // 0 = far, 1 = mid, 2 = near
  isCross: boolean;
  isDiamond: boolean;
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
  length: number;
}

function hash01(n: number): number {
  let x = (n * 1664525 + 1013904223) | 0;
  x = ((x ^ (x >> 13)) * 1274126177) | 0;
  return ((x ^ (x >> 16)) >>> 0) / 4294967295;
}

const GALAXY_SHADES = [
  "#ffffff",
  "#ededed",
  "#cfcfcf",
  "#9e9e9e",
  "#6e6e6e",
  "#424242",
];

function buildSpiralGalaxyPixels(): GalaxyPixel[] {
  const list: GalaxyPixel[] = [];

  // 1. Central barred stellar bulge (dense glowing monochrome core)
  for (let i = 0; i < 160; i++) {
    const h1 = hash01(i * 11 + 2);
    const h2 = hash01(i * 17 + 5);
    const h3 = hash01(i * 29 + 7);
    const barAngle = (h1 > 0.5 ? 0 : Math.PI) + (h2 - 0.5) * 0.65;
    const rad = Math.pow(h3, 1.35) * 0.24;
    list.push({
      r: rad,
      baseAngle: barAngle,
      zOffset: (h2 - 0.5) * 0.08,
      shade: rad < 0.1 ? GALAXY_SHADES[0] : GALAXY_SHADES[1],
      size: rad < 0.12 ? 2 : 1,
      phase: Math.floor(h1 * 20),
    });
  }

  // 2. Two primary dense spiral arms + two wispy outer spur arms
  const totalArmPixels = 980;
  for (let i = 0; i < totalArmPixels; i++) {
    const h1 = hash01(i * 7 + 1);
    const h2 = hash01(i * 13 + 3);
    const h3 = hash01(i * 19 + 9);
    const h4 = hash01(i * 37 + 13);

    const isSpur = i >= 680;
    const arm = isSpur ? (i % 2) + 0.5 : i % 2;
    const t = Math.pow(h1, isSpur ? 0.72 : 0.88);
    const radius = (isSpur ? 0.22 : 0.08) + t * 0.98;

    const scatterScale = isSpur ? 0.36 + t * 0.68 : 0.2 + t * 0.58;
    const scatter = (h2 - 0.5) * scatterScale;
    const baseAngle =
      (arm / 2) * Math.PI * 2 + radius * 4.8 + scatter;
    const zOffset = (h3 - 0.5) * (0.14 * (1 - t * 0.55));

    const shadeIdx = Math.min(
      5,
      Math.floor(t * 4.3 + h3 * 1.4 + (isSpur ? 0.8 : 0))
    );

    list.push({
      r: radius,
      baseAngle,
      zOffset,
      shade: radius < 0.14 ? "#ffffff" : GALAXY_SHADES[shadeIdx],
      size: !isSpur && radius < 0.32 && h4 > 0.45 ? 2 : 1,
      phase: Math.floor(h2 * 24),
      isCluster: h4 > 0.94 && radius > 0.25 && radius < 0.85,
    });
  }

  return list;
}

function buildStarfield(): PixelStar[] {
  const stars: PixelStar[] = [];
  const shades = ["#3f3f46", "#6b6b6b", "#a3a3a3", "#e5e5e5", "#ffffff"];
  for (let i = 0; i < 270; i++) {
    const h1 = hash01(i * 23 + 11);
    const h2 = hash01(i * 31 + 17);
    const h3 = hash01(i * 41 + 29);
    const h4 = hash01(i * 53 + 37);
    const layer = i < 150 ? 0 : i < 225 ? 1 : 2;
    const isCross = layer === 2 && h3 > 0.52;
    const isDiamond = layer === 1 && h4 > 0.82;
    stars.push({
      xFrac: h1,
      yFrac: h2,
      layer,
      isCross,
      isDiamond,
      shade: shades[Math.min(4, layer + (h3 > 0.55 ? 2 : 1))],
      phase: Math.floor(h3 * 28),
    });
  }
  return stars;
}

// Fixed constellation anchor fractions (subtle crisp monochrome star bridges)
const CONSTELLATIONS: Array<[number, number][]> = [
  [
    [0.09, 0.17],
    [0.14, 0.22],
    [0.19, 0.18],
    [0.24, 0.25],
    [0.18, 0.3],
  ],
  [
    [0.72, 0.72],
    [0.78, 0.68],
    [0.84, 0.74],
    [0.89, 0.67],
  ],
];

const GALAXY_PIXELS = buildSpiralGalaxyPixels();
const STARFIELD = buildStarfield();

/**
 * Fullscreen detailed 8-bit monochrome Black & White Galaxy backdrop:
 * - Central barred 4-arm logarithmic spiral galaxy with dithered dust clusters
 * - Companion distant micro-spiral & drifting constellation anchors
 * - Multi-depth parallax starfield with stepped cross & diamond glints
 * - Dithered ringed gas giant planet + orbiting pixel satellite
 * - Stepped monochrome shooting stars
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
    let nextMeteorSec = 1.6;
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
      mouseTiltX = (e.clientX / width - 0.5) * 0.16;
      mouseTiltY = (e.clientY / height - 0.5) * 0.12;
    };

    handleResize();
    window.addEventListener("resize", handleResize);
    window.addEventListener("mousemove", handleMouseMove, { passive: true });

    const startMs = performance.now();

    const drawPixelLine = (
      x0: number,
      y0: number,
      x1: number,
      y1: number,
      cell: number,
      color: string,
      alpha: number
    ) => {
      const steps = Math.max(4, Math.floor(Math.hypot(x1 - x0, y1 - y0) / (cell * 3)));
      ctx.fillStyle = color;
      ctx.globalAlpha = alpha;
      for (let s = 1; s < steps; s += 2) {
        const u = s / steps;
        const px = Math.floor((x0 + (x1 - x0) * u) / cell) * cell;
        const py = Math.floor((y0 + (y1 - y0) * u) / cell) * cell;
        ctx.fillRect(px, py, cell, cell);
      }
    };

    const drawFrame = (nowMs: number) => {
      const timeSec = prefersReduced ? 8.0 : (nowMs - startMs) / 1000;
      const cell = Math.max(3, Math.min(4, Math.round(Math.min(width, height) / 240)));

      // 1. Deep Pitch-Black Space Void + Faint Galactic Core Aura
      ctx.fillStyle = "#040404";
      ctx.fillRect(0, 0, width, height);

      const gxCenter = width * 0.51;
      const gyCenter = height * 0.49;
      const nebulaRadius = Math.max(width, height) * 0.62;
      const glow = ctx.createRadialGradient(
        gxCenter,
        gyCenter,
        8,
        gxCenter,
        gyCenter,
        nebulaRadius
      );
      glow.addColorStop(0, "rgba(255, 255, 255, 0.11)");
      glow.addColorStop(0.28, "rgba(210, 210, 210, 0.045)");
      glow.addColorStop(0.65, "rgba(120, 120, 120, 0.02)");
      glow.addColorStop(1, "rgba(4, 4, 4, 0)");
      ctx.fillStyle = glow;
      ctx.fillRect(0, 0, width, height);

      // 2. Stepped Constellation Bridges
      for (let cIdx = 0; cIdx < CONSTELLATIONS.length; cIdx++) {
        const chain = CONSTELLATIONS[cIdx];
        for (let k = 0; k < chain.length - 1; k++) {
          drawPixelLine(
            chain[k][0] * width,
            chain[k][1] * height,
            chain[k + 1][0] * width,
            chain[k + 1][1] * height,
            cell,
            "#525252",
            0.38
          );
        }
        for (let k = 0; k < chain.length; k++) {
          const ax = Math.floor((chain[k][0] * width) / cell) * cell;
          const ay = Math.floor((chain[k][1] * height) / cell) * cell;
          ctx.globalAlpha = 0.72;
          ctx.fillStyle = "#e5e5e5";
          ctx.fillRect(ax, ay, cell, cell);
        }
      }

      // 3. Multi-Depth Parallax Twinkling 8-Bit Starfield
      const twinkleStep = Math.floor(timeSec * 3.6);
      for (let i = 0; i < STARFIELD.length; i++) {
        const s = STARFIELD[i];
        const drift = timeSec * (1.8 + s.layer * 3.4);
        const rawX = ((s.xFrac * width - drift) % width + width) % width;
        const rawY = ((s.yFrac * height + drift * 0.14) % height + height) % height;
        const px = Math.floor(rawX / cell) * cell;
        const py = Math.floor(rawY / cell) * cell;

        const blink = (twinkleStep + s.phase) % 10;
        ctx.globalAlpha = blink === 0 ? 0.22 : blink <= 2 ? 0.96 : 0.68;
        ctx.fillStyle = s.shade;

        if (s.isCross) {
          const arm = blink % 4 === 0 ? cell * 2 : cell;
          ctx.fillRect(px, py, cell, cell);
          ctx.fillRect(px - arm, py, arm, cell);
          ctx.fillRect(px + cell, py, arm, cell);
          ctx.fillRect(px, py - arm, cell, arm);
          ctx.fillRect(px, py + cell, cell, arm);
        } else if (s.isDiamond) {
          ctx.fillRect(px, py - cell, cell, cell);
          ctx.fillRect(px - cell, py, cell * 3, cell);
          ctx.fillRect(px, py + cell, cell, cell);
        } else {
          ctx.fillRect(px, py, cell, cell);
        }
      }

      // 4. Distant Companion Micro-Spiral Galaxy (bottom-left cosmic depth)
      const compX = width * 0.16;
      const compY = height * 0.78;
      const compSpin = -timeSec * 0.14;
      for (let p = 0; p < 54; p++) {
        const t = p / 54;
        const ang = (p % 2) * Math.PI + t * 4.2 + compSpin;
        const r = (0.08 + t * 0.92) * Math.min(width, height) * 0.075;
        const px = Math.floor((compX + Math.cos(ang) * r) / cell) * cell;
        const py = Math.floor((compY + Math.sin(ang) * r * 0.56) / cell) * cell;
        ctx.globalAlpha = 0.65 - t * 0.35;
        ctx.fillStyle = t < 0.25 ? "#ffffff" : "#a3a3a3";
        ctx.fillRect(px, py, cell, cell);
      }

      // 5. Dithered 8-Bit Ringed Planet + Orbiting Pixel Satellite (upper-right sky)
      const planetCx = Math.floor((width * 0.85) / cell) * cell;
      const planetCy = Math.floor((height * 0.19) / cell) * cell;
      const pR = 8;

      // Back half of ring
      for (let a = 180; a < 360; a += 6) {
        const rad = (a * Math.PI) / 180;
        for (let ringBand = 0; ringBand < 2; ringBand++) {
          const rr = 12 + ringBand * 2;
          const rx = Math.cos(rad) * rr;
          const ry = Math.sin(rad) * (rr * 0.34);
          const tiltRx = rx * 0.92 - ry * 0.38;
          const tiltRy = rx * 0.38 + ry * 0.92;
          ctx.globalAlpha = ringBand === 0 ? 0.55 : 0.32;
          ctx.fillStyle = ringBand === 0 ? "#d4d4d4" : "#737373";
          ctx.fillRect(
            planetCx + Math.round(tiltRx) * cell,
            planetCy + Math.round(tiltRy) * cell,
            cell,
            cell
          );
        }
      }

      // Dithered banded sphere body
      for (let dy = -pR; dy <= pR; dy++) {
        for (let dx = -pR; dx <= pR; dx++) {
          if (dx * dx + dy * dy > pR * pR) continue;
          const shadowSide = dx + dy * 0.5 > 2.2;
          if (shadowSide && (dx + dy) % 2 === 0) continue;
          ctx.globalAlpha = shadowSide ? 0.3 : 0.88;
          const bandShade =
            shadowSide
              ? "#404040"
              : Math.abs(dy) % 3 === 0
                ? "#e5e5e5"
                : dx - dy < -2
                  ? "#ffffff"
                  : "#a3a3a3";
          ctx.fillStyle = bandShade;
          ctx.fillRect(planetCx + dx * cell, planetCy + dy * cell, cell, cell);
        }
      }

      // Front half of ring
      for (let a = 0; a < 180; a += 5) {
        const rad = (a * Math.PI) / 180;
        for (let ringBand = 0; ringBand < 2; ringBand++) {
          const rr = 12 + ringBand * 2;
          const rx = Math.cos(rad) * rr;
          const ry = Math.sin(rad) * (rr * 0.34);
          const tiltRx = rx * 0.92 - ry * 0.38;
          const tiltRy = rx * 0.38 + ry * 0.92;
          ctx.globalAlpha = ringBand === 0 ? 0.86 : 0.5;
          ctx.fillStyle = ringBand === 0 ? "#ffffff" : "#a3a3a3";
          ctx.fillRect(
            planetCx + Math.round(tiltRx) * cell,
            planetCy + Math.round(tiltRy) * cell,
            cell,
            cell
          );
        }
      }

      // Orbiting pixel satellite moon circling planet
      const satAng = timeSec * 0.55;
      const satX = planetCx + Math.round(Math.cos(satAng) * 18) * cell;
      const satY = planetCy + Math.round(Math.sin(satAng) * 8) * cell;
      ctx.globalAlpha = 0.9;
      ctx.fillStyle = "#ffffff";
      ctx.fillRect(satX, satY, cell * 2, cell * 2);

      // 6. Detailed 3D Barred 4-Arm Logarithmic Spiral Galaxy Vortex
      const galaxyScale = Math.min(width, height) * 0.47;
      const spin = timeSec * 0.085;
      const tilt = 0.64 + Math.sin(timeSec * 0.19) * 0.09 + mouseTiltY;
      const cosT = Math.cos(tilt);
      const sinT = Math.sin(tilt);
      const roll = -0.32 + mouseTiltX;
      const cosR = Math.cos(roll);
      const sinR = Math.sin(roll);

      const seenGalaxyCells = new Set<string>();
      for (let i = 0; i < GALAXY_PIXELS.length; i++) {
        const g = GALAXY_PIXELS[i];
        const ang = g.baseAngle + spin * (1.35 - g.r * 0.48);
        const lx = Math.cos(ang) * g.r;
        const lz = Math.sin(ang) * g.r;
        const ly = g.zOffset;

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

        const shimmer = (twinkleStep + g.phase) % 11 === 0 ? 0.96 : 0.78;
        ctx.globalAlpha = shimmer;
        ctx.fillStyle = g.shade;
        const block = g.size === 2 ? cell * 2 - 1 : cell;
        ctx.fillRect(qx * cell, qy * cell, block, block);

        if (g.isCluster) {
          ctx.globalAlpha = 0.55;
          ctx.fillStyle = "#ffffff";
          ctx.fillRect((qx + 1) * cell, qy * cell, cell, cell);
          ctx.fillRect(qx * cell, (qy - 1) * cell, cell, cell);
        }
      }

      // 7. Stepped 8-Bit Shooting Stars
      if (!prefersReduced) {
        if (timeSec >= nextMeteorSec) {
          const seed = Math.floor(timeSec * 10);
          meteors.push({
            x: width * (0.12 + hash01(seed) * 0.78),
            y: height * (0.04 + hash01(seed + 7) * 0.3),
            vx: (hash01(seed + 13) > 0.5 ? -1 : 1) * (460 + hash01(seed + 19) * 220),
            vy: 230 + hash01(seed + 23) * 150,
            life: 0,
            maxLife: 1.0,
            length: 10 + Math.floor(hash01(seed + 29) * 6),
          });
          nextMeteorSec = timeSec + 2.2 + hash01(seed + 31) * 3.0;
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

          for (let t = 0; t < met.length; t++) {
            const tx = met.x - met.vx * t * 0.012;
            const ty = met.y - met.vy * t * 0.012;
            const px = Math.floor(tx / cell) * cell;
            const py = Math.floor(ty / cell) * cell;
            ctx.globalAlpha = Math.max(0, (1 - t / met.length) * (1 - met.life / met.maxLife));
            ctx.fillStyle = t === 0 ? "#ffffff" : t < 5 ? "#d4d4d4" : "#737373";
            ctx.fillRect(px, py, t === 0 ? cell * 2 - 1 : cell, t === 0 ? cell * 2 - 1 : cell);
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
