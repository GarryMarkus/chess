import Link from "next/link";
import { getAllCourses } from "@/lib/curriculum";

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
        <Link href="/booklets">Chapter booklets</Link>
      </nav>
    </footer>
  );
}
