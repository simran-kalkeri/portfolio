export type Project = {
  id: string;
  title: string;
  category: "Software" | "Hardware";
  track: "Data" | "Software" | "AI / ML" | "IoT";
  short: string;
  overview: string;
  highlights: string[];
  stack: string[];
  /** Public GitHub repository name; omitted for private projects. */
  repository?: string;
  live?: string;
  stat?: { value: string; label: string };
  visual: "cobot" | "echolens" | "webvla" | "reconciliation" | "helmet" | "synapse";
  /** Short demo video under /public, as a relative path (videos/x.mp4) so it works under any base path. Empty until recorded. */
  video?: string;
  context?: string;
};

export type MinorProject = {
  title: string; note: string; overview: string; track: Project["track"]; tag?: string;
  /** Public repository name; omitted for confidential work. */
  repository?: string;
  live?: string;
  stack?: string[];
  /** Confidential work shows only its problem statement and objectives. */
  confidential?: boolean;
  objectives?: string[];
  /** Demo video under public/, as a relative path like videos/x.mp4. */
  video?: string;
};

export const profile = {
  name: "Simran Kalkeri",
  firstName: "Simran",
  github: "https://github.com/simran-kalkeri",
  linkedin: "https://www.linkedin.com/in/simran-kalkeri",
  email: "kalkerisimran26@gmail.com",
  introduction: "Exploring code, data & the physical world.",
  about: "My projects explore the connections between data systems, intelligent software and connected hardware. This is a collection of experiments, applications and things I’m learning by building.",
};

