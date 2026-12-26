// How each book looks. Colours that differ between day and night are CSS variables.
export type Look = [cloth: string, lettering: string, accent: string, face: keyof typeof FACES, size: number, spine: "band" | "rib" | "label" | "split", cover: "top" | "alt" | "lab"];
export const T = "#e4452b", M = "#f5b324", P = "var(--bp)", B = "var(--bb)", G = "#1d6148", C = "#fbeed3", I = "#1f1730", L = "var(--bl)", S = "var(--bs)", V = "#641f4b";
/** Pale colours, which need dark text on top. */
export const LIGHT = [C, P, M, S, L];
export const FACES = { cap: "400 1em Caprasimo", abr: "400 1em 'Abril Fatface'", jos: "700 1em 'Josefin Sans'", fell: "400 1em 'IM Fell English'", slab: "400 1em 'Alfa Slab One'", lime: "400 1em Limelight" };
export const LOOKS: Record<string, Look> = {
  "web-vla-agent": [B, C, M, "slab", 1.45, "band", "top"], "synapse-ai-tutor": [P, V, T, "cap", 1.6, "rib", "alt"], "self-healing-ml-agent": [G, C, P, "jos", 1.4, "split", "top"],
  "modernizer-agent": [M, I, T, "lime", 1.4, "band", "alt"], "dc-sam": [I, M, T, "abr", 2.1, "label", "lab"], "email-summarizer": [S, I, T, "fell", 1.75, "band", "top"], bayaan: [T, C, I, "cap", 2.2, "rib", "alt"],
  echolens: [V, P, M, "lime", 2, "band", "top"], "payment-reconciliation": [C, G, T, "abr", 1.2, "rib", "lab"], "kintsugi-search-engine": [I, C, M, "fell", 1.45, "label", "top"],
  cobot: [M, V, B, "slab", 2, "split", "alt"], touristguardian: [G, M, C, "jos", 1.55, "band", "top"], "one-shelf": [L, I, T, "cap", 1.4, "label", "alt"], kairos: [T, C, M, "abr", 2.2, "band", "top"],
  "youth-competency-graph": [S, B, C, "jos", 1.15, "rib", "lab"], verdantia: [C, G, M, "lime", 1.8, "split", "alt"],
  "smart-helmet": [B, P, T, "abr", 1.4, "rib", "top"], "offline-appliance-command-parsing": [V, C, P, "jos", 0.98, "label", "lab"],
};
const st = (d: string, w = 5) => `<path d="${d}" fill="none" stroke="currentColor" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/>`;
const ci = (x: number, y: number, r: number, a?: number | boolean) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${a ? "var(--a)" : "currentColor"}"/>`;
const re = (x: number, y: number, w: number, h: number, a?: number | boolean) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${a ? "var(--a)" : "currentColor"}"/>`;
/** Each book's emblem, drawn in a 100 by 100 box. */
export const ART: Record<string, () => string> = {
  "web-vla-agent": () => [0, 1, 2, 3, 4, 5, 6, 7, 8].map(i => re(4 + i % 3 * 33, 4 + (i / 3 | 0) * 33, 26, 26, i == 4)).join("") + `<path d="M52 50v44l11-10 8 17 10-5-8-16h15z" fill="currentColor" stroke="var(--c)" stroke-width="4"/>`,
  "synapse-ai-tutor": () => st("M50 52 18 20M50 52 82 18M50 52 14 66M50 52 88 62M50 52 48 90") + ci(18, 20, 9) + ci(82, 18, 12, 1) + ci(14, 66, 8, 1) + ci(88, 62, 9) + ci(48, 90, 8) + ci(50, 52, 17),
  "self-healing-ml-agent": () => st("M79 24A38 38 0 1 0 88 54", 10) + `<g transform="rotate(38 82 36)">${re(62, 27, 40, 18, 1)}${ci(75, 36, 2)}${ci(82, 36, 2)}${ci(89, 36, 2)}</g>`,
  "modernizer-agent": () => re(6, 76, 88, 18) + re(16, 54, 68, 18, 1) + re(28, 32, 44, 18) + re(40, 10, 20, 18, 1),
  "dc-sam": () => ci(27, 27, 20) + st("M73 9a18 18 0 1 0 .1 0") + [0, 1, 2, 3, 4].map(i => re(8 + i * 9, 73 - [8, 15, 18, 15, 8][i], 4, 2 * [8, 15, 18, 15, 8][i])).join("") + ci(73, 73, 20, 1),
  "email-summarizer": () => re(6, 22, 88, 58) + `<path d="m6 22 44 34 44-34" fill="none" stroke="var(--c)" stroke-width="6"/>` + ci(86, 22, 14, 1),
  bayaan: () => [18, 44, 80, 56, 92, 40, 66, 24].map((h, i) => re(3 + i * 12.5, 50 - h / 2, 7, h, i % 3 == 1)).join(""),
  echolens: () => ci(42, 42, 38) + `<circle cx="42" cy="42" r="28" fill="var(--c)"/>` + ci(42, 42, 19, 1) + `<circle cx="42" cy="42" r="9" fill="var(--c)"/>` + st("M70 70 94 94", 12),
  "payment-reconciliation": () => `<circle cx="35" cy="50" r="27" fill="none" stroke="currentColor" stroke-width="10"/><circle cx="65" cy="50" r="27" fill="none" stroke="var(--a)" stroke-width="10"/>`,
  "kintsugi-search-engine": () => `<path d="M6 30h88c0 32-20 50-44 50S6 62 6 30z" fill="currentColor"/><path d="m36 30 10 16-8 12 12 22M46 46l22-4 8 14M68 42l4-12" fill="none" stroke="var(--a)" stroke-width="4"/>` + re(34, 80, 32, 7),
  cobot: () => [0, 1, 2].map(i => ci(20 + i * 30, 18, 11, i == 1) + `<path d="M${6 + i * 30} 52a14 18 0 0 1 28 0z" fill="${i == 1 ? "var(--a)" : "currentColor"}"/>`).join("") + st("m28 76 14 14 32-24", 8),
  touristguardian: () => `<path d="M50 4c20 0 33 14 33 32 0 24-33 60-33 60S17 60 17 36C17 18 30 4 50 4z" fill="currentColor"/>` + ci(50, 36, 14, 1),
  "one-shelf": () => re(14, 32, 72, 62) + st("M34 44V24a16 16 0 0 1 32 0v20", 6) + ci(34, 46, 4, 1) + ci(66, 46, 4, 1),
  kairos: () => re(18, 4, 64, 8) + re(18, 88, 64, 8) + `<path d="M24 14h52c0 22-20 26-20 36s20 14 20 36H24c0-22 20-26 20-36S24 36 24 14z" fill="currentColor"/><path d="M34 84c2-10 16-12 16-18 0 6 14 8 16 18zM36 30h28c-4 8-14 11-14 18 0-7-10-10-14-18z" fill="var(--a)"/>`,
  "youth-competency-graph": () => st("M12 88 34 62 58 70 66 36 90 12M34 62 26 28M66 36 26 28") + [[12, 88], [34, 62, 1], [58, 70], [66, 36], [90, 12, 1], [26, 28]].map(q => ci(q[0], q[1], 8, q[2])).join(""),
  verdantia: () => `<path d="M50 4C88 24 88 66 50 84 12 66 12 24 50 4z" fill="currentColor"/><path d="M50 20v76M50 40 34 30M50 40l16-10M50 58 32 48M50 58l18-10" fill="none" stroke="var(--a)" stroke-width="4"/>`,
  "smart-helmet": () => `<path d="M8 62C8 30 28 14 52 14s42 18 42 46v10H60l-8 14H20C12 84 8 74 8 62z" fill="currentColor"/><path d="M50 40h44v18H56c-5 0-8-4-8-9s0-9 2-9z" fill="var(--a)"/>`,
  "offline-appliance-command-parsing": () => ci(50, 50, 44) + `<circle cx="50" cy="50" r="30" fill="var(--c)"/><rect x="45" y="14" width="10" height="36" rx="5" fill="var(--a)"/>`,
};
