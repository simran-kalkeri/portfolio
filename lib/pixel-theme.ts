// Pixel theme: pixel-art illustrations, a stepped hero edge, and two colour modes.
//   light -> "forest" (Forest Quest palette)
//   dark  -> "matrix" (Matrix palette, with binary rain behind the whole site)
// Styles live in app/pixel-theme.css, scoped to html.theme-pixel[data-palette=...].

export type ThemeMode = "light" | "dark";

const STORAGE_KEY = "simran-theme";
const PIXEL = 7; // one art pixel = this many source pixels
const LEVELS = 6; // colour levels per channel for full-colour art

type Palette = { id: "forest" | "matrix"; art?: string[] };
// art: when set, the illustrations are recoloured into these shades (dark to light) by brightness.
const PALETTES: Record<ThemeMode, Palette> = {
  light: { id: "forest" },
  dark: { id: "matrix", art: ["#001a07", "#00501a", "#00992e", "#00e03a", "#9dffb5"] },
};

/**
 * Runs in <head> before the page draws, so the right theme is in place on the first frame.
 * Saved choice first, otherwise the visitor's system setting.
 */
export const THEME_BOOT_SCRIPT = `(function(){try{var m=localStorage.getItem("${STORAGE_KEY}");if(m!=="light"&&m!=="dark")m=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";var d=document.documentElement;d.classList.add("theme-pixel");d.dataset.palette=m==="dark"?"matrix":"forest";d.dataset.mode=m;}catch(e){document.documentElement.classList.add("theme-pixel");document.documentElement.dataset.palette="forest";}})();`;

export function currentMode(): ThemeMode {
  return document.documentElement.dataset.mode === "dark" ? "dark" : "light";
}

// ---- Binary rain behind the whole site (dark mode only) ----
// Characters drawn one step at a time, fading as the canvas is dimmed each frame; a few flash bright.
let rainStop: (() => void) | null = null;

function startRain() {
  if (rainStop) return;
  const canvas = document.createElement("canvas");
  canvas.className = "matrix-rain";
  canvas.setAttribute("aria-hidden", "true");
  document.body.appendChild(canvas);
  const ctx = canvas.getContext("2d")!;
  const size = 16;
  let drops: number[] = [];
  const resize = () => {
    canvas.width = window.innerWidth; canvas.height = window.innerHeight;
    drops = Array.from({ length: Math.ceil(canvas.width / size) }, () => Math.floor(Math.random() * -canvas.height / size));
  };
  resize();
  window.addEventListener("resize", resize);
  const draw = () => {
    ctx.fillStyle = "rgba(0, 0, 0, 0.12)";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.font = `${size}px "VT323", monospace`;
    drops.forEach((y, i) => {
      ctx.fillStyle = Math.random() > 0.96 ? "#d6ffe0" : "#00ff41";
      ctx.fillText(Math.random() < 0.5 ? "0" : "1", i * size, y * size);
      drops[i] = y * size > canvas.height && Math.random() > 0.975 ? 0 : y + 1;
    });
  };
  const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let timer = 0;
  if (reduced) { for (let i = 0; i < 60; i++) draw(); } // a still frame instead of motion
  else timer = window.setInterval(draw, 60);
  rainStop = () => { clearInterval(timer); window.removeEventListener("resize", resize); canvas.remove(); rainStop = null; };
}

// ---- Pixel-art illustrations ----
let palette: Palette = PALETTES.light;
const cache = new Map<string, Promise<string>>();
const hex = (h: string) => [1, 3, 5].map((i) => parseInt(h.slice(i, i + 2), 16));

