"use client";
// The things that live on the shelves: the lamp, the window, the tea, the cat, the plant and the clock.
import { useEffect, useRef, useState, useSyncExternalStore } from "react";
import { lampIsOn, onLamp, toggleLamp } from "../../lib/lamp";
import { CAT, CLOCK, LAMP, MOTH, MUG, PLANT, PRINT_BOOK, PRINT_QUILL, WINDOW } from "./room-art";

const svg = (markup: string) => ({ dangerouslySetInnerHTML: { __html: markup } });

export const useLamp = () => useSyncExternalStore(onLamp, lampIsOn, () => false);

/** The light and dark switch. At night its glow falls on the wall around it. */
export function Lamp() {
  const on = useLamp(), ref = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    const place = () => {
      const r = ref.current?.getBoundingClientRect(), room = document.getElementById("room"); if (!r || !room) return;
      room.style.setProperty("--lx", r.left + r.width / 2 + "px"); room.style.setProperty("--ly", r.top + scrollY + r.height * .55 + "px");
    };
    place(); void document.fonts?.ready.then(place); addEventListener("resize", place);
    return () => removeEventListener("resize", place);
  }, []);
  return <button ref={ref} type="button" className="lamp" onClick={toggleLamp} aria-pressed={on} aria-label="Reading lamp: dark mode">
    <span {...svg(LAMP)} /><span className="moth" {...svg(MOTH)} />
  </button>;
}

export const Window = () => <div className="window" aria-hidden="true" {...svg(WINDOW)} />;
export const Plant = () => <div className="plant" aria-hidden="true" {...svg(PLANT)} />;

// Three sips, then the pot comes round. 418 is the real "I'm a teapot" web status code.
const SIPS = ["One more chapter.", "One more commit.", "404: tea not found."];
export function Tea() {
  const [sips, setSips] = useState(0);
  const [note, setNote] = useState("");
  const [pouring, setPouring] = useState(false);
  const cup = useRef<HTMLButtonElement>(null), timer = useRef(0);
  useEffect(() => () => clearTimeout(timer.current), []);
  function say(text: string, ms: number, then?: () => void) {
    setNote(text); clearTimeout(timer.current);
    timer.current = window.setTimeout(() => { setNote(""); then?.(); }, ms);
  }
  function drink() {
    if (pouring) return;
    if (sips === SIPS.length) { setPouring(true); say("418: I'm a teapot.", 3600, () => { setPouring(false); setSips(0); }); return; }
    cup.current?.querySelector(".sip")?.animate([{ transform: "none" }, { transform: "translate(-4px,-26px) rotate(-34deg)", offset: .35 }, { transform: "translate(-4px,-26px) rotate(-34deg)", offset: .65 }, { transform: "none" }],
      { duration: matchMedia("(prefers-reduced-motion: reduce)").matches ? 0 : 1300, easing: "ease-in-out" });
    say(SIPS[sips], 3200); setSips(sips + 1);
  }
  return <button ref={cup} type="button" className={"mug" + (note ? " says" : "") + (pouring ? " fill-up" : "")} onClick={drink}
    style={{ "--heat": 1 - sips / SIPS.length } as React.CSSProperties} aria-label={sips === SIPS.length ? "Refill the tea" : "Take a sip of tea"}>
    <span className="note" role="status">{note}</span><span {...svg(MUG)} />
  </button>;
}

/** Sleeps on a book. Wakes when clicked, watches the pointer for a while and dozes off again. */
export function Cat() {
  const [up, setUp] = useState(0);
  const ref = useRef<HTMLButtonElement>(null);
  useEffect(() => {
    if (!up) return;
    const watch = (e: PointerEvent) => {
      const el = ref.current; if (!el) return;
      const q = el.getBoundingClientRect(), dx = e.clientX - (q.left + q.width * .72), dy = e.clientY - (q.top + q.height * .5), d = Math.hypot(dx, dy) || 1;
      el.querySelector(".pup")?.setAttribute("transform", `translate(${dx / d * 3.6} ${dy / d * 3.2})`);
    };
    const nap = setTimeout(() => setUp(0), 7000); document.addEventListener("pointermove", watch);
    return () => { clearTimeout(nap); document.removeEventListener("pointermove", watch); };
  }, [up]);
  return <button ref={ref} type="button" className={"cat" + (up ? " up" : "")} onClick={() => setUp((n) => n + 1)} aria-label="Wake the cat" {...svg(CAT)} />;
}

/** Tells the visitor's real time. */
export function Clock() {
  const ref = useRef<HTMLDivElement>(null);
  useEffect(() => {
    const tick = () => {
      const now = new Date(), m = now.getMinutes(), h = now.getHours() % 12 + m / 60;
      ref.current?.querySelector(".hh")?.setAttribute("transform", `rotate(${h * 30} 60 62)`);
      ref.current?.querySelector(".mm")?.setAttribute("transform", `rotate(${m * 6} 60 62)`);
    };
    tick(); const t = setInterval(tick, 15_000); return () => clearInterval(t);
  }, []);
  return <div ref={ref} className="clock" aria-hidden="true" {...svg(CLOCK)} />;
}

const Print = ({ art }: { art: string }) => <div className="print" aria-hidden="true"><svg viewBox="0 0 100 100" {...svg(art)} /></div>;
export const Pictures = () => <div className="frames">
  <Print art={PRINT_BOOK} />
  <figure className="portrait">
    {/* eslint-disable-next-line @next/next/no-img-element -- the static build has no image optimiser */}
    <img src="assets/portrait.webp" width={480} height={600} alt="Illustrated portrait of Simran at a laptop, looking up and smiling" loading="lazy" />
    <figcaption>The author</figcaption>
  </figure>
  <Print art={PRINT_QUILL} />
</div>;