export const projects: Project[] = [
  {
    id: "cobot",
    title: "Cobot",
    category: "Software",
    track: "Software",
    short: "Assessing team projects and each student’s own understanding, with faculty in control.",
    overview: "Cobot is a collaborative project assessment platform for colleges. It reads a team’s project material and GitHub repository, builds a structured understanding of what was actually built, prepares mixed question papers grounded in that project, and produces scores that faculty review, approve and publish. LLMs only work inside bounded, validated steps; they never control access, workflow state, answer keys or publication.",
    highlights: [
      "Institutional hierarchy from colleges and departments down to cohorts, teams and students, with role boundaries enforced in the backend.",
      "Analyses a team’s GitHub repository at an exact commit with static analysis only, separating what the documentation claims from what the code shows.",
      "Prepares fixed mixed papers (MCQ plus descriptive) across seven subject engines, with project-grounded questions checked by deterministic validation.",
      "Scores MCQs instantly against official answer keys, evaluates descriptive answers afterwards, and routes everything through faculty review, retests and audit.",
    ],
    stack: ["FastAPI", "Next.js", "React", "TypeScript", "SQLAlchemy", "Alembic", "SQLite", "Ollama", "GitPython"],
    stat: { value: "7", label: "subject engines, from data structures to networks" },
    visual: "cobot",
    video: "videos/cobot.mp4",
    context: "In development",
  },
  {
    id: "echolens",
    title: "EchoLens",
    category: "Software",
    track: "Data",
    short: "Turning app reviews, support chats and surveys into evidence-backed product insights.",
    overview: "EchoLens is a customer-feedback intelligence platform. An offline pipeline cleans feedback, enriches it with a distilled multi-task model, discovers themes and spots emerging issues; a FastAPI service and a nine-view dashboard serve the results, and a live AI analyst answers questions with cited, verified evidence.",
    highlights: [
      "Predicts sentiment, intent, urgency and aspect-level sentiment with a student model distilled from teacher labels.",
      "Discovers and names themes with embeddings, UMAP and HDBSCAN, and flags spikes against trailing baselines.",
      "A live analyst retrieves evidence, streams answers with citations and scores how well each claim is supported.",
      "Deployed: dashboard on GitHub Pages, API on Render with Swagger docs, CI and Docker.",
    ],
    stack: ["Python", "PySpark", "ModernBERT", "HDBSCAN", "FastAPI", "Next.js", "Groq", "Docker"],
    repository: "echolens",
    live: "https://simran-kalkeri.github.io/echolens/",
    stat: { value: "207,552", label: "feedback items processed in the live dataset" },
    visual: "echolens",
    video: "videos/echolens.mp4",
  },
  {
    id: "web-vla-agent",
    title: "Web VLA Agent",
    category: "Software",
    track: "AI / ML",
    short: "A vision-language-action agent that looks at real web pages and acts on them.",
    overview: "An end-to-end multimodal agent for autonomous web navigation. It takes a screenshot and the page’s elements, decides which element to act on and how (click, type or select), and steps through real websites in a Playwright environment. The backbone is Qwen3-VL-2B, fine-tuned with 4-bit QLoRA on human demonstrations from Multimodal-Mind2Web.",
    highlights: [
      "Fine-tunes Qwen3-VL-2B-Instruct with 4-bit QLoRA on Multimodal-Mind2Web, on a free Kaggle GPU.",
      "Raises fully correct steps on unseen tasks from 6.0% to 51.4% (500 test steps).",
      "Knows when it is sure: 82% right on the half of steps it is most confident about.",
      "Checks every live click and retries if the page did not respond: 54% to 70% of tasks finished on a small test shop.",
    ],
    stack: ["Python", "PyTorch", "Qwen3-VL", "QLoRA", "Transformers", "Playwright"],
    repository: "web-vla-agent",
    stat: { value: "51%", label: "of steps fully right on unseen tasks, up from 6% before fine-tuning" },
    live: "https://simran-kalkeri.github.io/web-vla-agent/",
    visual: "webvla",
    video: "videos/web-vla-agent.mp4",
  },
  {
    id: "payment-reconciliation",
    title: "Payment Reconciliation Engine",
    category: "Software",
    track: "Data",
    short: "Making sense of late, duplicate and inconsistent bank and UPI settlements.",
    overview: "A reconciliation engine that compares expected collections with bank and UPI settlement data. It matches the strongest evidence first, scores mistyped references with a small model, sends anything uncertain to review, and can replay files without duplicating records.",
    highlights: [
      "Stages and validates CSV records in PostgreSQL, preserving the original inputs and quarantining invalid rows.",
      "Matches bank references, exact references, split payments, mistyped references and batch payouts, in that order; ties go to a person.",
      "Finds 99.53% of links on a harder synthetic test, up from 97.76% with rules alone, with no false links.",
    ],
    stack: ["Python", "PostgreSQL", "SQLAlchemy", "RapidFuzz", "Docker", "pytest"],
    repository: "payment-reconciliation-engine",
    live: "https://simran-kalkeri.github.io/payment-reconciliation-engine/",
    stat: { value: "12,248 / 12,260", label: "true pairs matched on the benchmark, with zero false links" },
    visual: "reconciliation",
    video: "videos/payment-reconciliation.mp4",
  },
  {
    id: "smart-helmet",
    title: "Smart Helmet System",
    category: "Hardware",
    track: "IoT",
    short: "Detecting crashes on the road and getting help there fast.",
    overview: "An IoT accident-detection and monitoring system connecting ESP32 hardware, an MPU6050 motion sensor, a mobile application, a Node.js server and a web dashboard, with a TensorFlow Lite detection path and sensor-data collection.",
    highlights: [
      "Connects an ESP32 and MPU6050 to the server through MQTT; the mobile app can also provide sensor data.",
      "Gives the rider 10 seconds to cancel; raised an alarm on all 27 crash replays in lab tests.",
      "A Next.js dashboard brings together telemetry, maps, alerts, event history and CSV export.",
    ],
    stack: ["ESP32", "C++", "MQTT", "React Native", "Node.js", "Next.js", "MongoDB", "TensorFlow Lite"],
    repository: "smart-helmet-system",
    live: "https://simran-kalkeri.github.io/smart-helmet-system/",
    visual: "helmet",
    video: "videos/smart-helmet.mp4",
  },
  {
    id: "synapse-ai-tutor",
    title: "Synapse AI Tutor",
    category: "Software",
    track: "AI / ML",
    short: "An adaptive tutor that finds knowledge gaps and explains concepts visually.",
    overview: "Synapse is a multimodal tutoring platform. A 15-question adaptive diagnostic places each learner, GraphRAG retrieval pulls the right material, explanations stream in at the learner’s level, and a visual engine animates concepts like transformers, binary search and recursion step by step.",
    highlights: [
      "GraphRAG retrieval that widens each question with a NetworkX knowledge graph before searching textbooks with FAISS.",
      "Adaptive diagnostic with easy, intermediate and hard questions to estimate proficiency and spot gaps.",
      "Concept animations, voice input and output, and real-time streamed answers.",
    ],
    stack: ["Python", "FastAPI", "React", "TypeScript", "FAISS", "Groq", "Faster-Whisper"],
    repository: "synapse-ai-tutor",
    live: "https://simran-kalkeri.github.io/synapse-ai-tutor/",
    stat: { value: "15", label: "question adaptive diagnostic per learner" },
    visual: "synapse",
    video: "videos/synapse-ai-tutor.mp4",
    context: "Gen AI class hackathon",
  },
];

