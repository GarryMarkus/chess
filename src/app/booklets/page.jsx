import fs from "node:fs";
import path from "node:path";
import Link from "next/link";
import { assetUrl } from "@/lib/assets";
import { getAllCourses } from "@/lib/curriculum";
import { buildHubCommandItems } from "@/lib/commands";
import { CommandPaletteButton } from "@/components/Topbar";
import { BookletsIndex } from "@/components/BookletsIndex";
import { SiteFooter } from "@/components/SiteFooter";

export const metadata = {
  title: "Chapter booklets",
  description: "Printable grayscale PDF booklets for every ready chess module.",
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

  const groups = courses
    .map((course) => {
      const booklets = course.modules
        .filter((mod) => mod.isReady && mod.pdfHref)
        .map((mod) => ({
          moduleId: mod.moduleId,
          order: mod.order,
          title: mod.title,
          pdfHref: mod.pdfHref,
          sizeBytes: getPdfSizeBytes(mod.pdfHref),
        }));
      return {
        courseId: course.id,
        courseTitle: course.title,
        level: course.level,
        levelLabel: course.levelLabel,
        booklets,
      };
    })
    .filter((group) => group.booklets.length > 0);

  return (
    <div className="relative z-10 mx-auto max-w-[1120px] px-4 pt-6 sm:px-6 sm:pt-8">
      <div className="mb-1 flex items-center justify-between gap-3">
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
