"use client";
// One page per project, opened from the projects shelf (?project=<slug>).
// Order: title with the demo video beside it → how it works → what it is and what I built, with the
// project guide alongside → project file → more in this area.
// The guide appears for projects covered by the notes. Every non-confidential project gets a demo-video
// slot that shows "coming soon" until project.video is set. Confidential work (Havells) shows only the
// problem and the objectives: no video, no code, no guide.
import { useEffect, useState } from "react";
import { ArrowLeft, ArrowUpRight, Moon, Sun, Play, Lock } from "lucide-react";
import { initPixelTheme, setThemeMode, currentMode } from "../../lib/pixel-theme";
import { bySlug, byTrack, hasNotes, type Entry } from "../../lib/project-catalog";
import { flows, trackStyle } from "../shared";
import { Flow } from "../landing/project-shelf";
import { Sprite, BUG, CAT, SLIME, PLANT } from "../landing/sprites";
import { PetReactions } from "../landing/pets";
import { docChunks } from "../../lib/knowledge.generated";
import { ProjectChat } from "./project-chat";
import { backToProjects, openProjectPage } from "./nav";

function VideoSlot({ e }: { e: Entry }) {
  const p = e.project;
  const video = p?.video ?? e.video;
  const chapters = p ? flows[p.visual] : [];
  const [reduce] = useState(() => matchMedia("(prefers-reduced-motion: reduce)").matches);
  return <section className="pp-video" aria-labelledby="pp-video-title">
    <h2 id="pp-video-title" className="pp-video-label">▶ Demo video</h2>
    <div className={"pp-tv tone-" + trackStyle[e.track].tone}>
      <div className="pp-tv-screen">
        {video
          ? <video src={video} controls playsInline muted autoPlay={!reduce} loop aria-label={"Demo of " + e.title} />
          : <div className="pp-tv-empty">
            <span className="pp-play" aria-hidden="true"><Play size={34} /></span>
            <p><strong>Demo video coming soon</strong></p>
            <p className="pp-muted">A short walkthrough of {e.title} from start to finish.</p>
            <Sprite frames={BUG} className="pp-tv-bug" scale={3} />
          </div>}
      </div>
      <div className="pp-tv-bar" aria-hidden="true"><span className="wk-led" /> {video ? "PLAYING" : "NO SIGNAL"} · {e.title.toUpperCase()}</div>
    </div>
    {chapters.length > 0 && <ol className="pp-chapters" aria-label="What the video walks through">
      {chapters.map((c, i) => <li key={c}><b>{String(i + 1).padStart(2, "0")}</b>{c}</li>)}
    </ol>}
  </section>;
}

function Confidential({ e }: { e: Entry }) {
  const m = e.minor!;
  return <>
    <section className="pp-block">
      <h2>The problem</h2>
      <p>{m.overview}</p>
    </section>
    {m.objectives && <section className="pp-block">
      <h2>Objectives</h2>
      <ol className="pp-list">{m.objectives.map((o) => <li key={o}>{o}</li>)}</ol>
    </section>}
    <p className="pp-lock"><Lock size={18} aria-hidden="true" /> This is internship work at Havells, so the approach, results and code are confidential.</p>
  </>;
}

function ProjectFile({ e, stack, wide }: { e: Entry; stack: string[]; wide?: boolean }) {
  const ts = trackStyle[e.track];
  return <aside className={"pp-file" + (wide ? " is-wide" : "")} aria-label="Project file">
    <div className="frame-bar" aria-hidden="true"><i /><i /><i /><span>project.file</span></div>
    <div className="pp-file-body">
      <dl className="pp-facts">
        <div><dt>Area</dt><dd>{ts.label}</dd></div>
        {e.tag && <div><dt>Context</dt><dd>{e.tag}</dd></div>}
        <div><dt>Demo</dt><dd>{e.live ? <a className="text-link" href={e.live} target="_blank" rel="noreferrer">Live ↗</a> : e.project?.video ?? e.video ? "Video above" : "Video coming soon"}</dd></div>
        <div><dt>Code</dt><dd>{e.repo ? <a className="text-link" href={e.repo} target="_blank" rel="noreferrer">GitHub ↗</a> : "Private"}</dd></div>
      </dl>
      <div className="pp-file-stack">
        {stack.length > 0 && <>
          <h2 className="pp-file-h">Built with</h2>
          <div className="card-stack pp-stack">{stack.map((s) => <span key={s}>{s}</span>)}</div>
        </>}
        {/* A small pet corner, like the landing page. Decorative; the pets react when clicked. */}
        <div className="pp-pets" aria-hidden="true">
          <span className="pp-pets-dots" />
          <Sprite frames={BUG} className="pp-bug" scale={3} />
          <Sprite frames={PLANT} className="pp-plant" scale={3} />
          <Sprite frames={SLIME} className="pp-slime" scale={3} />
          <Sprite frames={CAT} className="pp-cat" scale={4} />
        </div>
      </div>
    </div>
  </aside>;
}

