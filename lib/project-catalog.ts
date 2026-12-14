// Every project for the projects shelf, sorted by area. The six featured projects and the smaller ones
// come from portfolio-data; the rest are public GitHub repositories, described with their own
// descriptions and topics. Forks and the profile README are left out. The Havells project stays
// confidential: no repository link and no technical detail.
import { projects, moreProjects, type Project, type MinorProject } from "./portfolio-data";

export type Track = Project["track"];
export type Entry = {
  key: string; slug: string; title: string; track: Track; short: string; tags: string[];
  repo?: string; live?: string; tag?: string; confidential?: boolean;
  project?: Project; minor?: MinorProject;
  /** Has its own note in knowledge/, so the project page shows the guide. */
  notes?: boolean;
  /** Demo video for projects listed here rather than in portfolio-data.ts (relative path, like videos/x.mp4). */
  video?: string;
};
const GH = "https://github.com/simran-kalkeri/";

type Draft = Omit<Entry, "slug">;
const featured: Draft[] = projects.map((p) => ({ key: p.id, title: p.title, track: p.track, short: p.short, tags: p.stack.slice(0, 4),
  repo: p.repository && GH + p.repository, live: p.live, tag: p.context, project: p }));
const minor: Draft[] = moreProjects.map((m) => ({ key: m.title, title: m.title, track: m.track, short: m.note, tags: (m.stack ?? []).slice(0, 4),
  repo: m.repository && GH + m.repository, tag: m.tag, confidential: !!m.confidential, minor: m }));
const fromGitHub: Draft[] = [
  { key: "e-commerce-website", notes: true, title: "E-commerce Store", track: "Software", short: "MERN store with cart, orders, product variants, live updates over Socket.IO and an admin analytics dashboard.", tags: ["MERN", "MongoDB", "Socket.IO", "Recharts"], repo: GH + "e-commerce-website" },
  { key: "inventory-management-system", notes: true, title: "Inventory Management", track: "Software", short: "MERN inventory app with admin and user roles, JWT cookie auth, stock-status badges, purchases and invoices.", tags: ["MERN", "Express", "JWT", "MongoDB"], repo: GH + "inventory-management-system" },
  { key: "task-tracker", notes: true, title: "Task Tracker", track: "Software", short: "MERN task tracker with an Express REST API, a Docker Compose setup and GitHub Actions CI.", tags: ["MERN", "Express", "Docker", "GitHub Actions"], repo: GH + "task-tracker" },
  { key: "tourist-safety", notes: true, title: "Tourist Safety ID", track: "Software", short: "Prototype blockchain tourist ID: an ERC-721 with expiry, an Express and ethers backend, and MetaMask registration.", tags: ["Solidity", "ERC-721", "Hardhat", "Express"], repo: GH + "tourist-safety" },
  { key: "bayaan", notes: true, title: "Bayaan", track: "AI / ML", short: "Voice-first police complaints for India: speak in Kannada, Hindi or English and get a formal complaint drafted.", tags: ["Speech AI", "Groq", "Sarvam", "Next.js"], repo: GH + "bayaan", live: "https://bayaan-v46e.onrender.com", video: "videos/bayaan.mp4" },
  { key: "youth-competency-graph", notes: true, title: "Youth Competency Graph", track: "Software", short: "MERN career platform that maps skill dependencies as a graph for learning paths, role readiness and aptitude tests.", tags: ["MERN", "React Flow", "Redux", "Graphs"], repo: GH + "Youth-Competency-Graph" },
  { key: "verdantia", notes: true, title: "Verdantia", track: "Software", short: "Course project site: railway network optimisation for a planned city using Dijkstra, Prim, hashing and sorting.", tags: ["Graph algorithms", "DAA", "HTML/CSS"], repo: GH + "verdantia", live: "https://simran-kalkeri.github.io/verdantia/" },
  { key: "portfolio", notes: true, title: "This portfolio", track: "Software", short: "This site: a pixel-art portfolio with a project explorer and a chatbot that answers from my project notes.", tags: ["React", "RAG", "Guardrails", "Cloudflare Workers"], repo: GH + "portfolio", live: "https://simran-kalkeri.github.io/portfolio/" },
];

const slugify = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
export const ALL: Entry[] = [...featured, ...minor, ...fromGitHub].map((e) => ({ ...e, slug: slugify(e.key) }));
export const TOP: Entry[] = ALL.filter((e) => e.project);
export const bySlug = (slug: string) => ALL.find((e) => e.slug === slug);
/** Projects the guide's notes cover: every one with a note in knowledge/, never confidential work. */
export const hasNotes = (e: Entry) => !e.confidential && (!!e.project || !!e.minor || !!e.notes);
export const byTrack = (t: Track) => ALL.filter((e) => e.track === t);
