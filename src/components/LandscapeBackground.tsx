"use client";

import React, { useEffect, useRef } from "react";

interface SamplePoint {
  x: number;
  y: number;
  z: number;
  kind: "stem" | "leaf" | "core" | "petal";
  edgeFactor: number; // 0 = dense interior, 1 = outer tip / edge
  id: number;
}

interface GridCell {
  gx: number;
  gy: number;
  z: number;
  kind: SamplePoint["kind"];
  edgeFactor: number;
  id: number;
}

const ACCENT_PALETTE = [
  "#e11d48", // crimson
  "#f59e0b", // amber gold
  "#ba6333", // terracotta wood
  "#2563eb", // sapphire blue
  "#fb7185", // coral rose
];

function deterministicHash(a: number, b: number, c: number): number {
  let h = (a * 374761393 + b * 668265263 + c * 1442695041) | 0;
  h = ((h ^ (h >> 13)) * 1274126177) | 0;
  return ((h ^ (h >> 16)) >>> 0) / 4294967295;
}

/**
 * Generate 3D surface sample points for a blooming flower whose curvature,
 * petal tilt angle, and spread respond smoothly to `bloom` (0.15 .. 1.0).
 */
function buildFlowerPoints(bloom: number, timeSec: number): SamplePoint[] {
  const pts: SamplePoint[] = [];
  const eased = Math.max(0.08, Math.min(1, bloom));

  // 1. Gently swaying 3D stem (vertical y down from receptacle y=0.25 to bottom y=-3.2)
  const stemSteps = 38;
  for (let i = 0; i <= stemSteps; i++) {
    const t = i / stemSteps; // 0 = top receptacle, 1 = bottom base
    const y = 0.25 - t * 3.45;
    const swayX = Math.sin(t * 2.1 + timeSec * 0.65) * 0.09 * t;
    const swayZ = Math.cos(t * 1.7 + timeSec * 0.5) * 0.06 * t;
    const radius = 0.075 + (1 - t) * 0.035;
    for (let a = 0; a < 6; a++) {
      const ang = (a / 6) * Math.PI * 2;
      pts.push({
        x: swayX + Math.cos(ang) * radius,
        y,
        z: swayZ + Math.sin(ang) * radius,
        kind: "stem",
        edgeFactor: a % 2 === 0 ? 0.25 : 0.6,
        id: i * 10 + a,
      });
    }
  }

  // 2. Two sculpted leaves along mid-stem
  for (let side = 0; side < 2; side++) {
    const baseAngle = side * Math.PI + 0.6;
    const baseY = side === 0 ? -1.45 : -2.05;
    for (let u = 0; u <= 8; u++) {
      const fu = u / 8;
      const dist = fu * (0.55 + 0.45 * eased);
      const lift = Math.sin(fu * Math.PI) * 0.22 - fu * 0.12;
      const halfW = Math.sin(fu * Math.PI) * 0.22;
      for (let v = -2; v <= 2; v++) {
        const fv = (v / 2) * halfW;
        const cosA = Math.cos(baseAngle);
        const sinA = Math.sin(baseAngle);
        pts.push({
          x: cosA * dist - sinA * fv,
          y: baseY + lift,
          z: sinA * dist + cosA * fv,
          kind: "leaf",
          edgeFactor: Math.abs(v) === 2 || u >= 7 ? 0.85 : 0.2,
          id: 900 + side * 100 + u * 10 + (v + 3),
        });
      }
    }
  }

  // 3. Golden/Warm Receptacle Stamen Crown at top of stem
  for (let r = 0; r <= 4; r++) {
    const fr = r / 4;
    const rad = fr * (0.34 + 0.14 * eased);
    const count = Math.max(1, r * 6);
    for (let k = 0; k < count; k++) {
      const ang = (k / count) * Math.PI * 2 + r * 0.4;
      pts.push({
        x: Math.cos(ang) * rad,
        y: 0.34 + Math.cos(fr * Math.PI * 0.5) * 0.18,
        z: Math.sin(ang) * rad,
        kind: "core",
        edgeFactor: fr,
        id: 1400 + r * 30 + k,
      });
    }
  }

  // 4. Dual Petal Rings (Outer 8 broad petals + Inner 6 upright-curling petals)
  const petalTiers = [
    { count: 8, lenBase: 2.35, widthBase: 0.58, openTilt: 0.16 + 0.96 * eased, phase: 0.15, yBase: 0.24 },
    { count: 6, lenBase: 1.72, widthBase: 0.44, openTilt: 0.1 + 0.64 * eased, phase: 0.52, yBase: 0.34 },
  ];

  let pid = 2000;
  for (let tierIdx = 0; tierIdx < petalTiers.length; tierIdx++) {
    const tier = petalTiers[tierIdx];
    for (let p = 0; p < tier.count; p++) {
      const phi = (p / tier.count) * Math.PI * 2 + tier.phase;
      const cosP = Math.cos(phi);
      const sinP = Math.sin(phi);
      const flutter = Math.sin(timeSec * 1.1 + p * 1.4 + tierIdx) * 0.04 * eased;
      const petalTilt = tier.openTilt + flutter;

      const uSteps = 12;
      const vSteps = 4;
      for (let u = 1; u <= uSteps; u++) {
        const fu = u / uSteps;
        const len = fu * tier.lenBase * (0.48 + 0.52 * eased);
        // Sculpted petal outline: narrow base -> wide belly -> rounded tip
        const halfW = Math.sin(Math.pow(fu, 0.78) * Math.PI) * tier.widthBase * (0.55 + 0.45 * eased);
        // Arch outward as bloom opens
        const theta = petalTilt + fu * (0.28 + 0.38 * eased);
        const rDist = Math.sin(theta) * len + 0.18;
        const yPos = tier.yBase + Math.cos(theta) * len + Math.sin(fu * Math.PI) * 0.14;

        for (let v = -vSteps; v <= vSteps; v++) {
          const fv = (v / vSteps) * halfW;
          // Cup the petal slightly inward
          const cupLift = (fv * fv) * 0.35;
          const x = cosP * rDist - sinP * fv;
          const z = sinP * rDist + cosP * fv;
          const edgeFactor = Math.max(fu > 0.72 ? (fu - 0.72) / 0.28 : 0, Math.abs(v) / vSteps);

          pts.push({
            x,
            y: yPos + cupLift,
            z,
            kind: "petal",
            edgeFactor,
            id: pid++,
          });
        }
      }
    }
  }

  return pts;
}

