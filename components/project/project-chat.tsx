"use client";
// The project guide on a project page: the same chat look and /api/chat pipeline as the site's guide,
// with starter questions for this project. Answers type out word by word.
import { useEffect, useRef, useState } from "react";
import { Send } from "lucide-react";
import type { Entry } from "../../lib/project-catalog";
import { Thread, type ChatResponse, type Message } from "../shared";

/** Delay between words while an answer types out. About 60 words take 5 seconds. */
const WORD_MS = 85;

export function ProjectChat({ e }: { e: Entry }) {
  const starters = [`How does ${e.title} work?`, `What tech does ${e.title} use?`, `What did Simran build in ${e.title}?`];
  const [messages, setMessages] = useState<Message[]>([{ id: "hi", role: "assistant", text: `Hi! Ask me anything about ${e.title}. I answer from Simran's project notes.` }]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const busy = useRef(false);
  const end = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const box = end.current?.parentElement;
    if (box && messages.length > 1) box.scrollTo({ top: box.scrollHeight, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  }, [messages, loading]);

  // Questions that don't name the project get its name added, so "what dataset did it use?" stays on this project.
  const mentions = (t: string) => t.toLowerCase().includes(e.title.toLowerCase().split(" ")[0]);
  // The answer appears word by word at a calm reading pace; sources show once it has finished.
  async function typeOut(m: Message) {
    const words = m.text.split(/(\s+)/);
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) { setMessages((old) => [...old, m]); return; }
    setMessages((old) => [...old, { ...m, text: "", sources: [] }]);
    for (let i = 1; i <= words.length; i += 2) {
      await new Promise((r) => setTimeout(r, WORD_MS));
      const text = words.slice(0, i).join("");
      setMessages((old) => old.map((x) => (x.id === m.id ? { ...x, text } : x)));
    }
    setMessages((old) => old.map((x) => (x.id === m.id ? m : x)));
  }

  async function ask(value: string) {
    const text = value.trim(); if (!text || busy.current || text.length > 1000) return;
    busy.current = true; setLoading(true); setQuestion("");
    // The project name goes along as context, so short follow-ups ("what was hard?") stay on this project.
    const history = [e.title, ...messages.filter((m) => m.role === "user").map((m) => m.text)].slice(-4);
    setMessages((old) => [...old, { id: crypto.randomUUID(), role: "user", text }]);
    try {
      const response = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message: mentions(text) ? text : text + " (" + e.title + ")", history }), signal: AbortSignal.timeout(20_000) });
      const r = await response.json() as ChatResponse;
      setLoading(false);
      await typeOut({ id: crypto.randomUUID(), role: "assistant", text: response.ok ? r.answer : (r.error || "The guide is offline right now."), sources: response.ok ? r.sources : [], mode: r.mode, notice: r.notice });
    } catch { setMessages((old) => [...old, { id: crypto.randomUUID(), role: "assistant", text: "The guide couldn't connect. Try again in a moment." }]); }
    finally { busy.current = false; setLoading(false); }
  }

  return <div className="chat-card pp-chat" role="region" aria-label={"Ask about " + e.title}>
    <div className="chat-head"><span className="status-dot" aria-hidden="true" />Project guide<span className="chat-meta">ask about {e.title}</span></div>
    <Thread messages={messages} loading={loading} endRef={end} />
    {messages.length <= 1 && <div className="chips">{starters.map((s) => <button key={s} onClick={() => ask(s)} disabled={loading}>{s}</button>)}</div>}
    <form className="composer" onSubmit={(ev) => { ev.preventDefault(); ask(question); }}>
      <label className="sr-only" htmlFor="pp-question">Ask about {e.title}</label>
      <textarea id="pp-question" rows={1} value={question} maxLength={1000} onChange={(ev) => setQuestion(ev.target.value)} placeholder={"Ask about " + e.title + "…"} disabled={loading}
        onKeyDown={(ev) => { if (ev.key === "Enter" && !ev.shiftKey && !ev.nativeEvent.isComposing) { ev.preventDefault(); ev.currentTarget.form?.requestSubmit(); } }} />
      <button type="submit" disabled={loading || !question.trim()} aria-label="Send question"><Send size={18} /></button>
    </form>
  </div>;
}
