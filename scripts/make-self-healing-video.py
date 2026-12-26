# 30-second Self-Healing ML Agent explainer. Facts come from knowledge/self-healing-ml-agent.md; the mending story
# and scores are the recorded "one in five answers is wrong" run in the repo's site/js. Colours follow the project site.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-self-healing-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("AI / ML")

TITLE = "Self-Healing ML Agent"
ORANGE = (242, 150, 94); ROSE = (228, 44, 92); SUN = (255, 214, 60); TEAL = (30, 172, 138); GRAPE = (146, 88, 222); COPPER = (206, 112, 58)
PIPES = [("photos", ROSE), ("titles", SUN), ("table", TEAL), ("answers", GRAPE)]
light = lambda c: mix(c, (255, 255, 255), 0.45)

def pipe(d, pts, col, w=34, dry=False):
    c = mix(col, PANEL, 0.72) if dry else col
    d.line(pts, fill=CREAM, width=w + 8, joint="curve"); d.line(pts, fill=c, width=w, joint="curve")
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):  # a shine along each stretch
        o = w // 4
        if y0 == y1: d.line([(min(x0, x1) + 14, y0 - o), (max(x0, x1) - 14, y0 - o)], fill=light(c), width=4)
        else: d.line([(x0 - o, min(y0, y1) + 14), (x0 - o, max(y0, y1) - 14)], fill=light(c), width=4)

def ring(d, x, y, w=34, across=True, col=COPPER):
    a, b = (9, w // 2 + 9) if across else (w // 2 + 9, 9)
    d.rectangle([x - a, y - b, x + a, y + b], fill=col, outline=INK, width=2)

def crack(d, x, y, r=15):
    for dx, dy in [(-r, -r), (r, -r), (-r - 5, 4), (r + 5, 4), (0, -r - 5)]: d.line([(x, y), (x + dx, y + dy)], fill=CREAM, width=3)
    d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=INK)

def drips(d, x, y, col, t, reach=110, n=5):
    for i in range(n):
        k = (t * 0.9 + i / n) % 1; yy = y + 14 + k * reach; r = 6 - 3 * k
        d.ellipse([x - r + (i % 3 - 1) * 5, yy - r * 1.6, x + r + (i % 3 - 1) * 5, yy + r * 1.6], fill=mix(col, INK, k * 0.7))

def robot(d, x, y):
    d.rectangle([x - 18, y - 32, x + 18, y + 32], fill=COPPER, outline=INK, width=3)
    for dy in (-12, 12): d.ellipse([x - 9, y + dy - 9, x + 9, y + dy + 9], fill=CREAM); d.ellipse([x - 1, y + dy - 4, x + 7, y + dy + 4], fill=INK)