/**
 * Fullscreen animated 3D pixel-mosaic blooming flower with a continuously
 * rotating orbit camera, crisp cream/walnut/terracotta/azure pixel tiles,
 * and dispersing pixel-pollen sparks matching the user's reference style.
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
    let mouseOffsetX = 0;
    let mouseOffsetY = 0;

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
      mouseOffsetX = (e.clientX / width - 0.5) * 0.32;
      mouseOffsetY = (e.clientY / height - 0.5) * 0.16;
    };

    handleResize();
    window.addEventListener("resize", handleResize);
    window.addEventListener("mousemove", handleMouseMove, { passive: true });

    const startMs = performance.now();

    const drawFrame = (nowMs: number) => {
      const timeSec = prefersReduced ? 4.2 : (nowMs - startMs) / 1000;

      // 1. Bright vibrant ivory-sky daylight gradient wash
      const bgGrad = ctx.createLinearGradient(0, 0, 0, height);
      bgGrad.addColorStop(0, "#eef7fd");
      bgGrad.addColorStop(0.42, "#fdfaf3");
      bgGrad.addColorStop(1, "#faebd6");
      ctx.fillStyle = bgGrad;
      ctx.fillRect(0, 0, width, height);

      // Soft sunlit center glow behind the blossom
      const cx = width * 0.5;
      const cy = height * 0.54;
      const haloGrad = ctx.createRadialGradient(
        cx,
        cy - height * 0.08,
        12,
        cx,
        cy,
        Math.max(width, height) * 0.56
      );
      haloGrad.addColorStop(0, "rgba(255, 250, 235, 0.95)");
      haloGrad.addColorStop(0.45, "rgba(254, 235, 200, 0.42)");
      haloGrad.addColorStop(1, "rgba(253, 250, 243, 0)");
      ctx.fillStyle = haloGrad;
      ctx.fillRect(0, 0, width, height);

      // 2. Smooth Bloom Envelope: unfurls 0.15 -> 1.0 over first 3.6s, then breathes 0.62 <-> 1.0
      let bloom = 1.0;
      if (!prefersReduced) {
        if (timeSec < 3.6) {
          const u = timeSec / 3.6;
          bloom = 0.16 + 0.84 * (1 - Math.pow(1 - u, 3));
        } else {
          bloom = 0.81 + 0.19 * Math.sin((timeSec - 3.6) * 0.52 + Math.PI * 0.5);
        }
      }

      // 3. Rotating 3D Camera Orbit (360° yaw rotation + gentle pitch elevation wave)
      const yaw = timeSec * 0.38 + mouseOffsetX;
      const pitch = 0.42 + 0.22 * Math.sin(timeSec * 0.44) + mouseOffsetY;
      const cosY = Math.cos(yaw);
      const sinY = Math.sin(yaw);
      const cosP = Math.cos(pitch);
      const sinP = Math.sin(pitch);

      const scale = Math.min(width, height) * 0.17;
      const cellSize = Math.max(9, Math.min(14, Math.round(Math.min(width, height) / 70)));
      const camDist = 8.2;

      const points = buildFlowerPoints(bloom, timeSec);
      const gridMap = new Map<string, GridCell>();

      for (let i = 0; i < points.length; i++) {
        const pt = points[i];
        // Rotate around Y (orbit yaw)
        const rx = pt.x * cosY - pt.z * sinY;
        const rz1 = pt.x * sinY + pt.z * cosY;
        // Tilt around X (camera pitch)
        const ry = pt.y * cosP - rz1 * sinP;
        const rz = pt.y * sinP + rz1 * cosP;

        const persp = camDist / (camDist - rz);
        const sx = cx + rx * scale * persp;
        const sy = cy - ry * scale * persp;

        const gx = Math.round(sx / cellSize);
        const gy = Math.round(sy / cellSize);
        const key = `${gx},${gy}`;

        const prev = gridMap.get(key);
        if (!prev || rz > prev.z) {
          gridMap.set(key, {
            gx,
            gy,
            z: rz,
            kind: pt.kind,
            edgeFactor: pt.edgeFactor,
            id: pt.id,
          });
        }
      }

      // Painter sort back-to-front by quantized z
      const cells = Array.from(gridMap.values()).sort((a, b) => a.z - b.z);
      const pulseTick = Math.floor(timeSec * 2.5);

      // 4. Halftone Dispersion Halo Particles (outer scattered tiny squares matching uploaded image)
      const haloRingDrawn = new Set<string>();
      for (let i = 0; i < cells.length; i++) {
        const c = cells[i];
        if (c.edgeFactor < 0.55) continue;

        const burst = deterministicHash(c.gx, c.gy, 71);
        if (burst < 0.35) continue;

        const dirs = [
          [1, 0],
          [-1, 0],
          [0, 1],
          [0, -1],
          [1, -1],
          [-1, -1],
          [2, -1],
          [-2, 1],
        ];
        const dir = dirs[Math.floor(burst * 100) % dirs.length];
        const nx = c.gx + dir[0];
        const ny = c.gy + dir[1];
        const nKey = `${nx},${ny}`;
        if (gridMap.has(nKey) || haloRingDrawn.has(nKey)) continue;
        haloRingDrawn.add(nKey);

        const colorPick = deterministicHash(nx, ny, pulseTick >> 1);
        const px = nx * cellSize;
        const py = ny * cellSize;
        const tinySize = Math.max(3, Math.floor(cellSize * (colorPick > 0.5 ? 0.45 : 0.62)));
        const pad = Math.floor((cellSize - tinySize) / 2);

        ctx.globalAlpha = 0.68;
        ctx.fillStyle =
          ACCENT_PALETTE[Math.floor(colorPick * ACCENT_PALETTE.length) % ACCENT_PALETTE.length];
        ctx.fillRect(px + pad, py + pad, tinySize, tinySize);

        // Second tiny drifting outer spore
        if (burst > 0.78) {
          const sx = (nx + dir[0]) * cellSize + Math.floor(cellSize * 0.3);
          const sy = (ny + dir[1] - (prefersReduced ? 0 : Math.floor((timeSec * 1.4) % 2))) * cellSize;
          ctx.globalAlpha = 0.42;
          ctx.fillRect(sx, sy, Math.max(2, tinySize - 2), Math.max(2, tinySize - 2));
        }
      }

      // 5. Render Crisp Quantized Mosaic Cells (Ivory/Cream Core + Multi-Color Accent Borders)
      ctx.globalAlpha = 0.86;
      const tileW = Math.max(4, cellSize - 1);

      for (let i = 0; i < cells.length; i++) {
        const c = cells[i];
        const px = c.gx * cellSize;
        const py = c.gy * cellSize;
        const h = deterministicHash(c.gx, c.gy, c.id % 19);

        let fill = "#fffdf6";
        let stroke = "#422617";

        if (c.kind === "stem") {
          if (c.edgeFactor > 0.48 && h > 0.55) {
            fill = h > 0.78 ? "#ba6333" : "#f59e0b";
          } else {
            fill = h > 0.4 ? "#fffaf0" : "#eec99d";
          }
          stroke = "#422617";
        } else if (c.kind === "leaf") {
          fill = c.edgeFactor > 0.6 ? "#22c55e" : "#16a34a";
          if (h > 0.82) fill = "#f59e0b";
          stroke = "#14532d";
        } else if (c.kind === "core") {
          fill = h > 0.5 ? "#fbbf24" : "#f97316";
          if (h < 0.2) fill = "#dc2626";
          stroke = "#422617";
        } else {
          // Petal cell: bright creamy interior, terracotta/red/amber/cobalt edge mosaic
          const isOuterMosaic =
            c.edgeFactor > 0.68 ||
            !gridMap.has(`${c.gx + 1},${c.gy}`) ||
            !gridMap.has(`${c.gx - 1},${c.gy}`) ||
            !gridMap.has(`${c.gx},${c.gy - 1}`) ||
            !gridMap.has(`${c.gx},${c.gy + 1}`);

          if (isOuterMosaic && h > 0.34) {
            const cIdx = Math.floor(h * 20) % ACCENT_PALETTE.length;
            fill = ACCENT_PALETTE[cIdx];
          } else if (c.edgeFactor > 0.45 && h > 0.66) {
            fill = "#fde68a";
          } else {
            fill = h > 0.25 ? "#fffef9" : "#fef5e4";
          }
          stroke = "#422617";
        }

        ctx.fillStyle = fill;
        ctx.fillRect(px, py, tileW, tileW);

        // Crisp 1px pixel-tile outline matching the reference mosaic artwork
        ctx.strokeStyle = stroke;
        ctx.lineWidth = 1;
        ctx.strokeRect(px + 0.5, py + 0.5, tileW - 1, tileW - 1);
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
      className="pixel-flower-backdrop pointer-events-none fixed inset-0 -z-10 overflow-hidden select-none"
    >
      <canvas ref={canvasRef} className="block h-full w-full" />
    </div>
  );
}
