import type { Metadata, Viewport } from "next";
import { Courier_Prime, JetBrains_Mono } from "next/font/google";
import { assetUrl } from "@/lib/assets";
import { LandscapeBackground } from "@/components/LandscapeBackground";
import { BackToTop } from "@/components/BackToTop";
import "./globals.css";

const courierPrime = Courier_Prime({
  subsets: ["latin"],
  weight: ["400", "700"],
  variable: "--font-courier-prime",
  display: "swap",
});

const jetbrainsMono = JetBrains_Mono({
  subsets: ["latin"],
  weight: ["400", "500", "600", "700"],
  variable: "--font-jetbrains-mono",
  display: "swap",
});

export const viewport: Viewport = {
  themeColor: "#070707",
};

const SITE_URL = "https://chess.garrymarkus.xyz";

export const metadata: Metadata = {
  metadataBase: new URL(SITE_URL),
  title: {
    default: "chess-garrymarkus",
    template: "%s — chess-garrymarkus",
  },
  description:
    "Interactive chess study modules, annotated master games, endgame guides, and tactical workbooks.",
  alternates: {
    canonical: "/",
  },
  openGraph: {
    type: "website",
    url: SITE_URL,
    siteName: "chess-garrymarkus",
    title: "chess-garrymarkus",
    description:
      "Interactive chess study modules, annotated master games, endgame guides, and tactical workbooks.",
  },
  icons: {
    icon: [{ url: assetUrl("/images/logo-mark.svg"), type: "image/svg+xml" }],
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      className={`${courierPrime.variable} ${jetbrainsMono.variable}`}
    >
      <body>
        <LandscapeBackground />
        {children}
        <BackToTop />
      </body>
    </html>
  );
}
