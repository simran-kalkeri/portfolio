// The project guide's answer pipeline, shared by the chat route and the local preview.
// The route adds transport concerns (origin checks, rate limits, daily budget) around these two steps.
import type { KnowledgeChunk } from "./portfolio-data.ts";
import { retrieveScored, publicSources, sourceAnswer, projectHints } from "./retrieval.ts";
import { docChunks } from "./knowledge.generated.ts";
import { screenInput, mentionsPortfolio, checkAnswer, trimAnswer, REPLIES, SYSTEM_PROMPT, ANSWER_SCHEMA } from "./guardrails.ts";

/** Below this relevance score no passage is close enough to answer from, so the model is not called. */
export const MIN_RELEVANCE = 2.5;
/** Passages sent to the model. Fewer passages keep requests small under Groq's rate limits. */
const MAX_EVIDENCE = 4;

export type GuideReply = {
  answer: string;
  sources: { id: string; title: string; url: string }[];
  mode: "guard" | "ai" | "sources";
  reason?: string;
  notice?: string;
};

const guard = (reason: keyof typeof REPLIES): GuideReply => ({ answer: REPLIES[reason], sources: [], mode: "guard", reason });

/** Questions about the confidential Havells internship that the notes cannot answer get a confidentiality reply. */
const CONFIDENTIAL = /\bhavells\b|\bappliance command\b|\boffline appliance\b/i;
const notCoveredFor = (message: string): GuideReply => guard(CONFIDENTIAL.test(message) ? "confidential" : "notCovered");

export type Preflight = { reply: GuideReply } | { chunks: KnowledgeChunk[]; fallback: GuideReply };

