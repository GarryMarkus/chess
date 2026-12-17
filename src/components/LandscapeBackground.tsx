"use client";

/**
 * Fullscreen vibrant sunlit valley landscape backdrop.
 * Blends crisp azure daylight sky, luminous golden sun bloom, emerald highlands,
 * and warm terracotta-walnut foreground ridges tuned to the chessboard wood palette
 * (#eec99d birch, #ba6333 cherrywood, #422617 walnut).
 */
export function LandscapeBackground() {
  return (
    <div
      aria-hidden="true"
      className="pointer-events-none fixed inset-0 -z-10 overflow-hidden select-none"
    >
      {/* Bright luminous daylight sky gradient */}
      <div
        className="absolute inset-0"
        style={{
          background: "var(--landscape-sky)",
        }}
      />

      {/* Warm sunlit golden horizon bloom */}
      <div
        className="absolute inset-x-0 bottom-[18%] h-[54%] opacity-85 blur-3xl"
        style={{
          background: "var(--landscape-glow)",
        }}
      />

      {/* Radiant afternoon sun disc & soft halo */}
      <div
        className="absolute right-[12%] top-[9%] h-28 w-28 rounded-full sm:h-36 sm:w-36"
        style={{
          background: "var(--landscape-orb)",
          boxShadow: "var(--landscape-orb-shadow)",
        }}
      />

      {/* Crisp fluffy sunlit daylight clouds */}
      <svg
        className="absolute inset-x-0 top-12 h-[220px] w-full opacity-80"
        viewBox="0 0 1440 220"
        preserveAspectRatio="xMidYMid slice"
      >
        <g fill="#ffffff">
          {/* Cloud cluster left */}
          <ellipse cx="195" cy="96" rx="74" ry="22" opacity="0.88" />
          <circle cx="165" cy="84" r="24" opacity="0.92" />
          <circle cx="204" cy="76" r="30" opacity="0.95" />
          <circle cx="238" cy="88" r="20" opacity="0.88" />

          {/* Cloud cluster center-left */}
          <ellipse cx="545" cy="54" rx="64" ry="18" opacity="0.75" />
          <circle cx="520" cy="46" r="19" opacity="0.82" />
          <circle cx="554" cy="40" r="24" opacity="0.85" />
          <circle cx="582" cy="49" r="16" opacity="0.76" />

          {/* Cloud cluster right near sun */}
          <ellipse cx="1010" cy="116" rx="82" ry="22" opacity="0.82" />
          <circle cx="972" cy="106" r="22" opacity="0.88" />
          <circle cx="1015" cy="96" r="31" opacity="0.9" />
          <circle cx="1055" cy="108" r="22" opacity="0.84" />
        </g>
      </svg>

      {/* 5-Layer Panoramic Valley: Alpine Blue -> Emerald -> Warm Amberwood/Walnut */}
      <svg
        className="absolute inset-x-0 bottom-0 h-[66vh] min-h-[380px] w-full"
        viewBox="0 0 1440 540"
        preserveAspectRatio="none"
      >
        <defs>
          <linearGradient id="alpineFar" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-1)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-1-end)" />
          </linearGradient>
          <linearGradient id="emeraldMid" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-2)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-2-end)" />
          </linearGradient>
          <linearGradient id="terraceAmber" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-3)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-3-end)" />
          </linearGradient>
          <linearGradient id="cherryFore" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-4)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-4-end)" />
          </linearGradient>
          <pattern
            id="sunlitChessTerrace"
            width="52"
            height="24"
            patternUnits="userSpaceOnUse"
            patternTransform="skewX(-20)"
          >
            <rect width="26" height="12" fill="var(--landscape-terrace-a)" />
            <rect x="26" y="12" width="26" height="12" fill="var(--landscape-terrace-a)" />
          </pattern>
        </defs>

        {/* Layer 1: Distant sunlit sky-blue alpine sierra */}
        <path
          d="M0,192 C110,148 215,124 345,168 C480,210 585,108 725,142 C860,175 975,112 1125,150 C1255,182 1350,132 1440,156 L1440,540 L0,540 Z"
          fill="url(#alpineFar)"
          opacity="0.88"
        />

        {/* Layer 2: Bright teal-emerald highlands & chess rook bastion */}
        <path
          d="M0,264 C165,214 295,256 445,208 C590,162 745,244 900,196 C1000,166 1072,175 1114,188 L1114,158 L1122,158 L1122,146 L1130,146 L1130,158 L1138,158 L1138,146 L1146,146 L1146,158 L1154,158 L1154,184 C1240,204 1345,224 1440,198 L1440,540 L0,540 Z"
          fill="url(#emeraldMid)"
          opacity="0.94"
        />

        {/* Layer 3: Sunlit honey-amber & cherrywood terraced meadow slopes */}
        <path
          d="M0,336 C210,290 355,346 565,304 C760,266 935,342 1140,296 C1275,266 1365,304 1440,286 L1440,540 L0,540 Z"
          fill="url(#terraceAmber)"
        />
        <path
          d="M0,336 C210,290 355,346 565,304 C760,266 935,342 1140,296 C1275,266 1365,304 1440,286 L1440,540 L0,540 Z"
          fill="url(#sunlitChessTerrace)"
          opacity="0.28"
        />

        {/* Layer 4: Foreground cherrywood-walnut ridge */}
        <path
          d="M0,424 C225,382 420,444 675,406 C925,368 1140,426 1440,382 L1440,540 L0,540 Z"
          fill="url(#cherryFore)"
        />

        {/* Soft luminous ground horizon band */}
        <rect
          x="0"
          y="468"
          width="1440"
          height="72"
          fill="var(--landscape-mist)"
          opacity="0.45"
        />
      </svg>

      {/* Light top reading scrim so cards & text remain crystal clear */}
      <div
        className="absolute inset-0"
        style={{
          background: "var(--landscape-veil)",
        }}
      />
    </div>
  );
}
