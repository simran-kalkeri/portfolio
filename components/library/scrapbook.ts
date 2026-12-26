// Scrapbook pages: cut-out letters, taped photos of the real project, the demo video, notes and tickets.
// Each entry becomes the four pages after the title page. Sizes are in em, so a page scales with the book.
// Facts come from knowledge/<project>.md; photos are screenshots of the live project, or stills from its film
// when the project has no website (their captions say so).
import type { Book } from "../../lib/books";

const PAPERS = ["l1", "l2", "l3", "l4", "l5"];
const TILT = [-5, 3, -2, 6, -4, 2, 5, -3, 4, -6];
/** A title made of letters cut from different papers. */
const cutout = (word: string) => `<h3 class="cut" aria-label="${word}">${[...word].map((c, i) => `<span aria-hidden="true" class="${PAPERS[(i * 3 + 1) % 5]}" style="transform:rotate(${TILT[i % 10]}deg) translateY(${(i % 3 - 1) * .05}em)">${c}</span>`).join("")}</h3>`;
/** Width by height, so a page can be measured before its photos load. */
const SIZE: Record<string, [number, number]> = {
  "bayaan-front": [1200, 759],
  "bayaan-hear": [1200, 664],
  "vla-dots": [1290, 400],
  "pay-missed": [1360, 590],
  "dcsam-styles": [1130, 520],
  "bayaan-letter": [516, 345],
  "helmet-speed": [940, 410],
  "cobot-marks": [1200, 660],
  "cobot-steps": [1200, 660],
  "cobot-why": [1200, 660],
  "dcsam-front": [1200, 759],
  "dcsam-sketch": [1200, 595],
  "echolens-crowd": [1200, 761],
  "echolens-map": [1000, 595],
  "echolens-spike": [618, 386],
  "helmet-front": [1200, 759],
  "helmet-road": [1200, 794],
  "kairos-app": [1120, 680],
  "kairos-bread": [1200, 581],
  "kairos-front": [1200, 759],
  "kintsugi-front": [1200, 759],
  "kintsugi-bowls": [1200, 671],
  "kintsugi-plates": [820, 450],
  "verdantia-front": [1200, 759],
  "verdantia-track": [1200, 636],
  "verdantia-budget": [820, 472],
  "shelf-front": [1200, 759],
  "shelf-who": [1200, 698],
  "shelf-rush": [820, 375],
  "healing-front": [1200, 759],
  "healing-found": [1200, 706],
  "healing-ask": [820, 314],
  "pay-front": [1200, 759],
  "pay-million": [1200, 352],
  "synapse-abacus": [1200, 326],
  "synapse-draws": [1200, 727],
  "synapse-front": [1200, 759],
  "email-front": [1200, 759],
  "email-lie": [1200, 700],
  "email-peel": [640, 560],
  "tourist-front": [1200, 759],
  "tourist-lamps": [1200, 649],
  "tourist-report": [620, 490],
  "vla-front": [1200, 759],
  "vla-training": [1200, 682],
  "ycg-site": [1200, 759],
  "ycg-explorer": [1200, 697],
  "ycg-app": [820, 646],
};
const photo = (src: string, alt: string, caption: string, style: string, url = "") => `<figure class="snap" style="${style}">${url && `<a href="${url}" target="_blank" rel="noreferrer">`}<img src="assets/scrap/${src}.webp" width="${SIZE[src][0]}" height="${SIZE[src][1]}" alt="${alt}"><figcaption>${caption}</figcaption>${url && "</a>"}</figure>`;
const tag = (text: string, url: string) => `<a class="tie" href="${url}" target="_blank" rel="noreferrer">${text}</a>`;
const ink = (d: string, w = 2.6) => `<path d="${d}" fill="none" stroke="#33101f" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const word = (x: number, y: number, t: string) => `<text x="${x}" y="${y}" text-anchor="middle">${t}</text>`;

const ECHO_FLOW = `<svg class="doodle" viewBox="0 0 330 196" role="img" aria-label="How it works: collect, read, group, spot, ask">
${ink("M14 24q26-4 52 1l-1 34q-25 3-51 0zM14 25l27 20 25-20M20 16q24-4 52 1l1 32")}
<path d="M132 42a17 17 0 1 1 34 0 17 17 0 1 1-34 0M180 42a17 17 0 1 1 34 0 17 17 0 1 1-34 0" fill="#f5b324" fill-opacity=".55" stroke="#33101f" stroke-width="2.6"/>${ink("M166 39q7-5 14 0M132 38l-8-6M214 38l8-6")}
${ink("M270 58h16V44h-16zM289 58h16V44h-16zM279 41h16V27h-16zM312 58h12V46h-12z")}
${ink("M82 43h30m-9-6 9 6-9 6M232 43h26m-8-6 8 6-8 6", 2.2)}${ink("M298 96q4 26-30 32m10-8-10 8 11 5", 2.2)}
<path d="M233 158V112h13v46z" fill="#e4452b" stroke="#33101f" stroke-width="2.6"/>${ink("M176 158h80M182 156v-9h9v9M199 156v-14h9v14M216 156v-8h9v8M239 100v-9M228 104l-6-7M251 104l6-7")}
${ink("M160 136h-34m9-6-9 6 9 6", 2.2)}
<path d="M38 112q36-8 66 3 12 20-2 34-20 8-36 5l-16 14 1-17q-26-14-13-39z" fill="#fffaf0" stroke="#33101f" stroke-width="2.6"/>${ink("M62 126q8-10 15-2 1 7-7 9v4M70 144v.5", 3)}
${word(41, 84, "collect")}${word(173, 84, "read")}${word(298, 84, "group")}${word(217, 184, "spot")}${word(66, 188, "ask")}</svg>`;

/** Small ink drawings, each in a box of about 60 by 44. */
const box = (x: number, y: number, w: number, h: number) => `M${x} ${y}h${w}v${h}h-${w}z`;
const ICON: Record<string, string> = {
  folder: ink("M8 12h16l5 6h24v24H8zM8 20h45"),
  glasses: ink("M10 24a10 10 0 1 1 20 0 10 10 0 1 1-20 0M34 24a10 10 0 1 1 20 0 10 10 0 1 1-20 0M30 22q2-3 4 0"),
  paper: ink("M14 4h26l8 8v32H14zM40 4v8h8M20 18h20M20 26h20M20 34h12"),
  tick: ink("M10 24l12 14L52 6", 4),
  person: ink("M22 14a9 9 0 1 1 18 0 9 9 0 1 1-18 0M12 44q2-18 19-18t19 18"),
  quiz: ink(box(12, 4, 38, 40) + "M18 14h6v6h-6zM30 17h14M18 28h6v6h-6zM30 31h14M19 16l3 4 5-9"),
  blocks: ink(box(8, 26, 20, 17) + box(31, 26, 20, 17) + "M33 6l14 5-5 14-14-5z"),
  books: ink(box(10, 34, 42, 9) + box(14, 24, 36, 10) + box(9, 14, 38, 10) + "M18 14v10M22 24v10"),
  bubble: ink("M10 6h42v26H30L18 42V32h-8zM19 15h24M19 23h16"),
  easel: ink(box(8, 4, 46, 28) + "M20 32l-6 12M42 32l6 12M16 25l9-9 8 6 12-13"),
  mic: ink("M23 6q8-6 16 0v18q-8 7-16 0zM16 20q0 14 15 14t15-14M31 34v10M22 44h18"),
  speaker: ink("M8 17h10l13-11v34L18 29H8zM38 15q6 8 0 16M45 9q11 14 0 28"),
  plane: ink("M6 22L54 4 42 42 28 30zM28 30L54 4M28 30v12l7-7"),
  eye: ink("M6 24q25-28 50 0-25 24-50 0zM23 23a8 8 0 1 1 16 0 8 8 0 1 1-16 0"),
  numbers: ink(box(6, 6, 22, 16) + box(33, 6, 22, 16) + box(6, 27, 22, 16) + box(33, 27, 22, 16)) + `<g class="n"><text x="13" y="20">1</text><text x="39" y="20">2</text><text x="12" y="41">3</text><text x="39" y="41">4</text></g>`,
  pointer: ink("M20 4l24 22-12 1 7 14-7 3-6-14-8 8z"),
  again: ink("M48 16A19 19 0 1 0 50 30M50 6v12H38"),
  pictures: ink(box(6, 12, 32, 30) + "M14 12V5h38v30H38M11 36l9-13 7 8 4-5 5 9M28 19v.5", 2.6),
  overlap: `<path d="M8 24a15 15 0 1 1 30 0 15 15 0 1 1-30 0" fill="#f5b324" fill-opacity=".55" stroke="#33101f" stroke-width="2.6"/><path d="M24 24a15 15 0 1 1 30 0 15 15 0 1 1-30 0" fill="#7fae6b" fill-opacity=".55" stroke="#33101f" stroke-width="2.6"/>`,
  hill: ink("M4 42q14 0 22-20 6-15 12 0 7 20 20 20M12 28l10-13m-9 1 9-1 1 9"),
  valley: ink("M4 6q4 34 27 34T58 6") + `<circle cx="31" cy="34" r="5.5" fill="#e4452b" stroke="#33101f" stroke-width="2.4"/>`,
  target: ink("M12 24a19 19 0 1 1 38 0 19 19 0 1 1-38 0M21 24a10 10 0 1 1 20 0 10 10 0 1 1-20 0M31 24L54 3"),
  ledger: ink("M31 10q-10-7-24-3v32q14-4 24 3 10-7 24-3V7q-14-4-24 3zM31 10v32M13 16l11 2M13 25l11 2M38 18l11-2M38 27l11-2"),
  bank: ink("M6 18L31 4l25 14zM12 18v18M24 18v18M38 18v18M50 18v18M6 42h50M9 36h44"),
  link: ink("M28 16l6-6a10 10 0 0 1 14 14l-8 8a10 10 0 0 1-14 0M34 30l-6 6a10 10 0 0 1-14-14l8-8a10 10 0 0 1 14 0", 3.2),
  list: ink("M8 10h7M8 24h7M8 38h7M22 10h30M22 24h22M22 38h27", 3.2),
  clock: ink("M12 24a19 19 0 1 1 38 0 19 19 0 1 1-38 0M31 12v12l9 6"),
  calendar: ink(box(9, 9, 44, 34) + "M9 19h44M20 4v9M42 4v9M17 27h7M29 27h7M41 27h6M17 35h7M29 35h7"),
  dice: ink(box(7, 14, 28, 28) + "M35 8l18 7-7 19-11-4") + `<g fill="#33101f"><circle cx="15" cy="22" r="2.6"/><circle cx="27" cy="34" r="2.6"/><circle cx="21" cy="28" r="2.6"/><circle cx="43" cy="20" r="2.2"/></g>`,
  flag: `<path d="M16 5q12-5 20 1t18 0v19q-10 5-18 0t-20 0z" fill="#e4452b" stroke="#33101f" stroke-width="2.6"/>${ink("M16 3v42")}`,
  pin: `<path d="M31 44Q14 24 17 14q5-11 14-11t14 11q3 10-14 30z" fill="#e4452b" stroke="#33101f" stroke-width="2.6"/><circle cx="31" cy="17" r="5" fill="#fffaf0" stroke="#33101f" stroke-width="2.4"/>`,
  card: ink(box(6, 8, 50, 34) + "M14 20a6 6 0 1 1 12 0 6 6 0 1 1-12 0M11 35q2-8 9-8t9 8M36 18h14M36 26h14M36 34h9"),
  bell: `<path d="M13 35q6-4 6-17 2-12 12-12t12 12q0 13 6 17z" fill="#f5b324" stroke="#33101f" stroke-width="2.6"/>${ink("M27 40q4 5 8 0M8 12l-5-4M54 12l5-4")}`,
  screen: ink(box(6, 5, 50, 29) + "M22 43h18M31 34v9M13 27l9-10 8 6 13-12"),
  nodes: ink("M18 14l22-4M18 18l20 16M46 14l-4 18M16 22v10M20 37h16") + `<g fill="#f5b324" stroke="#33101f" stroke-width="2.4"><circle cx="14" cy="16" r="6"/><circle cx="46" cy="9" r="6"/><circle cx="42" cy="37" r="6"/><circle cx="15" cy="37" r="5"/></g>`,
  path: ink("M8 40q18 2 16-10t16-10 14-14M46 4l9 1-2 10") + `<g fill="#e4452b" stroke="#33101f" stroke-width="2"><circle cx="9" cy="40" r="4"/><circle cx="24" cy="29" r="4"/><circle cx="41" cy="19" r="4"/></g>`,
  gauge: ink("M7 38a24 24 0 0 1 48 0zM31 38L44 22M15 26l4 3M31 14v5M47 26l-4 3"),
  helmet: `<path d="M8 32q-2-26 24-27 22 1 22 24v6H34l-3 7H12q-4-4-4-10z" fill="#f5b324" stroke="#33101f" stroke-width="2.6"/>${ink("M54 19H36q-7 1-5 10l3 6")}`,
  wave: ink("M3 26h12l4-6 5 11 6-29 7 40 5-20 4 4h12"),
  mail: ink(box(7, 9, 48, 32) + "M7 10l24 19L55 10"),
};
/** Five drawings in a loop: three across the top, two back along the bottom. */
const AT = [[4, 12], [136, 12], [264, 12], [196, 110], [48, 110]], ARROWS = ["M76 36q22-5 48 1m-9-6 9 6-9 6", "M206 37q22-6 46-1m-8-6 8 6-8 6", "M298 94q3 30-30 38m10-9-10 9 12 5", "M182 136q-28 6-54 0m9-6-9 6 9 6"];
function flow(steps: [icon: string, label: string][]) {
  const names = steps.map((s) => s[1]).join(", ");
  return `<svg class="doodle" viewBox="-14 0 360 200" role="img" aria-label="How it works: ${names}">${steps.map(([icon, label], i) => `<g transform="translate(${AT[i]}) rotate(${[-2, 1.5, -1, 2, -2][i]} 31 24)">${ICON[icon]}</g>${word(AT[i][0] + 31, AT[i][1] + 72, label)}`).join("")}${ARROWS.map((d) => ink(d, 2.2)).join("")}</svg>`;
}

type Pic = [src: string, alt: string, caption: string, url?: string];
type Scrap = {
  /** Paper: kraft when left out. */
  paper?: "sage" | "ledger" | "graph" | "butter" | "linen";
  /** Puts the photos on the other side, so neighbouring books do not look alike. */
  flip?: boolean;
  title: string; line: string; front: Pic; ticket: [big: string, small: string]; pen: string;
  note: string; doodle: string; problem: string; fix: string; big: Pic; small: Pic; last: string;
};

const IT: Record<string, Scrap> = {
  echolens: {
    title: "EchoLens", line: "Finds the complaint that just started, before it turns into a crowd.",
    front: ["echolens-crowd", "The EchoLens front page: a crowd holding donut signs under a magnifying glass, beside the words Find the complaint that just started", "the front page, click to visit!"],
    ticket: ["207,552", "messages read"], pen: "about Spotify, Uber, Apple, Amazon, Delta and Xbox",
    note: "It once caught 270 messages about a confusing free donut promo, all in one day.", doodle: ECHO_FLOW,
    problem: "A big AI is too slow and costly to read every message.", fix: "It labels just 1.7%. A small model I trained learns from that and reads the rest.",
    big: ["echolens-spike", "Chart of log-out complaints with one tall spike of 296", "a real one: 296 log-out complaints in a day. Normal is about 0.5!"],
    small: ["echolens-map", "The EchoLens knowledge graph, a web of connected topics", "all the topics, joined up"], last: "The full run raised 164 alarms in all.",
  },
  "synapse-ai-tutor": {
    paper: "butter", flip: true, title: "Synapse", line: "A tutor that finds what you missed before it teaches you anything new.",
    front: ["synapse-front", "The Synapse front page: a tower of toy blocks labelled with machine learning topics", "pull a block out. Go on!"],
    ticket: ["15", "questions to find your gaps"], pen: "easy, medium and hard ones, 30 points in all",
    note: "It answers from real textbooks, and shows you the book and page.", doodle: flow([["quiz", "quiz"], ["blocks", "find gaps"], ["books", "look it up"], ["bubble", "explain"], ["easel", "draw it"]]),
    problem: "Everyone gets the same explanation, even if they skipped the basics.", fix: "It pitches each answer at your level, then animates the hard bits.",
    big: ["synapse-draws", "Synapse drawing how attention works, one frame at a time", "it draws attention, step by step"],
    small: ["synapse-abacus", "An abacus of quiz results beside stacks of solid and shaky topics", "what's solid, what's shaky"], last: "A team project for Gen AI Hackathon 2026.",
  },
  bayaan: {
    paper: "linen", title: "Bayaan", line: "“Aap boliye. Bayaan hum likhenge.” You speak. We write the statement.",
    front: ["bayaan-front", "The Bayaan front page, with a spoken complaint turning into a written one", "the front page. It wakes up slowly, give it a moment!"],
    ticket: ["1.8 s", "until it talks back"], pen: "in Kannada, Hindi, English, or all three mixed",
    note: "It got the language right in all 18 of my recorded test turns.", doodle: flow([["mic", "you talk"], ["bubble", "it asks"], ["paper", "it writes"], ["speaker", "reads back"], ["plane", "updates"]]),
    problem: "A police complaint is formal writing, often in a language you rarely write.", fix: "Just talk. It asks short questions and suggests law sections from a checked list.",
    big: ["bayaan-hear", "Bayaan on a phone, reading a complaint back", "say “three, not two” and it fixes it"],
    small: ["bayaan-letter", "Bayaan showing the finished sentence and its law section", "messy talk in, neat letter out"], last: "The police portal is a simulation, and says so.",
  },
  "web-vla-agent": {
    paper: "graph", flip: true, title: "Web VLA", line: "Give it a task. It looks at the web page, picks one thing, and clicks it.",
    front: ["vla-front", "The Web VLA Agent front page: a claw machine full of numbered web page buttons", "it's a claw machine for web pages"],
    ticket: ["6% to 51%", "steps fully right"], pen: "after training, on tasks it had never seen",
    note: "It knows when it's sure: 82% right on the half it feels best about.", doodle: flow([["eye", "look"], ["numbers", "number it"], ["pointer", "pick one"], ["tick", "check"], ["again", "go again"]]),
    problem: "Click scripts break as soon as a website changes.", fix: "I trained a small model that sees the page, then checks that each click did something.",
    big: ["vla-training", "Tubes of dots showing results before and after training", "before and after, three kinds of test"],
    small: ["vla-dots", "Rows of right and wrong steps, most sure on the left", "surest on the left, mostly right"], last: "Trained on a free Kaggle GPU!",
  },
  "dc-sam": {
    paper: "sage", title: "DC-SAM", line: "Teach a model with photos, paintings and cartoons. Then show it a sketch.",
    front: ["dcsam-front", "The DC-SAM front page: one animal scene in four styles, photo, painting, cartoon and sketch", "a horse is a horse, however you draw it"],
    ticket: ["96", "training runs"], pen: "4 methods, 2 datasets, 3 tries each",
    note: "The honest result: plain SAM came first. Ours came second.", doodle: flow([["pictures", "mix styles"], ["overlap", "line up"], ["hill", "step uphill"], ["valley", "find flat"], ["target", "test"]]),
    problem: "A model trained on photos often fails on a style it never saw.", fix: "We joined two ideas: line up the features (CORAL), and look for safe, flat spots (SAM).",
    big: ["dcsam-sketch", "Results on hidden sketches: ERM 70.1, SAM 77.7, CORAL 76.4, DC-SAM 79.3 percent", "with sketches hidden, ours did best!"],
    small: ["dcsam-styles", "The same scene as a painting, a cartoon and a sketch", "train on three, test on one"], last: "A team project, built on DomainBed.",
  },
  "payment-reconciliation": {
    paper: "ledger", flip: true, title: "Payments", line: "Matches the money you were owed with the money that actually arrived.",
    front: ["pay-front", "The Payment Reconciliation front page: a zip joining a ledger to a bank file", "zip it up!"],
    ticket: ["0", "wrong links"], pen: "12,248 of 12,260 true pairs found, on made-up test data",
    note: "When two payments tie, it never guesses. It asks a person.", doodle: flow([["ledger", "owed"], ["bank", "arrived"], ["link", "match"], ["person", "review"], ["paper", "report"]]),
    problem: "Payments come late, twice, short of a fee, or with a typo.", fix: "It tries the strongest proof first, then a small model scores the typos.",
    big: ["pay-million", "One million ledger rows matched in 17.45 seconds", "a million rows, quicker than making tea"],
    small: ["pay-missed", "A heap of tags for the 203 payments the older rules missed", "203 the old rules missed"], last: "The small model found 160 links the rules threw away.",
  },
  cobot: {
    paper: "graph", title: "Cobot", line: "Your team shipped a project. Do you all understand it?",
    front: ["cobot-steps", "A still from the film: repo, freeze, paper, attempt, review", "from the film: repo to marks"],
    ticket: ["7", "subject engines"], pen: "from data structures to networks",
    note: "It never runs student code. It only reads the files and Git history.", doodle: flow([["folder", "read repo"], ["glasses", "understand"], ["quiz", "ask"], ["tick", "mark"], ["person", "faculty"]]),
    problem: "One team mark hides who knows what.", fix: "Every student gets questions about their own team's project. Faculty approve the marks.",
    big: ["cobot-marks", "A still from the film: 80 marks multiple choice, 20 written", "80 marks by rules, 20 written"],
    small: ["cobot-why", "A still from the film: why team marks are hard", "why it's hard"], last: "Real students have already tested it. Still being built!",
  },
  kairos: {
    title: "Kairos", flip: true, line: "A planner that learns how long your work really takes.",
    front: ["kairos-front", "The Kairos front page: tasks as loaves of dough on a week of shelves", "work is like dough. It rises"],
    ticket: ["1.43×", "how long it really took"], pen: "for this sample student's assignments",
    note: "There's no AI model in it. Just counting, and maths you can check.", doodle: flow([["list", "guess"], ["clock", "time it"], ["calendar", "plan"], ["dice", "2,000 tries"], ["flag", "warn"]]),
    problem: "We all think a job will take less time than it does.", fix: "It learns how far off you are for each kind of work, then plans with the real number.",
    big: ["kairos-bread", "A loaf showing a guess of 1 hour 30 growing to 2 hours 8", "you said 1 h 30. It says 2 h 8!"],
    small: ["kairos-app", "The Kairos planner showing a week", "the real planner. Try it!", "https://simran-kalkeri.github.io/kairos/app/"], last: "Tested on 300 pretend students, not real ones yet.",
  },
  touristguardian: {
    paper: "sage", flip: true, title: "Guardian", line: "Watches over trips in remote places, and raises the alarm when someone doesn't come back.",
    front: ["tourist-front", "The TouristGuardian front page: a torch lighting up dark mountains", "somebody is lost. Find them with the torch!"],
    ticket: ["561/600", "people in trouble noticed"], pen: "made-up trips, in places it had never seen",
    note: "No signal? The SOS waits in the phone, then goes first.", doodle: flow([["card", "plan a trip"], ["pin", "follow"], ["bell", "alarm"], ["screen", "control room"], ["link", "stamp it"]]),
    problem: "Someone goes missing in the hills, and it can take hours to notice.", fix: "It checks every trip against its plan, every minute, and says what looks wrong.",
    big: ["tourist-lamps", "Two hillsides of lamps, one lamp for each person noticed: many more for the detector than for fixed limits", "one lamp for each person noticed"],
    small: ["tourist-report", "An example report with a stamp showing it is unchanged", "change a word and the stamp stops matching"], last: "Our team qualified in Smart India Hackathon 2025!",
  },
  "self-healing-ml-agent": {
    paper: "ledger", title: "Self Heal", line: "When a model’s data breaks, it finds the leak and tries to mend it.",
    front: ["healing-front", "The project site: four coloured pipes of data feeding a glass tank, one of them mended with a copper patch", "break a pipe, watch it mend"],
    ticket: ["21/21", "planted faults found"], pen: "8 of them it had never been built for",
    note: "If a patch makes things worse, it takes the patch off again.", doodle: flow([["gauge", "score drops"], ["glasses", "find the leak"], ["link", "patch it"], ["tick", "check"], ["person", "or ask"]]),
    problem: "Bad data makes a model worse without any error message.", fix: "It finds what broke, tries a repair, and undoes it if it didn’t help.",
    big: ["healing-found", "A long pipe with 21 leaks, every one ticked as found", "found all 21. Mending is harder!"],
    small: ["healing-ask", "A small robot on a yellow pipe beside a copper patch, under the words: On your data, it asks first", "it asks before touching your data"], last: "Every number comes from recorded runs, bad ones too.",
  },
  "one-shelf": {
    paper: "linen", title: "One Shelf", line: "An online shop and its stock room, counting the same shelf.",
    front: ["shelf-front", "The One Shelf project page: a purple shelf of tiffins, pots, bells, tops, kites, tea and diyas with prices", "tap anything to buy it"],
    ticket: ["10/200", "got the last 10 kites"], pen: "never 11, checked on every test run",
    note: "Pull the plug halfway through an order, and it still knows how many kites it has.", doodle: flow([["card", "buy"], ["clock", "set aside"], ["ledger", "write it down"], ["list", "fair line"], ["gauge", "order more"]]),
    problem: "Two counts drift apart, and a shop sells what it doesn’t have.", fix: "One count for the shop and the stock room. Sold out? You join a fair line.",
    big: ["shelf-who", "Three piles of people: 307, 23 and 12 out of 1,000 went home with nothing", "who went home with nothing? (invented sales)"],
    small: ["shelf-rush", "A crowd of 200 people, ten of them holding pink kites", "200 people, 10 kites"], last: "It began as my e-commerce store, rebuilt from the ground up.",
  },
  verdantia: {
    paper: "sage", title: "Verdantia", line: "We drew a city. Then we had to run it.",
    front: ["verdantia-front", "The Verdantia home page: a small 3D city with 27 numbered stations and a route picked out in red", "tap a station, the train finds the way"],
    ticket: ["69 km", "of track for 27 stations"], pen: "all in a made-up green city",
    note: "Prim’s algorithm laid exactly the network we had drawn by hand.", doodle: flow([["pin", "draw a city"], ["link", "lay the track"], ["path", "find the way"], ["clock", "sort trains"], ["glasses", "lost & found"]]),
    problem: "20 lakh people to move, and a railway to plan.", fix: "Six railway problems, each matched to a classic algorithm.",
    big: ["verdantia-track", "The team's hand-drawn plan with all 27 stations joined by red track", "our pencil plan, all joined up"],
    small: ["verdantia-budget", "The city budget as a skyline of nine coloured buildings", "the budget, as a skyline"], last: "A team project by four of us, for our algorithms course.",
  },
  "kintsugi-search-engine": {
    paper: "butter", title: "Kintsugi", line: "A shop search that mends your spelling in gold, and finds what you meant.",
    front: ["kintsugi-front", "The Kintsugi front page: a broken bowl mended with gold, now reading black boots", "typed “blak bootz”, got black boots"],
    ticket: ["199/200", "broken searches put right"], pen: "in a made-up shop of 450 things",
    note: "Kintsugi is the Japanese craft of mending broken pots with gold.", doodle: flow([["bubble", "type it badly"], ["glasses", "spot it"], ["link", "mend it"], ["list", "rank"], ["pointer", "learn"]]),
    problem: "One typo, and a shop search can come back empty.", fix: "It swaps the broken word for the closest one the shop uses, and shows you what changed.",
    big: ["kintsugi-bowls", "200 small bowls, one for each broken search, all but one mended in gold", "one bowl per search. Spot the broken one!"],
    small: ["kintsugi-plates", "Two broken plates reading headfones and sunglases", "press a plate to mend it"], last: "It began during my internship at KnitSpace.",
  },
  "email-summarizer": {
    paper: "linen", title: "Mailroom", line: "Reads your inbox, tells you what to do and by when, then checks its own work.",
    front: ["email-front", "The Email Summarizer front page: a red post box and a hand of letters", "feed it a letter and see what comes back"],
    ticket: ["3 tries", "to get a summary right"], pen: "if it still isn't sure, it tells you to check",
    note: "It can only read your Gmail. It never sends or deletes anything.", doodle: flow([["mail", "read"], ["paper", "summarise"], ["tick", "check"], ["folder", "file it"], ["bubble", "ask"]]),
    problem: "Too many emails, and an AI summary can get a number wrong.", fix: "Plain code checks that every figure and date is really in the email.",
    big: ["email-lie", "The site catching a wrong fee amount in a summary", "I changed the amount. It noticed!"],
    small: ["email-peel", "An airline email with its code wrapping peeled away", "peeling off the junk"], last: "First built for my workshop at Agent AI Hack Ignitrix!",
  },
  "youth-competency-graph": {
    paper: "butter", title: "Skill Map", line: "Youth Competency Graph: what should I learn next, and how close am I?",
    front: ["ycg-site", "The Youth Competency Graph project site: From a list of skills to a route into a role, above a live competency graph", "our team’s project site"],
    ticket: ["1 path", "to the job you want"], pen: "with the basics always before the hard parts",
    note: "Your readiness score goes up as you pick up skills.", doodle: flow([["target", "pick a role"], ["nodes", "map skills"], ["path", "find path"], ["books", "learn"], ["gauge", "get closer"]]),
    problem: "A plain list of skills doesn't tell you where to start.", fix: "It joins skills by what needs what, then sorts them into an order.",
    big: ["ycg-explorer", "The live competency graph: skills joined to three roles, with readiness bars and JavaScript marked as the next skill", "tick a skill, watch the route change"],
    small: ["ycg-app", "The app’s dashboard for a test learner: 75% ready for Frontend Developer, with React as the next best skill", "the real app, run on my laptop"], last: "A team project, made with the MERN stack.",
  },
  "smart-helmet": {
    paper: "linen", flip: true, title: "Helmet", line: "A helmet that notices a hard hit, and asks for help if you can't.",
    front: ["helmet-front", "The Smart Helmet front page: a rider heading for a long road", "it feels the crash. You get ten seconds"],
    ticket: ["27 / 27", "test hits caught"], pen: "in the lab, hit and shaken by hand. No real crashes!",
    note: "The brain of it is about 16 KB, and runs inside the helmet.", doodle: flow([["helmet", "feel it"], ["wave", "check"], ["clock", "10 seconds"], ["pin", "find you"], ["mail", "get help"]]),
    problem: "After a bad fall, you may not be able to call anyone.", fix: "Press the button and it's a false alarm. Stay quiet and it emails someone you trust.",
    big: ["helmet-road", "A winding road showing how the helmet decides, waits ten seconds and adds your location", "what happens, bend by bend"],
    small: ["helmet-speed", "223 milliseconds from the helmet to the dashboard", "helmet to dashboard"], last: "False alarms: 1 a minute, down from 4.2. Still working on that!",
  },
};

function pages(b: Book, s: Scrap): [string, string, string, string] {
  const f = s.flip, side = (t: number) => `transform:rotate(${f ? -t : t}deg)`, ties = [b.live && tag("Open the live site", b.live), b.repo && tag("See the code", b.repo)].filter(Boolean).join("");
  const note = `<p class="sticky" style="${side(2.5)}">${s.note}</p>`, ticket = `<p class="ticket"><b>${s.ticket[0]}</b>${s.ticket[1]}</p>`, pen = `<p class="pen" style="${side(-3)}">${s.pen}</p>`;
  const small = photo(s.small[0], s.small[1], s.small[2], side(-3), s.small[3]), last = `<p class="sticky${f ? " green" : ""}" style="${side(3)}">${s.last}</p>`;
  return [
    `${cutout(s.title)}
     <p class="torn">${s.line}</p>
     ${photo(s.front[0], s.front[1], s.front[2], `width:76%;${side(-2.5)};margin:1.300em ${f ? "1% 0 auto" : "0 0 1%"}`, b.live)}
     <div class="row2">${f ? pen + ticket : ticket + pen}</div>`,
    `<p class="pen big" style="transform:rotate(-2deg)">Watch it in 30 seconds <svg viewBox="0 0 60 40" aria-hidden="true">${ink("M6 6q34-4 40 26m-9-9 9 10 7-12", 3)}</svg></p>
     <figure class="snap film"><video src="${b.video}" controls muted loop playsinline preload="metadata" aria-label="${b.title} in 30 seconds"></video><figcaption>${b.title}, the short film</figcaption></figure>
     <div class="row2" style="margin-top:1.500em">${note}${ties && `<div class="ties">${ties}</div>`}</div>`,
    `<p class="label">How it works</p>${s.doodle}
     <div class="row2 top"><p class="sticky" style="transform:rotate(-3deg)"><b>Problem</b>${s.problem}</p>
     <p class="sticky green" style="transform:rotate(2deg)"><b>Fix</b>${s.fix}</p></div>`,
    `${photo(s.big[0], s.big[1], s.big[2], `width:74%;${side(1.8)};margin:.2em ${f ? "auto 0 0" : "0 0 auto"}`)}
     <div class="row2 wide${f ? " flip" : ""}">${f ? last + small : small + last}</div>
     <div class="dymo" aria-label="Made with">${b.stack.map((x) => `<span>${x}</span>`).join("")}</div>`,
  ];
}

/** Scrapbook pages by project, and the paper they are glued to. */
export const SCRAP: Record<string, (b: Book) => [string, string, string, string]> = Object.fromEntries(Object.entries(IT).map(([slug, s]) => [slug, (b: Book) => pages(b, s)]));
export const paperOf = (slug: string) => IT[slug]?.paper ?? "kraft";
