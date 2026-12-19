"use client";
import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import { ArrowDown, ArrowUpRight, Check, Moon, Sun, CodeXml, Copy, Mail, MessageCircle, Play, Send, X } from "lucide-react";
import { trackStyle, flows, Thread, type ChatResponse, type Message } from "../components/shared";
import { HeroScene } from "../components/landing/hero-scene";
import { MiniSimran } from "../components/landing/mini-simran";
import { PetReactions } from "../components/landing/pets";
import { ProjectShelf } from "../components/landing/project-shelf";
import ProjectPage from "../components/project/project-page";
import { currentProjectSlug } from "../components/project/nav";
import { initPixelTheme, setThemeMode, currentMode, type ThemeMode } from "../lib/pixel-theme";
import { profile, skillGroups, repositoryUrl, sourceUrl, type MinorProject, type Project } from "../lib/portfolio-data";


const suggestions = ["What do you build?", "Show me AI projects", "How does the smart helmet work?", "What's your tech stack?"];
const sectionTeasers = {
  about: "What technologies do you use?",
  work: "How does the smart helmet work?",
  contact: "What have you built with AI?",
};
const welcome ="Hi! I'm Simran's project guide. Ask me about her data pipelines, AI agents or the hardware she's wired up, and I'll answer from her project notes.";

/* Brand marks (Simple Icons paths); lucide has no brand icons. */
function GitHubMark() {
  return <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="currentColor"><path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12" /></svg>;
}
function LinkedInMark() {
  return <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true" fill="currentColor"><path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zM7.119 20.452H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z" /></svg>;
}

