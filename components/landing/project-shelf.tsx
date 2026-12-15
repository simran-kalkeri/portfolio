"use client";
// "Things I've built": area tabs over a shelf of pixel cartridges. Picking a cartridge loads it into
// the console above, which plays the project's workflow (or its README line) and opens the project's page.
import { useEffect, useRef, useState } from "react";
import { TOP, byTrack, type Entry, type Track } from "../../lib/project-catalog";
import type { Project } from "../../lib/portfolio-data";
import { openProjectPage } from "../project/nav";

type TrackStyle = Record<Track, { tone: string; label: string }>;
type Props = { flows: Record<Project["visual"], string[]>; trackStyle: TrackStyle; github: string };

/** The project's workflow, played step by step: a packet hops along and each step lights up. */
export function Flow({ p, flows }: { p: Project; flows: Props["flows"] }) {
  const steps = flows[p.visual];
  const [i, setI] = useState(0);
  const box = useRef<HTMLOListElement>(null);
  const [pos, setPos] = useState({ x: 0, y: 0 });
  useEffect(() => {
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) return;
    const t = setInterval(() => setI((n) => (n + 1) % (steps.length + 1)), 1100);
    return () => clearInterval(t);
  }, [steps.length]);
  useEffect(() => {
    const li = box.current?.children[Math.min(i, steps.length - 1)] as HTMLElement | undefined;
    if (li) setPos({ x: li.offsetLeft + li.offsetWidth / 2 - 6, y: li.offsetTop - 16 });
  }, [i, steps.length]);
  const done = i === steps.length;
  return <div className="wf">
    <div className="frame-bar" aria-hidden="true"><i /><i /><i /><span>{p.title}</span></div>
    <div className="wf-stage">
      <ol ref={box} className="wf-steps" aria-label={p.title + " workflow"}>
        {steps.map((s, n) => <li key={s} className={n < i ? "is-done" : n === i ? "is-on" : ""}><span>{s}</span></li>)}
        <i className={"wf-packet" + (done ? " is-done" : "")} style={{ transform: `translate(${pos.x}px, ${pos.y}px)` }} aria-hidden="true" />
      </ol>
      <p className="wf-log" aria-hidden="true">{done ? "✓ " + (p.stat ? p.stat.value + " " + p.stat.label : "run complete") : `step ${i + 1}/${steps.length} · ${steps[i]}`}</p>
    </div>
  </div>;
}

/** The project's demo video, playing muted in the window (still, with controls, for reduced motion). */
function VideoScreen({ e, src }: { e: Entry; src: string }) {
  const [reduce] = useState(() => matchMedia("(prefers-reduced-motion: reduce)").matches);
  return <div className="wf wk-video">
    <div className="frame-bar" aria-hidden="true"><i /><i /><i /><span>{e.title}</span></div>
    <div className="wk-video-box"><video src={src} muted playsInline loop autoPlay={!reduce} preload="metadata" aria-label={"Demo of " + e.title} /></div>
  </div>;
}

/** For projects without a workflow: their README line and topics, or a lock for confidential work. */
function RepoScreen({ e }: { e: Entry }) {
  return <div className="wf wk-repo">
    <div className="frame-bar" aria-hidden="true"><i /><i /><i /><span>{e.title}</span></div>
    <div className="wk-repo-body">
      {e.confidential ? <>
        <p className="wk-repo-lock">🔒 CONFIDENTIAL</p>
        <p>Internship work at Havells. Only the problem and the goals are shared here.</p>
      </> : <>
        <p className="wk-repo-cmd">$ cat README</p>
        <p>{e.short}</p>
        <div className="card-stack">{e.tags.map((t) => <span key={t}>{t}</span>)}</div>
      </>}
    </div>
  </div>;
}

const TABS = [["top", "Top"], ["Data", "Data"], ["AI / ML", "AI / ML"], ["Software", "Software"], ["IoT", "Hardware"]] as const;
type Tab = (typeof TABS)[number][0];

