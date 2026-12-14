---
id: portfolio
title: This portfolio
visibility: public
repository: https://github.com/simran-kalkeri/portfolio
status: complete
---

# This portfolio

## Summary
This portfolio is Simran's personal website: an illustrated one-page portfolio paired with a project guide chatbot that answers questions grounded only in her own project notes. The guide retrieves passages from a curated Markdown knowledge base and either quotes them or has a Groq model write a short, cited answer. Layered guardrails keep the guide on topic, keep personal details private and reject injected instructions.

## Why Simran built it
Simran built this portfolio because a list of project cards answers "what did she build?" but rarely "how does it work?" or "what were the results?". Pairing the one-page portfolio with a project guide lets visitors ask those questions and get answers drawn from her own notes about each project.

## The problem
This portfolio addresses a gap in typical portfolio sites: project cards say what was built but rarely explain how it works or what the results were. A chatbot can answer those questions, but it has to stay grounded in real project facts, stay on topic, protect personal details and resist prompt injection. The portfolio's project guide answers only from a curated knowledge base and wraps the model in several guardrail layers.

## How it works
The portfolio's project guide answers a question in these steps:
1. The visitor opens the guide from "Ask about me" in the header or the bottom-right launcher. The guide keeps the last four visitor questions as context for follow-ups.
2. An input screen gives fixed replies for greetings, prompt injection, unrelated tasks (code, essays, maths, translation) and personal questions.
3. BM25 retrieval ranks knowledge chunks, with title and tag boosts, query aliases (for example "iot" to helmet, ESP32 and MQTT), project-name detection and follow-up handling.
4. A relevance gate stops low-scoring questions: below a score of 2.5 no model is called.
5. With a Groq key and a database configured, a Groq model writes the answer as strict JSON, declaring whether the question is in scope and covered, and citing the passages it used (`mode: "ai"`). Otherwise the guide quotes the best passages with source links (`mode: "sources"`).
6. An answer check rejects empty or over-long answers (1,500+ characters), code or HTML, unapproved links or emails, and answers that talk about their own instructions. Uncited answers are discarded.

## Architecture
This portfolio is built from these parts:
- `app/page.tsx`: the whole one-page site (curtain hero with a blinking cursor and a looping chat preview, About section, six featured projects, a More projects drop-down with popup cards, project dialogs and contact tiles) and the chat UI.
- `app/api/chat/route.ts`: the project guide endpoint, with an origin check, rate limits, a daily usage budget and the Groq call.
- `lib/guide.ts`: the answer pipeline (preflight, notes-only answers and Groq generation).
- `lib/guardrails.ts`: the input screen, answer check, system prompt and JSON schema.
- `lib/retrieval.ts`: BM25 retrieval, project hints and payload validation.
- `lib/portfolio-data.ts`: the profile, featured and more projects, and skill groups.
- `knowledge/`: one Markdown note per project, compiled by `scripts/build-knowledge.mjs` into `lib/knowledge.generated.ts`. Each `## ` section becomes a chunk, and long sections are split at about 180 words.
- Cloudflare D1: rate-limit counters only.
- `static-site/`: a static GitHub Pages build in which the same guardrails and retrieval run in the browser in notes-only mode.

## Key design decisions
- This portfolio's guide uses BM25 retrieval written in TypeScript, so no embedding service is needed.
- A relevance gate means no model is called for questions that do not match the notes well enough.
- The model must return strict JSON that declares scope and coverage and cites its passages, and uncited answers are discarded.
- Without a Groq key and database, the guide answers by quoting notes with source links and never pretends to be a live LLM.
- The server route has abuse controls: an 8 KiB body cap, JSON-only requests, a same-origin check, D1-backed rate limits (12 requests per visitor per minute, 120 in total per minute) and a daily usage budget. Live model calls are limited to 4 per 15-second window and 100 per UTC day; when a limit is hit, the route returns the notes-only answer.
- Visitors are identified only by a truncated SHA-256 hash of IP and date in expiring counters, and chat transcripts are not stored. The model receives no credentials or tools.
- Questions about confidential internship work get a fixed reply limited to the project's problem statement.
- Fonts (Instrument Serif and DM Sans) are self-hosted, and the site supports reduced motion.

## Results and evaluation
This portfolio has an automated test suite, run with the Node test runner and needing no network or API key. They cover retrieval relevance, follow-up context, unrelated questions, source attribution, missing personal information, prompt injection, task requests, the answer check and input bounds. On every push to `main`, a GitHub Actions workflow checks that the compiled knowledge module is up to date, runs the tests, builds the static site and publishes it to GitHub Pages.

## Tech stack
- React 19 and TypeScript 5.9: this portfolio's frontend.
- Hand-written CSS, Tailwind CSS 4, shadcn/ui primitives and lucide-react icons: styling and UI.
- Next.js 16 App Router, served by Vinext on Cloudflare Workers: the chat API route.
- Groq Chat Completions (`openai/gpt-oss-20b` by default): AI-written answers.
- Cloudflare D1 (SQLite) with Drizzle ORM: rate-limit counters.
- Vite 8, Wrangler and the Cloudflare Vite plugin: development and builds.
- Node test runner and ESLint: tests and linting.
- GitHub Actions and GitHub Pages: CI and the static site.

## Next steps
A planned addition to this portfolio is short workflow demo videos for the featured project cards, which already have a slot for them.

## Links
- Repository: https://github.com/simran-kalkeri/simran-kalkeri-portfolio

## Frequently asked questions
**What is this portfolio?**
Simran's one-page portfolio website with a project guide chatbot that answers questions about her projects from a curated set of Markdown notes.

**Where do the project guide's answers come from?**
Only from the Markdown notes in the portfolio's knowledge base. The guide either quotes the best passages or has a Groq model write a short answer that must cite them.

**Does the project guide use embeddings?**
No. It uses BM25 retrieval written in TypeScript, with title and tag boosts, query aliases and project-name detection.

**How does the portfolio keep the guide on topic?**
With four guardrail layers: an input screen, a relevance gate, strict JSON output with citations, and an answer check that rejects off-limits content.

**Are chat conversations stored?**
No. Chat transcripts are not stored. Visitors are identified only by a truncated hash of IP and date in expiring rate-limit counters.

**How is this portfolio tested?**
With automated tests for retrieval and guardrails, run in CI on every push before the site is built and published.
