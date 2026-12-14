import type { KnowledgeChunk } from "./portfolio-data.ts";
import { docChunks } from "./knowledge.generated.ts";

const stopWords = new Set("a an and are as at be can could do does for from have how i in is it me my of on or please s she tell that the their them there these they this to use what when where which who why with would you your about her project projects did done doing should would could shall will might must good best better get got know like want need more most some any all has had was were been being also just very much many one way make made thing things really ever get give tell show explain describe".split(" "));
const aliases: Record<string, string[]> = {
  ai: ["agent", "llm", "model", "langgraph"],
  ml: ["learning", "model", "training"],
  hardware: ["helmet", "esp32", "iot", "sensor"],
  iot: ["helmet", "esp32", "mqtt"],
  money: ["payment", "reconciliation", "settlement"],
  payments: ["payment", "reconciliation"],
  skills: ["technologies", "stack", "tools"],
  tech: ["technologies", "stack"],
  stack: ["technologies", "tools"],
  frontend: ["react", "next"],
  backend: ["fastapi", "node", "express", "postgresql"],
  build: ["projects"],
  built: ["projects"],
  accuracy: ["results", "evaluation", "f1", "recall"],
  results: ["evaluation", "accuracy", "measured"],
  contact: ["email", "linkedin", "reach"],
  email: ["contact", "reach"],
  hackathon: ["hackathons", "team"],
  internship: ["experience", "intern"],
  education: ["university", "student", "studies"],
  college: ["university", "student"],
};