/** A browser-style frame for each project's workflow demo. Shows the workflow steps until a video is added. */
function DemoFrame({ project }: { project: Project }) {
  const { tone, Icon } = trackStyle[project.track];
  const [reduce] = useState(() => typeof window !== "undefined" && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
  return <div className={"demo-frame tone-" + tone}>
    <div className="frame-bar" aria-hidden="true"><i /><i /><i /><span>{project.title}</span></div>
    {project.video
      ? <video src={project.video} muted loop playsInline autoPlay={!reduce} controls={reduce} aria-label={"Workflow demo of " + project.title} />
      : <div className="frame-placeholder">
        <Icon className="frame-icon" size={34} strokeWidth={1.5} aria-hidden="true" />
        <ol className="frame-flow" aria-label={project.title + " workflow"}>{flows[project.visual].map(s => <li key={s}><span>{s}</span></li>)}</ol>
        <span className="frame-note"><Play size={13} aria-hidden="true" />Workflow demo coming soon</span>
      </div>}
  </div>;
}


function onAddressChange(notify: () => void) {
  addEventListener("popstate", notify); addEventListener("app-navigate", notify);
  return () => { removeEventListener("popstate", notify); removeEventListener("app-navigate", notify); };
}

/** Shows a project's page when the address has ?project=<slug>, the home page otherwise. */
export default function Portfolio() {
  // The server has no address to read, so it renders the home page; the client switches on hydration.
  const slug = useSyncExternalStore(onAddressChange, currentProjectSlug, () => null);
  return slug ? <ProjectPage key={slug} slug={slug} /> : <Home />;
}

function Home() {
  const [selected, setSelected] = useState<Project | MinorProject | null>(null);
  const [panelOpen, setPanelOpen] = useState(false);
  const [greeted, setGreeted] = useState(false);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [messages, setMessages] = useState<Message[]>([]);
  const dialog = useRef<HTMLDialogElement>(null);
  const hero = useRef<HTMLElement>(null);
  const panelEnd = useRef<HTMLDivElement>(null);
  const panelInput = useRef<HTMLTextAreaElement>(null);
  const launcher = useRef<HTMLButtonElement>(null);
  const busy = useRef(false);
  const lastTrigger = useRef<HTMLElement | null>(null);
  const [copied, setCopied] = useState(false);
  // Pixel theme: light = Forest Quest, dark = Matrix. The boot script in <head> already picked the mode.
  useEffect(() => { initPixelTheme(); }, []);
  function toggleMode() {
    const next: ThemeMode = currentMode() === "dark" ? "light" : "dark";
    setThemeMode(next);
  }
  async function copyEmail() {
    try { await navigator.clipboard.writeText(profile.email); setCopied(true); setTimeout(() => setCopied(false), 2000); }
    catch { window.location.href = "mailto:" + profile.email; }
  }
  const [teaser, setTeaser] = useState(sectionTeasers.about);
  const [teaserDismissed, setTeaserDismissed] = useState(false);

  // The launcher's speech bubble suggests a question that fits whatever section is on screen.
  useEffect(() => {
    if (!window.IntersectionObserver) return;
    const io = new IntersectionObserver(entries => {
      for (const e of entries) if (e.isIntersecting) setTeaser(sectionTeasers[e.target.id as keyof typeof sectionTeasers]);
    }, { rootMargin: "-45% 0px -45% 0px" });
    Object.keys(sectionTeasers).forEach(id => { const el = document.getElementById(id); if (el) io.observe(el); });
    return () => io.disconnect();
  }, []);

  // The header stays out of the way on the landing view and drops in once you scroll past it.
  const [pastHero, setPastHero] = useState(false);
  useEffect(() => {
    if (!hero.current || !window.IntersectionObserver) { setPastHero(true); return; }
    const io = new IntersectionObserver(([e]) => setPastHero(!e.isIntersecting), { rootMargin: "-35% 0px 0px 0px" });
    io.observe(hero.current);
    return () => io.disconnect();
  }, []);

  /** Every "ask" entry point opens the chat panel. */
  function openGuide(prompt?: string) {
    setTeaserDismissed(true);
    lastTrigger.current = null;
    setPanelOpen(true);
    if (prompt) ask(prompt);
  }

  // The guide "types" its hello on load.
  useEffect(() => {
    const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const t = setTimeout(() => { setMessages([{ id: "welcome", role: "assistant", text: welcome }]); setGreeted(true); }, reduce ? 0 : 1100);
    return () => clearTimeout(t);
  }, []);

  useEffect(() => {
    const behavior = window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";
    const box = panelEnd.current?.parentElement;
    if (box && messages.length > 1) box.scrollTo({ top: box.scrollHeight, behavior });
  }, [messages, loading, panelOpen]);

  useEffect(() => {
    if (panelOpen) panelInput.current?.focus();
    const esc = (e: KeyboardEvent) => { if (e.key === "Escape" && panelOpen && !dialog.current?.open) { setPanelOpen(false); launcher.current?.focus(); } };
    document.addEventListener("keydown", esc); return () => document.removeEventListener("keydown", esc);
  }, [panelOpen]);

  useEffect(() => {
    const d = dialog.current;
    if (selected && d && !d.open) { lastTrigger.current = document.activeElement as HTMLElement; d.showModal(); document.body.style.overflow = "hidden"; }
    else if (!selected && d?.open) { d.close(); document.body.style.overflow = ""; lastTrigger.current?.focus(); }
    return () => { document.body.style.overflow = ""; };
  }, [selected]);

  async function ask(value: string) {
    const text = value.trim(); if (!text || busy.current || text.length > 1000) return;
    busy.current = true; setLoading(true); setQuestion("");
    const history = messages.filter(m => m.role === "user").slice(-4).map(m => m.text);
    setMessages(old => [...old, { id: crypto.randomUUID(), role: "user", text }]);
    try {
      const response = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message: text, history }), signal: AbortSignal.timeout(20_000) });
      const r = await response.json() as ChatResponse;
      setMessages(old => [...old, { id: crypto.randomUUID(), role: "assistant", text: response.ok ? r.answer : (r.error || "The guide is offline right now. The projects below are all still here."), sources: response.ok ? r.sources : [], mode: r.mode, notice: r.notice }]);
    } catch { setMessages(old => [...old, { id: crypto.randomUUID(), role: "assistant", text: "The guide couldn't connect. Try again in a moment, or browse the projects below." }]); }
    finally { busy.current = false; setLoading(false); }
  }

  const composer = (id: string, inputRef?: React.RefObject<HTMLTextAreaElement | null>) =>
    <form className="composer" onSubmit={e => { e.preventDefault(); ask(question); }}>
      <label className="sr-only" htmlFor={id}>Ask about Simran&rsquo;s work</label>
      <textarea ref={inputRef} id={id} rows={1} value={question} maxLength={1000} onChange={e => setQuestion(e.target.value)} placeholder="Ask about a project…" disabled={loading}
        onKeyDown={e => { if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); e.currentTarget.form?.requestSubmit(); } }} />
      <button type="submit" disabled={loading || !question.trim()} aria-label="Send question"><Send size={18} /></button>
    </form>;

  const chips = messages.length <= 1 && <div className="chips">{suggestions.map(s => <button key={s} onClick={() => ask(s)} disabled={loading || !greeted}>{s}</button>)}</div>;


  return <>
    <a className="skip-link" href="#main">Skip to content</a>
    <header className={"site-header on-landing" + (pastHero ? "" : " is-hidden")} inert={!pastHero}>
      <div className="shell header-inner">
        <a className="wordmark" href="#home" aria-label="Simran Kalkeri, back to top"><span className="mini-face" aria-hidden="true" />simran</a>
        <nav aria-label="Main"><a href="#about">about</a><a href="#work">projects</a><a href="#contact">contact</a></nav>
        <button className="header-ask" onClick={() => openGuide()}><MessageCircle size={17} />ask about me</button>
        <button className="mode-toggle" onClick={toggleMode} aria-label="Switch between light and dark mode" title="Light / dark mode">
          <Moon className="icon-moon" size={18} aria-hidden="true" />
          <Sun className="icon-sun" size={18} aria-hidden="true" />
        </button>
      </div>
    </header>

    <PetReactions />
    <main id="main">
      <section ref={hero} className="vl" id="home" aria-labelledby="hero-title">
        <div className="vl-sky" aria-hidden="true" /><div className="vl-land" aria-hidden="true" />
        <div className="shell hero-intro">
          <h1 id="hero-title">hi, i&rsquo;m simran.</h1>
          <p className="lede">I build data pipelines, AI agents and small connected devices, mostly to find out how they work.</p>
          <div className="hero-cta">
            <a className="btn btn-ink" href="#work">see my work<ArrowDown size={18} aria-hidden="true" /></a>
            <a className="btn btn-light" href="#contact">say hi</a>
          </div>
        </div>
        <MiniSimran host={hero} />
      </section>

      <section className="about" id="about" aria-labelledby="about-title">
        <div className="shell about-grid">
          <HeroScene openProject={p => setSelected(p)} askGuide={q => openGuide(q)} />
          <div className="about-copy">
            <h2 id="about-title">About me</h2>
            <p>{profile.about}</p>
            <div className="toolbox">
              {skillGroups.map(g => <div key={g.title}><h3>{g.title}</h3><ul>{g.skills.map(s => <li key={s}>{s}</li>)}</ul></div>)}
            </div>
          </div>
        </div>
      </section>

      <section className="work shell" id="work" aria-labelledby="work-title">
        <div className="work-head">
          <h2 id="work-title">Things I&rsquo;ve built</h2>
          <p className="work-sub">Start with my top six, or browse everything by area. Pick a cartridge to load it.</p>
        </div>

        <ProjectShelf flows={flows} trackStyle={trackStyle} github={profile.github} />
      </section>

      <section className="contact" id="contact" aria-labelledby="contact-title">
        <div className="shell contact-inner">
          <h2 id="contact-title">Got an idea, a question, or just want to connect?</h2>
          <p className="contact-sub">Pick whichever is easiest.</p>
          <ul className="contact-tiles">
            <li className="contact-tile">
              <a className="tile-main" href={"mailto:" + profile.email}>
                <span className="tile-icon"><Mail size={22} aria-hidden="true" /></span>
                <span className="tile-text"><strong>Email</strong><span>{profile.email}</span></span>
              </a>
              <button className="tile-copy" onClick={copyEmail} aria-label={copied ? "Email address copied" : "Copy email address"}>
                {copied ? <Check size={18} aria-hidden="true" /> : <Copy size={18} aria-hidden="true" />}
              </button>
              <span className="sr-only" role="status">{copied ? "Email address copied" : ""}</span>
            </li>
            <li className="contact-tile">
              <a className="tile-main" href={profile.linkedin} target="_blank" rel="noreferrer">
                <span className="tile-icon"><LinkedInMark /></span>
                <span className="tile-text"><strong>LinkedIn</strong><span>in/simran-kalkeri</span></span>
                <ArrowUpRight className="tile-arrow" size={18} aria-hidden="true" />
              </a>
            </li>
            <li className="contact-tile">
              <a className="tile-main" href={profile.github} target="_blank" rel="noreferrer">
                <span className="tile-icon"><GitHubMark /></span>
                <span className="tile-text"><strong>GitHub</strong><span>@simran-kalkeri</span></span>
                <ArrowUpRight className="tile-arrow" size={18} aria-hidden="true" />
              </a>
            </li>
          </ul>
          <button className="contact-guide" onClick={() => openGuide()}><MessageCircle size={18} />Or ask the project guide first</button>
        </div>
      </section>
      <footer className="shell footer"><span>Simran Kalkeri, {new Date().getFullYear()}</span><a href="#home">back to top</a></footer>
    </main>

    <div className={"launcher-wrap" + (panelOpen ? " is-hidden" : "")} inert={panelOpen}>
      {pastHero && !teaserDismissed && <div className="teaser">
        <button className="teaser-ask" onClick={() => openGuide(teaser)}>{teaser}</button>
        <button className="teaser-close" onClick={() => setTeaserDismissed(true)} aria-label="Hide suggestion"><X size={14} /></button>
      </div>}
      <button ref={launcher} className="launcher" onClick={() => openGuide()} aria-expanded={panelOpen} aria-controls="chat-panel">
        <span className="launcher-face mini-face" aria-hidden="true" />
        <span className="launcher-text"><strong>Ask about me</strong><small>Project guide</small></span>
      </button>
    </div>
    {panelOpen && <aside id="chat-panel" className="chat-card panel" role="dialog" aria-modal="false" aria-label="Project guide">
      <div className="chat-head"><span className="status-dot" aria-hidden="true" />Project guide
        <button className="icon-btn" onClick={() => { setPanelOpen(false); launcher.current?.focus(); }} aria-label="Close project guide"><X size={18} /></button></div>
      <Thread messages={messages} loading={loading} endRef={panelEnd} />
      {chips}
      {composer("panel-question", panelInput)}
    </aside>}

    <dialog className="project-dialog" ref={dialog} aria-labelledby="dialog-title" onCancel={e => { e.preventDefault(); setSelected(null); }} onClick={e => { if (e.target === e.currentTarget) setSelected(null); }}>
      {selected && <div className={"dialog-inner tone-" + trackStyle[selected.track].tone + ("visual" in selected ? "" : " dialog-mini")}>
        <button className="icon-btn dialog-close" onClick={() => setSelected(null)} aria-label="Close project details"><X size={20} /></button>
        {"visual" in selected ? <DemoFrame project={selected} /> : <div className="mini-band" aria-hidden="true" />}
        <div className="dialog-body">
          <span className="card-kind"><i aria-hidden="true" />{trackStyle[selected.track].label}{"tag" in selected && selected.tag && <em>{selected.tag}</em>}</span>
          <h2 id="dialog-title">{selected.title}</h2>
          {"confidential" in selected && selected.confidential && <h3>Problem statement</h3>}
          <p className="dialog-overview">{selected.overview}</p>
          {"objectives" in selected && selected.objectives && <>
            <h3>Objectives</h3>
            <ul className="highlights">{selected.objectives.map(o => <li key={o}>{o}</li>)}</ul>
          </>}
          {"highlights" in selected && <>
            <h3>How it works</h3>
            <ul className="highlights">{selected.highlights.map(h => <li key={h}>{h}</li>)}</ul>
          </>}
          {selected.stack && selected.stack.length > 0 && <>
            <h3>Built with</h3>
            <div className="card-stack">{selected.stack.map(s => <span key={s}>{s}</span>)}</div>
          </>}
          {"confidential" in selected && selected.confidential && <p className="confidential-note">This is confidential internship work, so only the problem statement and objectives are shared here. Everything else, including methods, models, data and results, is confidential.</p>}
          <div className="dialog-links">
            {repositoryUrl(selected) && <a className="btn btn-ink" href={repositoryUrl(selected)!} target="_blank" rel="noreferrer"><CodeXml size={17} />View the code</a>}
            {"live" in selected && selected.live && <a className="btn btn-light" href={selected.live} target="_blank" rel="noreferrer"><ArrowUpRight size={17} />Open live demo</a>}
            <button className="btn btn-ghost" onClick={() => { const q = "confidential" in selected && selected.confidential ? "What did Simran work on in her Havells internship?" : "How does " + selected.title + " work?"; lastTrigger.current = null; setSelected(null); openGuide(q); }}><MessageCircle size={17} />Ask about this project</button>
            {"visual" in selected && (selected.repository ? <a className="text-link" href={sourceUrl(selected)} target="_blank" rel="noreferrer">Read the README<ArrowUpRight size={16} /></a>
              : <span className="private-note">The code is in a private repository.</span>)}
          </div>
        </div>
      </div>}
    </dialog>
  </>;
}