export const moreProjects: MinorProject[] = [
  { title: "Offline Appliance Command Parsing", note: "Plain-language appliance control that runs fully offline on an ESP32.", track: "IoT", tag: "Havells internship", confidential: true,
    overview: "Home appliances are usually controlled through fixed buttons and menus. This internship project at Havells explores letting people control an appliance with plain-language commands, fully offline, using a small language model that runs on a low-cost ESP32 microcontroller.",
    objectives: [
      "Understand plain-language commands on the device itself, without any cloud connection.",
      "Turn each request into a valid and safe command for the appliance.",
      "Work within the memory and response-time limits of a microcontroller.",
    ] },
  { title: "Self-Healing ML Agent", note: "Finds what broke in an ML pipeline, tries a repair, and undoes it if it didn’t help.", track: "AI / ML", repository: "self-healing-pipeline-agent", live: "https://simran-kalkeri.github.io/self-healing-pipeline-agent/", video: "videos/self-healing-ml-agent.mp4",
    overview: "An agent that finds, explains and repairs data and model failures in a pipeline that uses images, text and tables. In 264 recorded runs it located all 21 planted faults, eight of which it had never been built for. Mending is harder: it won back 17% of the lost score on faults it knew and 26% on new ones. When a repair doesn’t help, it takes it back or asks a person.",
    stack: ["Python", "PyTorch", "LangGraph", "LightGBM", "OpenCLIP", "FastAPI", "Docker"] },
  { title: "Modernizer Agent", note: "Local LangGraph assistant that plans, proposes and verifies code changes with a human in the loop.", track: "AI / ML", repository: "codebase-improvising-agent",
    overview: "A local code-modernization assistant built with LangGraph and an Ollama model. It scans a repository, plans file-by-file changes, shows each diff for approval, and runs lint and tests before committing, retrying or reverting when checks fail.",
    stack: ["Python", "LangGraph", "Ollama", "SQLite", "pytest", "Git"] },
  { title: "DC-SAM", note: "Domain generalisation on the PACS and VLCS benchmarks.", track: "AI / ML", repository: "domain-bed", live: "https://simran-kalkeri.github.io/domain-bed/", video: "videos/dc-sam.mp4",
    overview: "A domain generalisation project built on the DomainBed benchmark suite. It trains the CORAL objective with sharpness-aware minimisation (SAM) and compares four methods over 96 runs. Plain SAM averaged best (82.0% on PACS); DC-SAM came second (81.2%), ahead of ERM (80.0%) and CORAL (80.1%).",
    stack: ["Python", "PyTorch", "DomainBed", "ResNet-18"] },
  { title: "Email Summarizer", note: "Gmail summariser that checks its own work and answers questions about your mail.", track: "AI / ML", tag: "Agent AI Hack Ignitrix", repository: "email_summarizer_agent", live: "https://simran-kalkeri.github.io/email_summarizer_agent/", video: "videos/email-summarizer.mp4",
    overview: "A Streamlit app that reads new Gmail messages, marks what matters, and writes a short summary with what to do and by when. Code checks that every figure and date really appears in the email, and a rejected summary is rewritten with the reason. Afterwards you can ask questions about your mail.",
    stack: ["Python", "Streamlit", "Gmail API", "Groq", "Ollama", "SQLite", "ChromaDB"] },
  { title: "Kintsugi Search Engine", note: "Shop search that mends misspelled words, shows the repair and finds what you meant.", track: "Data", tag: "KnitSpace internship", repository: "search-engine", live: "https://simran-kalkeri.github.io/search-engine/", video: "videos/kintsugi-search-engine.mp4",
    overview: "A shop search that repairs misspelled queries with the shop's own words, shows what it changed, and ranks the products. It began during an internship at KnitSpace and has since been rebuilt with tests and a benchmark: a right product came first for 199 of 200 deliberately broken searches on a made-up shop.",
    stack: ["Python", "Flask", "SQLite", "BM25", "Fuzzy matching", "pytest"] },
  { title: "TouristGuardian", note: "Watches over trips in remote places and raises the alarm when someone doesn't come back.", track: "Software", tag: "SIH 2025", repository: "tourist-guardian", live: "https://simran-kalkeri.github.io/tourist-guardian/", video: "videos/tourist-guardian.mp4",
    overview: "A phone app shares a traveller's position, a trained detector compares the trip with its plan, and a live control room gets the alarm with the reason. In simulated trips it noticed 561 of 600 people in trouble, with far fewer false alarms than fixed limits. An SOS works without signal, and a blockchain shows if a report was changed. First built by a team for Smart India Hackathon 2025.",
    stack: ["React", "React Native", "Node.js", "MongoDB", "LightGBM", "Solidity"] },
];

export function repositoryUrl(project: { repository?: string }) {
  return project.repository ? profile.github + "/" + project.repository : null;
}

export function sourceUrl(project: Project) {
  return project.repository ? profile.github + "/" + project.repository + "/blob/main/README.md" : profile.github;
}

export const skillGroups = [
  { title: "Languages", skills: ["Python", "TypeScript", "JavaScript", "C++"] },
  { title: "Applications & data", skills: ["React", "Next.js", "Node.js", "PostgreSQL", "MongoDB", "FastAPI", "Flask", "PySpark"] },
  { title: "AI & retrieval", skills: ["LangGraph", "Groq", "Ollama", "PyTorch", "QLoRA", "FAISS", "scikit-learn", "Fuzzy search"] },
  { title: "Connected hardware", skills: ["ESP32", "MPU6050", "MQTT", "TensorFlow Lite"] },
];

export type KnowledgeChunk = {
  id: string;
  title: string;
  text: string;
  url: string;
  projectId?: string;
  tags: string[];
};

// The project guide answers from knowledge/*.md, compiled into lib/knowledge.generated.ts.