export default function ProjectPage({ slug }: { slug: string }) {
  const e = bySlug(slug);
  useEffect(() => { initPixelTheme(); }, []);
  useEffect(() => {
    const before = document.title;
    if (e) document.title = e.title + " · Simran Kalkeri";
    return () => { document.title = before; };
  }, [e]);
  if (!e) return <main className="shell pp pp-missing"><p>That project isn&rsquo;t here.</p><button className="btn btn-ink" onClick={backToProjects}>Back to projects</button></main>;

  const p = e.project, m = e.minor, ts = trackStyle[e.track];
  // Projects listed from GitHub have no overview in the catalog; their note's summary fills "What it is".
  const overview = p?.overview ?? m?.overview ?? (e.notes ? docChunks.find((c) => c.id === e.slug + ":summary")?.text : undefined) ?? e.short;
  const highlights = p?.highlights ?? [];
  const stack = p?.stack ?? m?.stack ?? e.tags;
  const siblings = byTrack(e.track);
  const i = siblings.indexOf(e);
  const next = siblings[(i + 1) % siblings.length], prev = siblings[(i - 1 + siblings.length) % siblings.length];
  const what = <section className="pp-block pp-what">
    <h2>What it is</h2>
    <p>{overview}</p>
  </section>;

  return <>
    <a className="skip-link" href="#pp-main">Skip to content</a>
    <header className="site-header">
      <div className="shell header-inner">
        <a className="wordmark" href="./" onClick={(ev) => { ev.preventDefault(); backToProjects(); }}>simran kalkeri</a>
        <nav aria-label="Project"><button type="button" className="pp-back" onClick={backToProjects}><ArrowLeft size={17} aria-hidden="true" />All projects</button></nav>
        <button className="mode-toggle" onClick={() => setThemeMode(currentMode() === "dark" ? "light" : "dark")} aria-label="Switch between light and dark mode">
          <Moon className="icon-moon" size={18} aria-hidden="true" /><Sun className="icon-sun" size={18} aria-hidden="true" />
        </button>
      </div>
    </header>

    <main id="pp-main" className={"pp tone-" + ts.tone}>
      <section className={"pp-hero" + (e.confidential ? "" : " has-video")}>
        <div className="shell pp-hero-grid">
          <div className="pp-hero-copy">
            <p className="pp-crumbs"><button type="button" onClick={backToProjects}>Projects</button> / {ts.label}</p>
            <h1>{e.title}</h1>
            <p className="pp-short">{e.short}</p>
            <div className="pp-tags">
              <span className="pp-tag is-track">{ts.label}</span>
              {e.tag && <span className="pp-tag">{e.tag}</span>}
              {e.live && <span className="pp-tag is-live">● Live</span>}
              {e.confidential && <span className="pp-tag is-lock">🔒 Confidential</span>}
            </div>
            {!e.confidential && <div className="project-actions pp-actions">
              {e.live && <a className="btn btn-ink" href={e.live} target="_blank" rel="noreferrer">Open the live site <ArrowUpRight size={16} /></a>}
              {e.repo && <a className={e.live ? "text-link" : "btn btn-ink"} href={e.repo} target="_blank" rel="noreferrer">View the code <ArrowUpRight size={16} /></a>}
              {!e.repo && !e.live && <span className="pp-muted">The code for this one is private.</span>}
            </div>}
            {p?.stat && <p className="pp-stat"><strong>{p.stat.value}</strong><span>{p.stat.label}</span></p>}
          </div>
          {!e.confidential && <VideoSlot e={e} />}
        </div>
      </section>

      <div className="shell pp-body">
        {e.confidential ? <Confidential e={e} /> : <>
          {p && <section className="pp-block">
            <h2>How it works</h2>
            <Flow p={p} flows={flows} />
          </section>}

          {hasNotes(e) ? <>
            {/* The story on the left; the guide runs alongside it, as tall as the story. */}
            <div className="pp-split pp-split-chat">
              <div className="pp-story">
                {what}
                {highlights.length > 0 && <section className="pp-block">
                  <h2>What I built</h2>
                  <ol className="pp-list">{highlights.map((h) => <li key={h}>{h}</li>)}</ol>
                </section>}
              </div>
              <ProjectChat e={e} />
            </div>
            <ProjectFile e={e} stack={stack} wide />
          </> : <div className="pp-split">
            <div className="pp-story">{what}</div>
            <ProjectFile e={e} stack={stack} />
          </div>}
        </>}

        {siblings.length > 1 && <nav className="pp-next" aria-label={"More " + ts.label + " projects"}>
          <h2>More in {ts.label}</h2>
          <div className="pp-next-row">
            <button type="button" className={"wk-cart tone-" + trackStyle[prev.track].tone} onClick={() => openProjectPage(prev.slug)}>
              <span className="wk-cart-label"><small>← Previous</small>{prev.title}</span><span className="wk-cart-pins" aria-hidden="true" /></button>
            <button type="button" className="btn btn-light" onClick={backToProjects}>Back to all projects</button>
            <button type="button" className={"wk-cart tone-" + trackStyle[next.track].tone} onClick={() => openProjectPage(next.slug)}>
              <span className="wk-cart-label"><small>Next →</small>{next.title}</span><span className="wk-cart-pins" aria-hidden="true" /></button>
          </div>
        </nav>}
      </div>
    </main>
    <PetReactions />
    <footer className="shell footer pp-footer"><span>Simran Kalkeri, {new Date().getFullYear()}</span></footer>
  </>;
}
