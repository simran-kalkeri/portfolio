// The reading lamp is the light/dark switch. The site always opens in daylight unless the visitor left the lamp on.
const KEY = "simran-lamp";

/** Runs in <head> before the page draws. static-site/index.html has the same script. */
export const LAMP_BOOT_SCRIPT = `try{if(localStorage.getItem("${KEY}")==="on")document.documentElement.classList.add("night")}catch(e){}`;

export const lampIsOn = () => document.documentElement.classList.contains("night");

export function toggleLamp() {
  const on = document.documentElement.classList.toggle("night");
  try { localStorage.setItem(KEY, on ? "on" : "off"); } catch { /* storage off */ }
  window.dispatchEvent(new Event("lamp"));
}

export function onLamp(notify: () => void) {
  window.addEventListener("lamp", notify);
  return () => window.removeEventListener("lamp", notify);
}
