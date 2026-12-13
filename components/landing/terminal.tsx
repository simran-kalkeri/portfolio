"use client";
// The hero terminal: types a short intro, then takes commands. "ls -a" reveals a few hidden ones
// that talk to the pets around it.
import { useEffect, useRef, useState } from "react";
import { projects, profile, type Project } from "../../lib/portfolio-data";
import { petReact } from "./pets";

type Line = { kind: "cmd" | "out" | "link"; text: string; act?: () => void };
export function Terminal({ openProject, askGuide }: { openProject: (p: Project) => void; askGuide: (q?: string) => void }) {
  const [lines, setLines] = useState<Line[]>([]);
  const [typing, setTyping] = useState("");
  const [input, setInput] = useState("");
  const [ready, setReady] = useState(false);
  const box = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const run = (cmd: string): Line[] => {
    const [c, ...rest] = cmd.trim().split(/\s+/); const arg = rest.join(" ");
    const whole = cmd.trim().toLowerCase().replace(/\s+/g, " ");
    // Hidden commands. "ls -a" hints at them; help only says some exist.
    const later = (fn: () => void, ms: number) => setTimeout(fn, ms);
    switch (whole) {
      case "ls -a": case "ls -la": return [{ kind: "out", text: ".  ..  .hire  .pet-cat  .feed-bug  .coffee  .theme  projects/" },
        { kind: "out", text: "hint: hire simran · pet cat · pet slime · feed bug · coffee · theme" }];
      case "hire simran": return [{ kind: "out", text: "hire: permission denied. maybe try sudo?" }];
      case "sudo hire simran": case "sudo hire": later(() => document.getElementById("contact")?.scrollIntoView({ behavior: "smooth" }), 1400);
        return [{ kind: "out", text: "[sudo] password for recruiter: ********" }, { kind: "out", text: "access granted ✓ taking you to the contact section…" }];
      case "pet cat": petReact("cat", "purr ♥"); return [{ kind: "out", text: "the cat purrs and pretends it didn't." }];
      case "pet slime": petReact("slime", "boing!"); return [{ kind: "out", text: "the slime wobbles happily." }];
      case "pet bug": case "feed bug": case "feed pacman": petReact("bug", "snacks!"); window.dispatchEvent(new Event("roamer-feed"));
        return [{ kind: "out", text: "you scatter a few extra dots. the bug is thrilled." }];
      case "coffee": case "chai": case "tea": petReact("gear", "whirr!");
        return [{ kind: "out", text: "brewing ☕ ……… done." }, { kind: "out", text: "the gears are spinning a little faster now." }];
      case "theme": case "dark": case "light": later(() => (document.querySelector(".mode-toggle") as HTMLElement | null)?.click(), 300);
        return [{ kind: "out", text: "switching palette…" }];
      case "rm -rf /": case "sudo rm -rf /": petReact("cat", "hss!"); return [{ kind: "out", text: "nice try. the cat is guarding the files." }];
      case "exit": case "quit": return [{ kind: "out", text: "there's no exit, but there is a contact section. try: sudo hire simran" }];
      case "hello": case "hi": case "hey": petReact("slime"); return [{ kind: "out", text: "hi! type help to look around." }];
    }
    switch ((c || "").toLowerCase()) {
      case "help": return [{ kind: "out", text: "whoami · ls projects · open <number> · skills · contact · ask <question> · clear" }, { kind: "out", text: "psst: some files are hidden." }];
      case "whoami": return [{ kind: "out", text: "Simran Kalkeri. Computer Science (AI) student at KLE Technological University, graduating August 2027." },
        { kind: "out", text: "I build data pipelines, AI agents and small connected devices, mostly to find out how they work." }];
      case "ls": return projects.map((p, i) => ({ kind: "link" as const, text: `[${i + 1}] ${p.title}  ${p.short}`, act: () => openProject(p) }));
      case "open": { const p = projects[Number(arg) - 1]; if (p) { openProject(p); return [{ kind: "out", text: "opening " + p.title + "…" }]; } return [{ kind: "out", text: "usage: open <1-" + projects.length + ">" }]; }
      case "skills": return [{ kind: "out", text: "Python · TypeScript · C++ · React · Next.js · FastAPI · PostgreSQL · PySpark · LangGraph · PyTorch · ESP32 · MQTT" }];
      case "contact": return [{ kind: "link", text: profile.email, act: () => { location.href = "mailto:" + profile.email; } },
        { kind: "link", text: profile.github.replace("https://", ""), act: () => window.open(profile.github, "_blank") },
        { kind: "link", text: profile.linkedin.replace("https://www.", ""), act: () => window.open(profile.linkedin, "_blank") }];
      case "ask": askGuide(arg || undefined); return [{ kind: "out", text: arg ? "asking the project guide…" : "opening the project guide…" }];
      case "": return [];
      default: return [{ kind: "out", text: `command not found: ${c}. Type help.` }];
    }
  };

  // Types a short intro on its own, then hands the prompt to the visitor.
  useEffect(() => {
    const script = ["whoami", "ls projects"]; let alive = true;
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    (async () => {
      for (const cmd of script) {
        if (!reduce) for (let i = 1; i <= cmd.length; i++) { if (!alive) return; setTyping(cmd.slice(0, i)); await new Promise((r) => setTimeout(r, 70)); }
        if (!alive) return; setTyping(""); setLines((l) => [...l, { kind: "cmd", text: cmd }, ...run(cmd)]);
        await new Promise((r) => setTimeout(r, reduce ? 0 : 500));
      }
      if (alive) { setLines((l) => [...l, { kind: "out", text: "type help for more commands" }]); setReady(true); }
    })();
    return () => { alive = false; };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  useEffect(() => { box.current?.scrollTo({ top: box.current.scrollHeight }); }, [lines, typing]);

  return <div className="hb-term" onClick={() => inputRef.current?.focus()}>
    <div className="hb-bar"><i /><i /><i /><span>simran@portfolio: ~</span></div>
    <div className="hb-body" ref={box} aria-live="polite">
      {lines.map((l, i) => l.kind === "cmd" ? <p key={i} className="hb-cmd"><span>$</span> {l.text}</p>
        : l.kind === "link" ? <p key={i}><button type="button" className="hb-link" onClick={(e) => { e.stopPropagation(); l.act?.(); }}>{l.text}</button></p>
        : <p key={i} className="hb-out">{l.text}</p>)}
      {!ready && <p className="hb-cmd"><span>$</span> {typing}<i className="hb-caret" /></p>}
      {ready && <form className="hb-prompt" onSubmit={(e) => { e.preventDefault(); const c = input; setInput("");
        if (c.trim() === "clear") setLines([]); else setLines((l) => [...l, { kind: "cmd", text: c }, ...run(c)]); }}>
        <label><span>$</span><input ref={inputRef} value={input} onChange={(e) => setInput(e.target.value)} aria-label="Terminal command" autoComplete="off" spellCheck={false} placeholder="type help" /></label>
      </form>}
    </div>
  </div>;
}