function pixelArt(src: string, p: Palette): Promise<string> {
  const key = src + "|" + (p.art ? p.id : "full");
  if (!cache.has(key)) cache.set(key, new Promise((resolve, reject) => {
    const image = new Image();
    image.onload = () => {
      const w = Math.max(1, Math.round(image.naturalWidth / PIXEL));
      const h = Math.max(1, Math.round(image.naturalHeight / PIXEL));
      const canvas = document.createElement("canvas");
      canvas.width = w; canvas.height = h;
      const ctx = canvas.getContext("2d")!;
      ctx.imageSmoothingQuality = "high";
      ctx.drawImage(image, 0, 0, w, h);
      const data = ctx.getImageData(0, 0, w, h);
      const shades = p.art?.map(hex);
      const step = 255 / (LEVELS - 1);
      for (let i = 0; i < data.data.length; i += 4) {
        const [r, g, b] = [data.data[i], data.data[i + 1], data.data[i + 2]];
        if (shades) {
          const lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255;
          const shade = shades[Math.min(shades.length - 1, Math.floor(lum * shades.length))];
          data.data[i] = shade[0]; data.data[i + 1] = shade[1]; data.data[i + 2] = shade[2];
        } else {
          data.data[i] = Math.round(r / step) * step;
          data.data[i + 1] = Math.round(g / step) * step;
          data.data[i + 2] = Math.round(b / step) * step;
        }
        data.data[i + 3] = data.data[i + 3] < 110 ? 0 : 255; // hard edges, no soft alpha
      }
      ctx.putImageData(data, 0, 0);
      resolve(canvas.toDataURL("image/png"));
    };
    image.onerror = reject;
    image.src = src;
  }));
  return cache.get(key)!;
}

function pixelateImage(img: HTMLImageElement) {
  if (!img.dataset.origSrc) {
    const src = img.currentSrc || img.src;
    if (!src || src.startsWith("data:")) return;
    img.dataset.origSrc = src;
  }
  const wanted = palette.id;
  if (img.dataset.palette === wanted) return;
  img.dataset.palette = wanted;
  pixelArt(img.dataset.origSrc, palette).then((url) => { if (img.dataset.palette === wanted) { img.src = url; img.srcset = ""; } }).catch(() => {});
}

function pixelateLauncherFace() {
  const face = document.querySelector<HTMLElement>(".launcher-face");
  if (!face || face.dataset.palette === palette.id) return;
  const wanted = (face.dataset.palette = palette.id);
  pixelArt(new URL("assets/hero-girl-v2.png", document.baseURI).href, palette).then((url) => {
    if (face.dataset.palette === wanted) face.style.backgroundImage = `url("${url}")`;
  }).catch(() => {});
}

/** A regular "pixel wave": repeating 32-unit steps rising and falling, like an 8-bit hill line. */
function stepHeroEdge() {
  const path = document.querySelector<SVGPathElement>(".hero-edge path");
  if (!path || path.dataset.pixel) return;
  path.dataset.pixel = "1";
  const levels = [32, 24, 16, 8, 16, 24];
  let d = `M0 40V${levels[0]}`;
  for (let i = 0, x = 0; x < 1440; i++, x += 32) d += `V${levels[i % levels.length]}H${Math.min(x + 32, 1440)}`;
  path.setAttribute("d", d + "V40Z");
  path.closest("svg")?.setAttribute("shape-rendering", "crispEdges");
}

function apply() {
  document.querySelectorAll<HTMLImageElement>(".hero-art img, .about-art").forEach((img) => {
    if (img.complete && img.naturalWidth) pixelateImage(img);
    else img.addEventListener("load", () => pixelateImage(img), { once: true });
  });
  pixelateLauncherFace();
  stepHeroEdge();
  if (palette.id === "matrix" && !rainStop) startRain();
}

/** Switch mode, remember it, and update the art and background. */
export function setThemeMode(mode: ThemeMode, remember = true) {
  palette = PALETTES[mode];
  const root = document.documentElement;
  root.classList.add("theme-pixel");
  root.dataset.palette = palette.id;
  root.dataset.mode = mode;
  if (remember) { try { localStorage.setItem(STORAGE_KEY, mode); } catch { /* private mode: fine */ } }
  if (palette.id === "matrix") startRain(); else rainStop?.();
  apply();
}

let observer: MutationObserver | null = null;

/** Start the theme on page load: keeps pixel art in sync as React renders new elements. */
export function initPixelTheme() {
  setThemeMode(currentMode(), false);
  if (!observer) {
    observer = new MutationObserver(apply);
    observer.observe(document.body, { childList: true, subtree: true });
  }
}
