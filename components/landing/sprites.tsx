// Pixel line-art sprites for the landing page: light outlines with a few colour accents.
// Each letter is one pixel and a space is empty. Colours are CSS variables, so light and dark mode just work.
// Letter -> colour. --ln is the line colour; accents are pink, yellow, teal, leaf; --fl is a faint fill.
const INK: Record<string, string> = {
  K: "var(--ln)", E: "var(--ln)", n: "var(--ln)", d: "var(--ln)",
  P: "var(--pink)", M: "var(--pink)", m: "var(--pink)", O: "var(--pink)", B: "var(--pink)",
  Y: "var(--yellow)", G: "var(--yellow)", T: "var(--teal)", L: "var(--leaf)",
  H: "var(--shade)", h: "var(--shade)", D: "var(--shade)",
  F: "var(--pet)", f: "var(--pet2)",
};

function Pixels({ rows }: { rows: string[] }) {
  const rects: React.ReactElement[] = [];
  rows.forEach((row, y) => {
    let x = 0;
    while (x < row.length) {
      const c = row[x];
      let end = x + 1;
      while (end < row.length && row[end] === c) end++;
      if (INK[c]) rects.push(<rect key={`${y}-${x}`} x={x} y={y} width={end - x} height={1} fill={INK[c]} />);
      x = end;
    }
  });
  return <>{rects}</>;
}

/** One sprite; with two frames it flips between them (CSS .pf-a / .pf-b). */
export function Sprite({ frames, className, scale = 4 }: { frames: string[][]; className?: string; scale?: number }) {
  const w = Math.max(...frames.flat().map((r) => r.length));
  const h = Math.max(...frames.map((f) => f.length));
  return <span className={"px-sprite " + (className ?? "")} style={{ width: w * scale, height: h * scale }} aria-hidden="true">
    {frames.map((rows, i) => <svg key={i} className={frames.length > 1 ? (i ? "pf-b" : "pf-a") : undefined} viewBox={`0 0 ${w} ${h}`} shapeRendering="crispEdges"><Pixels rows={rows} /></svg>)}
  </span>;
}
const CAT_TOP = [
  "  K   K       ",
  " KFK KFK      ",
  " KPFKFPK      ",
  "KFFFFFFFK     ",
  "KFEFFFEFK     ",
  "KFFFPFFFK     ",
  " KFFFFFK      ",
];
export const CAT = [
  [...CAT_TOP,
    " KFFFFFFK  K  ",
    "KFFFFFFFFK K  ",
    "KFFFFFFFFFK   ",
    "KFFKFFFKFFFK  ",
    " KK KKK KKK   "],
  [...CAT_TOP,
    " KFFFFFFK     ",
    "KFFFFFFFFK    ",
    "KFFFFFFFFFKKK ",
    "KFFKFFFKFFFK K",
    " KK KKK KKK   "],
];

// A round bug with antennae and feet that chomps along a line of dots.
export const BUG = [
  ["   K   K   ", "    K K    ", "   KKKKK   ", "  KFFFFFK  ", " KFFFFKEFK ", " KFFFFFFFK ",
   "KFFFFFFKKK ", "KFFFFFK    ", "KFFFFFFKKK ", " KFFFFFFFK ", "  KFFFFFK  ", "  K K K K  "],
  ["   K   K   ", "    K K    ", "   KKKKK   ", "  KFFFFFK  ", " KFFFFKEFK ", " KFFFFFFFK ",
   "KFFFFFFFFFK", "KFFFFFFKKKK", "KFFFFFFFFFK", " KFFFFFFFK ", "  KFFFFFK  ", "  K K K K  "],
];

// A slime that squashes as it hops.
export const SLIME = [
  ["          ", "   KKKK   ", "  KffffK  ", " KffffffK ", " KfEffEfK ", "KffffffffK", "KfffPPfffK", "KffffffffK", " KKKKKKKK "],
  ["          ", "          ", "          ", "   KKKK   ", " KKffffKK ", "KffEffEffK", "KfffPPfffK", "KffffffffK", "KKKKKKKKKK"],
];

export const GEAR = [[
  "    KKK    ",
  " KK K K KK ",
  " K KK KK K ",
  "  K     K  ",
  "KKK  K  KKK",
  "K   KKK   K",
  "KKK  K  KKK",
  "  K     K  ",
  " K KK KK K ",
  " KK K K KK ",
  "    KKK    ",
]];

export const PLANT = [[
  "     LL     ",
  "    LLL  L  ",
  "  L  LL LL  ",
  " LLL L LLL  ",
  "  LL L LL   ",
  "   LLLL     ",
  "LL   L  LL  ",
  "LLL  L LLL  ",
  " LLL LLLL   ",
  "   LLL      ",
  "    L       ",
  "KKKKKKKKKK  ",
  "K PPPPPPPK  ",
  " K      K   ",
  " K      K   ",
  " K      K   ",
  "  KKKKKK    ",
]];

export const LAPTOP = [[
  "  KKKKKKKKKKKKK ",
  "  K           K ",
  "  K PPP YY    K ",
  "  K  TT PPPP  K ",
  "  K YYY  TT   K ",
  "  K PP TTT    K ",
  "  K           K ",
  "  KKKKKKKKKKKKK ",
  " K             K",
  "KKKKKKKKKKKKKKKK",
]];
