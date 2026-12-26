// The open book: a spine, a back board, leaves that turn, and the last page. It flies off the shelf,
// opens, and goes back. Built with plain DOM and the Web Animations API, because the whole thing is one
// 3D object whose pages are rebuilt per book. Book text is escaped before it becomes markup.
import type { Book } from "../../lib/books";
import { ART, C, FACES, I, LIGHT, LOOKS, T, V } from "./looks";
import { SCRAP, paperOf } from "./scrapbook";

type Side = "L" | "R";
/** "scrap" is the big book with scrapbook pages, for projects that have them. */
export type Style = boolean | "scrap";
type Current = { book: Book; spine: HTMLElement; W: number; big: Style };
export type Reader = { open: (book: Book, spine: HTMLElement, big?: Style) => Promise<void>; shut: () => Promise<void>; turn: (d: 1 | -1) => void; current: () => Book | null; destroy: () => void };
type Parts = { desk: HTMLElement; room: HTMLElement; prev: HTMLButtonElement; next: HTMLButtonElement; onChange: (book: Book | null) => void; blocked: () => boolean };

const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/"/g, "&quot;");
const look = (b: Book) => LOOKS[b.slug] ?? [T, C, I, "cap", 1.4, "band", "top"] as const;
const art = (b: Book) => `<svg viewBox="0 0 100 100" aria-hidden="true">${(ART[b.slug] ?? ART["dc-sam"])()}</svg>`;

/** Shorter names for the narrow spines. */
const SPINE_TITLE: Record<string, string> = { "payment-reconciliation": "Payment Reconciliation", "offline-appliance-command-parsing": "Offline Appliance Commands" };

/** The printed spine, used on the shelf and again on the open book. */
export function spineMarkup(b: Book, height: number) {
  const l = look(b), foot = l[5] === "split" ? ` style="color:${l[0]};--a:${l[1]};--c:${l[2]}"` : "";
  return `<span class="face ${l[5]}" style="--c:${l[0]};--f:${l[1]};--a:${l[2]};font-size:${height / 20}px"><i></i><i></i><span class="tt"><span style="font:${FACES[l[3]]};font-size:${l[4]}em;line-height:1">${esc(SPINE_TITLE[b.slug] ?? b.title)}</span></span><span class="ic"${foot}>${art(b)}</span></span>`;
}

/** Long overviews are split over two pages, at a sentence end. */
function splitText(text: string, max: number): [string, string[]] {
  const s = text.match(/[^.!?]+(?:[.!?](?!\s|$)[^.!?]*)*[.!?]+(?:\s|$)/g) ?? [text];
  let first = s[0], i = 1;
  while (i < s.length - 1 && (first + s[i]).length < max) first += s[i++];
  return [first, s.slice(i)];
}

const WIDE: Record<keyof typeof FACES, number> = { slab: .78, lime: .88, cap: .95, abr: 1, jos: 1.02, fell: 1.15 };
const list = (items: string[], cls = "") => `<ul${cls && ` class="${cls}"`}>${items.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`;
const link = (text: string, url: string) => `<a class="go" href="${esc(url)}" target="_blank" rel="noreferrer">${text}</a>`;

/** The front cover. */
function front(b: Book) {
  const l = look(b), longest = Math.max(...b.title.split(" ").map((w) => w.length)), big = Math.min(3.3, 24 / longest * WIDE[l[3]]);
  return `<div class="cov ${l[6]}"><div class="ct" style="font:${FACES[l[3]]};font-size:${big}em;line-height:1.04">${esc(b.title)}</div><div class="m">${art(b)}</div><div class="by">Simran Kalkeri</div></div><div class="gloss"></div>`;
}
export function coverMarkup(b: Book, width: number) {
  const l = look(b);
  return `<div class="side board" style="--c:${l[0]};--f:${l[1]};--a:${l[2]};font-size:${width / 23.5}px">${front(b)}</div>`;
}

/** The bigger book: one spread says what matters, and featured projects get a second one for the detail. */
function bigBody(b: Book, picture: (w: number) => string, links: string): { body: string[]; last: string } {
  const film = b.video ? `<video src="${esc(b.video)}" controls muted loop playsinline preload="metadata" aria-label="Demo of ${esc(b.title)}"></video>` : "";
  const made = `<h4>Made with</h4><p>${esc(b.stack.join(", "))}</p>`;
  const where = `<div class="links">${links}${b.repo || b.confidential ? "" : "<p>The code is in a private repository.</p>"}</div>`;
  const stat = b.stat ? `<p class="bigstat"><strong>${esc(b.stat.value)}</strong><span>${esc(b.stat.label)}</span></p>` : "";
  const intro = `<h3 class="name" style="font-size:${Math.min(2.3, 28 / Math.max(...b.title.split(" ").map((w) => w.length)))}em">${esc(b.title)}</h3><p class="blurb lead">${esc(b.short)}</p><p class="para">${esc(b.overview)}</p>`;
  if (!b.steps) return { body: [intro + (b.confidential ? "" : where)], last: b.confidential ? `<h3>Objectives</h3>${list(b.points ?? [])}<p class="para">This is internship work at Havells, so the approach, results and code are confidential.</p>` : (film || picture(44)) + made };
  return { body: [intro + stat + where, `${film || picture(50)}<h4>How it works</h4><ol class="path">${b.steps.map((s, i) => `<li><b>${i + 1}</b>${esc(s)}</li>`).join("")}</ol>`, `<h3>${b.pointsTitle}</h3>${list(b.points ?? [])}`], last: made.replace(/h4/g, "h3").replace(/<p>.*<\/p>/, list(b.stack, "two")) + picture(34) };
}

