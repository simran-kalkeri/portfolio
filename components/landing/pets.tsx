"use client";
// The pets react when clicked, and when the hero terminal talks to them.
// Anything can call petReact("cat" | "slime" | "bug" | "gear", "text") to make one react.
import { useEffect } from "react";

export type Pet = "cat" | "slime" | "bug" | "gear";
// The hero's pets, and the pet corner in a project page's project file.
const SEL: Record<Pet, string> = { cat: ".hd-scene .hd-cat, .pp-pets .pp-cat", slime: ".hd-scene .hd-slime, .pp-pets .pp-slime", bug: ".rm-bug, .pp-pets .pp-bug", gear: ".hd-scene .hd-gear.g1" };
const LINES: Record<Pet, string[]> = {
  cat: ["meow", "purr…", "mrrp?", "*stretches*"],
  slime: ["blub!", "boing", "squish"],
  bug: ["nom!", "wheee", "more dots?"],
  gear: ["click-clack", "whirr"],
};
const MOVES: Record<Pet, Keyframe[]> = {
  cat: [{ translate: "0 0" }, { translate: "0 -14px" }, { translate: "0 -14px" }, { translate: "0 0" }],
  slime: [{ translate: "0 0", scale: "1 1" }, { translate: "0 0", scale: "1.3 .7" }, { translate: "0 -30px", scale: ".8 1.25" }, { translate: "0 0", scale: "1 1" }],
  bug: [],
  gear: [{ rotate: "0deg" }, { rotate: "360deg" }],
};

export function petReact(pet: Pet, text?: string) { window.dispatchEvent(new CustomEvent("pet-react", { detail: { pet, text } })); }

function say(el: Element, text: string) {
  const r = el.getBoundingClientRect(), b = document.createElement("span");
  b.className = "pet-bubble"; b.textContent = text;
  b.style.left = Math.round(Math.max(50, Math.min(innerWidth - 50, r.left + r.width / 2)) + scrollX) + "px"; b.style.top = Math.round(r.top + scrollY - 8) + "px";
  document.body.appendChild(b); setTimeout(() => b.remove(), 1800);
}

export function PetReactions() {
  useEffect(() => {
    const busy = new WeakSet<Element>();
    const react = (pet: Pet, text?: string, only?: Element) => {
      const els = only ? [only] : [...document.querySelectorAll(SEL[pet])];
      for (const el of els) {
        if (busy.has(el)) continue;
        busy.add(el); setTimeout(() => busy.delete(el), 700);
        const lines = LINES[pet]; say(el, text ?? lines[Math.floor(Math.random() * lines.length)]);
        if (pet === "bug" && !el.classList.contains("rm-bug")) el.animate([{ rotate: "0deg" }, { rotate: "360deg" }], { duration: 800, easing: "steps(8)" });
        else if (pet === "bug") window.dispatchEvent(new CustomEvent("roamer-spin", { detail: { i: only ? Number((el as HTMLElement).dataset.i) : undefined } }));
        else el.animate(MOVES[pet], { duration: pet === "gear" ? 900 : 600, easing: "steps(4)" });
      }
    };
    const onEvt = (e: Event) => { const d = (e as CustomEvent).detail; react(d.pet, d.text); };
    const onClick = (e: MouseEvent) => {
      const t = e.target as Element;
      (Object.keys(SEL) as Pet[]).forEach((p) => { const hit = t.closest(SEL[p]); if (hit) react(p, undefined, hit); });
    };
    window.addEventListener("pet-react", onEvt); document.addEventListener("click", onClick);
    return () => { window.removeEventListener("pet-react", onEvt); document.removeEventListener("click", onClick); };
  }, []);
  return null;
}
