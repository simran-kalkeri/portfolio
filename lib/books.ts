// The portfolio's projects as books: everything a book needs for its spine, cover and pages.
// The content comes from the project catalog and, for projects listed from GitHub, from their notes.
import { ALL, hasNotes, type Entry, type Track } from "./project-catalog";
import { docChunks } from "./knowledge.generated";
import type { Project } from "./portfolio-data";

export type Book = {
  slug: string; title: string; track: Track; short: string; overview: string;
  points?: string[]; pointsTitle: string; stack: string[]; steps?: string[]; stat?: Project["stat"];
  tag?: string; video?: string; live?: string; repo?: string; confidential: boolean; askable: boolean;
  /** Length of the project's notes. The more there is to read, the thicker the book. */
  words: number;
};

/** The steps each featured project works through, in order. */
const STEPS: Record<Project["visual"], string[]> = {
  cobot: ["Read repo", "Understand", "Question", "Evaluate", "Faculty review"],
  echolens: ["Ingest", "Enrich", "Find themes", "Spot spikes", "Ask analyst"],
  webvla: ["See page", "Ground element", "Act", "Next step"],
  reconciliation: ["Ingest", "Match", "Review", "Report"],
  helmet: ["Sense", "MQTT", "Alert", "Dashboard"],
  synapse: ["Diagnose", "Retrieve", "Explain", "Animate"],
};

/** Notes whose file name differs from the project's slug. */
const NOTE_ID: Record<string, string> = { touristguardian: "tourist-guardian", "kintsugi-search-engine": "kintsugi-search" };

function toBook(e: Entry): Book {
  const p = e.project, m = e.minor, note = NOTE_ID[e.slug] ?? e.slug;
  const notes = docChunks.filter((c) => c.id.startsWith(note + ":"));
  return {
    slug: e.slug, title: e.title, track: e.track, short: e.short,
    overview: p?.overview ?? m?.overview ?? notes.find((c) => c.id === note + ":summary")?.text ?? e.short,
    points: p?.highlights ?? m?.objectives, pointsTitle: e.confidential ? "Objectives" : "What I built",
    stack: p?.stack ?? m?.stack ?? e.tags, steps: p && STEPS[p.visual], stat: p?.stat,
    tag: e.tag, video: p?.video ?? e.video, live: e.live, repo: e.repo,
    confidential: !!e.confidential, askable: hasNotes(e),
    words: notes.reduce((n, c) => n + c.text.split(/\s+/).length, 0),
  };
}

export const books: Book[] = ALL.map(toBook);

const on = (t: Track) => books.filter((b) => b.track === t);
/** Two long shelves on a computer; phones split these into shelves of four. */
export const shelves: { label: string; books: Book[] }[][] = [
  [{ label: "AI and machine learning", books: on("AI / ML") }, { label: "Data", books: on("Data") }],
  [{ label: "Software", books: on("Software") }, { label: "Hardware", books: on("IoT") }],
];

/** Other names a skill goes by in the project lists. MERN is MongoDB, Express, React and Node.js. */
const ALSO: Record<string, string[]> = { React: ["mern"], "Node.js": ["mern"], MongoDB: ["mern"], "Fuzzy search": ["rapidfuzz", "fuzzy matching"], PyTorch: ["pytorch"] };

/** Slugs of the books that use a skill: by their stack first, then by their description. */
export function booksUsing(skill: string): string[] {
  const names = [skill.toLowerCase(), ...(ALSO[skill] ?? [])];
  const inStack = books.filter((b) => b.stack.some((s) => names.includes(s.toLowerCase())) || names.slice(1).some((n) => b.short.toLowerCase().includes(n)));
  const found = inStack.length ? inStack : books.filter((b) => names.some((n) => b.overview.toLowerCase().includes(n)));
  return found.map((b) => b.slug);
}
