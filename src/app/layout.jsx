import { Bricolage_Grotesque, Fraunces, Martian_Mono } from "next/font/google";
import { assetUrl } from "@/lib/assets";
import { LandscapeBackground } from "@/components/LandscapeBackground";
import { BackToTop } from "@/components/BackToTop";
import "./globals.css";
const fraunces = Fraunces({
    subsets: ["latin"],
    weight: ["600", "700"],
    variable: "--font-fraunces",
    display: "swap",
});
const bricolage = Bricolage_Grotesque({
    subsets: ["latin"],
    weight: ["400", "500", "600", "700", "800"],
    variable: "--font-bricolage",
    display: "swap",
});
const martianMono = Martian_Mono({
    subsets: ["latin"],
    weight: ["400", "500", "700"],
    variable: "--font-martian-mono",
    display: "swap",
});
export const viewport = {
    themeColor: "#070707",
};
const SITE_URL = "https://chess.garrymarkus.xyz";
export const metadata = {
    metadataBase: new URL(SITE_URL),
    title: {
        default: "chess-garrymarkus",
        template: "%s — chess-garrymarkus",
    },
    description: "Interactive chess study modules, annotated master games, endgame guides, and tactical workbooks.",
    alternates: {
        canonical: "/",
    },
    openGraph: {
        type: "website",
        url: SITE_URL,
        siteName: "chess-garrymarkus",
        title: "chess-garrymarkus",
        description: "Interactive chess study modules, annotated master games, endgame guides, and tactical workbooks.",
    },
    icons: {
        icon: [{ url: assetUrl("/images/logo-mark.svg"), type: "image/svg+xml" }],
        shortcut: [assetUrl("/images/logo-mark.svg")],
    },
};
export default function RootLayout({ children, }) {
    return (<html lang="en" className={`${fraunces.variable} ${bricolage.variable} ${martianMono.variable}`}>
      <body>
        <LandscapeBackground />
        {children}
        <BackToTop />
      </body>
    </html>);
}
