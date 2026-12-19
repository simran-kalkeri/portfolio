"use client";
// Mini Simran: waves hello on load, then strolls along the path, following the mouse if there is one.
// Click to make her jump and say something else. Art: scripts/make-landing-art.py.
import { useEffect, useRef, useState } from "react";

const LINES = ["hi! i’m simran", "data in, ideas out", "curious by default", "say hi, i don’t byte", "scroll down, it’s all real"];

// Frame numbers in the sprite sheet.
const STAND = 0, BLINK = 1, WAVE = [2, 3, 2, 5, 4, 3, 2, 5], TURN = [6, 7], WALK = 8, WALK_FRAMES = 8, JUMP = 16;
const TICK = 100; // ms per frame

export function MiniSimran({ host }: { host: React.RefObject<HTMLElement | null> }) {
  const box = useRef<HTMLDivElement>(null);
  const body = useRef<HTMLSpanElement>(null);
  const jump = useRef<() => void>(() => {});
  const [line, setLine] = useState(0);

  useEffect(() => {
    const hero = host.current, el = box.current, art = body.current;
    if (!hero || !el || !art) return;
    const show = (frame: number, left = false) => { art.style.setProperty("--frame", String(frame)); art.style.scale = left ? "-1 1" : "1 1"; };
    if (matchMedia("(prefers-reduced-motion: reduce)").matches) { show(WAVE[0]); return; }

    let x = 0, target = 0, left = false, tick = 0, turn = 0, waveFor = 32, rest = 0, air = 0, visible = true, stops = 0;
    // Keeps her on screen, and clear of the chat button on the right.
    const reach = () => Math.max(30, Math.min(hero.clientWidth / 2 - (hero.clientWidth > 900 ? 280 : 70), 460));
    const clamp = (v: number) => Math.max(-reach(), Math.min(reach(), v));

    const step = () => {
      if (!visible || document.hidden) return;
      tick++;
      if (air > 0) { air--; show(air > 1 ? JUMP : STAND); art.style.translate = `0 ${[0, -10, -24, -30, -24, -10][air] ?? 0}px`; return; }
      if (waveFor > 0) { waveFor--; show(WAVE[tick % WAVE.length]); return; }
      const gap = target - x;
      if (Math.abs(gap) > 8) {
        left = gap < 0;
        if (turn < TURN.length) { show(TURN[turn++], left); return; }
        x += Math.sign(gap) * Math.min(Math.abs(gap), 8);
        el.style.setProperty("--x", Math.round(x) + "px");
        show(WALK + (tick % WALK_FRAMES), left);
        rest = 25 + Math.random() * 40;
        return;
      }
      if (turn > 0) {
        show(TURN[--turn], left);
        if (turn === 0 && ++stops % 2 === 0) { waveFor = 14; setLine((n) => (n + 1) % LINES.length); }
        return;
      }
      show(tick % 34 < 2 ? BLINK : STAND);
      if (--rest < 0) target = clamp((Math.random() - 0.5) * 2 * reach());
    };
    const timer = setInterval(step, TICK);

    const follow = (e: PointerEvent) => {
      if (e.pointerType !== "mouse") return;
      const r = hero.getBoundingClientRect(), at = clamp(e.clientX - r.left - r.width / 2);
      // Ignore small moves, so she is easy to click.
      if (Math.abs(at - x) > 90) { target = at; waveFor = Math.min(waveFor, 6); }
    };
    const fit = () => { x = clamp(x); target = clamp(target); el.style.setProperty("--x", Math.round(x) + "px"); };
    jump.current = () => { air = 6; target = x; rest = 40; };
    const io = new IntersectionObserver(([e]) => { visible = e.isIntersecting; });
    io.observe(el);
    hero.addEventListener("pointermove", follow);
    addEventListener("resize", fit);
    return () => { clearInterval(timer); io.disconnect(); hero.removeEventListener("pointermove", follow); removeEventListener("resize", fit); };
  }, [host]);

  return <div ref={box} className="mini">
    <span className="mini-says" aria-hidden="true">{LINES[line]}</span>
    <button type="button" aria-label="Mini Simran: click for another hello" onClick={() => { setLine((n) => (n + 1) % LINES.length); jump.current(); }}>
      <span ref={body} className="mini-body" />
    </button>
  </div>;
}
