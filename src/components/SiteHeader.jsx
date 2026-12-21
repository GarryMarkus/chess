import Link from "next/link";
import { assetUrl } from "@/lib/assets";
import { CommandPaletteButton } from "@/components/Topbar";

export function SiteHeader({ cmdItems }) {
  return (
    <header className="site-header-shell">
      <div className="home-meta">
        <Link className="brand" href="/" prefetch>
          <img
            className="brand-logo"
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
          alwaysShowLabel
          className="home-search"
        />
      </div>
    </header>
  );
}
