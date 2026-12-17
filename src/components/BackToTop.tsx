"use client";

import { useEffect, useState } from "react";

export function BackToTop() {
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    function onScroll() {
      const top = window.scrollY || document.documentElement.scrollTop;
      setVisible(top > 340);
    }
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  return (
    <button
      id="back-to-top"
      className={`back-top-btn${visible ? " visible" : ""}`}
      type="button"
      aria-label="Back to top"
      onClick={() => window.scrollTo({ top: 0, behavior: "smooth" })}
    >
      <svg className="ico" viewBox="0 0 24 24">
        <path d="m18 15-6-6-6 6" />
      </svg>
      <span>Top</span>
    </button>
  );
}