/** The printed pages: right and left sides alternate, the first is the front cover and the last stays on the back board. */
function pages(b: Book, W: number, H: number, big: Style): { markup: string; leaves: number; dark: string } {
  const l = look(b), dark = [l[0], l[1]].find((c) => !LIGHT.includes(c)) ?? V, accent = l[0] === dark ? l[2] : l[0];
  const size = `style="font-size:${Math.min(W, H / 1.52) / 23.5}px"`, print = `style="font-size:${W > 450 ? W / 32 : W / 23.5}px"`, onPaper = `--a:${accent};--c:#fffaf0`;
  const picture = (w: number) => `<div style="width:${w}%;margin:8% auto;color:${dark};${onPaper}">${art(b)}</div>`;
  const madeWith = `<h3>Made with</h3>${list(b.stack, b.stack.length > 6 ? "two" : "")}`;
  const [first, rest] = !b.points && b.overview.length > 420 ? splitText(b.overview, 420) : [b.overview, []];

  let body: string[] = [];
  body.push(`<h3>${b.confidential ? "The problem" : "What it is"}</h3><p class="drop">${esc(first.trim())}</p>`);
  body.push(`${b.video ? `<video src="${esc(b.video)}" controls muted loop playsinline preload="metadata" aria-label="Demo of ${esc(b.title)}"></video><p class="cap">${esc(b.title)} in 30 seconds</p>` : picture(70)}<p class="blurb">${esc(b.short)}</p>`);
  if (b.steps) {
    body.push(`<h3>How it works</h3><ol class="steps">${b.steps.map((s, i) => `<li><b>${i + 1}</b>${esc(s)}</li>`).join("")}</ol>`);
    body.push(b.stat ? `<p class="stat" style="font-size:${Math.min(5.4, 27 / b.stat.value.length)}em">${esc(b.stat.value)}</p><p class="blurb">${esc(b.stat.label)}</p>${picture(34)}` : picture(70));
  }
  const extra = b.points || rest.length > 0;
  if (b.points) body.push(`<h3>${b.pointsTitle}</h3>${list(b.points)}`);
  else if (rest.length) body.push(`<h3>How it goes</h3>${rest.map((x) => `<p class="para">${esc(x)}</p>`).join("")}`);
  else body.push(madeWith);
  const links = [b.live && link("Open the live site", b.live), b.repo && link("See the code", b.repo)].filter(Boolean).join("");
  let last = b.confidential ? `${picture(46)}<p>This is internship work at Havells, so the approach, results and code are confidential.</p>`
    : `${extra ? madeWith : picture(46)}<div class="links">${links}${b.repo ? "" : "<p>The code is in a private repository.</p>"}</div>`;

  const scrap = big === "scrap" ? SCRAP[b.slug]?.(b) : undefined, kind = scrap ? `pg big scrap ${paperOf(b.slug)}` : big ? "pg big" : "pg";
  if (scrap) { body = scrap.slice(0, 3); last = scrap[3]; } else if (big) ({ body, last } = bigBody(b, picture, links));

  const page = (html: string, n: number) => `<p class="run">${esc(b.title)}</p>${html}<span class="no">${n}</span>`;
  const endpaper = `<div class="tile">${Array(35).fill(art(b)).join("")}</div><div class="plate">This book belongs to<b>Simran Kalkeri</b></div>`;
  const title = `<div><h3>${esc(b.title)}</h3><p style="margin-top:1em">${esc(b.short)}</p></div><div class="m" style="${onPaper}">${art(b)}</div><p>Simran Kalkeri${b.tag ? "<br>" + esc(b.tag) : ""}</p>`;

  const sides = [[front(b), "board"], [endpaper, "board end"], [title, "pg title"], ...body.map((html, i) => [page(html, i + 2), kind])];
  let markup = `<div class="side ${kind} last" ${print}>${page(last, body.length + 2)}</div>`;
  for (let i = 0; i < sides.length; i += 2) markup += `<div class="leaf"><div class="side ${sides[i][1]}" ${i > 2 ? print : size}>${sides[i][0]}</div><div class="side b ${sides[i + 1][1]}" ${i > 0 ? print : size}>${sides[i + 1][0]}</div></div>`;
  return { markup, dark, leaves: sides.length / 2 };
}

