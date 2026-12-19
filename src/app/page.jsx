import { assetUrl } from "@/lib/assets";
import { getAllCourses, getFeaturedLessonPositions } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { HomePuzzleWidget } from "@/components/HomePuzzleWidget";
import { CourseHubExplorer } from "@/components/CourseHubExplorer";

export default function HomePage() {
  const courses = getAllCourses();
  const featuredPositions = getFeaturedLessonPositions();

  return (
    <main className="home">
      <section className="chess-poster" aria-label="Chess training">
        <div className="knight knight-white" aria-hidden="true">
          <img src={assetUrl("/images/knights.png")} width="1774" height="887" alt="" />
        </div>
        <HomePuzzleWidget positions={featuredPositions}>
          <div className="poster-brand">
            <img width="26" height="26" src={assetUrl("/images/logo-mark.svg")} alt="" />
            chess
          </div>
          <h1>Think deeper.<br /><span>Play sharper.</span></h1>
          <p>Study master games, solve tactical puzzles, and learn to win endgames.</p>
        </HomePuzzleWidget>
        <div className="knight knight-black" aria-hidden="true">
          <img src={assetUrl("/images/knights.png")} width="1774" height="887" alt="" />
        </div>
      </section>
      <CourseHubExplorer courses={courses}>
        <CommandPaletteButton
          cmdItems={buildHubCommandItems(courses)}
          cmdPlaceholder="Jump to any track, course, or chapter..."
          label="Search"
          alwaysShowLabel
          className="home-search"
        />
      </CourseHubExplorer>
    </main>
  );
}
