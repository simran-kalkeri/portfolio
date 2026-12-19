// Pixel theme: two colour modes over one pixel-art valley (art: scripts/make-landing-art.py).
//   light -> "forest" (daylight in the valley)
//   dark  -> "matrix" (Matrix palette, with binary rain behind the whole site)
// Styles live in app/pixel-theme.css, scoped to html.theme-pixel[data-palette=...].

export type ThemeMode = "light" | "dark";

const STORAGE_KEY = "simran-theme";

const PALETTES: Record<ThemeMode, "forest" | "matrix"> = { light: "forest", dark: "matrix" };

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
    ctx.font = `${size}px "Jersey 15", monospace`;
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

/** Switch mode, remember it, and update the art and background. */
export function setThemeMode(mode: ThemeMode, remember = true) {
  const palette = PALETTES[mode];
  const root = document.documentElement;
  root.classList.add("theme-pixel");
  root.dataset.palette = palette;
  root.dataset.mode = mode;
  if (remember) { try { localStorage.setItem(STORAGE_KEY, mode); } catch { /* private mode: fine */ } }
  if (palette === "matrix") { if (!rainStop) startRain(); } else rainStop?.();
}

/** Start the theme on page load. */
export function initPixelTheme() { setThemeMode(currentMode(), false); }
