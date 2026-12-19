import Link from "next/link";
import { Geist } from "next/font/google";
import { ArrowDown, ArrowRight } from "lucide-react";
import { assetUrl } from "@/lib/assets";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

const geist = Geist({ subsets: ["latin"] });

export default function HomePage() {
  const courses = getAllCourses();
  const featuredPositions = getFeaturedLessonPositions();
  const firstCourse = courses.find((course) => course.modules.some((mod) => mod.isReady));

  return (
    <main className={`home ${geist.className}`}>
      <header className="home-header">
        <Link className="home-brand" href="/">
          <img width="30" height="30" src={assetUrl("/images/logo-mark.svg")} alt="" />
          chess
        </Link>
        <nav aria-label="Study shortcuts">
          <a href="#tracks">Learning tracks</a>
          <Link href="/courses/move-by-move-master-games">Master games</Link>
          <Link href="/courses/essential-endgame-studies">Endgames</Link>
        </nav>
        <CommandPaletteButton
          cmdItems={buildHubCommandItems(courses)}
          cmdPlaceholder="Jump to any track, course, or chapter..."
          label="Search"
          alwaysShowLabel
          className="home-search"
        />
      </header>

      <div className="home-hero">
        <section className="home-intro">
          <div className="home-kicker">
            <svg viewBox="0 0 16 16" width="24" height="24" fill="currentColor" shapeRendering="crispEdges" aria-hidden="true">
              <path fillRule="evenodd" d="M5 1h2v1h3V1h1v2h1v1h1v2h1v6H5v-2h1V9h1V7H6v1H4v1H2V8H1V6h1V5h1V4h1V3h1zM5 4v1h2V4zM4 13h10v1h1v1H3v-1h1z" />
            </svg>
            Interactive chess training
          </div>
          <h1>Think deeper.<br /><span>Play sharper.</span></h1>
          <p>Learn from master games, solve tactical puzzles, and build endgame skills with guided chess lessons.</p>
          <div className="home-actions">
            <Link href={firstCourse ? `/courses/${firstCourse.id}` : "#tracks"}>
              Start learning <ArrowRight aria-hidden="true" size={18} />
            </Link>
            <a href="#tracks">Explore tracks <ArrowDown aria-hidden="true" size={16} /></a>
          </div>
        </section>
        <HomePuzzleWidget positions={featuredPositions} />
      </div>

      <CourseHubExplorer courses={courses} />
      <footer className="home-footer">
        <Link href="/">chess</Link>
        <a href="#tracks">Learning tracks</a>
        <Link href="/courses/beginner">Analysis board</Link>
      </footer>
    </main>
  );
}
