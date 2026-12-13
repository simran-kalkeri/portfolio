import type { Metadata } from "next";
import "./globals.css";
import "./pixel-theme.css";
import { THEME_BOOT_SCRIPT } from "../lib/pixel-theme";

export const metadata: Metadata = {
  title: "Simran Kalkeri — Data, AI & Connected Hardware",
  description: "Projects by Simran Kalkeri in data pipelines, AI agents and connected hardware, with a project guide you can ask questions.",
  icons: {
    icon: "/favicon.svg",
    shortcut: "/favicon.svg",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    // The boot script sets the theme class on <html> before React hydrates, hence suppressHydrationWarning.
    <html lang="en" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: THEME_BOOT_SCRIPT }} />
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="" />
        <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap" />
      </head>
      <body>{children}</body>
    </html>
  );
}