/** Stops the page scrolling behind the book, keeping the scrollbar's width so nothing shifts sideways. */
export function lockScroll(on: boolean) {
  document.body.style.paddingRight = on ? innerWidth - document.documentElement.clientWidth + "px" : "";
  document.documentElement.style.overflow = on ? "hidden" : "";
}

export function createReader({ desk, room, prev, next, onChange, blocked }: Parts): Reader {
  const vol = desk.querySelector<HTMLElement>(".vol")!;
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const phone = () => innerWidth <= 760;
  const wait = (ms: number) => new Promise<void>((r) => setTimeout(r, still ? 0 : ms));
  let cur: Current | null = null, flips = 0, side: Side = "R", leaves = 3, busy = false, closeAfter = false, closing = false;

  const at = (x: number, y: number, s: number, turn: number, z = 0) => `translate3d(${x}px,${y}px,${z}px) rotateY(${turn}deg) scale3d(${s},${s},${s})`;
  /** Phones show one page at a time, so the open book slides to whichever side is being read. */
  const rest = () => at(phone() ? (side === "R" ? -cur!.W / 2 : cur!.W / 2) : 0, 0, 1, 0);
  function move(to: string, ms: number, easing = "cubic-bezier(.4,0,.2,1)") {
    const from = vol.style.transform; vol.style.transform = to;
    return Promise.race([vol.animate([{ transform: from }, { transform: to }], { duration: still ? 1 : ms, easing }).finished, wait(ms + 400)]).catch(() => undefined);
  }

  function pageSize(big: Style) {
    if (phone()) { const W = Math.min(innerWidth - 34, 400); return { W, H: Math.min(W * (big ? 1.85 : 1.52), innerHeight - (big ? 130 : 170)) }; }
    if (big) return { H: Math.min(innerHeight - 110, 760), W: Math.min(640, (innerWidth - (innerWidth >= 1200 ? 200 : 70)) / 2) }; // wide screens keep room for the arrows
    const H = Math.min(innerHeight * .8, 640); return { H, W: Math.min(H * .7, (innerWidth - 90) / 2) };
  }

  function build(book: Book, spine: HTMLElement, big: Style) {
    const { W, H } = pageSize(big), q = spine.getBoundingClientRect(), scale = q.height / H, thick = q.width / scale, l = look(book);
    const p = pages(book, W, H, big); leaves = p.leaves;
    desk.style.setProperty("--w", W + "px");
    vol.style.cssText = `width:${W}px;height:${H}px;margin-top:${-H / 2}px;--c:${l[0]};--f:${l[1]};--a:${l[2]};--k:${p.dark};--kf:${C}`;
    vol.innerHTML = `<div class="board" style="inset:0;transform:translateZ(${-thick}px)"></div>
      <div class="back" style="width:${thick}px;height:${H}px"><div>${spineMarkup(book, H)}</div></div>
      <div class="edge" style="right:${W * .016}px;width:${thick}px"></div>${p.markup}`;
    // Long text: step the page's type size down until it clears the page number.
    vol.querySelectorAll<HTMLElement>(".pg").forEach((pg) => {
      const no = pg.querySelector<HTMLElement>(".no"), end = [...pg.children].filter((c) => c !== no).pop() as HTMLElement, limit = pg.clientHeight * (no ? .915 : .96);
      for (let i = 0; i < 16 && end.offsetTop + end.offsetHeight > limit; i++) pg.style.fontSize = parseFloat(pg.style.fontSize) * .97 + "px";
    });
    return { W, home: homeOf(spine, H), q, scale };
  }
  /** Where the closed book sits on the shelf, seen from its spine. */
  function homeOf(spine: HTMLElement, H: number) {
    const q = spine.getBoundingClientRect();
    return at(q.right - innerWidth / 2, q.top + q.height / 2 - (innerHeight / 2 - 26), q.height / H, 90);
  }

  function show(f: number, s: Side) {
    flips = f; side = s;
    const one = phone(), leaf = [...vol.querySelectorAll<HTMLElement>(".leaf")];
    leaf.forEach((l, i) => {
      const on = i < f;
      l.style.transitionDelay = still ? "0s" : (on ? i : leaves - 1 - i) * .13 + "s";
      l.style.transform = `translateZ(${on ? i + 1 : leaves + 1 - i}px) rotateY(${on ? -180 : 0}deg)`;
      // Only the pages being read can be reached with the keyboard or a screen reader.
      (l.children[0] as HTMLElement).inert = !(i === f && (!one || s === "R"));
      (l.children[1] as HTMLElement).inert = !(i === f - 1 && (!one || s === "L"));
    });
    vol.querySelector<HTMLElement>(".last")!.inert = !(f === leaves && (!one || s === "R"));
    prev.disabled = f <= 1 && (!one || s === "R"); next.disabled = f >= leaves && (!one || s === "R");
    const v = vol.querySelector("video");
    if (v) { if (!v.closest("[inert]")) { if (!still) v.play().catch(() => undefined); } else v.pause(); }
  }

  async function open(book: Book, spine: HTMLElement, big: Style = false) {
    if (busy || cur) return;
    busy = true; desk.hidden = false; desk.setAttribute("aria-label", book.title);
    const { W, home, q, scale } = build(book, spine, big);
    cur = { book, spine, W, big }; spine.toggleAttribute("data-out", true);
    vol.style.transform = home; show(0, "R");
    void desk.offsetWidth; desk.classList.add("on"); lockScroll(true); room.inert = true; onChange(book);
    const x = q.right - innerWidth / 2, y = q.top + q.height / 2 - (innerHeight / 2 - 26);
    await move(at(x, y - q.height * .28, scale * 1.04, 90, 60), 260, "ease-out");
    await move(at(-W / 2, 0, 1, 0), 820); await wait(450);
    show(2, phone() ? "L" : "R"); void move(rest(), 950); await wait(1000);
    desk.classList.add("ready"); (next.disabled ? prev.nextElementSibling as HTMLElement : next).focus({ preventScroll: true }); busy = false;
    if (closeAfter) { closeAfter = false; await shut(); }
  }

  async function shut() {
    // Asked to close while still opening: close as soon as it is open.
    if (busy) { closeAfter = !closing && !!cur; return; }
    if (!cur) return;
    busy = closing = true; desk.classList.remove("ready");
    const { spine, W } = cur;
    show(0, "R"); await move(at(-W / 2, 0, 1, 0), 950); await wait(250);
    desk.classList.remove("on"); await move(homeOf(spine, vol.offsetHeight), 760);
    spine.removeAttribute("data-out"); desk.hidden = true; vol.innerHTML = "";
    lockScroll(false); room.inert = false; cur = null; busy = closing = false;
    onChange(null); spine.focus({ preventScroll: true });
  }

  function turn(d: 1 | -1) {
    if (busy || !cur) return;
    let f = flips, s = side;
    if (!phone()) f += d;
    else if (d > 0) { if (s === "L") s = "R"; else { f++; s = "L"; } }
    else if (s === "L") { f--; s = "R"; } else if (f > 1) s = "L"; else return;
    if (f < 1 || f > leaves) return;
    show(f, s); void move(rest(), 700);
    if (next.disabled && document.activeElement === document.body) prev.focus(); else if (prev.disabled && document.activeElement === document.body) next.focus();
  }

  const keys = (e: KeyboardEvent) => {
    if (!cur || blocked() || (e.target as HTMLElement).tagName === "VIDEO") return;
    if (e.key === "Escape") void shut(); else if (e.key === "ArrowRight") turn(1); else if (e.key === "ArrowLeft") turn(-1);
  };
  const click = (e: MouseEvent) => { if (e.target === desk) void shut(); };
  let touch = NaN;
  const down = (e: TouchEvent) => { touch = (e.target as HTMLElement).tagName === "VIDEO" ? NaN : e.touches[0].clientX; }; // dragging the film's own bar is not a page turn
  const up = (e: TouchEvent) => { const d = e.changedTouches[0].clientX - touch; if (Math.abs(d) > 50) turn(d < 0 ? 1 : -1); };
  let width = innerWidth, timer = 0;
  // Turning a phone or resizing the window rebuilds the book at the same page.
  const resize = () => { clearTimeout(timer); timer = window.setTimeout(() => {
    if (!cur || busy || innerWidth === width) { width = innerWidth; return; }
    width = innerWidth; cur.spine = room.querySelector<HTMLElement>(`[data-slug="${cur.book.slug}"]`) ?? cur.spine; cur.spine.toggleAttribute("data-out", true);
    cur.W = build(cur.book, cur.spine, cur.big).W; show(flips, side); vol.style.transform = rest();
  }, 200); };
  addEventListener("keydown", keys); addEventListener("resize", resize);
  desk.addEventListener("click", click); desk.addEventListener("touchstart", down, { passive: true }); desk.addEventListener("touchend", up);

  return { open, shut, turn, current: () => cur?.book ?? null, destroy() {
    removeEventListener("keydown", keys); removeEventListener("resize", resize); clearTimeout(timer);
    desk.removeEventListener("click", click); desk.removeEventListener("touchstart", down); desk.removeEventListener("touchend", up);
    lockScroll(false); room.inert = false;
  } };
}
