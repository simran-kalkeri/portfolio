// Pieces shared by the home page and the project pages: area colours, project workflows and the chat thread.
import { BookOpen, BrainCircuit, Cpu, Database, LayoutGrid } from "lucide-react";
import type { Project } from "../lib/portfolio-data";

export type Source = { id: string; title: string; url: string };
export type ChatResponse = { answer: string; error?: string; sources?: Source[]; mode?: string; notice?: string };
export type Message = { id: string; role: "user" | "assistant"; text: string; sources?: Source[]; mode?: string; notice?: string };
export type Track = Project["track"];

/* One colour per kind of work, taken from the illustration's paint streaks. */
export const trackStyle: Record<Track, { tone: string; label: string; Icon: typeof Cpu }> = {
  "Data": { tone: "mustard", label: "Data", Icon: Database },
  "AI / ML": { tone: "pink", label: "AI / ML", Icon: BrainCircuit },
  "Software": { tone: "teal", label: "Software", Icon: LayoutGrid },
  "IoT": { tone: "crimson", label: "Hardware", Icon: Cpu },
};

/** The steps each featured project's workflow animation walks through. */
export const flows: Record<Project["visual"], string[]> = {
  cobot: ["Read repo", "Understand", "Question", "Evaluate", "Faculty review"],
  echolens: ["Ingest", "Enrich", "Find themes", "Spot spikes", "Ask analyst"],
  webvla: ["See page", "Ground element", "Act", "Next step"],
  reconciliation: ["Ingest", "Match", "Review", "Report"],
  helmet: ["Sense", "MQTT", "Alert", "Dashboard"],
  synapse: ["Diagnose", "Retrieve", "Explain", "Animate"],
};

export function Thread({ messages, loading, endRef }: { messages: Message[]; loading: boolean; endRef: React.RefObject<HTMLDivElement | null> }) {
  return <div className="thread" aria-live="polite" aria-relevant="additions">
    {messages.map(m => <div className={"bubble " + m.role} key={m.id}>
      <span className="sr-only">{m.role === "user" ? "You: " : "Guide: "}</span>
      <p>{m.text}</p>
      {m.sources && m.sources.length > 0 && <div className="sources">{m.sources.map(s => <a href={s.url} target="_blank" rel="noreferrer" key={s.id}><BookOpen size={13} />{s.title}</a>)}</div>}
      {m.notice && <small>{m.notice}</small>}
    </div>)}
    {loading && <div className="bubble assistant typing" role="status"><span className="sr-only">Looking through the project notes</span><i /><i /><i /></div>}
    <div ref={endRef} />
  </div>;
}
