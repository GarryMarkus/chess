"use client";
import React, { useEffect, useRef } from "react";
function hash01(n) {
    let x = (n * 1664525 + 1013904223) | 0;
    x = ((x ^ (x >> 13)) * 1274126177) | 0;
    return ((x ^ (x >> 16)) >>> 0) / 4294967295;
}
const STAR_COLORS = ["#e0f2fe", "#fef3c7", "#ffffff", "#bfdbfe", "#fde68a", "#94a3b8"];
function buildStars() {
    const list = [];
    for (let i = 0; i < 250; i++) {
        const h1 = hash01(i * 19 + 3);
        const h2 = hash01(i * 29 + 7);
        const h3 = hash01(i * 41 + 11);
        const layer = i < 140 ? 0 : i < 210 ? 1 : 2;
        list.push({
            xFrac: h1,
            yFrac: h2,
            layer,
            isCross: layer === 2 && h3 > 0.45,
            color: STAR_COLORS[Math.floor(h3 * STAR_COLORS.length) % STAR_COLORS.length],
            phase: Math.floor(h2 * 24),
        });
    }
    return list;
}
function buildAsteroidBelt() {
    const list = [];
    const shades = ["#a8a29e", "#78716c", "#d6d3d1", "#b45309", "#57534e"];
    for (let i = 0; i < 115; i++) {
        const h1 = hash01(i * 17 + 5);
        const h2 = hash01(i * 31 + 13);
        const h3 = hash01(i * 47 + 19);
        list.push({
            rFrac: 0.255 + (h1 - 0.5) * 0.042,
            angle: h2 * Math.PI * 2,
            speed: 0.17 + (h3 - 0.5) * 0.03,
            color: shades[Math.floor(h3 * shades.length) % shades.length],
            zOff: (h3 - 0.5) * 0.015,
        });
    }
    return list;
}
const PLANETS = [
    { name: "Mercury", orbitFrac: 0.105, radiusPxCells: 2, speed: 0.62, startAngle: 0.7, drawType: "rock" },
    { name: "Venus", orbitFrac: 0.145, radiusPxCells: 3, speed: 0.44, startAngle: 2.3, drawType: "venus" },
    { name: "Earth", orbitFrac: 0.19, radiusPxCells: 4, speed: 0.31, startAngle: 4.1, drawType: "earth" },
    { name: "Mars", orbitFrac: 0.23, radiusPxCells: 3, speed: 0.23, startAngle: 5.5, drawType: "mars" },
    // Asteroid belt sits cleanly at orbitFrac ~0.255
    { name: "Jupiter", orbitFrac: 0.31, radiusPxCells: 7, speed: 0.13, startAngle: 1.2, drawType: "jupiter" },
    { name: "Saturn", orbitFrac: 0.38, radiusPxCells: 6, speed: 0.092, startAngle: 3.6, drawType: "saturn" },
    { name: "Uranus", orbitFrac: 0.435, radiusPxCells: 4, speed: 0.062, startAngle: 5.1, drawType: "uranus" },
    { name: "Neptune", orbitFrac: 0.485, radiusPxCells: 4, speed: 0.045, startAngle: 2.8, drawType: "neptune" },
];
const OUTER_ORBIT_FRACS = [0.56, 0.66, 0.78, 0.92, 1.08, 1.26, 1.46, 1.72, 2.02];
function buildOuterBelt() {
    const list = [];
    const shades = ["#64748b", "#94a3b8", "#7dd3fc", "#475569"];
    for (let i = 0; i < 95; i++) {
        const h1 = hash01(i * 23 + 17);
        const h2 = hash01(i * 37 + 29);
        const h3 = hash01(i * 59 + 41);
        list.push({
            rFrac: 0.56 + h1 * 1.1,
            angle: h2 * Math.PI * 2,
            speed: 0.025 + h3 * 0.03,
            color: shades[Math.floor(h3 * shades.length) % shades.length],
            zOff: (h3 - 0.5) * 0.025,
        });
    }
    return list;
}
const STARS = buildStars();
const ASTEROIDS = buildAsteroidBelt();
const OUTER_BELT = buildOuterBelt();
/**
 * Fullscreen animated 8-bit Solar System backdrop in vivid cosmic colors:
 * Glowing pixel Sun with flares, all 8 orbiting planets (including Earth + Moon,
 * banded Jupiter with Great Red Spot, Saturn with tilted rings, Asteroid Belt,
 * Uranus & Neptune), multi-color nebula wisps, and icy shooting comet.
 */
