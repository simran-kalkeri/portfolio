# 30-second EchoLens explainer in the portfolio's pixel style. Facts come from knowledge/echolens.md.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-echolens-video.py node_modules/@fontsource public/videos/echolens.mp4 [--frames dir]
import math, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
from video_kit import wipe, WIPE
import imageio_ffmpeg

FONTS, OUT = sys.argv[1], sys.argv[2]
FRAMES_DIR = sys.argv[4] if len(sys.argv) > 4 and sys.argv[3] == "--frames" else None
W, H, FPS, DUR = 1280, 720, 30, 30.0

INK = (13, 12, 10); FRAME = (48, 47, 43); CREAM = (241, 230, 210); YELLOW = (240, 217, 135)
RED = (191, 45, 12); GREY = (150, 146, 134); NOTE = (206, 200, 182); GREEN = (120, 200, 120); BLUSH = (242, 213, 207)

def font(name, size): return ImageFont.truetype(os.path.join(FONTS, name.split("-latin")[0], "files", name), size)
PIX = lambda s: font("press-start-2p-latin-400-normal.woff", s)
VT = lambda s: font("vt323-latin-400-normal.woff", s)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def prog(t, start, dur): return ease((t - start) / dur)
def mix(c1, c2, k):
    # Things appearing out of the background pop on in one step: slow fades from black look like the video blurring.
    if c1 == INK: return c2 if k >= 0.3 else INK
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))

def background(d, t):
    d.rectangle([0, 0, W, H], fill=INK)
    for x in range(0, W, 32): d.line([x, 0, x, H], fill=(24, 23, 20))
    for y in range(0, H, 32): d.line([0, y, W, y], fill=(24, 23, 20))
    # Scattered squares, like the site's hero texture, drifting slowly.
    for i in range(18):
        x = (i * 211 + int(t * 6)) % W; y = (i * 137) % H
        d.rectangle([x, y, x + 6, y + 6], fill=(36, 34, 30))

def text(d, xy, s, f, fill, anchor="la"): d.text(xy, s, font=f, fill=fill, anchor=anchor)

def typed(s, t, start, cps=40):
    n = int(max(0, t - start) * cps); return s[:n]

def box(d, x, y, w, h, fill=FRAME, outline=CREAM, shadow=True, border=3):
    if shadow: d.rectangle([x + 6, y + 6, x + w + 6, y + h + 6], fill=(0, 0, 0))
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=border)

def header(d, label, t, start=0.0):
    k = 1  # the header stays put from scene to scene
    text(d, (64, 48), "ECHOLENS", PIX(14), mix(INK, YELLOW, k))
    text(d, (W - 64, 48), label, PIX(14), mix(INK, GREY, k), "ra")
    d.rectangle([64, 76, 64 + int((W - 128) * k), 79], fill=FRAME)