export function tokenize(value: string): string[] {
  return (value.normalize("NFKC").toLowerCase().match(/[\p{L}\p{N}+#]+/gu) ?? [])
    .filter((word) => word.length > 1 && !stopWords.has(word));
}

// The index is built once per worker, not per question.
type Indexed = { chunk: KnowledgeChunk; body: string[]; title: Set<string>; tags: Set<string> };
const index: Indexed[] = docChunks.map((chunk) => ({
  chunk,
  body: tokenize(chunk.title + " " + chunk.text + " " + chunk.tags.join(" ")),
  title: new Set(tokenize(chunk.title)),
  tags: new Set(tokenize(chunk.tags.join(" "))),
}));
const documentFrequency = new Map<string, number>();
for (const doc of index) for (const term of new Set(doc.body)) documentFrequency.set(term, (documentFrequency.get(term) ?? 0) + 1);
const averageLength = index.reduce((sum, doc) => sum + doc.body.length, 0) / Math.max(index.length, 1);

const projectPatterns: [string, RegExp][] = [
  ["cobot", /\bcobot\b|\bassessment platform\b|\bproject assessment\b/i],
  ["echolens", /\becho ?lens\b|\bcustomer feedback\b|\bfeedback intelligence\b/i],
  ["web-vla-agent", /\bvla\b|\bweb (navigation )?agent\b|\bmind2web\b|\bqwen\b/i],
  ["payment-reconciliation", /\b(payment|reconcil\w*|settlements?)\b/i],
  ["smart-helmet", /\b(helmet|esp32|mpu6050)\b/i],
  ["synapse-ai-tutor", /\bsynapse\b|\btutor\b|\bgraphrag\b/i],
  ["self-healing-ml-agent", /\bself[- ]?healing\b/i],
  ["modernizer-agent", /\bmoderni[sz]er\b|\bcode moderni[sz]ation\b/i],
  ["dc-sam", /\bdc[- ]?sam\b|\bdomain generali[sz]ation\b|\bdomainbed\b/i],
  ["email-summarizer", /\bemail summari[sz]er\b|\bgmail\b/i],
  ["kintsugi-search", /\bkintsugi\b|\bknit ?space\b|\bsearch engine\b|\bmini parser\b|\bquery parser\b/i],
  ["tourist-guardian", /\btourist ?guardian\b|\btourist safety\b(?! id)|\bsmart india hackathon\b|\bsih\b/i],
  ["e-commerce-website", /\be-?commerce (store|website)\b|\bmern store\b/i],
  ["inventory-management-system", /\binventory\b/i],
  ["task-tracker", /\btask ?tracker\b/i],
  ["tourist-safety", /\btourist safety id\b|\berc-?721\b/i],
  ["verdantia", /\bverdantia\b|\brailway network\b/i],
  ["bayaan", /\bbayaan\b|\bpolice complaint\b|\be-?fir\b/i],
  ["youth-competency-graph", /\byouth competency\b|\bcompetency graph\b|\bskill graph\b/i],
  ["portfolio", /\bthis portfolio\b|\bportfolio (site|website)\b|\bproject guide\b/i],
];

export function projectHints(question: string): string[] {
  return projectPatterns.filter(([, pattern]) => pattern.test(question)).map(([id]) => id);
}

export type Scored = { chunk: KnowledgeChunk; score: number };

/** BM25 over the knowledge chunks. Earlier questions give topic continuity, never instructions. */
export function retrieveScored(question: string, history: string[] = [], limit = 5): Scored[] {
  const current = tokenize(question);
  const previous = tokenize(history.slice(-2).join(" "));
  const query = [...new Set([...current, ...current.flatMap((word) => aliases[word] ?? [])])];
  if (query.length === 0 && previous.length === 0) return [];
  const explicitProjects = projectHints(question);
  const isFollowUp = /\b(it|its|this project|that project|this system|that system|the same|there)\b/i.test(question) || current.length <= 2;
  const previousProject = [...history].reverse().map(projectHints).find((ids) => ids.length === 1) ?? [];
  const activeProjects = explicitProjects.length ? explicitProjects : isFollowUp ? previousProject : [];
  const terms = query.length ? query : previous;
  const wantsLinks = /\b(link|links|repo|repository|github|code|source|demo|url|website|live)\b/i.test(question);
  const wantsFuture = /\b(next|future|plan|plans|planned|improve|roadmap|upcoming)\b/i.test(question);

  const scored: Scored[] = [];
  for (const doc of index) {
    if (activeProjects.length && !(doc.chunk.projectId && activeProjects.includes(doc.chunk.projectId))) continue;
    let score = activeProjects.length ? 1.2 : 0;
    for (const term of terms) {
      let frequency = 0;
      for (const word of doc.body) if (word === term) frequency++;
      if (!frequency) continue;
      const containing = documentFrequency.get(term) ?? 0;
      const idf = Math.log(1 + (index.length - containing + 0.5) / (containing + 0.5));
      score += idf * (frequency * 2.2) / (frequency + 1.2 * (0.25 + 0.75 * doc.body.length / averageLength));
      if (doc.title.has(term)) score += idf * 1.1;
      if (doc.tags.has(term)) score += idf * 0.4;
    }
    for (const term of previous) if (doc.title.has(term)) score += 0.65;
    if (score <= 0) continue;
    // Short Links / Next steps sections rank too high for general questions; prefer substance unless asked.
    const section = doc.chunk.id.split(":")[1] ?? "";
    if (section.startsWith("links") && !wantsLinks) score *= 0.3;
    if (section.startsWith("next-steps") && !wantsFuture) score *= 0.5;
    if (section.startsWith("summary")) score += 1.5;
    scored.push({ chunk: doc.chunk, score });
  }
  return scored.sort((a, b) => b.score - a.score).slice(0, Math.min(limit, 6));
}

export function retrieve(question: string, history: string[] = [], limit = 5): KnowledgeChunk[] {
  return retrieveScored(question, history, limit).map((item) => item.chunk);
}

export function publicSources(chunks: KnowledgeChunk[]) {
  const seen = new Set<string>();
  return chunks.filter((chunk) => {
    if (seen.has(chunk.url)) return false;
    seen.add(chunk.url);
    return true;
  }).map(({ id, title, url }) => ({ id, title: title.replace(/ — .+$/, ""), url }));
}

/** Used when the language model is unavailable: quote the best passage directly. */
/** Longest notes-only answer, in words. Keeps quoted answers short enough to read in a chat bubble. */
export const SOURCE_ANSWER_WORDS = 60;

/**
 * Notes-only answer: a few sentences from the best passages, capped at about SOURCE_ANSWER_WORDS words.
 * Sentences are ranked by the question words they share, ignoring words found in most sentences
 * (such as the project's name), with a small lift for a passage's opening sentence and for higher-ranked
 * passages. Broad questions ("how does it work?") start from the project summary when it was retrieved.
 * The picked sentences are returned in their original order.
 */
/** Question words too generic to pick a sentence by ("how does it work?" is a broad question). */
const GENERIC_ASK = new Set(["work", "works", "working", "use", "uses", "used", "build", "built", "made", "make", "tell", "explain", "project", "simran"]);

export function sourceAnswer(chunks: KnowledgeChunk[], question = ""): string {
  const top = chunks.slice(0, 3);
  const sentences = top.flatMap((chunk, c) => chunk.text
    .split(/\n+|(?<=[.!?])\s+(?=["“(]?[A-Z0-9])/)
    .map((s) => s.replace(/^[-*•]\s*/, "").trim())
    .filter((s) => s.split(/\s+/).length >= 4)
    .map((text, i) => ({ text, c, i, words: new Set(tokenize(text)) })));
  if (!sentences.length) return top[0]?.text ?? "";
  const common = (t: string) => sentences.filter((s) => s.words.has(t)).length > sentences.length / 2;
  const asked = [...new Set(tokenize(question))].filter((t) => !GENERIC_ASK.has(t) && !common(t) && !projectHints(t).length);
  const summary = top.findIndex((chunk) => chunk.id.endsWith(":summary"));
  const score = (s: (typeof sentences)[number]) => asked.length
    ? asked.filter((t) => s.words.has(t)).length + (s.i === 0 ? 0.5 : 0) + (2 - s.c) * 0.2
    : (s.c === Math.max(summary, 0) ? 10 - s.i : -s.c * 10 - s.i);
  const ranked = [...sentences].sort((x, y) => score(y) - score(x));
  const picked: typeof sentences = [];
  let words = 0;
  // Notes often restate a point in two passages; a sentence sharing most of its words with one already picked is skipped.
  const repeats = (s: (typeof sentences)[number]) => picked.some((p) => {
    const shared = [...s.words].filter((w) => p.words.has(w)).length;
    return shared / Math.min(s.words.size, p.words.size) > 0.6;
  });
  for (const s of ranked) {
    const n = s.text.split(/\s+/).length;
    if (picked.length && (words + n > SOURCE_ANSWER_WORDS || repeats(s))) continue;
    picked.push(s); words += n;
    if (words >= SOURCE_ANSWER_WORDS * 0.6 || picked.length === 3) break;
  }
  return picked.sort((x, y) => x.c - y.c || x.i - y.i).map((s) => s.text).join(" ");
}

export function validateChatPayload(value: unknown): { message: string; history: string[] } | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  const input = value as Record<string, unknown>;
  if (Object.keys(input).some((key) => key !== "message" && key !== "history")) return null;
  if (typeof input.message !== "string" || input.message.trim().length < 1 || input.message.length > 1000) return null;
  if (input.history !== undefined && (!Array.isArray(input.history) || input.history.length > 4 || input.history.some((item) => typeof item !== "string" || item.length > 1000))) return null;
  return { message: input.message.trim(), history: (input.history as string[] | undefined) ?? [] };
}
