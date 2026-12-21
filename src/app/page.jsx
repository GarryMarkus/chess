import Link from "next/link";
import { ArrowDown, ArrowRight } from "lucide-react";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { SiteHeader } from "@/components/SiteHeader";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";
import { SiteFooter } from "@/components/SiteFooter";

export default function HomePage() {
  const courses = getAllCourses();
  const firstCourse = courses.find((course) => course.modules.some((mod) => mod.isReady));

  return (
    <>
      <SiteHeader cmdItems={buildHubCommandItems(courses)} />
      <main className="home">
      <h1 className="home-title">
        <span className="home-title-left">Think deeper.</span>
        <span className="home-title-right">Play sharper.</span>
      </h1>
      <div className="home-intro">
        <p>Study annotated master games, practice tactics, and learn essential endgames.</p>
        <div className="home-actions">
          {firstCourse && (
            <Link className="btn-primary-dark" href={`/courses/${firstCourse.id}`}>
              Start learning <ArrowRight size={16} aria-hidden="true" />
            </Link>
          )}
          <a className="btn-secondary" href="#tracks">
            Explore tracks <ArrowDown size={15} aria-hidden="true" />
          </a>
        </div>
      </div>
      <HomePuzzleWidget positions={getFeaturedLessonPositions()} />
      <CourseHubExplorer courses={courses} />
      <SiteFooter />
      </main>
    </>
  );
}