const SAVED = "shelf";
/** Set by backToProjects, so only a return from a project page restores the shelf (a plain reload starts on Top). */
export const SHELF_RETURN = "shelf-return";
function savedShelf(): { tab: Tab; sel: number } | null {
  try {
    if (typeof sessionStorage === "undefined" || !sessionStorage.getItem(SHELF_RETURN)) return null;
    const s = JSON.parse(sessionStorage.getItem(SAVED) ?? "null") as { tab: Tab; sel: number } | null;
    return s && TABS.some(([k]) => k === s.tab) ? s : null;
  } catch { return null; }
}

export function ProjectShelf({ flows, trackStyle: ts, github }: Props) {
  // Coming back from a project page puts the visitor on the same tab and cartridge.
  const [tab, setTab] = useState<Tab>(() => savedShelf()?.tab ?? "top");
  const [sel, setSel] = useState(() => savedShelf()?.sel ?? 0);
  useEffect(() => { try { sessionStorage.removeItem(SHELF_RETURN); } catch { /* storage off */ } }, []);
  useEffect(() => { try { sessionStorage.setItem(SAVED, JSON.stringify({ tab, sel })); } catch { /* storage off */ } }, [tab, sel]);
  const list = tab === "top" ? TOP : byTrack(tab);
  const e = list[Math.min(sel, list.length - 1)];
  const open = () => openProjectPage(e.slug);
  const pick = (t: Tab) => { setTab(t); setSel(0); };
  const video = e.confidential ? undefined : e.project?.video ?? e.video;
  const screen = video ? <VideoScreen e={e} src={video} /> : e.project ? <Flow p={e.project} flows={flows} /> : <RepoScreen e={e} />;

  return <div className="wk-carts">
    <div className="wk-tabs" role="tablist" aria-label="Project areas">
      {TABS.map(([k, label]) => <button key={k} role="tab" aria-selected={tab === k} className={k === "top" ? "" : "tone-" + ts[k].tone} onClick={() => pick(k)}>
        {label}<b>{k === "top" ? TOP.length : byTrack(k).length}</b></button>)}
    </div>

    <div className={"wk-console tone-" + ts[e.track].tone}>
      <div className="wk-screen" key={tab + e.key}>
        <button type="button" className="wk-screen-open" onClick={open} aria-label={"Open the page for " + e.title}>{screen}<span className="wk-screen-hint" aria-hidden="true">▶ open</span></button>
        <div className="wk-console-copy">
          <span className="card-kind"><i aria-hidden="true" />{ts[e.track].label}{e.tag && <em>{e.tag}</em>}</span>
          {e.live && <span className="wk-badges"><span className="wk-badge is-live">● Live</span></span>}
          <h3>{e.title}</h3>
          <p className="feature-short">{e.short}</p>
          {e.project?.stat && <p className="stat"><strong>{e.project.stat.value}</strong><span>{e.project.stat.label}</span></p>}
          <div className="project-actions">
            <button className="btn btn-ink" onClick={open}>{e.confidential ? "Read the brief →" : "Open project →"}</button>
            {e.live && <a className="text-link" href={e.live} target="_blank" rel="noreferrer">Live demo ↗</a>}
            {e.repo && <a className="text-link" href={e.repo} target="_blank" rel="noreferrer">Code ↗</a>}
          </div>
        </div>
      </div>
      <div className="wk-slot" aria-hidden="true"><span className="wk-led" /> NOW PLAYING: {e.title.toUpperCase()}</div>
    </div>

    <div className="wk-shelf" role="listbox" aria-label="Choose a project">
      {list.map((q, i) => <button key={q.key} role="option" aria-selected={q === e} className={"wk-cart tone-" + ts[q.track].tone} onClick={() => setSel(i)}>
        {q.confidential && <span className="wk-cart-lock" title="Confidential">🔒</span>}
        <span className="wk-cart-label"><small>{ts[q.track].label}{q.confidential && <span className="sr-only"> (confidential)</span>}</small>{q.title}</span>
        <span className="wk-cart-pins" aria-hidden="true" />
      </button>)}
    </div>
    <p className="wk-shelf-note">More projects on <a className="text-link" href={github} target="_blank" rel="noreferrer">GitHub ↗</a></p>
  </div>;
}
