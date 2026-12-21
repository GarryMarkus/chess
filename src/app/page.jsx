import Link from "next/link";
import { ArrowDown, ArrowRight } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";
import { SiteFooter } from "@/components/SiteFooter";

export default function HomePage() {
  const courses = getAllCourses();
  const firstCourse = courses.find((course) => course.modules.some((mod) => mod.isReady));

  return (
    <main className="home">
      <div className="home-meta">
        <span className="brand">
          <img className="brand-logo" src={assetUrl("/images/logo-mark.svg")} alt="" />
          chess
        </span>
        <CommandPaletteButton
          cmdItems={buildHubCommandItems(courses)}
          cmdPlaceholder="Jump to any track, course, or chapter..."
          label="Search"
          alwaysShowLabel
          className="home-search"
        />
      </div>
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
  );
}