export function LandscapeBackground() {
    const canvasRef = useRef(null);
    useEffect(() => {
        const canvas = canvasRef.current;
        if (!canvas)
            return;
        const ctx = canvas.getContext("2d");
        if (!ctx)
            return;
        const prefersReduced = typeof window !== "undefined" &&
            window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        let animId = 0;
        let width = 0;
        let height = 0;
        let dpr = 1;
        let mouseTiltX = 0;
        let mouseTiltY = 0;
        let nextMeteorSec = 2.0;
        const meteors = [];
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
        const handleMouseMove = (e) => {
            if (!width || !height)
                return;
            mouseTiltX = (e.clientX / width - 0.5) * 0.14;
            mouseTiltY = (e.clientY / height - 0.5) * 0.1;
        };
        handleResize();
        window.addEventListener("resize", handleResize);
        window.addEventListener("mousemove", handleMouseMove, { passive: true });
        const startMs = performance.now();
        const drawPixelPlanet = (cx, cy, rCells, cell, kind, perspScale, timeSec) => {
            const r = Math.max(2, Math.round(rCells * perspScale));
            const baseX = Math.round(cx / cell) * cell;
            const baseY = Math.round(cy / cell) * cell;
            // Back half of planetary rings (Saturn & Uranus)
            if (kind === "saturn" || kind === "uranus") {
                const ringOuter = r + (kind === "saturn" ? 5 : 3);
                const ringInner = r + 2;
                for (let a = 180; a < 360; a += 6) {
                    const rad = (a * Math.PI) / 180;
                    for (let rr = ringInner; rr <= ringOuter; rr++) {
                        const rx = Math.cos(rad) * rr;
                        const ry = Math.sin(rad) * rr * 0.34;
                        const tx = kind === "uranus" ? ry : rx * 0.94 - ry * 0.34;
                        const ty = kind === "uranus" ? rx : rx * 0.34 + ry * 0.94;
                        ctx.globalAlpha = 0.72;
                        ctx.fillStyle =
                            kind === "saturn"
                                ? rr % 2 === 0
                                    ? "#fde68a"
                                    : "#d97706"
                                : "#a5f3fc";
                        ctx.fillRect(baseX + Math.round(tx) * cell, baseY + Math.round(ty) * cell, cell, cell);
                    }
                }
            }
            // Sphere pixel shading per planet
            for (let dy = -r; dy <= r; dy++) {
                for (let dx = -r; dx <= r; dx++) {
                    if (dx * dx + dy * dy > r * r)
                        continue;
                    const lit = dx * 0.4 + dy * 0.5 < 1.5;
                    let color = "#9ca3af";
                    if (kind === "rock") {
                        color = lit ? ((dx + dy) % 3 === 0 ? "#d6d3d1" : "#a8a29e") : "#57534e";
                    }
                    else if (kind === "venus") {
                        color = lit ? (Math.abs(dy) % 2 === 0 ? "#fef08a" : "#f59e0b") : "#b45309";
                    }
                    else if (kind === "earth") {
                        if (Math.abs(dy) >= r - 1) {
                            color = "#f8fafc"; // ice caps
                        }
                        else {
                            const land = Math.sin(dx * 0.9 + timeSec * 0.4) + Math.cos(dy * 1.1) > 0.45;
                            color = lit ? (land ? "#22c55e" : "#3b82f6") : land ? "#15803d" : "#1d4ed8";
                        }
                    }
                    else if (kind === "mars") {
                        if (dy === -r + 1 && Math.abs(dx) <= 1)
                            color = "#f8fafc";
                        else
                            color = lit ? (dx % 2 === 0 ? "#f97316" : "#ef4444") : "#991b1b";
                    }
                    else if (kind === "jupiter") {
                        const isSpot = dy === 1 && dx >= 0 && dx <= 2;
                        if (isSpot) {
                            color = "#dc2626";
                        }
                        else {
                            const band = Math.abs(dy) % 4;
                            color = lit
                                ? band === 0
                                    ? "#fef3c7"
                                    : band === 1
                                        ? "#f59e0b"
                                        : band === 2
                                            ? "#fed7aa"
                                            : "#c2410c"
                                : "#7c2d12";
                        }
                    }
                    else if (kind === "saturn") {
                        color = lit
                            ? Math.abs(dy) % 2 === 0
                                ? "#fef08a"
                                : "#eab308"
                            : "#a16207";
                    }
                    else if (kind === "uranus") {
                        color = lit ? "#67e8f9" : "#0e7490";
                    }
                    else if (kind === "neptune") {
                        color = lit ? (dy === 0 ? "#93c5fd" : "#3b82f6") : "#1e3a8a";
                    }
                    ctx.globalAlpha = lit ? 0.98 : 0.85;
                    ctx.fillStyle = color;
                    ctx.fillRect(baseX + dx * cell, baseY + dy * cell, cell, cell);
                }
            }
            // Front half of planetary rings (Saturn & Uranus)
            if (kind === "saturn" || kind === "uranus") {
                const ringOuter = r + (kind === "saturn" ? 5 : 3);
                const ringInner = r + 2;
                for (let a = 0; a < 180; a += 5) {
                    const rad = (a * Math.PI) / 180;
                    for (let rr = ringInner; rr <= ringOuter; rr++) {
                        const rx = Math.cos(rad) * rr;
                        const ry = Math.sin(rad) * rr * 0.34;
                        const tx = kind === "uranus" ? ry : rx * 0.94 - ry * 0.34;
                        const ty = kind === "uranus" ? rx : rx * 0.34 + ry * 0.94;
                        ctx.globalAlpha = 0.95;
                        ctx.fillStyle =
                            kind === "saturn"
                                ? rr % 2 === 0
                                    ? "#fef9c3"
                                    : "#f59e0b"
                                : "#cffafe";
                        ctx.fillRect(baseX + Math.round(tx) * cell, baseY + Math.round(ty) * cell, cell, cell);
                    }
                }
            }
            // Earth's Moon / Jupiter's Io
            if (kind === "earth" || kind === "jupiter") {
                const mAng = timeSec * (kind === "earth" ? 2.1 : 1.5);
                const mDist = r + 3;
                const mx = baseX + Math.round(Math.cos(mAng) * mDist) * cell;
                const my = baseY + Math.round(Math.sin(mAng) * mDist * 0.5) * cell;
                ctx.globalAlpha = 0.95;
                ctx.fillStyle = kind === "earth" ? "#e2e8f0" : "#fde047";
                ctx.fillRect(mx, my, cell, cell);
            }
        };
        const drawFrame = (nowMs) => {
            const timeSec = prefersReduced ? 6.4 : (nowMs - startMs) / 1000;
            const cell = Math.max(3, Math.min(5, Math.round(Math.min(width, height) / 215)));
            // 1. Deep Cosmic Night Backdrop + Soft Colorful Nebula Glows
            const bgGrad = ctx.createLinearGradient(0, 0, width, height);
            bgGrad.addColorStop(0, "#050712");
            bgGrad.addColorStop(0.5, "#070b1a");
            bgGrad.addColorStop(1, "#0b0714");
            ctx.fillStyle = bgGrad;
            ctx.fillRect(0, 0, width, height);
            const sunCx = width * 0.52;
            const sunCy = height * 0.51;
            const minDim = Math.min(width, height);
            // Subtle indigo/teal/amber galactic nebulae
            const neb1 = ctx.createRadialGradient(width * 0.18, height * 0.25, 10, width * 0.18, height * 0.25, minDim * 0.48);
            neb1.addColorStop(0, "rgba(56, 189, 248, 0.06)");
            neb1.addColorStop(1, "rgba(5, 7, 18, 0)");
            ctx.fillStyle = neb1;
            ctx.fillRect(0, 0, width, height);
            const neb2 = ctx.createRadialGradient(width * 0.84, height * 0.78, 10, width * 0.84, height * 0.78, minDim * 0.45);
            neb2.addColorStop(0, "rgba(236, 72, 153, 0.05)");
            neb2.addColorStop(1, "rgba(5, 7, 18, 0)");
            ctx.fillStyle = neb2;
            ctx.fillRect(0, 0, width, height);
            const sunAura = ctx.createRadialGradient(sunCx, sunCy, 8, sunCx, sunCy, minDim * 0.36);
            sunAura.addColorStop(0, "rgba(253, 224, 71, 0.15)");
            sunAura.addColorStop(0.45, "rgba(249, 115, 22, 0.05)");
            sunAura.addColorStop(1, "rgba(5, 7, 18, 0)");
            ctx.fillStyle = sunAura;
            ctx.fillRect(0, 0, width, height);
            // 2. Multi-Color Twinkling 8-Bit Starfield
            const twinkleStep = Math.floor(timeSec * 3.5);
            for (let i = 0; i < STARS.length; i++) {
                const s = STARS[i];
                const drift = timeSec * (1.5 + s.layer * 2.8);
                const rawX = ((s.xFrac * width - drift) % width + width) % width;
                const rawY = s.yFrac * height;
                const px = Math.floor(rawX / cell) * cell;
                const py = Math.floor(rawY / cell) * cell;
                const blink = (twinkleStep + s.phase) % 10;
                ctx.globalAlpha = blink === 0 ? 0.14 : blink <= 2 ? 0.56 : 0.38;
                ctx.fillStyle = s.color;
                if (s.isCross) {
                    const arm = blink % 4 === 0 ? cell * 2 : cell;
                    ctx.fillRect(px, py, cell, cell);
                    ctx.fillRect(px - arm, py, arm, cell);
                    ctx.fillRect(px + cell, py, arm, cell);
                    ctx.fillRect(px, py - arm, cell, arm);
                    ctx.fillRect(px, py + cell, cell, arm);
                }
                else {
                    ctx.fillRect(px, py, cell, cell);
                }
            }
            // Quiet pixel dust and tiny distant galaxies add depth around the edges.
            for (let i = 0; i < 80; i++) {
                const x = Math.floor(hash01(i * 53 + 8) * width / cell) * cell;
                const y = Math.floor(hash01(i * 71 + 9) * height / cell) * cell;
                ctx.globalAlpha = 0.09;
                ctx.fillStyle = i % 3 === 0 ? "#a5b4fc" : "#94a3b8";
                ctx.fillRect(x, y, cell, cell);
            }
            for (const [fx, fy] of [[0.08, 0.28], [0.9, 0.66], [0.79, 0.08]]) {
                const gx = Math.floor(width * fx / cell) * cell;
                const gy = Math.floor(height * fy / cell) * cell;
                for (let dx = -5; dx <= 5; dx++) {
                    const dy = Math.round(dx * 0.4);
                    ctx.globalAlpha = 0.12;
                    ctx.fillStyle = "#818cf8";
                    ctx.fillRect(gx + dx * cell, gy + dy * cell, cell, cell);
                    if (Math.abs(dx) < 3) {
                        ctx.fillRect(gx + dx * cell, gy + (dy - 1) * cell, cell, cell);
                    }
                }
                ctx.globalAlpha = 0.3;
                ctx.fillStyle = "#e0e7ff";
                ctx.fillRect(gx, gy, cell, cell);
            }
            // Camera tilt parameters for tilted 3D ecliptic orbits
            const eclipticSquash = 0.44 + Math.sin(timeSec * 0.15) * 0.05 + mouseTiltY;
            const planeRoll = -0.22 + mouseTiltX * 0.45;
            const cosR = Math.cos(planeRoll);
            const sinR = Math.sin(planeRoll);
            const projectOrbit = (rWorld, ang) => {
                const lx = Math.cos(ang) * rWorld;
                const lz = Math.sin(ang) * rWorld;
                const ly = lz * eclipticSquash;
                const rx = lx * cosR - ly * sinR;
                const ry = lx * sinR + ly * cosR;
                const depth = lz / (minDim * 0.52); // -1 back .. +1 front
                return { x: sunCx + rx, y: sunCy + ry, z: depth };
            };
            // 3. Crisp Dotted Pixel Orbit Paths (including outer rings reaching the lower background)
            ctx.fillStyle = "rgba(148, 163, 184, 0.13)";
            ctx.globalAlpha = 1;
            const orbitFracs = [...PLANETS.map((p) => p.orbitFrac), ...OUTER_ORBIT_FRACS];
            for (let oi = 0; oi < orbitFracs.length; oi++) {
                const rWorld = orbitFracs[oi] * minDim * 1.15;
                const steps = Math.max(44, Math.floor((rWorld * 2 * Math.PI) / (cell * 4.5)));
                ctx.fillStyle = oi < PLANETS.length ? "rgba(148, 163, 184, 0.13)" : "rgba(148, 163, 184, 0.1)";
                for (let s = 0; s < steps; s++) {
                    const pt = projectOrbit(rWorld, (s / steps) * Math.PI * 2);
                    if (pt.x < -cell || pt.x > width + cell || pt.y < -cell || pt.y > height + cell)
                        continue;
                    ctx.fillRect(Math.floor(pt.x / cell) * cell, Math.floor(pt.y / cell) * cell, cell - 1, cell - 1);
                }
            }
            for (const d of OUTER_BELT) {
                const rWorld = d.rFrac * minDim * 1.15;
                const pt = projectOrbit(rWorld, d.angle + timeSec * d.speed);
                const dy = pt.y + d.zOff * minDim;
                if (pt.x < -cell || pt.x > width + cell || dy < -cell || dy > height + cell)
                    continue;
                ctx.globalAlpha = 0.24;
                ctx.fillStyle = d.color;
                ctx.fillRect(Math.floor(pt.x / cell) * cell, Math.floor(dy / cell) * cell, cell, cell);
            }
            ctx.globalAlpha = 1;
            const queue = [{ kind: "sun", z: 0 }];
            for (const p of PLANETS) {
                const rWorld = p.orbitFrac * minDim * 1.15;
                const ang = p.startAngle + timeSec * p.speed;
                const pos = projectOrbit(rWorld, ang);
                queue.push({ kind: "planet", p, x: pos.x, y: pos.y, z: pos.z });
            }
            for (const a of ASTEROIDS) {
                const rWorld = a.rFrac * minDim * 1.15;
                const pos = projectOrbit(rWorld, a.angle + timeSec * a.speed);
                queue.push({
                    kind: "asteroid",
                    x: pos.x,
                    y: pos.y + a.zOff * minDim,
                    z: pos.z,
                    color: a.color,
                });
            }
            queue.sort((a, b) => a.z - b.z);
            // 5. Render Depth-Sorted Solar System
            for (const node of queue) {
                if (node.kind === "asteroid") {
                    ctx.globalAlpha = 0.44;
                    ctx.fillStyle = node.color;
                    ctx.fillRect(Math.floor(node.x / cell) * cell, Math.floor(node.y / cell) * cell, cell, cell);
                }
                else if (node.kind === "sun") {
                    const sunR = Math.max(7, Math.round(minDim * 0.012));
                    const sx = Math.round(sunCx / cell) * cell;
                    const sy = Math.round(sunCy / cell) * cell;
                    // Pulsing pixel solar flare corona
                    const flareStep = Math.floor(timeSec * 4) % 2;
                    ctx.globalAlpha = 0.65;
                    for (let dy = -sunR - 2; dy <= sunR + 2; dy++) {
                        for (let dx = -sunR - 2; dx <= sunR + 2; dx++) {
                            const d2 = dx * dx + dy * dy;
                            if (d2 <= sunR * sunR) {
                                const distRatio = Math.sqrt(d2) / sunR;
                                ctx.fillStyle =
                                    distRatio < 0.45
                                        ? "#ffffff"
                                        : distRatio < 0.74
                                            ? "#fef08a"
                                            : distRatio < 0.92
                                                ? "#f59e0b"
                                                : "#ea580c";
                                ctx.fillRect(sx + dx * cell, sy + dy * cell, cell, cell);
                            }
                            else if (d2 <= (sunR + 2) * (sunR + 2) &&
                                (dx + dy + flareStep) % 3 === 0) {
                                ctx.fillStyle = "#dc2626";
                                ctx.fillRect(sx + dx * cell, sy + dy * cell, cell, cell);
                            }
                        }
                    }
                }
                else {
                    const perspScale = 0.92 + node.z * 0.14;
                    drawPixelPlanet(node.x, node.y, node.p.radiusPxCells, cell, node.p.drawType, perspScale, timeSec);
                }
            }
            // 6. Occasional Icy Cyan-Gold Comet / Shooting Stars
            if (!prefersReduced) {
                if (timeSec >= nextMeteorSec) {
                    const seed = Math.floor(timeSec * 10);
                    meteors.push({
                        x: width * (0.1 + hash01(seed) * 0.8),
                        y: height * (0.04 + hash01(seed + 7) * 0.28),
                        vx: (hash01(seed + 13) > 0.5 ? -1 : 1) * (430 + hash01(seed + 19) * 200),
                        vy: 210 + hash01(seed + 23) * 140,
                        life: 0,
                        maxLife: 1.05,
                        length: 11,
                        color: hash01(seed + 29) > 0.45 ? "#67e8f9" : "#fde68a",
                    });
                    nextMeteorSec = timeSec + 2.4 + hash01(seed + 31) * 3.0;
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
                        ctx.fillStyle = t === 0 ? "#ffffff" : met.color;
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
            if (animId)
                window.cancelAnimationFrame(animId);
        };
    }, []);
    return (<div aria-hidden="true" className="pixel-galaxy-backdrop pointer-events-none fixed inset-0 z-0 overflow-hidden select-none">
      <canvas ref={canvasRef} className="block h-full w-full opacity-75"/>
      <div className="absolute inset-0" style={{
            background: "radial-gradient(ellipse 78% 64% at 50% 24%, rgba(5, 7, 18, 0.54) 0%, rgba(5, 7, 18, 0.2) 70%, rgba(5, 7, 18, 0.26) 100%)",
        }}/>
    </div>);
}
