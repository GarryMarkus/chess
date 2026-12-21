import Link from "next/link";
import { getAllCourses } from "@/lib/curriculum";

const GITHUB_REPO_URL = "https://github.com/GarryMarkus/chess";

export function SiteFooter() {
  const firstCourse = getAllCourses().find((course) =>
    course.modules.some((mod) => mod.isReady)
  );

  return (
    <footer className="site-footer">
      <div className="wavy-divider site-footer-divider">
        <span className="site-footer-motto">KEEP PLAYING.</span>
      </div>

      <nav className="site-footer-links" aria-label="Footer links">
        <Link href="/#tracks">Tracks</Link>
        {firstCourse && (
          <>
            <span className="site-footer-dot" aria-hidden="true">·</span>
            <Link href={`/courses/${firstCourse.id}`}>Start learning</Link>
          </>
        )}
        <span className="site-footer-dot" aria-hidden="true">·</span>
        <a
          href={`${GITHUB_REPO_URL}/tree/main/latex`}
          target="_blank"
          rel="noopener noreferrer"
        >
          LaTeX booklets
        </a>
      </nav>
    </footer>
  );
}
