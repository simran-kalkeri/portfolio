# 30-second Web VLA Agent explainer. Facts come from knowledge/web-vla-agent.md and the README, results and
# recorded Wikipedia run in the web-vla-agent repository. The Wikipedia pages are simplified redrawings.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-web-vla-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("AI / ML")  # pale pink accents, like the AI / ML pages

TITLE = "Web VLA Agent"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(200 - 30 * (1 - k))
    text(d, (W // 2, y), "Web VLA Agent", PIX(52), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 330, y + 48, W // 2 - 330 + int(660 * prog(t, 0.4, 0.6)), y + 54], fill=RED)
    text(d, (W // 2, y + 110), typed("Give it a task. It looks at the web page and does it.", t, 0.6, 50), VT(42), ACC(), "mm")
    text(d, (W // 2, y + 160), "VLA = vision, language, action", VT(32), mix(INK, NOTE, prog(t, 1.7, 0.3)), "mm")
    chips(d, ["Qwen3-VL 2B", "QLoRA", "PyTorch", "Playwright"], y + 220, t, 1.9, size=32, filled=True, colors=[BLUSH, SKY, YELLOW, MINT])

def cursor(d, x, y):
    d.polygon([(x, y), (x, y + 30), (x + 8, y + 23), (x + 14, y + 35), (x + 20, y + 32), (x + 14, y + 20), (x + 24, y + 20)], fill=INK, outline=CREAM)

PAPER = (247, 244, 236); RULE = (205, 200, 188); LINK = (62, 98, 160)

def browser(d, x, y, w, h, url):
    box(d, x, y, w, h, fill=PAPER, outline=CREAM)
    d.rectangle([x + 3, y + 3, x + w - 3, y + 38], fill=FRAME)
    for i, c in enumerate((RED, YELLOW, MINT)): d.rectangle([x + 14 + i * 20, y + 14, x + 26 + i * 20, y + 26], fill=c)
    text(d, (x + 90, y + 21), url, VT(26), NOTE, "lm")

def lines(d, x, y, w, n, gap=20):
    for i in range(n): d.rectangle([x, y + i * gap, x + int(w * (1, 0.92, 0.97, 0.7)[i % 4]), y + i * gap + 7], fill=RULE)

def home(d, x, y, w, h, query="", suggest=False, focus=False):
    """A simplified Wikipedia main page. Returns the spots the agent uses."""
    browser(d, x, y, w, h, "en.wikipedia.org")
    text(d, (x + 22, y + 96), "Wikipedia", VT(34), INK, "lm")
    sx, sy, sw = x + 170, y + 78, w - 350
    lines(d, x + 22, y + 198, w // 2 - 50, (h - 216) // 20)
    d.rectangle([x + w // 2 + 10, y + 194, x + w - 24, y + 276], fill=(196, 214, 232))
    lines(d, x + w // 2 + 10, y + 294, w // 2 - 34, max(1, (h - 316) // 20))
    text(d, (x + 22, y + 162), "Main Page", VT(30), INK, "lm"); text(d, (x + 160, y + 162), "Talk", VT(30), LINK, "lm")
    d.rectangle([sx, sy, sx + sw, sy + 36], fill=(255, 255, 255), outline=LINK if focus else GREY, width=3 if focus else 2)
    text(d, (sx + 12, sy + 18), query or "Search Wikipedia", VT(28), INK if query else GREY, "lm")
    d.rectangle([sx + sw + 6, sy, sx + sw + 92, sy + 36], fill=(232, 228, 218), outline=GREY, width=2)
    text(d, (sx + sw + 49, sy + 18), "Search", VT(28), INK, "mm")
    if suggest:
        d.rectangle([sx, sy + 38, sx + sw, sy + 80], fill=(255, 255, 255), outline=GREY, width=2)
        text(d, (sx + 12, sy + 59), "Machine learning", VT(28), LINK, "lm")
    return {"search": (sx, sy, sw, 36), "button": (sx + sw + 6, sy, 86, 36), "suggest": (sx, sy + 38, sw, 42), "main": (x + 14, y + 144, 126, 34), "talk": (x + 152, y + 144, 62, 34)}

def tag(d, r, n, col, inside=False):
    x, y, w, h = r
    d.rectangle([x - 4, y - 4, x + w + 4, y + h + 4], outline=col, width=4)
    s = str(n); tw = 14 * len(s) + 14
    if inside: x, y = x + w - tw + 4, y + 30  # at the right end, so it doesn't cover the row above
    d.rectangle([x - 4, y - 30, x - 4 + tw, y - 4], fill=col)
    text(d, (x - 4 + tw // 2, y - 17), s, VT(28), INK, "mm")

CANDS = [("search", 2, 'INPUT "Search Wikipedia"', BLUSH), ("button", 0, 'BUTTON "Search"', SKY), ("main", 3, 'A "Main Page"', YELLOW), ("talk", 1, 'A "Talk"', MINT)]

def s_look(d, t):
    header(d, TITLE, "1  LOOK AND PICK", t)
    text(d, (64, 110), "It numbers up to 64 things it could use", VT(40), ACC())
    spots = home(d, 64, 180, 650, 380)
    for i, (key, n, label, col) in enumerate(CANDS):
        if t >= 0.5 + i * 0.3: tag(d, spots[key], n, col)
    box(d, 750, 180, 466, 218, fill=PANEL)
    for n in range(4):
        i, (key, _, label, col) = next((i, c) for i, c in enumerate(CANDS) if c[1] == n)
        if t < 0.5 + i * 0.3: continue
        y = 210 + n * 48
        if n == 2 and t >= 2.6: d.rectangle([756, y - 22, 1210, y + 22], fill=ACC())
        chosen = n == 2 and t >= 2.6
        text(d, (770, y), f"[{n}]", VT(32), INK if chosen else col, "lm")
        text(d, (828, y), label, VT(32), INK if chosen else CREAM, "lm")
    if t >= 2.6:
        text(d, (750, 430), "and answers with one action", VT(32), NOTE)
        box(d, 750, 474, 466, 86, fill=FRAME, outline=ACC())
        text(d, (770, 500), typed('{"action": "TYPE", "candidate": 2,', t, 2.7, 60), VT(29), CREAM, "lm")
        text(d, (770, 534), typed(' "value": "Machine Learning"}', t, 3.3, 60), VT(29), MINT, "lm")
    text(d, (64, 604), typed("Click, type, select, scroll or stop. Then it looks again.", t, 3.0, 50), VT(36), CREAM)
    text(d, (64, 654), "Simplified page with example numbers", VT(26), GREY)

# Candidate numbers are the ones in the recorded run's file names (inference_output/task_02).
STEPS = [(0.7, "TYPE", 47, "in the search box", BLUSH), (2.3, "CLICK", 52, "the suggestion", SKY), (3.6, "CLICK", 41, "to open the article", MINT)]

def s_run(d, t):
    header(d, TITLE, "2  A RECORDED RUN", t)
    text(d, (64, 110), 'Task: "Search for Machine Learning"', VT(42), YELLOW)
    x, y, w, h = 64, 180, 760, 420
    if t < 4.3:
        q = typed("Machine Learning", t, 0.9, 18) if t < 3.0 else "Machine learning"
        sp = home(d, x, y, w, h, q, suggest=2.0 <= t < 3.0, focus=t >= 0.7)
        key = "search" if t < 2.3 else "suggest" if t < 3.0 else "button"
        if 0.7 <= t < 2.0: tag(d, sp["search"], 47, BLUSH)
        if 2.3 <= t < 3.0: tag(d, sp["suggest"], 52, SKY, inside=True)
        if t >= 3.6: tag(d, sp["button"], 41, MINT)
        rx, ry, rw, rh = sp[key]; px, py, pw, ph = sp["search"]
        cx, cy = rx + rw - 30, ry + rh // 2
        if key == "suggest":
            cx = rx + 220
        if key == "button":
            k = prog(t, 3.0, 0.5); cx = int(sp["suggest"][0] + 220 + (rx + rw // 2 - sp["suggest"][0] - 220) * k); cy = int(sp["suggest"][1] + 20 + (ry + rh // 2 - sp["suggest"][1] - 20) * k)
        cursor(d, cx, cy)
    else:
        browser(d, x, y, w, h, "en.wikipedia.org/wiki/Machine_learning")
        text(d, (x + 30, y + 84), "Machine learning", VT(52), INK, "lm")
        d.rectangle([x + 30, y + 116, x + w - 30, y + 118], fill=GREY)
        text(d, (x + 30, y + 142), "From Wikipedia, the free encyclopedia", VT(26), INK, "lm")
        lines(d, x + 30, y + 176, 440, 11)
        d.rectangle([x + 510, y + 176, x + w - 30, y + 390], fill=(228, 224, 214), outline=RULE)
        text(d, (x + 620, y + 200), "Contents", VT(28), INK, "mm"); lines(d, x + 530, y + 226, 180, 7, 22)
    for i, (at, act, n, what, col) in enumerate(STEPS):
        if t < at: continue
        yy = 180 + i * 108
        box(d, 860, yy, 356, 88, fill=col, outline=INK)
        text(d, (878, yy + 28), f"{act} {n}", PIX(20), INK, "lm")
        text(d, (878, yy + 64), what, VT(30), FRAME, "lm")
    if t >= 4.5:
        box(d, 860, 504, 356, 96, fill=FRAME, outline=YELLOW)
        text(d, (1038, 536), "Found it", PIX(20), YELLOW, "mm"); text(d, (1038, 574), "in three actions", VT(30), CREAM, "mm")
    text(d, (64, 636), "Redrawn from its screenshots. April 2026, with an earlier version of the model.", VT(28), NOTE)

def _tube(d, x, n, t, st, col, label, note):
    """100 squares, n of them filled."""
    c, g = 24, 30
    shown = int(n * prog(t, st, 0.9) + 0.5)
    for i in range(100):
        cx, cy = x + (i % 10) * g, 480 - (i // 10) * g
        d.rectangle([cx, cy, cx + c, cy + c], fill=col if i < shown else FRAME)
    text(d, (x + 330, 270), str(shown), PIX(56), col, "lm")
    text(d, (x + 330, 322), "in 100", VT(36), CREAM, "lm")
    text(d, (x + 330, 400), label, VT(36), CREAM, "lm"); text(d, (x + 330, 434), note, VT(28), NOTE, "lm")

def s_results(d, t):
    header(d, TITLE, "3  TRAINING IT", t)
    text(d, (64, 110), "Steps it gets fully right on tasks it has never seen", VT(40), ACC())
    _tube(d, 64, 6, t, 0.2, GREY, "Before", "the model as it comes")
    _tube(d, 668, 51, t, 0.9, MINT, "After", "1,949 example steps")
    k = prog(t, 2.2, 0.3)
    if k > 0:
        box(d, 64, 540, W - 128, 66, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (W // 2, 573), "Trained on one free Kaggle graphics card", VT(38), INK, "mm")
    text(d, (64, 640), "Right element, action and text. 500 Mind2Web steps, give or take 4 points.", VT(28), NOTE)

# Every fine-tuned test step with a screenshot, most confident first; 1 = fully correct (results/table1).
N = 1419
RIGHT = bin(int(
    "7ffffffffffffffffbfffffffffffffff9ffffffffdffffffffefffffffffffffefffffffffbfffdffff3fff5dfbffffffffff7ffeef61"
    "fdf7edfffefa37f6f7bcbfdfec7fedbf983adb8a632bc28d82531b41b5ac7442bd404e190a0a19fc2d62cb79459a497001620071420902"
    "18804b080a040002300a004d420224048452a080000010604404080103b000310081080000000008000100010000000000000000000900"
    "0000000000000000000080000", 16))[2:].zfill(N)

def s_sure(d, t):
    header(d, TITLE, "4  KNOWING WHEN IT'S SURE", t)
    text(d, (64, 110), "1,419 real test steps, most sure on the left", VT(40), YELLOW)
    cols, rows, g, x0, y0 = 95, 15, 12, 70, 176
    shown = int(cols * clamp((t - 0.2) / 1.5))
    for i, c in enumerate(RIGHT):
        cx, cy = i // rows, i % rows
        if cx >= shown: continue
        d.rectangle([x0 + cx * g, y0 + cy * g, x0 + cx * g + 8, y0 + cy * g + 8], fill=MINT if c == "1" else RED)
    half = x0 + int(N / 2 / rows * g) - 2
    if t >= 1.8:
        d.rectangle([half - 2, y0 - 10, half + 2, 560], fill=CREAM)
        for cx, big, small, col in ((x0, "82% right", "on the half it is most sure of", MINT), (half + 28, "17% right", "on the other half", RED)):
            box(d, cx, 396, 530, 112, fill=FRAME, outline=col)
            text(d, (cx + 24, 432), big, PIX(26), CREAM, "lm"); text(d, (cx + 24, 480), small, VT(34), NOTE, "lm")
    text(d, (64, 580), typed("A good signal for when to look again before clicking.", t, 2.5, 50), VT(38), CREAM)
    d.rectangle([66, 648, 80, 662], fill=MINT); text(d, (90, 655), "fully right", VT(28), NOTE, "lm")
    d.rectangle([236, 648, 250, 662], fill=RED); text(d, (260, 655), "wrong", VT(28), NOTE, "lm")

def s_checks(d, t):
    header(d, TITLE, "5  CHECKING ITS OWN CLICKS", t)
    text(d, (64, 110), "Did the page change? If not, it tries another way.", VT(40), ACC())
    text(d, (64, 186), "Tasks finished on a small test shop", VT(34), CREAM)
    for i, (name, v, col) in enumerate([("Without checks", 54.4, GREY), ("With checks and re-asking", 70.0, SKY)]):
        k = prog(t, 0.3 + i * 0.4, 0.7); y = 246 + i * 96
        text(d, (64, y + 30), name, VT(32), CREAM, "lm")
        d.rectangle([430, y, 1060, y + 60], fill=PANEL, outline=FRAME)
        d.rectangle([430, y, 430 + int(630 * v / 100 * k), y + 60], fill=col)
        text(d, (1084, y + 30), f"{int(v * k + 0.5)}%", PIX(28), CREAM, "lm")
    k = prog(t, 1.5, 0.3)
    if k > 0:
        box(d, 64, 466, W - 128, 76, fill=mix(INK, SKY, k), outline=INK)
        text(d, (W // 2, 504), "Most of the gain: buttons that ignore scripted clicks", VT(38), INK, "mm")
    text(d, (64, 600), "180 browser runs each. The shop was built for this test, with faults added on purpose.", VT(28), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 200), "Web VLA Agent", PIX(44), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 272), "It looks, it picks, it checks", VT(40), mix(INK, YELLOW, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.7, 0.5)
    if kb > 0:
        bw = 820; x = W // 2 - bw // 2
        box(d, x, 340, bw, 76, fill=mix(INK, ACC(), kb), outline=INK)
        text(d, (W // 2, 378), "simran-kalkeri.github.io/web-vla-agent", VT(40), INK, "mm")
    text(d, (W // 2, 466), "See every test step for yourself", VT(32), mix(INK, MINT, prog(t, 1.0, 0.5)), "mm")
    text(d, (W // 2, 536), "Built by Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.2, 0.5)), "mm")

main([(0.0, 3.5, s_title), (3.5, 8.8, s_look), (8.8, 14.6, s_run), (14.6, 18.8, s_results), (18.8, 23.3, s_sure), (23.3, 27.0, s_checks), (27.0, 30.0, s_end)])
