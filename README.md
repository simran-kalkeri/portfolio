# Simran Kalkeri — Portfolio

**A pixel-art portfolio with a project guide you can question, grounded only in my own project notes.**

A list of project cards answers "what did she build?" but rarely "how does it work?" or "what were the results?". This site pairs a pixel-art portfolio (a terminal hero with pets, an About section, a cartridge shelf of projects, a page per project and contact tiles) with a **project guide** chatbot. The guide retrieves passages from a curated Markdown knowledge base and either quotes them or has a Groq model write a short, cited answer. Layered guardrails keep it on topic, hide personal details and reject injected instructions.

## Badges

[![Deploy to GitHub Pages](https://github.com/simran-kalkeri/portfolio/actions/workflows/pages.yml/badge.svg)](https://github.com/simran-kalkeri/portfolio/actions/workflows/pages.yml)
![Version](https://img.shields.io/badge/version-0.1.0-blue)
[![License](https://img.shields.io/badge/license-not%20chosen-lightgrey)](#license)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6?logo=typescript&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![Vite](https://img.shields.io/badge/Vite-8-646CFF?logo=vite&logoColor=white)
![Node.js](https://img.shields.io/badge/Node.js-24-339933?logo=nodedotjs&logoColor=white)
![Render](https://img.shields.io/badge/Render-web%20service-46E3B7?logo=render&logoColor=black)

## Table of Contents

- [Features](#features)
- [Demo](#demo)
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

- **Pixel-art portfolio with two modes:** light mode is a red grid board with paper cards; dark mode is green-on-black with falling binary rain. The toggle remembers the visitor's choice.
- **Terminal hero:** a working terminal (`help`, `ls projects`, hidden commands) with pixel pets and roaming bugs that react when clicked.
- **Cartridge shelf:** projects grouped into Top, Data, AI / ML, Software and Hardware tabs. Picking a cartridge shows its workflow; "Open project" opens its page, and coming back restores the tab and cartridge.
- **A page per project** (`?project=<slug>`): title with a demo-video slot, an animated "How it works" workflow, "What it is" and "What I built", the project guide beside them, a project file with the stack, and the previous and next projects in the same area.
- **Demo videos:** eleven projects have a 30-second video in `public/videos/`, drawn by the Python scripts in `scripts/make-*-video.py` from facts in each project's repository.
- **Project guide chatbot:** on the home page ("Ask about me") and on every project page that has notes, where it is scoped to that project. Answers type out word by word and stay within about 60 words; the last few questions are kept as context for follow-ups.
- **Curated knowledge base:** one Markdown file per project in `knowledge/`, compiled into `lib/knowledge.generated.ts` at build time. Each `## ` section becomes a chunk, long sections are split at about 180 words, and `TODO(Simran)` lines, HTML comments and `_`-prefixed files never reach the guide.
- **BM25 retrieval in TypeScript:** `lib/retrieval.ts` ranks chunks with BM25 plus title and tag boosts, query aliases, project-name detection and follow-up handling. No embedding service is needed.
- **Four guardrail layers** (`lib/guardrails.ts`, `lib/guide.ts`):
  1. Input screen with fixed replies for greetings, prompt injection, unrelated tasks (code, essays, maths, translation) and personal questions.
  2. Relevance gate: below a score of 2.5 no model is called.
  3. Strict JSON-schema output from the model, which must declare `in_scope` / `covered` and cite the passages it used.
  4. Answer check: rejects empty, over-long, code or HTML answers, unapproved links or emails, and answers that talk about their own instructions. Uncited answers are discarded, and long answers are cut back to whole sentences.
- **Two answer modes:** with a Groq key the guide writes answers (`mode: "ai"`); without one it quotes the best-matching sentences with source links (`mode: "sources"`) and never pretends to be a live LLM.
- **Abuse controls on the server:** 8 KiB body cap, JSON-only, origin allow-list, per-visitor and global rate limits, and a daily model budget (see [API Documentation](#api-documentation)).
- **Confidential work handled explicitly:** the Havells internship page and guide answers are limited to its problem statement and objectives.
- **Reduced-motion support:** animations, the typing effect and the page wipe are switched off for visitors who ask for less motion.

## Demo

- **GitHub Pages:** https://simran-kalkeri.github.io/portfolio/ (the guide answers from the notes, or from a hosted guide when one is configured)
- **Render:** one web service serving the site and the guide with AI-written answers (see [Deployment](#deployment))

Hero illustration used on the site:

![Hero illustration](public/assets/hero-girl-v2.png)

The character illustrations in `public/assets/` are generated artwork; their prompts are saved in `assets/*.prompt.txt`.

## Tech Stack

| Layer | Technologies |
| --- | --- |
| Frontend | React 19, TypeScript 5.9, hand-written CSS (`app/globals.css`, `app/pixel-theme.css`, `app/landing.css`, `app/project-page.css`), pixel fonts VT323 and Press Start 2P (`@fontsource`), lucide-react icons |
| Guide | BM25 retrieval and guardrails in TypeScript (`lib/`), Groq Chat Completions (`openai/gpt-oss-20b` by default) |
| Servers | `server/render.mjs`, a dependency-free Node 24 server for Render; `app/api/chat/route.ts`, the same guide as a Next.js route on Cloudflare Workers with D1 rate limits |
| Tools & DevOps | Vite 8, ESLint, Node test runner, GitHub Actions, GitHub Pages, Render Blueprint (`render.yaml`), Vinext and Wrangler for the Cloudflare build |

## Project Structure

```text
portfolio/
├── app/
│   ├── page.tsx              # Home page, the guide panel, and the router to project pages
│   ├── layout.tsx            # Metadata and stylesheets
│   ├── *.css                 # Base styles, pixel theme, landing page and project pages
│   └── api/chat/route.ts     # Guide endpoint for Cloudflare: origin check, rate limits, budget, Groq call
├── components/
│   ├── landing/              # Terminal hero, sprites, pets, roaming bugs, cartridge shelf
│   ├── project/              # Project page, its guide chat, and page navigation
│   └── shared.tsx            # Chat thread, area colours and workflow steps shared by both pages
├── lib/
│   ├── portfolio-data.ts     # Profile, featured and smaller projects, skill groups
│   ├── project-catalog.ts    # Every project on the shelf, its area, slug and whether it has notes
│   ├── guide.ts              # Answer pipeline: preflight, notes-only answers, Groq generation
│   ├── guardrails.ts         # Input screen, answer check, system prompt, JSON schema
│   ├── retrieval.ts          # BM25 retrieval, project hints, payload validation
│   └── knowledge.generated.ts# Compiled knowledge chunks (generated, committed)
├── knowledge/                # Markdown notes per project, About, FAQ, and a _TEMPLATE.md
├── server/render.mjs         # Node server for Render: the built site plus /api/chat
├── static-site/              # Vite entry for the static builds (GitHub Pages and Render)
├── scripts/build-knowledge.mjs # Compiles knowledge/ into lib/knowledge.generated.ts (--check in CI)
├── scripts/make-*-video.py  # Draw the demo videos (Pillow and imageio-ffmpeg)
├── tests/                    # Guardrail and retrieval unit tests, HTTP smoke test
├── public/                   # Illustrations, demo videos, favicon, fonts
├── render.yaml               # Render Blueprint
└── .github/workflows/pages.yml
```

## Installation & Setup

### Prerequisites

- Node.js 24 (Node 22.18+ also works; the server and tests run the TypeScript in `lib/` directly)
- npm (dependencies are locked in `package-lock.json`)
- Optional: a Groq API key for AI-written answers

### Steps

```bash
git clone https://github.com/simran-kalkeri/portfolio.git
cd portfolio
npm ci
npm run build:render                # builds the site into dist/pages
npm run start:render                # http://localhost:10000, with the guide at /api/chat
```

Without a key the guide answers from the notes. For AI-written answers, set `GROQ_API_KEY` in the shell before `npm run start:render`. Never put the key in React code, a public file, the knowledge base or Git.

| Variable | Purpose |
| --- | --- |
| `GROQ_API_KEY` | Enables AI-written answers. Without it the guide answers from notes. |
| `GROQ_MODEL` | Optional Groq model with structured-output support; defaults to `openai/gpt-oss-20b` |
| `PORT` | Port for `server/render.mjs` (Render sets it; defaults to 10000) |

## Usage

| Command | What it does |
| --- | --- |
| `npm run build:pages` | Static build for GitHub Pages into `dist/pages` (base path `/portfolio/`) |
| `npm run build:render` | Static build for Render into `dist/pages` (served from `/`, guide calls `/api/chat`) |
| `npm run start:render` | Serve `dist/pages` and the guide with `server/render.mjs` |
| `npm run knowledge` | Rebuild `lib/knowledge.generated.ts` from `knowledge/` |
| `npm test` | Guardrail and retrieval tests |
| `npm run lint` | ESLint |
| `npm run dev` / `npm run build` | Cloudflare Worker dev server and build (Vinext) |

### Updating content

- **Profile, projects, skills:** edit `lib/portfolio-data.ts`; projects listed straight from GitHub live in `lib/project-catalog.ts`.
- **What the guide knows:** add or edit a file in `knowledge/` (start from `knowledge/_TEMPLATE.md`), then run `npm run knowledge` and commit the regenerated `lib/knowledge.generated.ts`. CI fails if it is out of date. A new project also needs a name pattern in `projectPatterns` in `lib/retrieval.ts`.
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
| 403 | Browser `Origin` is neither the site itself nor `https://simran-kalkeri.github.io` |
| 413 | Body larger than 8 KiB |
| 415 | Content type is not `application/json` |
| 429 | 12 requests per visitor per minute or 120 total per minute exceeded |

Cross-site calls from the GitHub Pages site are allowed through CORS (`OPTIONS` preflight). Live model calls are further limited to 4 per 15-second window, 100 per UTC day and a 150,000-unit daily input/output budget; when a limit is hit or Groq fails, the server returns the notes-only answer instead. Visitors are identified only by a truncated SHA-256 hash of IP and date, kept in expiring counters; chat transcripts are not stored. The model receives no credentials or tools.

## Testing

```bash
npm test                            # node --test on the three files in tests/ (retrieval, guardrails, HR and general questions)
```

The tests import TypeScript directly, so use Node 24 (as in CI) or Node 22.18+. They need no network or API key and cover retrieval relevance, follow-up context, unrelated questions, source attribution, short answers, missing personal information, prompt injection, task requests, the answer check and input bounds.

Other checks:

```bash
node scripts/build-knowledge.mjs --check
npx tsc --noEmit
npm run lint
```

## Deployment

### GitHub Pages

`.github/workflows/pages.yml` runs on every push to `main` (and manually): `npm ci`, the knowledge `--check`, `npm test`, then `npm run build:pages`, and publishes `dist/pages` to https://simran-kalkeri.github.io/portfolio/. One-time setup: **Settings → Pages → Source: GitHub Actions**.

GitHub Pages cannot run a server or hold a key. By default the guide runs in the browser in notes-only mode (same guardrails and retrieval, answers quoted from the notes). To give it AI-written answers, add a repository variable **`GUIDE_API_URL`** (Settings → Secrets and variables → Actions → Variables) set to a deployed `/api/chat`, for example the Render service's `https://<service>.onrender.com/api/chat`, and rerun the workflow. If that server is down, the guide falls back to the notes.

### Render

`render.yaml` is a Render Blueprint for one free web service that serves the site and the guide:

1. Render dashboard → **New → Blueprint** → choose this repository.
2. After the first deploy, open the service's **Environment** and add `GROQ_API_KEY` (and optionally `GROQ_MODEL`) for AI-written answers. Without a key the guide answers from the notes.
3. Optional: set the GitHub repository variable `GUIDE_API_URL` to the service's `/api/chat` so the GitHub Pages copy uses it too.

Render runs `npm ci`, `npm test` and `npm run build:render`, then `npm run start:render`, and checks `/healthz`. Every push to `main` redeploys. On the free plan the service sleeps when idle, so the first visit after a while can take about a minute.

### Cloudflare Workers

The project was scaffolded from a Vinext starter and can also build a Cloudflare Worker (`npm run build`) where `app/api/chat/route.ts` serves the guide with D1-backed rate limits (schema in `db/`, migration in `drizzle/`). Set `GROQ_API_KEY` in the Worker's environment.

## Contributing

This is a personal portfolio, so content changes are made by the author, but bug reports and fixes are welcome:

1. Open an issue describing the bug or idea.
2. Fork the repo and create a branch from `main`.
3. Keep the knowledge module in sync (`npm run knowledge`), add a test for any guardrail change, and run `npm test` and `npm run lint`.
4. Open a pull request against `main` explaining the change and how you checked it.

Do not commit `.dev.vars`, `.env*`, keys or `dist/`.

## Roadmap / Future Improvements

- [ ] Add screenshots to this README.
- [ ] Remove unused starter code (`examples/`, most of `components/ui/`) to slim the repo.
- [ ] Choose and add a license.

## License

No license has been chosen for this project yet, so all rights are reserved by the author. Open an issue if you'd like to use it.

### Third-party code and assets

The original scaffolding (build and dev scripts in `scripts/`, `worker/`, `vite.config.ts`, connector helpers in `lib/connector-*`, `examples/d1/` and the `components/ui/` set) comes from a Vinext starter. Bundled notices are kept as shipped:

- `scripts/vite/sites-vite-plugin.ts` — MIT License, Copyright (c) 2026 OpenAI (`scripts/vite/sites-vite-plugin.LICENSE`)
- `vendor/shadcn-tailwind-4.13.0.css` and shadcn/ui components — MIT License, Copyright (c) 2023 shadcn (`vendor/shadcn-tailwind-4.13.0.LICENSE.md`)
- VT323 and Press Start 2P (via `@fontsource`), Instrument Serif and DM Sans (`public/assets/fonts/*-OFL.txt`) — SIL Open Font License

The page design, styles, pixel art, project pages, project guide (`app/api/chat/route.ts`, `server/render.mjs`, `lib/`), knowledge base and build script, tests, static builds and workflow are the author's own work.

## Contact / Author

**Simran Kalkeri** — CS (AI) undergraduate, KLE Technological University

GitHub [@simran-kalkeri](https://github.com/simran-kalkeri) · [LinkedIn](https://www.linkedin.com/in/simran-kalkeri/)
