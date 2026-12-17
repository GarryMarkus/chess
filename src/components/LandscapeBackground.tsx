"use client";

/**
 * Fullscreen panoramic landscape backdrop tuned to the chessboard walnut (#422617),
 * terracotta (#ba6333), and birch (#eec99d) palette.
 * Transitions smoothly between sunlit morning hills (light) and twilight walnut ridges (dark).
 */
export function LandscapeBackground() {
  return (
    <div
      aria-hidden="true"
      className="pointer-events-none fixed inset-0 -z-10 overflow-hidden select-none"
    >
      {/* Sky gradient */}
      <div
        className="absolute inset-0 transition-colors duration-500"
        style={{
          background: "var(--landscape-sky)",
        }}
      />

      {/* Ambient horizon glow */}
      <div
        className="absolute inset-x-0 bottom-[16%] h-[52%] opacity-75 blur-3xl transition-opacity duration-500"
        style={{
          background: "var(--landscape-glow)",
        }}
      />

      {/* Sun / Twilight Moon disc */}
      <div
        className="absolute right-[14%] top-[14%] h-28 w-28 rounded-full opacity-75 blur-[1px] transition-all duration-500 sm:h-36 sm:w-36"
        style={{
          background: "var(--landscape-orb)",
          boxShadow: "var(--landscape-orb-shadow)",
        }}
      />

      {/* Subtle atmospheric stars in dark mode */}
      <svg
        className="absolute inset-0 h-[55%] w-full opacity-0 transition-opacity duration-500 dark:opacity-55"
        viewBox="0 0 1440 420"
        preserveAspectRatio="xMidYMid slice"
      >
        <g fill="#eec99d">
          <circle cx="110" cy="64" r="1.4" opacity="0.7" />
          <circle cx="245" cy="112" r="1.1" opacity="0.5" />
          <circle cx="380" cy="48" r="1.6" opacity="0.8" />
          <circle cx="515" cy="138" r="1.1" opacity="0.45" />
          <circle cx="670" cy="72" r="1.5" opacity="0.7" />
          <circle cx="790" cy="36" r="1.2" opacity="0.6" />
          <circle cx="935" cy="96" r="1.7" opacity="0.75" />
          <circle cx="1090" cy="54" r="1.2" opacity="0.55" />
          <circle cx="1320" cy="88" r="1.5" opacity="0.65" />
          <circle cx="148" cy="195" r="1.0" opacity="0.4" />
          <circle cx="610" cy="180" r="1.2" opacity="0.45" />
          <circle cx="1220" cy="164" r="1.1" opacity="0.45" />
        </g>
      </svg>

      {/* Panoramic layered mountain & chess citadel landscape */}
      <svg
        className="absolute inset-x-0 bottom-0 h-[66vh] min-h-[380px] w-full transition-colors duration-500"
        viewBox="0 0 1440 540"
        preserveAspectRatio="none"
      >
        <defs>
          <linearGradient id="ridgeFar" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-1)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-1-end)" />
          </linearGradient>
          <linearGradient id="ridgeMid" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-2)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-2-end)" />
          </linearGradient>
          <linearGradient id="ridgeNear" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-3)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-3-end)" />
          </linearGradient>
          <linearGradient id="ridgeFore" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--landscape-ridge-4)" />
            <stop offset="100%" stopColor="var(--landscape-ridge-4-end)" />
          </linearGradient>
          {/* Subtle terraced chessboard valley pattern on the foreground slope */}
          <pattern
            id="chessTerrace"
            width="48"
            height="24"
            patternUnits="userSpaceOnUse"
            patternTransform="skewX(-18)"
          >
            <rect width="24" height="12" fill="var(--landscape-terrace-a)" />
            <rect x="24" y="12" width="24" height="12" fill="var(--landscape-terrace-a)" />
          </pattern>
        </defs>

        {/* Layer 1: Distant hazy Sierra */}
        <path
          d="M0,210 C120,175 210,145 330,175 C460,208 540,122 690,148 C830,172 920,115 1080,152 C1210,182 1320,136 1440,165 L1440,540 L0,540 Z"
          fill="url(#ridgeFar)"
          opacity="0.72"
        />

        {/* Layer 2: Mid-range terracotta hills + distant chess rook citadel */}
        <path
          d="M0,278 C160,235 280,270 430,224 C560,184 710,256 870,212 C990,178 1068,186 1114,198 L1114,174 L1120,174 L1120,164 L1126,164 L1126,174 L1132,174 L1132,164 L1138,164 L1138,174 L1144,174 L1144,194 C1225,210 1335,232 1440,210 L1440,540 L0,540 Z"
          fill="url(#ridgeMid)"
          opacity="0.86"
        />

        {/* Layer 3: Rolling amber/umber slopes with subtle terraced valley texture */}
        <path
          d="M0,342 C190,300 320,355 520,318 C720,282 880,352 1090,310 C1250,278 1350,312 1440,295 L1440,540 L0,540 Z"
          fill="url(#ridgeNear)"
        />
        <path
          d="M0,342 C190,300 320,355 520,318 C720,282 880,352 1090,310 C1250,278 1350,312 1440,295 L1440,540 L0,540 Z"
          fill="url(#chessTerrace)"
          opacity="0.22"
        />

        {/* Layer 4: Foreground walnut timberline ridge + stylized cypress/knight silhouettes */}
        <path
          d="M0,430 C210,392 390,446 640,415 C890,384 1110,432 1440,388 L1440,540 L0,540 Z"
          fill="url(#ridgeFore)"
        />

        {/* Subtle warm mist band along the valley floor */}
        <rect
          x="0"
          y="465"
          width="1440"
          height="75"
          fill="var(--landscape-mist)"
          opacity="0.55"
        />
      </svg>

      {/* Soft top reading veil so foreground text stays effortless to read */}
      <div
        className="absolute inset-0 transition-opacity duration-500"
        style={{
          background: "var(--landscape-veil)",
        }}
      />
    </div>
  );
}