def tank(d, x, y, w, h, level, plate, col=CREAM):
    d.rounded_rectangle([x, y, x + w, y + h], 34, fill=PANEL, outline=CREAM, width=5)
    top = y + h - int((h - 24) * level); band = (y + h - 10 - top) / 4
    for i, (_, c) in enumerate(PIPES): d.rectangle([x + 10, top + band * i, x + w - 10, top + band * (i + 1)], fill=c)
    d.rectangle([x + w // 2 - 92, y + h // 2 - 26, x + w // 2 + 92, y + h // 2 + 30], fill=INK, outline=COPPER, width=3)
    text(d, (x + w // 2, y + h // 2 + 3), plate, PIX(24), col, "mm")

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(170 - 30 * (1 - k))
    text(d, (W // 2, y), "Self-Healing", PIX(50), mix(INK, CREAM, k), "mm"); text(d, (W // 2, y + 66), "ML Agent", PIX(30), mix(INK, ORANGE, k), "mm")
    end = 320 + int(640 * prog(t, 0.5, 0.8))
    if end > 360:
        pipe(d, [(320, y + 126), (end, y + 126)], ORANGE, 18)
        for x in range(400, end, 160): ring(d, x, y + 126, 18)
    text(d, (W // 2, y + 186), typed("Break a pipe. It mends itself.", t, 0.9, 36), VT(46), SUN, "mm")
    text(d, (W // 2, y + 232), "It finds and repairs what broke in a model's data", VT(34), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["PyTorch", "LangGraph", "FastAPI", "Docker"], y + 290, t, 2.3, size=32, filled=True, colors=[ORANGE, SUN, MINT, BLUSH])

def s_quiet(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    broke = t > 1.7; k = ease((t - 1.7) / 0.8)
    ys = [180, 270, 360, 450]
    for i, ((name, c), y) in enumerate(zip(PIPES, ys)):
        text(d, (64, y), name, VT(36), c, "lm")
        pipe(d, [(210, y), (870, y)], c)
        if i == 3 and broke: pipe(d, [(540, y), (870, y)], c, dry=True)
        for x in (300, 780): ring(d, x, y)
    if broke: crack(d, 540, 450); drips(d, 540, 456, GRAPE, t)
    tank(d, 850, 150, 350, 340, 0.86 - 0.24 * k * broke, "0.933" if t > 2.1 else "0.950", RED if t > 2.1 else CREAM)
    text(d, (1025, 520), "how well it sorts, out of 1", VT(28), NOTE, "mm")
    if not broke: text(d, (64, 590), "Four pipes of data feed a model that sorts 37,390 clothes.", VT(36), CREAM)
    else: text(d, (64, 572), "One in five answers is now wrong.", VT(38), SUN); text(d, (64, 612), "No error message. It just gets quietly worse.", VT(34), CREAM)

LEAKS = [ROSE] * 5 + [SUN] * 2 + [TEAL] * 6 + [SUN] + [TEAL] * 3 + [GRAPE] * 4
NEW = {4, 6, 13, 14, 15, 16, 19, 20}
def s_find(d, t):
    header(d, TITLE, "1  FIND IT", t)
    text(d, (64, 118), typed("We broke the data in 21 ways", t, 0.1, 45), VT(46), SUN)
    n = int(clamp((t - 0.7) / 2.3) * 21); pos = []
    for r in range(3):
        y = 224 + r * 110
        for c in range(7): pos.append((130 + c * 115, y))
        for c in range(7):
            i = r * 7 + c; pipe(d, [(72 + c * 115, y), (188 + c * 115, y)], LEAKS[i], 30)
    for i, (x, y) in enumerate(pos):
        if i < n: ring(d, x, y, 30, col=MINT if i not in NEW else ORANGE)
        else: crack(d, x, y, 12); drips(d, x, y, LEAKS[i], t + i * 0.13, 60, 3)
    if 0 < n < 21: robot(d, pos[n][0], pos[n][1])
    text(d, (1065, 250), str(n), PIX(64), CREAM, "mm"); text(d, (1065, 318), "of 21 found", VT(38), NOTE, "mm")
    if t > 3.2:
        ring(d, 76, 556, 24, col=ORANGE); text(d, (104, 556), "8 of them it had never been built for.", VT(36), ORANGE, "lm")
        text(d, (64, 606), "It found every one, in all 3 rounds.", VT(36), CREAM, "lm")

def s_mend(d, t):
    header(d, TITLE, "2  MEND IT", t)
    text(d, (64, 118), "It tries a patch, then checks its own work", VT(46), SUN)
    y = 290; first = 0.9 < t < 2.9; second = t > 3.7; shut = first or second
    pipe(d, [(-20, y), (W + 20, y)], GRAPE, 56)
    if not shut: pipe(d, [(620, y), (W + 20, y)], GRAPE, 56, dry=True)
    for x in (180, 1100): ring(d, x, y, 56)
    if shut:
        shake = int(4 * ((t * 24) % 2 - 0.5)) if 2.2 < t < 2.9 else 0
        d.rectangle([572 + shake, y - 42, 668 + shake, y + 42], fill=RED if 2.0 < t < 2.9 else (MINT if t > 4.6 else COPPER), outline=INK, width=4)
        for bx in (588, 652): d.ellipse([bx + shake - 5, y - 30, bx + shake + 5, y - 20], fill=INK); d.ellipse([bx + shake - 5, y + 20, bx + shake + 5, y + 30], fill=INK)
    else: crack(d, 620, y, 26); drips(d, 620, y + 12, GRAPE, t, 90)
    robot(d, 470, y)
    rows = [(0.9, "Try 1: fix 3,195 answers, throw out 1,116", CREAM), (2.0, "That made it worse. The patch comes off.", RED), (3.7, "Try 2: throw out all 4,311 it doubts", CREAM), (4.6, "Better: 0.933 up to 0.939. It keeps this one.", MINT)]
    for i, (at, line, col) in enumerate(rows):
        if t > at: text(d, (64, 430 + i * 48), line, VT(38), (242, 100, 70) if col == RED else col, "lm")
    text(d, (W - 64, 640), "from a recorded run", VT(28), NOTE, "rm")

def s_honest(d, t):
    header(d, TITLE, "3  HOW GOOD IS IT?", t)
    text(d, (64, 118), "Finding is easy for it. Mending is harder.", VT(46), SUN)
    for i, (label, pct, col, note) in enumerate([("faults found", 100, MINT, "21 of 21"), ("score won back, new faults", 26, ORANGE, "26%"), ("score won back, known faults", 17, SUN, "17%")]):
        y = 210 + i * 92; k = prog(t, 0.4 + i * 0.4, 0.9)
        text(d, (64, y), label, VT(34), CREAM, "lm")
        d.rectangle([64, y + 22, 64 + 900, y + 52], fill=FRAME); d.rectangle([64, y + 22, 64 + int(900 * pct / 100 * k), y + 52], fill=col)
        text(d, (990, y + 37), note, PIX(20), col, "lm")
    if t > 2.0: text(d, (64, 512), "Measured over 264 recorded runs.", VT(36), CREAM, "lm")
    if t > 2.6: text(d, (64, 560), "An AI model choosing the repairs did no better than plain rules.", VT(34), NOTE, "lm")
    if t > 3.2: text(d, (64, 608), "Stuck? It stops, and leaves a note for a person.", VT(36), ORANGE, "lm")

def s_yours(d, t):
    header(d, TITLE, "4  YOUR DATA", t)
    text(d, (64, 118), "On your data, it asks first", VT(46), SUN)
    y = 260; ok = t > 2.0
    pipe(d, [(-20, y), (W + 20, y)], SUN, 50)
    for x in (150, 1130): ring(d, x, y, 50)
    if ok: ring(d, 700, y, 60, col=MINT)
    else: crack(d, 700, y, 22); drips(d, 700, y + 8, SUN, t, 80)
    robot(d, 560, y)
    text(d, (64, 420), "Found a leak. A patch is ready. Go ahead?", VT(38), CREAM, "lm")
    for i, (label, on) in enumerate([("Yes, mend it", True), ("No, leave it", False)]):
        box(d, 64 + i * 270, 456, 240, 62, fill=CREAM if on and t > 1.5 else FRAME, outline=CREAM); text(d, (184 + i * 270, 487), label, VT(34), INK if on and t > 1.5 else CREAM, "mm")
    if ok: text(d, (64, 580), "You get the repaired table and a list of every cell it changed.", VT(36), MINT, "lm")

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 160), "Self-Healing ML Agent", PIX(34), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 230), "Break a pipe yourself:", VT(40), mix(INK, SUN, prog(t, 0.3, 0.5)), "mm")
    if t > 0.5:
        box(d, W // 2 - 460, 280, 920, 70, fill=CREAM, outline=INK)
        text(d, (W // 2, 315), "simran-kalkeri.github.io/self-healing-pipeline-agent", VT(38), INK, "mm")
        text(d, (W // 2, 385), "github.com/simran-kalkeri/self-healing-pipeline-agent", VT(30), NOTE, "mm")
    for i, (_, c) in enumerate(PIPES): pipe(d, [(320 + i * 160, 460), (480 + i * 160, 460)], c, 18)
    for i in range(3): ring(d, 480 + i * 160, 460, 18)
    text(d, (W // 2, 550), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.1, 0.5)), "mm")

main([(0.0, 3.6, s_title), (3.6, 7.8, s_quiet), (7.8, 12.4, s_find), (12.4, 18.2, s_mend), (18.2, 22.8, s_honest), (22.8, 26.8, s_yours), (26.8, 30.0, s_end)])
