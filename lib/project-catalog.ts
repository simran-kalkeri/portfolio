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
  repo: m.repository && GH + m.repository, live: m.live, tag: m.tag, confidential: !!m.confidential, minor: m, video: m.video }));
const fromGitHub: Draft[] = [
  { key: "one-shelf", notes: true, title: "One Shelf", track: "Software", short: "An online store and its stock room on one count: it never sells what isn't there, and survives a crash mid-order.", tags: ["React", "Node.js", "MongoDB", "WebSockets"], repo: GH + "one-shelf", live: "https://simran-kalkeri.github.io/one-shelf/", video: "videos/one-shelf.mp4" },
  { key: "kairos", notes: true, title: "Kairos", track: "Software", short: "A planner that learns how long your work really takes, fits it into your free time and flags deadlines at risk.", tags: ["MERN", "Scheduling", "Monte Carlo", "Docker"], repo: GH + "kairos", live: "https://simran-kalkeri.github.io/kairos/", video: "videos/kairos.mp4" },
  { key: "bayaan", notes: true, title: "Bayaan", track: "AI / ML", short: "Voice-first police complaints for India: speak in Kannada, Hindi or English and get a formal complaint drafted.", tags: ["Speech AI", "Groq", "Sarvam", "Next.js"], repo: GH + "bayaan", live: "https://bayaan-v46e.onrender.com", video: "videos/bayaan.mp4" },
  { key: "youth-competency-graph", notes: true, title: "Youth Competency Graph", track: "Software", short: "MERN career platform that maps skill dependencies as a graph for learning paths, role readiness and aptitude tests.", tags: ["MERN", "React Flow", "Redux", "Graphs"], repo: GH + "Youth-Competency-Graph", live: "https://sparshsunilnaik.github.io/Youth-Competency-Graph/", video: "videos/youth-competency-graph.mp4" },
  { key: "verdantia", notes: true, title: "Verdantia", track: "Software", short: "A made-up city our team of four drew by hand, and the algorithms that run its 27-station metro.", tags: ["Graph algorithms", "DAA", "JavaScript", "Three.js"], repo: GH + "verdantia", live: "https://simran-kalkeri.github.io/verdantia/", video: "videos/verdantia.mp4" },
];

const slugify = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "");
export const ALL: Entry[] = [...featured, ...minor, ...fromGitHub].map((e) => ({ ...e, slug: slugify(e.key) }));
export const TOP: Entry[] = ALL.filter((e) => e.project);
/** Old slugs of renamed projects, so shared links keep working. */
const RENAMED: Record<string, string> = { "task-tracker": "kairos", "e-commerce-website": "one-shelf" };
export const bySlug = (slug: string) => ALL.find((e) => e.slug === (RENAMED[slug] ?? slug));
/** Projects the guide's notes cover: every one with a note in knowledge/, never confidential work. */
export const hasNotes = (e: Entry) => !e.confidential && (!!e.project || !!e.minor || !!e.notes);
export const byTrack = (t: Track) => ALL.filter((e) => e.track === t);
