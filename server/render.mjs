// Node server for Render: serves the built site (dist/pages) and the project guide's /api/chat.
// It reuses the same pipeline as the Cloudflare route (lib/guide.ts): input screen, relevance gate,
// Groq generation and the answer check. Node 24 runs the TypeScript in lib/ directly.
//
// Environment (set in the Render dashboard, never in Git):
//   GROQ_API_KEY  enables AI-written answers; without it the guide answers from the notes
//   GROQ_MODEL    optional Groq model (defaults to the one in lib/guide.ts)
//   PORT          set by Render
import { createServer } from "node:http";
import { readFile, stat } from "node:fs/promises";
import { createHash } from "node:crypto";
import { extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";
import { validateChatPayload } from "../lib/retrieval.ts";
import { SYSTEM_PROMPT } from "../lib/guardrails.ts";
import { preflight, generate } from "../lib/guide.ts";

const ROOT = fileURLToPath(new URL("../dist/pages/", import.meta.url));
const PORT = Number(process.env.PORT) || 10000;
// Other sites allowed to call /api/chat from a browser (the GitHub Pages copy of the portfolio).
const ALLOWED_ORIGINS = new Set(["https://simran-kalkeri.github.io"]);
const TYPES = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".svg": "image/svg+xml",
  ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp", ".gif": "image/gif", ".ico": "image/x-icon",
  ".json": "application/json", ".woff": "font/woff", ".woff2": "font/woff2", ".mp4": "video/mp4", ".webm": "video/webm", ".txt": "text/plain" };
const SECURITY = { "X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin", "X-Frame-Options": "DENY" };

// Limits kept in memory (one instance on Render): per visitor and overall per minute, and a daily Groq budget.
const counters = new Map();
function take(bucket, limit, amount, ttlMs) {
  const now = Date.now();
  if (counters.size > 5000) for (const [key, c] of counters) if (c.expires < now) counters.delete(key);
  const c = counters.get(bucket) ?? { used: 0, expires: now + ttlMs };
  if (c.expires < now) { c.used = 0; c.expires = now + ttlMs; }
  if (c.used + amount > limit) return false;
  c.used += amount; counters.set(bucket, c);
  return true;
}

function send(res, status, body, headers = {}) {
  res.writeHead(status, { ...SECURITY, ...headers });
  res.end(body);
}
function json(res, status, body, origin) {
  send(res, status, JSON.stringify(body), { "Content-Type": "application/json", "Cache-Control": "no-store", ...cors(origin) });
}
function cors(origin) {
  return origin && ALLOWED_ORIGINS.has(origin)
    ? { "Access-Control-Allow-Origin": origin, "Vary": "Origin", "Access-Control-Allow-Methods": "POST, OPTIONS", "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Max-Age": "86400" }
    : {};
}

async function readBody(req) {
  const chunks = []; let size = 0;
  for await (const part of req) {
    size += part.length;
    if (size > 8192) throw new Error("large");
    chunks.push(part);
  }
  return JSON.parse(Buffer.concat(chunks).toString("utf8"));
}

async function chat(req, res) {
  const origin = req.headers.origin;
  const own = `https://${req.headers.host}`;
  if (req.method === "OPTIONS") return send(res, origin && ALLOWED_ORIGINS.has(origin) ? 204 : 403, "", cors(origin));
  if (req.method !== "POST") return json(res, 405, { error: "Use POST." }, origin);
  if (origin && origin !== own && !origin.startsWith("http://localhost") && !ALLOWED_ORIGINS.has(origin)) return json(res, 403, { error: "This request is not allowed." }, origin);
  if ((req.headers["content-type"] ?? "").split(";")[0].trim().toLowerCase() !== "application/json") return json(res, 415, { error: "Use a JSON message." }, origin);

  let payload;
  try { payload = validateChatPayload(await readBody(req)); }
  catch (error) { return json(res, error instanceof Error && error.message === "large" ? 413 : 400, { error: "That message is too large or isn’t valid." }, origin); }
  if (!payload) return json(res, 400, { error: "Please send a question of 1–1,000 characters." }, origin);

  const now = Date.now();
  const minute = Math.floor(now / 60_000);
  // Render puts the visitor's address first in X-Forwarded-For; only a short daily hash of it is kept.
  const address = String(req.headers["x-forwarded-for"] ?? req.socket.remoteAddress ?? "").split(",")[0].trim();
  const visitor = createHash("sha256").update(address + new Date(now).toISOString().slice(0, 10)).digest("hex").slice(0, 24);
  if (!take("global:" + minute, 120, 1, 120_000) || !take("visitor:" + visitor + ":" + minute, 12, 1, 120_000)) {
    return json(res, 429, { error: "A few too many questions. Please try again in a minute." }, origin);
  }

  const pre = preflight(payload.message, payload.history);
  if ("reply" in pre) return json(res, 200, pre.reply, origin);
  const { chunks, fallback } = pre;
  const key = process.env.GROQ_API_KEY;
  if (!key) return json(res, 200, fallback, origin);

  const day = new Date(now).toISOString().slice(0, 10);
  const reservation = Buffer.byteLength(SYSTEM_PROMPT + JSON.stringify(chunks)) + 800;
  const allowed = take("groq-burst:" + Math.floor(now / 15_000), 4, 1, 60_000)
    && take("groq-calls:" + day, 100, 1, 172_800_000)
    && take("groq-budget:" + day, 150_000, reservation, 172_800_000);
  if (!allowed) return json(res, 200, fallback, origin);
  try {
    const answer = await generate(payload.message, payload.history, chunks, key, process.env.GROQ_MODEL || undefined);
    return json(res, 200, answer ?? fallback, origin);
  } catch {
    return json(res, 200, fallback, origin);
  }
}

async function file(req, res) {
  const url = new URL(req.url ?? "/", "http://local");
  let path = normalize(join(ROOT, decodeURIComponent(url.pathname)));
  if (!path.startsWith(ROOT)) return send(res, 403, "Forbidden");
  try { if ((await stat(path)).isDirectory()) path = join(path, "index.html"); }
  catch { path = join(ROOT, "index.html"); } // unknown paths get the app, which reads ?project= itself
  try {
    const body = await readFile(path);
    const cache = path.includes(`${join("dist", "pages", "assets")}`) ? "public, max-age=31536000, immutable" : "no-cache";
    send(res, 200, req.method === "HEAD" ? "" : body, { "Content-Type": TYPES[extname(path).toLowerCase()] ?? "application/octet-stream", "Cache-Control": cache });
  } catch { send(res, 404, "Not found"); }
}

createServer((req, res) => {
  const pathname = (req.url ?? "/").split("?")[0];
  if (pathname === "/api/chat") return void chat(req, res).catch(() => json(res, 500, { error: "The project guide is temporarily unavailable." }, req.headers.origin));
  if (pathname === "/healthz") return send(res, 200, "ok", { "Content-Type": "text/plain" });
  if (req.method !== "GET" && req.method !== "HEAD") return send(res, 405, "Method not allowed");
  return void file(req, res);
}).listen(PORT, () => console.log(`Portfolio listening on port ${PORT}`));