/** Interview-style questions about Simran and how she works, and the About section that answers each. */
const HR_QUESTIONS: [RegExp, string][] = [
  [/\b(stuck|blocked|hard problems?|difficult problems?|challenges?|obstacles?|problem[- ]solving|solves? problems|handles? (problems|failure|setbacks)|when (things|something) (go|goes) wrong|debug)\b/i, "about-me:how-simran-handles-problems-and-getting-stuck"],
  [/\b(weakness(es)?|weak (points?|spots?|areas?)|areas? (to|of|for) (grow|growth|improve|improvement)|improve on|needs? to improve|shortcomings?|flaws?)\b/i, "about-me:simran-s-weaknesses-and-areas-to-grow"],
  [/\b(strengths?|strong points?|good at|best at|stand out|why (should|would) (we|i|you|someone) hire|why hire|what makes (her|simran)|what (does she|would she|can she) bring|unique)\b/i, "about-me:simran-s-strengths"],
  [/\b(how (does|do|did) (she|simran|you) learn|learns? (new|quickly|fast|things)|learning (new|style|process|curve)|keep(s)? learning|(fast|quick) learner|picks? up|new (tools?|technolog(y|ies)|skills?)|upskill\w*|self[- ]taught|curious|curiosity|growth)\b/i, "about-me:how-simran-learns-new-things"],
  [/\b(lead|leads|leader|leadership|collaborat\w*|work(s|ing)? with (others|people)|teamwork|team player|deadlines?|pressure|time management|organi[sz](e|es|ed|ing|er|ers)|mentor\w*)\b/i, "about-me:leadership-collaboration-and-deadlines"],
  [/\b(how does she work|how (do|does) (you|she|simran) work|work(ing)? style|approach to (work|projects)|how (she|simran) (works|approaches))\b/i, "about-me:how-simran-likes-to-work"],
  [/^(?!.*\bhavells\b).*\b(internships?|interned|interning|work experience|worked at|companies)\b/i, "about-me:experience"],
  [/^\s*(so\s+)?what (do|does|did|have|has|kinds? of (things|projects) (do|does)) (you|she|simran) (build|built|make|made|work on)\s*\??\s*$/i, "about-me:what-simran-builds"],
  [/\b(tech(nology)? stack|(her|your|simran'?s?) (skills|tools|technologies)|what (skills|languages|tools|technologies) (do|does|has))\b/i, "about-me:skills-and-tools"],
  [/\b(awards?|achievements?|publications?|research papers?|published|competitions?)\b/i, "about-me:achievements-and-papers"],
  [/\bhackathons?\b/i, "about-me:hackathons-and-leadership"],
];

/** The About section an interview-style question is asking for, when it is about Simran rather than one project. */
function hrChunk(message: string): KnowledgeChunk | undefined {
  if (projectHints(message).length) return undefined;
  const hit = HR_QUESTIONS.find(([pattern]) => pattern.test(message));
  return hit ? docChunks.find((c) => c.id === hit[1]) : undefined;
}

// General-knowledge questions ("what is machine learning?") get a friendly "I only know Simran" reply,
// pointing at her projects that use the topic when there are any.
const CONCEPT = /^\s*(?:so\s+|and\s+|but\s+)?(?:what(?:'s| is| are| does)|whats|define|definition of|meaning of|explain|what do you mean by|how (?:does|do))\s+(?:an?\s+|the\s+)?(.{2,60}?)(?:\s+(?:mean|work|works))?\s*[?.!]*\s*$/i;
const PRONOUN = /^(it|that|this|these|those|they|them|he|she|her|his|you|your|yours|simran|which|who)\b/i;

function generalTopic(message: string): string | undefined {
  const m = CONCEPT.exec(message.normalize("NFKC"));
  if (!m || PRONOUN.test(m[1]) || mentionsPortfolio(message) || projectHints(message).length) return undefined;
  return m[1].trim();
}

function generalReply(topic: string): GuideReply {
  const titles: string[] = [];
  const sources: GuideReply["sources"] = [];
  // The whole topic phrase must appear in the passage, so "machine learning" doesn't match "learning paths".
  const phrase = new RegExp("\\b" + topic.replace(/[.*+?^${}()|[\]\\]/g, "\\$&").replace(/\s+/g, "[\\s-]+") + "(s|es)?\\b", "i");
  // Only sentences about work she did count, not plans ("next steps include reinforcement learning").
  const usedIn = (text: string) => text.split(/(?<=[.!?])\s+/).some((s) => phrase.test(s) && !/\b(next steps?|future|plans?|roadmap|would like)\b/i.test(s));
  let elsewhere = false;
  for (const { chunk } of retrieveScored(topic, [], 12).filter((item) => item.score >= MIN_RELEVANCE)) {
    if (!usedIn(chunk.text)) continue;
    if (!chunk.projectId) { elsewhere ||= chunk.id.startsWith("about-me:"); continue; }
    const title = chunk.title.split(" — ")[0];
    if (titles.includes(title)) continue;
    titles.push(title);
    sources.push(...publicSources([chunk]));
    if (titles.length === 2) break;
  }
  const answer = titles.length
    ? `I only know about Simran, so I'll leave textbook definitions to others! She has worked with ${topic} though: ask me how she used it in ${titles.join(" or ")}.`
    : elsewhere
      ? `I only know about Simran, so I'll leave textbook definitions to others! She has worked with ${topic} though: ask me about her work on it.`
      : "I only know about Simran, so I'll leave general questions to others! Ask me about her projects, skills or how she works.";
  return { answer, sources, mode: "guard", reason: "general" };
}

/**
 * Layers 1 and 2: input screen and relevance gate. Either a final reply, or the passages to answer from
 * plus the reply to use if the model is unavailable.
 */
export function preflight(message: string, history: string[]): Preflight {
  const screen = screenInput(message);
  if (screen.action === "reply") return { reply: guard(screen.reason) };
  const topic = generalTopic(message);
  if (topic) return { reply: generalReply(topic) };
  const hr = hrChunk(message);
  if (hr) return { chunks: [hr], fallback: { answer: sourceAnswer([hr], message), sources: publicSources([hr]), mode: "sources" } };
  const chunks = retrieveScored(message, history)
    .filter((item) => item.score >= MIN_RELEVANCE)
    .map((item) => item.chunk)
    .slice(0, MAX_EVIDENCE);
  if (!chunks.length) return { reply: CONFIDENTIAL.test(message) || mentionsPortfolio(message) ? notCoveredFor(message) : guard("outOfScope") };
  // Without the model there is no scope judgement, so passages are quoted only when the visitor
  // named one of Simran's projects. Anything else gets a "busy" reply instead of a loosely related passage.
  const named = projectHints(message);
  const fromNamed = chunks.filter((chunk) => chunk.projectId && named.includes(chunk.projectId));
  const fallback: GuideReply = fromNamed.length
    ? { answer: sourceAnswer(fromNamed, message), sources: publicSources(fromNamed.slice(0, 2)), mode: "sources" }
    : CONFIDENTIAL.test(message) ? guard("confidential") : guard("busy");
  return { chunks, fallback };
}

/** Relevance needed to quote a passage for a question that names no project (notes-only mode). */
const NOTES_MIN_RELEVANCE = 6;

/** Broad questions about Simran and the About section that answers each (notes-only mode). */
const GENERAL_QUESTIONS: [RegExp, string][] = [
  [/\b(who is|who's|tell me about|about|introduce)\s+(simran|her|yourself|you)\b|^\s*who are you\b/i, "about-me:who-simran-is"],
  [/\bwhat (do you|does she|does simran)\s+(build|make|do|work on)\b|\bwhat kind of (work|projects)\b/i, "about-me:what-simran-builds"],
  [/\b(internships?|work experience|experience)\b/i, "about-me:experience"],
];

/**
 * Notes-only answers, used where no language model is available (the static GitHub Pages build).
 * Same input screen and relevance gate; instead of a written answer it quotes the best passages,
 * but only when the visitor named a project, or clearly asked about Simran and the match is strong.
 */
export function notesAnswer(message: string, history: string[]): GuideReply {
  const pre = preflight(message, history);
  if ("reply" in pre) return pre.reply;
  if (pre.fallback.mode === "sources") return pre.fallback;
  if (CONFIDENTIAL.test(message)) return guard("confidential");
  // Broad questions about Simran go straight to the matching About section.
  for (const [pattern, id] of GENERAL_QUESTIONS) {
    const chunk = pattern.test(message) ? docChunks.find((c) => c.id === id) : undefined;
    if (chunk) return { answer: sourceAnswer([chunk], message), sources: publicSources([chunk]), mode: "sources" };
  }
  const top = retrieveScored(message, history, 2).filter((item) => item.score >= NOTES_MIN_RELEVANCE);
  if (top.length && mentionsPortfolio(message)) {
    const chunks = top.map((item) => item.chunk);
    return { answer: sourceAnswer(chunks, message), sources: publicSources(chunks), mode: "sources" };
  }
  return mentionsPortfolio(message) ? guard("notCovered") : guard("outOfScope");
}

/**
 * Layers 3 and 4: ask the model, then check its answer. Returns null when the model is unavailable,
 * so the caller can use the fallback.
 */
export async function generate(
  message: string,
  history: string[],
  chunks: KnowledgeChunk[],
  apiKey: string,
  model = "openai/gpt-oss-20b",
): Promise<GuideReply | null> {
  const evidence = chunks.map((chunk) => ({ id: chunk.id, title: chunk.title, text: chunk.text }));
  const body = JSON.stringify({
    model,
    temperature: 0.1,
    reasoning_effort: "low",
    max_completion_tokens: 800,
    messages: [
      { role: "system", content: SYSTEM_PROMPT },
      { role: "user", content: JSON.stringify({ question: message, previousVisitorQuestions: history, evidence }) },
    ],
    response_format: { type: "json_schema", json_schema: { name: "portfolio_answer", strict: true, schema: ANSWER_SCHEMA } },
  });
  const call = () => fetch("https://api.groq.com/openai/v1/chat/completions", {
    method: "POST",
    headers: { "Authorization": "Bearer " + apiKey, "Content-Type": "application/json" },
    signal: AbortSignal.timeout(12_000),
    body,
  });
  try {
    let response = await call();
    if (response.status === 429) {
      // One short retry when Groq asks us to slow down; longer waits fall back.
      const wait = Math.min(Number(response.headers.get("retry-after")) || 2, 3);
      await new Promise((resolve) => setTimeout(resolve, wait * 1000));
      response = await call();
    }
    if (!response.ok) return null;
    const result = await response.json() as { choices?: { message?: { content?: string } }[] };
    const parsed = JSON.parse(result.choices?.[0]?.message?.content ?? "{}") as { in_scope?: unknown; covered?: unknown; answer?: unknown; citations?: unknown };
    if (parsed.in_scope === false) return guard("outOfScope");
    if (parsed.covered === false) return notCoveredFor(message);
    if (typeof parsed.answer !== "string" || !Array.isArray(parsed.citations)) return null;
    const cited = new Set(parsed.citations.filter((id): id is string => typeof id === "string"));
    const verified = chunks.filter((chunk) => cited.has(chunk.id));
    if (!verified.length || !checkAnswer(parsed.answer).ok) return notCoveredFor(message);
    return { answer: trimAnswer(parsed.answer), sources: publicSources(verified), mode: "ai" };
  } catch {
    return null;
  }
}
