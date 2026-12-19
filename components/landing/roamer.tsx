"use client";
// Three dot-eating bugs wander the hero freely. Pellets are scattered in the open
// space; it steers towards one in a curve (with a little wobble), eats it, and a new pellet appears somewhere
// else. It slides around the terminal and the intro text instead of walking over them, and never resets.
import { useEffect, useRef } from "react";
import { Sprite, BUG } from "./sprites";

type Box = { l: number; t: number; r: number; b: number };
const TURN = 2.6, PELLETS = 14, REGROW = 2500, PAD = 18;
// each bug has its own colour, pace and wobble so they don't move in step
const BUGS = [{ speed: 75, wob: 700 }, { speed: 62, wob: 950 }, { speed: 88, wob: 560 }];
type Goal = { x: number; y: number; el?: HTMLElement };
type Bug = { el: HTMLElement; x: number; y: number; a: number; goal: Goal | null; since: number; best: number; spinUntil: number; speed: number; wob: number };

export function Roamer({ host, target, avoid }: { host: React.RefObject<HTMLElement | null>; target: string; avoid: string[] }) {
  const layer = useRef<HTMLDivElement>(null);

  useEffect(() => {
    const root = host.current, lay = layer.current;
    if (!root || !lay) return;
    const bugs: Bug[] = [...lay.querySelectorAll<HTMLElement>(".rm-bug")].map((el, i) =>
      ({ el, x: 0, y: 0, a: i * 2, goal: null, since: 0, best: Infinity, spinUntil: 0, ...BUGS[i] }));
    const reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    let W = 0, H = 0, blocks: Box[] = [], split: Box | null = null;
    let raf = 0, last = 0;
    const pellets: { el: HTMLElement; x: number; y: number; on: boolean; snack?: boolean }[] = [];

    const rel = (r: DOMRect): Box => { const R = root.getBoundingClientRect();
      return { l: r.left - R.left - PAD, t: r.top - R.top - PAD, r: r.right - R.left + PAD, b: r.bottom - R.top + PAD }; };
    const inside = (px: number, py: number) => blocks.some((k) => px > k.l && px < k.r && py > k.t && py < k.b);
    // On a phone the terminal spans the width, so the space above and below it are not connected.
    const side = (py: number) => (split ? (py < split.t ? 0 : 1) : 0);
    const spot = (sameAs?: number) => {
      for (let i = 0; i < 80; i++) {
        const px = 20 + Math.random() * (W - 40), py = 30 + Math.random() * (H - 70);
        if (!inside(px, py) && (sameAs === undefined || side(py) === sameAs)) return { x: px, y: py };
      }
      return { x: W / 2, y: H - 40 };
    };

    const measure = () => {
      const R = root.getBoundingClientRect(); W = R.width; H = R.height;
      const T = document.querySelector(target)?.getBoundingClientRect();
      blocks = [...(T ? [T] : []), ...avoid.flatMap((s) => [...document.querySelectorAll(s)].map((e) => e.getBoundingClientRect()))].map(rel);
      split = T && T.width > R.width - 80 ? rel(T) : null;
      for (const b of bugs) if (!b.y || inside(b.x, b.y)) { const p = spot(split ? 1 : undefined); b.x = p.x; b.y = p.y; }
      pellets.filter((p) => !p.snack).forEach((p) => { const s = spot(); p.x = s.x; p.y = s.y; place(p); });
    };
    const place = (p: typeof pellets[number]) => { p.el.style.left = Math.round(p.x) + "px"; p.el.style.top = Math.round(p.y) + "px"; p.el.classList.toggle("is-eaten", !p.on); };

    for (let i = 0; i < PELLETS; i++) { const el = document.createElement("i"); el.className = "rm-dot"; lay.appendChild(el); pellets.push({ el, x: 0, y: 0, on: true }); }
    measure();

    const choose = (B: Bug) => {
      const { x, y } = B, mine = side(y);
      // skip pellets another bug is already heading for
      const taken = new Set(bugs.filter((o) => o !== B).map((o) => o.goal?.el));
      const open = pellets.filter((p) => p.on && side(p.y) === mine && !taken.has(p.el));
      // mostly the nearest pellet, sometimes a random one or a random spot, so the route keeps changing
      if (open.length && Math.random() < 0.8) {
        open.sort((p, q) => Math.hypot(p.x - x, p.y - y) - Math.hypot(q.x - x, q.y - y));
        const p = open[Math.random() < 0.7 ? 0 : Math.floor(Math.random() * open.length)];
        B.goal = { x: p.x, y: p.y, el: p.el };
      } else B.goal = spot(mine);
      B.since = 0; B.best = Infinity;
    };
    const draw = (B: Bug, rot: string) => { B.el.style.transform = `translate(${Math.round(B.x / 3) * 3 - 16}px, ${Math.round(B.y / 3) * 3 - 18}px) ${rot}`; };

    const step = (B: Bug, now: number, dt: number) => {
      if (now < B.spinUntil) { draw(B, `rotate(${Math.round(((B.spinUntil - now) / 800) * 8) * 45}deg)`); return; } // a happy spin when clicked or fed
      if (!B.goal) choose(B);
      const g = B.goal!; let { x, y, a } = B;
      // steer towards the goal, with a slow wobble so the path curls
      const want = Math.atan2(g.y - y, g.x - x) + Math.sin(now / B.wob) * 0.5;
      let d = want - a; d = Math.atan2(Math.sin(d), Math.cos(d));
      a += Math.max(-TURN * dt, Math.min(TURN * dt, d));
      // keep a little distance from the other bugs
      for (const o of bugs) if (o !== B && Math.hypot(o.x - x, o.y - y) < 34) a += 0.08 * Math.sign(Math.sin(Math.atan2(o.y - y, o.x - x) - a)) * -1;
      let nx = x + Math.cos(a) * B.speed * dt, ny = y + Math.sin(a) * B.speed * dt;
      // slide along anything in the way instead of walking over it
      if (inside(nx, ny)) { if (!inside(nx, y)) ny = y; else if (!inside(x, ny)) nx = x; else { nx = x; ny = y; a += 1.2; } }
      nx = Math.max(16, Math.min(W - 16, nx)); ny = Math.max(20, Math.min(H - 24, ny));
      if (inside(nx, ny)) { nx = x; ny = y; a += 1.2; } // clamped into the text: stay put and turn away
      x = nx; y = ny; B.x = x; B.y = y; B.a = a;

      const dist = Math.hypot(g.x - x, g.y - y);
      if (dist < 10) {
        const p = pellets.find((q) => q.el === g.el);
        if (p?.snack) { p.el.remove(); pellets.splice(pellets.indexOf(p), 1); }
        else if (p) { p.on = false; place(p); setTimeout(() => { const s = spot(); p.x = s.x; p.y = s.y; p.on = true; place(p); }, REGROW); }
        B.goal = null;
        for (const o of bugs) if (o.goal?.el && o.goal.el === g.el) o.goal = null; // someone else got there first
      } else { // give up on a goal it can't reach (stuck behind a corner)
        B.since += dt; if (dist < B.best - 4) { B.best = dist; B.since = 0; } if (B.since > 1.6) B.goal = spot(side(y));
      }
      // face the way it moves in 45° steps, flipped when heading left so it stays upright
      const deg = Math.round(a / (Math.PI / 4)) * 45, left = Math.cos(a) < -0.01;
      draw(B, `rotate(${deg}deg)${left ? " scaleY(-1)" : ""}`);
    };
    const frame = (now: number) => {
      const dt = Math.min(0.05, (now - last) / 1000 || 0); last = now;
      for (const B of bugs) step(B, now, dt);
      raf = requestAnimationFrame(frame);
    };

    const ro = new ResizeObserver(() => measure()); ro.observe(root);
    // spin one bug (clicked) or all of them (from the terminal)
    const onSpin = (e: Event) => { const i = (e as CustomEvent).detail?.i; bugs.forEach((B, n) => { if (i === undefined || i === n) B.spinUntil = performance.now() + 800; }); };
    // "feed bug": a few extra pellets around it, which disappear once eaten
    const onFeed = () => bugs.forEach((B) => { for (let i = 0; i < 4; i++) { const ang = (i / 4) * Math.PI * 2 + 0.4, px = B.x + Math.cos(ang) * 60, py = B.y + Math.sin(ang) * 45;
      if (inside(px, py) || px < 16 || px > W - 16 || py < 20 || py > H - 24) continue;
      const el = document.createElement("i"); el.className = "rm-dot is-snack"; el.style.left = Math.round(px) + "px"; el.style.top = Math.round(py) + "px"; lay.appendChild(el);
      const p = { el, x: px, y: py, on: true, snack: true }; pellets.push(p); } B.goal = null; });
    window.addEventListener("roamer-spin", onSpin); window.addEventListener("roamer-feed", onFeed);
    const start = () => { cancelAnimationFrame(raf); raf = requestAnimationFrame((n) => { last = n; frame(n); }); };
    if (reduce) bugs.forEach((B) => draw(B, ""));
    const io = new IntersectionObserver(([e]) => { cancelAnimationFrame(raf); if (e.isIntersecting && !reduce) start(); });
    io.observe(root);
    return () => { window.removeEventListener("roamer-spin", onSpin); window.removeEventListener("roamer-feed", onFeed); cancelAnimationFrame(raf); ro.disconnect(); io.disconnect(); pellets.forEach((p) => p.el.remove()); };
  }, [host, target, avoid]);

  return <div className="rm-layer" ref={layer} aria-hidden="true">
    {BUGS.map((_, i) => <div key={i} className={"rm-bug b" + i} data-i={i}><Sprite frames={BUG} className="rm-sprite" scale={3} /></div>)}
  </div>;
}