# ---- Scenes (each gets local time) ----
def s_title(d, t):
    k = prog(t, 0.1, 0.6)
    y = int(250 - 30 * (1 - k))
    text(d, (W // 2, y), "EchoLens", PIX(64), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 260, y + 52, W // 2 - 260 + int(520 * prog(t, 0.5, 0.6)), y + 58], fill=RED)
    text(d, (W // 2, y + 110), typed("Customer feedback in, product insights out.", t, 0.9, 45), VT(46), YELLOW, "mm")
    k2 = prog(t, 2.0, 0.5)
    text(d, (W // 2, y + 180), "207,552 feedback records  ·  6 workspaces", VT(36), mix(INK, NOTE, k2), "mm")
    chips = ["Spotify", "Apple", "Amazon", "Uber", "Delta", "Xbox"]
    total = sum(len(c) * 16 + 40 for c in chips) + 16 * 5
    x = W // 2 - total // 2
    for i, c in enumerate(chips):
        kc = prog(t, 2.4 + i * 0.12, 0.3); w = len(c) * 16 + 40
        if kc > 0:
            yy = y + 240 + int(20 * (1 - kc))
            box(d, x, yy, w, 44, fill=mix(INK, FRAME, kc), outline=mix(INK, CREAM, kc), shadow=False, border=2)
            text(d, (x + w // 2, yy + 22), c, VT(30), mix(INK, CREAM, kc), "mm")
        x += w + 16

def s_problem(d, t):
    header(d, "THE PROBLEM", t)
    text(d, (64, 130), typed("Feedback piles up across channels.", t, 0.2, 50), VT(48), CREAM)
    text(d, (64, 180), typed("What are customers complaining about, and is it growing?", t, 0.9, 50), VT(36), YELLOW)
    srcs = [("Support conversations", "226,035", "Apple, Amazon, Uber, Delta, Xbox"),
            ("App reviews", "61,594", "Spotify"),
            ("Survey responses", "225", "Spotify NPS (synthetic)")]
    for i, (name, n, sub) in enumerate(srcs):
        k = prog(t, 0.5 + i * 0.4, 0.4)
        if k <= 0: continue
        x = 64 + i * 392 + int(30 * (1 - k)); y = 250
        box(d, x, y, 360, 150, fill=mix(INK, FRAME, k), outline=mix(INK, CREAM, k))
        text(d, (x + 20, y + 18), name, VT(30), mix(INK, GREY, k))
        text(d, (x + 20, y + 52), n, PIX(30), mix(INK, YELLOW, k))
        text(d, (x + 20, y + 112), sub, VT(24), mix(INK, NOTE, k))
    k = prog(t, 2.0, 0.5)
    if k > 0:
        box(d, 64, 450, W - 128, 120, fill=mix(INK, (22, 21, 18), k), outline=mix(INK, RED, k))
        text(d, (88, 474), "Fixed categories miss specific issues, like", VT(32), mix(INK, NOTE, k))
        text(d, (88, 514), typed("“shuffle repeats the same songs”", t, 2.3, 40), VT(40), mix(INK, CREAM, k))
    text(d, (64, 630), typed("And LLM summaries can claim things the data doesn't support.", t, 3.4, 60), VT(32), GREY)

STEPS = [("1", "Ingest", "Spark", "287,854 rows"), ("2", "Clean + dedupe", "MinHash LSH", "208,593 rows"),
         ("3", "LLM teacher", "Groq gpt-oss", "labels only 1.7%"), ("4", "Student model", "ModernBERT", "labels all, 521/s"),
         ("5", "Cluster themes", "UMAP + HDBSCAN", "291 themes"), ("6", "Trends", "z-score spikes", "164 alerts")]

def s_pipeline(d, t):
    header(d, "HOW IT WORKS", t)
    text(d, (64, 120), "A cheap LLM sample teaches a fast model to label everything.", VT(38), YELLOW)
    bw, bh, gap = 352, 150, 44
    for i, (n, name, tech, stat) in enumerate(STEPS):
        k = prog(t, 0.4 + i * 0.95, 0.45)
        col, row = i % 3, i // 3
        x = 64 + col * (bw + gap); y = 200 + row * (bh + 70)
        if k <= 0:
            d.rectangle([x, y, x + bw, y + bh], outline=(32, 31, 28), width=2); continue
        active = 0.4 + i * 0.95 <= t < 0.4 + (i + 1) * 0.95
        box(d, x, y + int(16 * (1 - k)), bw, bh, fill=mix(INK, FRAME, k), outline=mix(INK, YELLOW if active else CREAM, k))
        yy = y + int(16 * (1 - k))
        d.rectangle([x + 16, yy + 16, x + 52, yy + 52], fill=mix(INK, YELLOW, k))
        text(d, (x + 34, yy + 35), n, PIX(16), INK, "mm")
        text(d, (x + 68, yy + 18), name, PIX(16), mix(INK, CREAM, k))
        text(d, (x + 68, yy + 46), tech, VT(28), mix(INK, GREY, k))
        text(d, (x + 18, yy + 96), stat, VT(40), mix(INK, YELLOW if i in (3, 4) else CREAM, k))
        if i % 3 != 2 and prog(t, 0.4 + (i + 1) * 0.95, 0.3) > 0:
            ax = x + bw + 8; ay = yy + bh // 2
            d.polygon([(ax, ay - 12), (ax + 30, ay), (ax, ay + 12)], fill=RED)
        if i == 2 and prog(t, 0.4 + 3 * 0.95, 0.3) > 0:
            d.line([x + bw // 2, yy + bh + 10, x + bw // 2, yy + bh + 30, 64 + bw // 2, yy + bh + 30, 64 + bw // 2, yy + bh + 56], fill=RED, width=4)

BARS = [("Sentiment", 0.817, 0.696), ("Intent", 0.624, 0.582), ("Aspect + sentiment", 0.558, 0.471)]

def s_results(d, t):
    header(d, "RESULTS", t)
    text(d, (64, 120), "F1 on a 599-item test set, against a TF-IDF baseline", VT(36), YELLOW)
    for i, (name, ours, base) in enumerate(BARS):
        y = 210 + i * 140; k = prog(t, 0.4 + i * 0.5, 1.0)
        text(d, (64, y), name, PIX(18), CREAM)
        full = 760; x0 = 420
        d.rectangle([x0, y - 6, x0 + int(full * base * k), y + 26], fill=FRAME, outline=GREY)
        d.rectangle([x0, y + 38, x0 + int(full * ours * k), y + 70], fill=YELLOW)
        text(d, (x0 + int(full * base * k) + 14, y + 10), f"baseline {base * k:.3f}", VT(30), GREY, "lm")
        text(d, (x0 + int(full * ours * k) + 14, y + 54), f"EchoLens {ours * k:.3f}", VT(32), YELLOW, "lm")
    k = prog(t, 2.6, 0.5)
    text(d, (64, 640), "Also checked on human labels: SemEval-2014 aspect F1 0.849", VT(34), mix(INK, NOTE, k))

def s_analyst(d, t):
    header(d, "LIVE AI ANALYST", t)
    box(d, 64, 120, W - 128, 500, fill=(22, 21, 18), outline=CREAM)
    d.rectangle([64, 120, W - 64, 160], fill=FRAME)
    for i, c in enumerate([RED, YELLOW, GREEN]): d.rectangle([84 + i * 26, 132, 100 + i * 26, 148], fill=c)
    text(d, (180, 140), "Ask the analyst", VT(28), CREAM, "lm")
    text(d, (96, 196), "> " + typed("Ask anything about the feedback...", t, 0.2, 40), VT(38), YELLOW)
    lines = ["It searches the feedback with read-only tools,", "cites the messages behind every claim,", "and checks each claim before showing it."]
    for i, s in enumerate(lines):
        text(d, (96, 280 + i * 50), typed(s, t, 1.2 + i * 0.9, 50), VT(38), CREAM)
    for i in range(3):
        k = prog(t, 3.4 + i * 0.15, 0.3)
        if k > 0:
            x = 96 + i * 150
            box(d, x, 460, 130, 50, fill=mix(INK, YELLOW, k), outline=INK, shadow=False, border=2)
            text(d, (x + 65, 485), "[#id]", VT(32), INK, "mm")
    text(d, (560, 485), "citations back to the feedback", VT(30), mix(INK, NOTE, prog(t, 3.8, 0.3)), "lm")
    text(d, (96, 570), "Groq tool-calling loop · strict usage limits", VT(30), GREY)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 250), "EchoLens", PIX(56), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 330), "Spark · ModernBERT · HDBSCAN · FastAPI · Next.js", VT(38), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    bw = 640; x = W // 2 - bw // 2
    if kb > 0:
        box(d, x, 400, bw, 70, fill=mix(INK, YELLOW, kb), outline=INK)
        text(d, (W // 2, 435), "simran-kalkeri.github.io/echolens", VT(40), INK, "mm")
    text(d, (W // 2, 540), "Built by Simran Kalkeri", PIX(16), mix(INK, YELLOW, prog(t, 1.2, 0.5)), "mm")

SCENES = [(0.0, 4.0, s_title), (4.0, 9.0, s_problem), (9.0, 17.0, s_pipeline), (17.0, 22.5, s_results), (22.5, 27.0, s_analyst), (27.0, 30.0, s_end)]

def frame(t):
    img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
    background(d, t)
    for i, (start, end, fn) in enumerate(SCENES):
        if start <= t < end:
            fn(d, t - start)
            if i > 0 and t - start < WIPE:
                old = Image.new("RGB", (W, H)); od = ImageDraw.Draw(old); background(od, t)
                SCENES[i - 1][2](od, start - SCENES[i - 1][0])
                img = wipe(img, old, (t - start) / WIPE)
            break
    # Progress bar along the bottom, like the TV's status bar.
    ImageDraw.Draw(img).rectangle([0, H - 6, int(W * t / DUR), H], fill=RED)
    return img

if FRAMES_DIR:
    os.makedirs(FRAMES_DIR, exist_ok=True)
    for ts in [2.5, 7.5, 15.5, 21.0, 26.5, 29.5]:
        frame(ts).save(os.path.join(FRAMES_DIR, f"t{ts:04.1f}.png"))
    sys.exit()

ff = imageio_ffmpeg.get_ffmpeg_exe()
proc = subprocess.Popen([ff, "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                         "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    proc.stdin.write(frame(i / FPS).tobytes())
proc.stdin.close(); proc.wait()
print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB")
