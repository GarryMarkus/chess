import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import { assetUrl } from "@/lib/assets";
import { LEVEL_METADATA, getAllCourses } from "@/lib/curriculum";
import { TRACK_LADDER_ORDER, TRACK_SPECS } from "@/lib/tracks";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { BookletsIndex } from "@/components/BookletsIndex";
import { SiteFooter } from "@/components/SiteFooter";

export const metadata = {
  title: "Chapter booklets",
  description: "Printable grayscale PDF booklets for every ready chess curriculum track.",
  alternates: {
    canonical: "/booklets/",
  },
};

function getPdfSizeBytes(pdfHref) {
  if (!pdfHref) return null;
  try {
    const relative = pdfHref.split("/").map(decodeURIComponent).join(path.sep);
    const fullPath = path.join(process.cwd(), "public", relative.replace(/^[/\\]+/, ""));
    return fs.statSync(fullPath).size;
  } catch {
    return null;
  }
}

export default function BookletsPage() {
  const courses = getAllCourses();
  const cmdItems = buildHubCommandItems(courses);

  const groups = TRACK_LADDER_ORDER.map((slug) => {
    const track = TRACK_SPECS.find((item) => item.slug === slug);
    if (!track) return null;
    const meta = LEVEL_METADATA[track.level];
    const booklets = courses
      .filter((course) => course.level === track.level)
      .flatMap((course) =>
        course.modules
          .filter((mod) => mod.isReady && mod.pdfHref)
          .map((mod) => ({
            courseId: course.id,
            courseTitle: course.title,
            moduleId: mod.moduleId,
            title: mod.title,
            pdfHref: mod.pdfHref,
            sizeBytes: getPdfSizeBytes(mod.pdfHref),
          }))
      );

    return {
      trackSlug: track.slug,
      step: track.step,
      level: track.level,
      trackTitle: track.title,
      shortTitle: track.shortTitle,
      coverSrc: meta?.coverSrc || "",
      coverAlt: meta?.coverAlt || "",
      booklets,
    };
  }).filter((group) => group && group.booklets.length > 0);

  return (
    <div className="booklets-page-shell">
      <div className="booklets-masthead">
        <Link
          href="/"
          className="inline-flex items-center gap-2 font-mono-tech text-sm font-bold text-[var(--ink-900)] hover:no-underline"
        >
          <img
            className="h-5 w-5 shrink-0"
            src={assetUrl("/images/logo-mark.svg")}
            alt=""
            aria-hidden="true"
          />
          <span>chess</span>
        </Link>

        <CommandPaletteButton
          cmdItems={cmdItems}
          cmdPlaceholder="Jump to any track, course, or chapter..."
          label="Search"
          ariaLabel="Open quick search palette"
        />
      </div>

      <BookletsIndex groups={groups} />
      <SiteFooter />
    </div>
  );
}
