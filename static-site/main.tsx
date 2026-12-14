// Static GitHub Pages build of the portfolio.
// GitHub Pages cannot run the /api/chat server route or hold the Groq key. When the build is given
// VITE_GUIDE_API (the address of the deployed server route), questions go there for AI-written answers;
// otherwise, or if that server fails, the guide runs in notes-only mode: the same guardrails and
// retrieval, answering by quoting the knowledge docs.
import { createRoot } from "react-dom/client";
import "../app/globals.css";
import "../app/pixel-theme.css";
import "../app/landing.css";
import "../app/project-page.css";
import Page from "../app/page.tsx";
import { notesAnswer } from "../lib/guide.ts";
import { validateChatPayload } from "../lib/retrieval.ts";

const realFetch = window.fetch.bind(window);
window.fetch = async (input, init) => {
  const url = typeof input === "string" ? input : input instanceof URL ? input.href : input.url;
  if (!url.endsWith("/api/chat")) return realFetch(input, init);
  const payload = validateChatPayload(JSON.parse(String(init?.body ?? "{}")));
  if (!payload) return Response.json({ error: "Please send a question of 1-1,000 characters." }, { status: 400 });
  const remote = import.meta.env.VITE_GUIDE_API;
  if (remote) {
    try {
      const response = await realFetch(remote, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(payload), signal: AbortSignal.timeout(15_000) });
      if (response.ok || response.status === 429) return response;
    } catch { /* server unreachable: answer from the notes below */ }
  }
  // A short pause so the typing indicator shows, as it would with a server.
  await new Promise((resolve) => setTimeout(resolve, 450));
  return Response.json(notesAnswer(payload.message, payload.history));
};

createRoot(document.getElementById("root")!).render(<Page />);
