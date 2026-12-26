"use client";
// The librarian: the portfolio's question-and-answer guide. Questions go to /api/chat, which answers only
// from the notes in knowledge/. When a book is open, questions are about that book.
import { useEffect, useRef, useState } from "react";
import type { Book } from "../../lib/books";

type Source = { id: string; title: string; url: string };
type Reply = { answer: string; error?: string; sources?: Source[]; notice?: string };
type Message = { id: number; role: "you" | "librarian"; text: string; sources?: Source[]; notice?: string };

const STARTERS = ["What do you build?", "Show me AI projects", "What's your tech stack?", "What internships has she done?"];
const HELLO: Message = { id: 0, role: "librarian", text: "Hello! I look after this shelf. Ask me about Simran's projects, skills or experience, and I'll answer from her notes." };

export function Librarian({ open, book, onClose }: { open: boolean; book: Book | null; onClose: () => void }) {
  const [messages, setMessages] = useState<Message[]>([HELLO]);
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const busy = useRef(false), count = useRef(0), thread = useRef<HTMLDivElement>(null), input = useRef<HTMLTextAreaElement>(null);

  useEffect(() => { if (open) input.current?.focus(); }, [open]);
  useEffect(() => {
    const box = thread.current;
    if (box && messages.length > 1) box.scrollTo({ top: box.scrollHeight, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  }, [messages, loading]);

  async function ask(value: string) {
    const text = value.trim(); if (!text || busy.current) return;
    busy.current = true; setLoading(true); setQuestion("");
    const add = (m: Omit<Message, "id">) => setMessages((old) => [...old, { ...m, id: ++count.current }]);
    const asked = messages.filter((m) => m.role === "you").map((m) => m.text);
    // With a book open, its title goes along so "what was hard?" stays on that project.
    const named = !book || text.toLowerCase().includes(book.title.toLowerCase().split(" ")[0]);
    const message = (named ? text : `${text} (${book.title})`).slice(0, 1000), history = [...(book ? [book.title] : []), ...asked].slice(-4);
    add({ role: "you", text });
    try {
      const res = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ message, history }), signal: AbortSignal.timeout(20_000) });
      const r = await res.json() as Reply;
      if (res.ok) add({ role: "librarian", text: r.answer, sources: r.sources, notice: r.notice });
      else add({ role: "librarian", text: r.error || "The guide is offline right now. Every book on the shelf still opens." });
    } catch { add({ role: "librarian", text: "I couldn't connect. Try again in a moment, or pull a book off the shelf." }); }
    finally { busy.current = false; setLoading(false); }
  }

  if (!open) return null;
  const starters = book ? [`How does ${book.title} work?`, `What was hard about ${book.title}?`, `What are the results of ${book.title}?`] : STARTERS;
  return <aside id="librarian" className="librarian" role="dialog" aria-label="Ask the librarian" onKeyDown={(e) => { if (e.key === "Escape") { e.stopPropagation(); onClose(); } }}>
    <header><h2>Ask the librarian</h2><button type="button" onClick={onClose}>Close</button></header>
    <div className="thread" ref={thread} aria-live="polite">
      {messages.map((m) => <div key={m.id} className={"msg" + (m.role === "you" ? " you" : "")}>
        <span className="sr-only">{m.role === "you" ? "You asked: " : "Librarian: "}</span><p>{m.text}</p>
        {!!m.sources?.length && <p className="refs">From {m.sources.map((s, i) => <span key={s.id}>{i > 0 && ", "}<a href={s.url} target="_blank" rel="noreferrer">{s.title}</a></span>)}</p>}
        {m.notice && <p className="refs">{m.notice}</p>}
      </div>)}
      {loading && <p className="msg looking" role="status">Looking through the notes…</p>}
    </div>
    {(messages.length === 1 || book) && <div className="starters">{starters.map((s) => <button type="button" key={s} onClick={() => void ask(s)} disabled={loading}>{s}</button>)}</div>}
    <form onSubmit={(e) => { e.preventDefault(); void ask(question); }}>
      <label className="sr-only" htmlFor="question">Your question</label>
      <textarea ref={input} id="question" rows={1} maxLength={900} value={question} placeholder={book ? `Ask about ${book.title}` : "Ask about Simran's work"} onChange={(e) => setQuestion(e.target.value)}
        onKeyDown={(e) => { if (e.key === "Enter" && !e.shiftKey && !e.nativeEvent.isComposing) { e.preventDefault(); e.currentTarget.form?.requestSubmit(); } }} />
      <button type="submit" disabled={loading || !question.trim()}>Ask</button>
    </form>
  </aside>;
}
