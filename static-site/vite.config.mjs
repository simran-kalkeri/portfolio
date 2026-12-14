// Static build for GitHub Pages: npm run build:pages  ->  dist/pages (this folder is static-site/)
// The site is served from https://simran-kalkeri.github.io/portfolio/, hence the base path.
// Render build: npm run build:render (mode "render") serves from the domain root and points the
// guide at the server's own /api/chat (see server/render.mjs).
// Render build: npm run build:render (mode "render") serves from the domain root and reads
// static-site/.env.render, which points the guide at the server's own /api/chat.
import { fileURLToPath } from "node:url";
import react from "@vitejs/plugin-react";

const here = fileURLToPath(new URL(".", import.meta.url));

const config = ({ mode }) => ({
  root: here,
  base: process.env.PAGES_BASE ?? (mode === "render" ? "/" : "/portfolio/"),
  define: mode === "render" ? { "import.meta.env.VITE_GUIDE_API": JSON.stringify("/api/chat") } : {},
  publicDir: fileURLToPath(new URL("../public", import.meta.url)),
  plugins: [react()],
  build: {
    outDir: fileURLToPath(new URL("../dist/pages", import.meta.url)),
    emptyOutDir: true,
  },
});

export default config;
