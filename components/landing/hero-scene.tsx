"use client";
// The landing hero: a terminal on a faint grid, with pixel pets and props around it,
// and three dot-eating bugs that roam the whole hero.
import { Sprite, CAT, SLIME, GEAR, PLANT, LAPTOP } from "./sprites";
import { Terminal } from "./terminal";
import { Roamer } from "./roamer";
import { PetReactions } from "./pets";
import type { Project } from "../../lib/portfolio-data";

const ROAM_AVOID = ["#hero-title", ".hero .lede"];

/** Goes inside the hero <section>: the bugs roam all of it. */
export function HeroCritters({ host }: { host: React.RefObject<HTMLElement | null> }) {
  return <><Roamer host={host} target=".hd-scene .hb-term" avoid={ROAM_AVOID} /><PetReactions /></>;
}

export function HeroScene({ openProject, askGuide }: { openProject: (p: Project) => void; askGuide: (q?: string) => void }) {
  return <div className="hd-scene">
    <div className="hd-gridlines" aria-hidden="true" />
    <div className="hd-frame"><Terminal openProject={openProject} askGuide={askGuide} /></div>
    <div className="hd-art">
      <Sprite frames={GEAR} className="hd-gear g1" scale={5} /><Sprite frames={GEAR} className="hd-gear g2" scale={3} />
      <Sprite frames={LAPTOP} className="hd-laptop" scale={4} />
      <i className="hd-diamond d1" /><i className="hd-diamond d2" /><i className="hd-diamond d3" />
      <Sprite frames={CAT} className="hd-cat" scale={4} />
      <Sprite frames={PLANT} className="hd-plant" scale={4} />
      <Sprite frames={SLIME} className="hd-slime" scale={3} />
    </div>
  </div>;
}
