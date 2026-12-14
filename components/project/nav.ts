// Project pages live at ?project=<slug> on the same page, so they also work on GitHub Pages.
// Moving between the home page and a project page plays a short pixel wipe.
const reduce = () => matchMedia("(prefers-reduced-motion: reduce)").matches;

function wipe(): Promise<void> {
  if (reduce()) return Promise.resolve();
  const o = document.createElement("div"); o.className = "px-wipe"; o.setAttribute("aria-hidden", "true");
  const cols = 16, rows = 10;
  for (let i = 0; i < cols * rows; i++) { const b = document.createElement("i"); b.style.animationDelay = ((i % cols) * 14 + Math.random() * 60) + "ms"; o.appendChild(b); }
  document.body.appendChild(o);
  return new Promise((r) => setTimeout(r, 420));
}
function unwipe() {
  const o = document.querySelector(".px-wipe"); if (!o) return;
  o.classList.add("is-out"); setTimeout(() => o.remove(), 480);
}

async function go(slug: string | null, after: () => void) {
  await wipe();
  const u = new URL(location.href); u.hash = "";
  if (slug) u.searchParams.set("project", slug); else u.searchParams.delete("project");
  history.pushState(null, "", u);
  window.dispatchEvent(new Event("app-navigate"));
  requestAnimationFrame(() => requestAnimationFrame(() => { after(); unwipe(); }));
}
export const openProjectPage = (slug: string) => go(slug, () => scrollTo({ top: 0, behavior: "instant" }));
export const backToProjects = () => {
  try { sessionStorage.setItem("shelf-return", "1"); } catch { /* storage off */ }
  return go(null, () => document.getElementById("work")?.scrollIntoView({ behavior: "instant" }));
};

/** The project slug in the address, or null on the home page. Read after mount, so server and client markup match. */
export function currentProjectSlug(): string | null {
  return typeof location === "undefined" ? null : new URLSearchParams(location.search).get("project");
}
