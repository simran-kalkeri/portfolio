# Simran Kalkeri — Portfolio

**A personal portfolio with a project guide you can question, grounded only in my own project notes.**

A list of project cards answers "what did she build?" but rarely "how does it work?" or "what were the results?". This site pairs an illustrated one-page portfolio (hero, About, featured projects, a More projects drop-down and contact tiles) with a **project guide** chatbot. The guide retrieves passages from a curated Markdown knowledge base and either quotes them or has a Groq model write a short, cited answer. Layered guardrails keep it on topic, hide personal details and reject injected instructions.

## Badges

[![Deploy to GitHub Pages](https://github.com/simran-kalkeri/simran-kalkeri-portfolio/actions/workflows/pages.yml/badge.svg)](https://github.com/simran-kalkeri/simran-kalkeri-portfolio/actions/workflows/pages.yml)
![Version](https://img.shields.io/badge/version-0.1.0-blue)
[![License](https://img.shields.io/badge/license-not%20chosen-lightgrey)](#license)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6?logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![Next.js via Vinext](https://img.shields.io/badge/Next.js%20%28Vinext%29-16-000000?logo=nextdotjs&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?logo=vite&logoColor=white)
![Cloudflare Workers](https://img.shields.io/badge/Cloudflare-Workers%20%2B%20D1-F38020?logo=cloudflare&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind%20CSS-4-06B6D4?logo=tailwindcss&logoColor=white)

## Table of Contents

- [Features](#features)
- [Demo / Screenshots](#demo--screenshots)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Installation & Setup](#installation--setup)
- [Usage](#usage)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [Roadmap / Future Improvements](#roadmap--future-improvements)
- [License](#license)
- [Contact / Author](#contact--author)

## Features

- **Illustrated one-page portfolio:** crimson curtain hero with a blinking cursor and a looping chat preview, an About section, six featured projects, a More projects drop-down with popup cards, accessible project dialogs and contact tiles.
- **Project guide chatbot:** opened from "Ask about me" in the header or the bottom-right launcher; keeps the last four visitor questions as context for follow-ups.
- **Curated knowledge base:** one Markdown file per project in `knowledge/`, compiled into `lib/knowledge.generated.ts` at build time. Each `## ` section becomes a chunk, long sections are split at about 180 words, and `TODO(Simran)` lines, HTML comments and `_`-prefixed files never reach the guide.
- **BM25 retrieval in TypeScript:** `lib/retrieval.ts` ranks chunks with BM25 plus title and tag boosts, query aliases (for example "iot" to helmet, ESP32, MQTT), project-name detection and follow-up handling. No embedding service is needed.
- **Four guardrail layers** (`lib/guardrails.ts`, `lib/guide.ts`):
  1. Input screen with fixed replies for greetings, prompt injection, unrelated tasks (code, essays, maths, translation) and personal questions.
  2. Relevance gate: below a score of 2.5 no model is called.
  3. Strict JSON-schema output from the model, which must declare `in_scope` / `covered` and cite the passages it used.
  4. Answer check: rejects empty, over-long (1,500+ characters), code or HTML answers, unapproved links or emails, and answers that talk about their own instructions. Uncited answers are discarded.
- **Two answer modes:** with a Groq key and a D1 database the guide writes answers (`mode: "ai"`); without them it quotes the best passages with source links (`mode: "sources"`) and never pretends to be a live LLM.
- **Abuse controls on the server route:** 8 KiB body cap, JSON-only, same-origin check, D1-backed rate limits and a daily usage budget (see [API Documentation](#api-documentation)).
- **Confidential work handled explicitly:** questions about the Havells internship get a fixed reply limited to its problem statement.
- **Static GitHub Pages build:** the same page, guardrails and retrieval run in the browser in notes-only mode.
- **Self-hosted fonts and reduced-motion support:** Instrument Serif and DM Sans (OFL) ship in `public/assets/fonts/`.

## Demo / Screenshots

**Live site (GitHub Pages, notes-only guide):** https://simran-kalkeri.github.io/simran-kalkeri-portfolio/

The server route also allows requests from a hosted ChatGPT Sites origin configured in `app/api/chat/route.ts`; that is where the AI-written answers run when a Groq key is set.

Hero illustration used on the site:

![Hero illustration](public/assets/hero-girl-v2.png)

> **Screenshots:** add full-page screenshots of the hero, projects grid and an open guide conversation under `docs/screenshots/` and embed them here.

The two character illustrations (`public/assets/hero-girl-v2.png`, `public/assets/about-girl-v2.png`) and the curtain texture (`public/assets/red-curtain-v3.png`) are generated artwork; their exact prompts are saved in `assets/*.prompt.txt`. `public/assets/portrait-concept.png` is an earlier concept kept as an unused reference.

## Tech Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React 19, TypeScript 5.9, hand-written CSS (`app/globals.css`), Tailwind CSS 4 + shadcn/ui primitives from the starter, lucide-react icons |
| Backend | Next.js 16 App Router API route (`app/api/chat/route.ts`) served by Vinext on Cloudflare Workers; Groq Chat Completions (`openai/gpt-oss-20b` by default) |
| Database | Cloudflare D1 (SQLite) for rate-limit counters only, schema via Drizzle ORM / drizzle-kit |
| Tools & DevOps | Vite 8, Vinext, Wrangler, `@cloudflare/vite-plugin`, ESLint, Node test runner, GitHub Actions, GitHub Pages, ChatGPT Sites hosting config (`.openai/hosting.json`) |

## Project Structure

```text
simran-kalkeri-portfolio/
├── app/
│   ├── page.tsx              # The whole portfolio page and chat UI
│   ├── layout.tsx            # Metadata, fonts
│   ├── globals.css           # Site styles and motion
│   └── api/chat/route.ts     # Project guide endpoint: origin check, rate limits, budget, Groq call
├── lib/
│   ├── portfolio-data.ts     # Profile, featured and "more" projects, skill groups
│   ├── guide.ts              # Answer pipeline: preflight, notes-only answers, Groq generation
│   ├── guardrails.ts         # Input screen, answer check, system prompt, JSON schema
│   ├── retrieval.ts          # BM25 retrieval, project hints, payload validation
│   └── knowledge.generated.ts# Compiled knowledge chunks (generated, committed)
├── knowledge/                # Markdown notes per project, About, FAQ, and a _TEMPLATE.md
├── scripts/
│   ├── build-knowledge.mjs   # Compiles knowledge/ into lib/knowledge.generated.ts (--check in CI)
│   └── ...                   # Sites starter tooling (dev/build runner, install, env, connector preview)
├── static-site/              # Vite entry for the static GitHub Pages build (notes-only guide)
├── tests/                    # Guardrail and retrieval unit tests, HTTP smoke test
├── db/, drizzle/             # D1 schema (chat_limits table) and generated migration
├── worker/index.ts           # Cloudflare Worker entry (starter)
├── public/                   # Illustrations, favicon, self-hosted fonts with OFL notices
├── assets/                   # Image-generation prompts and source font files
├── components/ui/, hooks/    # shadcn/ui components and hooks from the starter (mostly unused by the page)
├── examples/d1/              # Starter example of a D1-backed route (not used by the site)
├── vendor/                   # shadcn Tailwind CSS with its MIT license
├── .github/workflows/pages.yml
├── groq.env.example          # Template for local Groq variables
└── vite.config.ts            # Vinext + Cloudflare dev/build config
```

## Installation & Setup

### Prerequisites

- Node.js 22.13 or later (`engines` in `package.json`); CI uses Node 24
- npm (dependencies are locked in `package-lock.json`)
- Optional: a Groq API key for AI-written answers

### Steps

```bash
git clone https://github.com/simran-kalkeri/simran-kalkeri-portfolio.git
cd simran-kalkeri-portfolio
npm ci
npm run dev                         # http://127.0.0.1:5173 (rebuilds the knowledge module first)
```

### Environment variables

Read by `app/api/chat/route.ts` through Cloudflare bindings. For local preview put them in the git-ignored `.dev.vars`, using `groq.env.example` as the template; restart the preview afterwards.

| Variable | Purpose |
| --- | --- |
| `GROQ_API_KEY` | Enables AI-written answers. Without it the guide answers from notes. |
| `GROQ_MODEL` | Optional Groq model with structured-output support; defaults to `openai/gpt-oss-20b` |
| `DB` (binding) | Cloudflare D1 database for rate limits, declared in `.openai/hosting.json`. AI answers also require it. |

Never put the key in React code, a public file, the knowledge base or Git.

### Local D1 database (only for AI mode)

Build once to generate the Wrangler config, then apply the migration to the local database:

```bash
npm run build
node --import ./scripts/sites-env.mjs ./node_modules/wrangler/bin/wrangler.js d1 execute DB --local \
  --config dist/server/wrangler.json --persist-to .wrangler/state --file drizzle/0000_woozy_nuke.sql
npm start                           # serves the built worker locally with Wrangler
```

## Usage

| Command | What it does |
| --- | --- |
| `npm run dev` | Dev server on port 5173 |
| `npm run build` | Production Worker build into `dist/` |
| `npm start` | Run the built Worker locally with Wrangler and local D1 state |
| `npm run build:pages` | Static GitHub Pages build into `dist/pages` |
| `npm run knowledge` | Rebuild `lib/knowledge.generated.ts` from `knowledge/` |
| `npm test` | Guardrail and retrieval tests |
| `npm run lint` | ESLint |
| `npm run db:generate` | Generate a Drizzle migration after editing `db/schema.ts` |

### Updating content

- **Profile, projects, skills:** edit `lib/portfolio-data.ts`.
- **What the guide knows:** add or edit a file in `knowledge/` (start from `knowledge/_TEMPLATE.md`), then run `npm run knowledge` and commit the regenerated `lib/knowledge.generated.ts`. CI fails if it is out of date.
- **Guide behaviour:** fixed replies, blocked patterns and allowed links live in `lib/guardrails.ts`; every rule has a test in `tests/guardrails.test.mjs`.

## API Documentation

### `POST /api/chat`

Request (`Content-Type: application/json`, body at most 8 KiB). Only `message` and `history` are accepted.

```json
{
  "message": "What communication protocol does the smart helmet use?",
  "history": ["How does the Smart Helmet work?"]
}
```

| Field | Rules |
| --- | --- |
| `message` | String, 1 to 1,000 characters |
| `history` | Optional array of up to 4 earlier visitor questions, each at most 1,000 characters |

Response `200`:

```json
{
  "answer": "…",
  "sources": [{ "id": "smart-helmet:…", "title": "Smart Helmet System", "url": "https://github.com/simran-kalkeri/…" }],
  "mode": "ai"
}
```

`mode` is `ai` (model-written, citations verified), `sources` (quoted notes) or `guard` (fixed reply, with a `reason` such as `injection`, `personal`, `outOfScope` or `notCovered`).

Errors return `{ "error": "<message>" }`:

| Status | When |
| --- | --- |
| 400 | Invalid JSON or payload shape |
| 403 | Browser `Origin` is neither the site itself nor the configured Sites origin |
| 413 | Body larger than 8 KiB |
| 415 | Content type is not `application/json` |
| 429 | 12 requests per visitor per minute or 120 total per minute exceeded |
| 503 | Rate-limit database unavailable |

Live model calls are further limited to 4 per 15-second window, 100 per UTC day and a 150,000-unit daily input/output reservation budget; when a limit is hit or Groq fails, the route returns the notes-only answer instead. Calls time out after 12 seconds, use at most 800 completion tokens and retry once on HTTP 429. Visitors are identified only by a truncated SHA-256 hash of IP and date, kept in expiring counters; chat transcripts are not stored.

The reservation budget is a usage control, not a billing guarantee, and prompt rules reduce but cannot rule out jailbreaks. The model receives no credentials or tools.

## Testing

```bash
npm test                            # node --test tests/retrieval.test.mjs tests/guardrails.test.mjs
```

The tests import TypeScript directly, so use Node 24 (as in CI) or Node 22.18+; on older 22.x add `--experimental-strip-types`. They need no network or API key and cover retrieval relevance, follow-up context, unrelated questions, source attribution, missing personal information, prompt injection, task requests, the answer check and input bounds (26 tests).

HTTP smoke test against a running dev server on port 5173:

```bash
npm run dev                         # in one terminal
node tests/http-smoke.mjs           # in another
```

Other checks:

```bash
node scripts/build-knowledge.mjs --check
npx tsc --noEmit
npm run lint
```

Live Groq generation can only be checked manually with a key configured. For the rest, open the site and try the More projects drop-down, project dialogs (including keyboard exit), the guide with project and off-topic questions, and narrow screen widths.

## Deployment

### GitHub Pages (current)

`.github/workflows/pages.yml` runs on every push to `main` (and manually): `npm ci`, the knowledge `--check`, `npm test`, then `npm run build:pages`, and publishes `dist/pages`. One-time setup: **Settings → Pages → Source: GitHub Actions**. The base path `/simran-kalkeri-portfolio/` is set in `static-site/vite.config.mjs` and can be overridden with `PAGES_BASE`.

GitHub Pages cannot run the server route or hold a key, so this build swaps `fetch('/api/chat')` for the in-browser `notesAnswer()`: same guardrails and retrieval, answers quoted from the notes.

### ChatGPT Sites / Cloudflare (full guide)

The project was scaffolded from the ChatGPT Sites Vinext starter and builds a Cloudflare Worker with a D1 binding (`.openai/hosting.json`). On that host, migrations are applied at deployment. Set `GROQ_API_KEY` (and optionally `GROQ_MODEL`) in the Site's runtime environment and redeploy. If the hosted origin changes, update `SITE_ORIGIN` in `app/api/chat/route.ts`.

## Contributing

This is a personal portfolio, so content changes are made by the author, but bug reports and fixes are welcome:

1. Open an issue describing the bug or idea.
2. Fork the repo and create a branch from `main`.
3. Keep the knowledge module in sync (`npm run knowledge`), add a test for any guardrail change, and run `npm test` and `npm run lint`.
4. Open a pull request against `main` explaining the change and how you checked it.

Do not commit `.dev.vars`, `.env*`, keys or `dist/`.

## Roadmap / Future Improvements

- [ ] Record the short workflow demo videos the featured project cards already have a slot for (`video` field in `lib/portfolio-data.ts`, empty until recorded).
- [ ] Add resume and availability details to `knowledge/about-me.md` if the guide should answer them (it currently reports them as not covered).
- [ ] Add screenshots to this README.
- [ ] Remove unused starter code (`examples/`, most of `components/ui/`, `app/chatgpt-auth.ts`) to slim the repo.
- [ ] Choose and add a license.

## License

No license has been chosen for this project yet, so all rights are reserved by the author. Open an issue if you'd like to use it.

### Third-party code and assets

The project scaffolding (build and dev scripts in `scripts/`, `worker/`, `vite.config.ts`, connector helpers in `lib/connector-*`, `app/chatgpt-auth.ts`, `examples/d1/` and the `components/ui/` set) comes from the ChatGPT Sites Vinext starter. Bundled notices are kept as shipped:

- `scripts/vite/sites-vite-plugin.ts` — MIT License, Copyright (c) 2026 OpenAI (`scripts/vite/sites-vite-plugin.LICENSE`)
- `vendor/shadcn-tailwind-4.13.0.css` and shadcn/ui components — MIT License, Copyright (c) 2023 shadcn (`vendor/shadcn-tailwind-4.13.0.LICENSE.md`)
- Instrument Serif and DM Sans — SIL Open Font License (`public/assets/fonts/*-OFL.txt`), from [google/fonts](https://github.com/google/fonts)

The page design, styles, project guide (`app/api/chat/route.ts`, `lib/guide.ts`, `lib/guardrails.ts`, `lib/retrieval.ts`, `lib/portfolio-data.ts`), knowledge base and build script, tests, static Pages build and workflow are the author's own work.

## Contact / Author

**Simran Kalkeri** — CS (AI) undergraduate, KLE Technological University

GitHub [@simran-kalkeri](https://github.com/simran-kalkeri) · [LinkedIn](https://www.linkedin.com/in/simran-kalkeri/)
