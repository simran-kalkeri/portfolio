import type { Metadata } from "next";
import "./library.css";
import { LAMP_BOOT_SCRIPT } from "../lib/lamp";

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
    // The lamp script may add the night class on <html> before React hydrates, hence suppressHydrationWarning.
    <html lang="en" suppressHydrationWarning>
      <head>
        <script dangerouslySetInnerHTML={{ __html: LAMP_BOOT_SCRIPT }} />
      </head>
      <body>{children}</body>
    </html>
  );
}
