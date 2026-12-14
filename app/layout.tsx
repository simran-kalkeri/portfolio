import type { Metadata } from "next";
import "./globals.css";
import "./pixel-theme.css";
import "./landing.css";
import "./project-page.css";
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
      </head>
      <body>{children}</body>
    </html>
  );
}
