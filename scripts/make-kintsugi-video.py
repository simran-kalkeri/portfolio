# 30-second Kintsugi Search Engine explainer. Facts come from knowledge/kintsugi-search.md, and every search
# shown is a real result from the engine on its made-up sample shop.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-kintsugi-video.py out.mp4  |  --frames dir
import math
import random
from video_kit import *
set_tone("Data")  # butter yellow, like the Data pages

TITLE = "Kintsugi Search"
GOLD = (245, 190, 60)
CRACKS = [[(-84, 0), (-70, 34), (-88, 74), (-70, 118), (-80, 200)], [(72, 0), (88, 40), (70, 80), (87, 122), (72, 200)]]

def bowl(d, cx, top, r, words, apart=0.0, gold=0.0, col=INK):
    """A bowl in three pieces. `apart` pulls them open, `gold` pours the seams from 0 to 1."""
    s = r / 200
    rim = lambda x: top + r * 0.92 * math.sqrt(max(0, 1 - (x / r) ** 2))
    def seam(c):  # the crack, stopped where it meets the bottom of the bowl
        pts = [(x * s, y * s) for x, y in c]
        return [(x, min(top + y, rim(x))) for x, y in pts]
    a, b = seam(CRACKS[0]), seam(CRACKS[1])
    arc = lambda x1, x2: [(x1 + (x2 - x1) * i / 24, rim(x1 + (x2 - x1) * i / 24)) for i in range(25)]
    pieces = [([(-r, top)] + a + arc(a[-1][0], -r), (-46, 16, )), (a + arc(a[-1][0], b[-1][0]) + b[::-1], (0, 34)), (b + arc(b[-1][0], r) + [(r, top)], (46, 10))]
    for pts, (ox, oy) in pieces:
        p = [(cx + x + ox * apart * s, y + oy * apart * s) for x, y in pts]
        d.polygon(p, fill=CREAM)
        if apart > 0.02: d.line(p + [p[0]], fill=(196, 180, 150), width=3)
    f = VT(int(86 * s)); cw = 52 * s  # letters sit on five fixed places, clear of the cracks
    for row, w in enumerate(words):
        x0 = -2.5 * cw; y = top + (54 + row * 66) * s
        for i, ch in enumerate(w):
            mid = x0 + cw * (i + .5)
            ox, oy = (0, 0) if apart == 0 else pieces[0 if mid < -79 * s else 2 if mid > 79 * s else 1][1]
            c = col(row, i) if callable(col) else col
            text(d, (cx + mid + ox * apart * s, y + oy * apart * s), ch, f, c, "mm")
    if gold > 0:
        for c in (a, b):
            n = max(2, int(gold * 40)); L = []
            for i in range(n):
                u = i / 39 * (len(c) - 1); j = min(int(u), len(c) - 2); q = u - j
                L.append((cx + c[j][0] + (c[j + 1][0] - c[j][0]) * q, c[j][1] + (c[j + 1][1] - c[j][1]) * q))
            d.line(L, fill=GOLD, width=max(3, int(9 * s)), joint="curve")
    d.rectangle([cx - r - 4 * s - 46 * apart * s, top - 8 * s, cx + r + 4 * s + 46 * apart * s, top + 3], fill=(212, 164, 104)) if apart < 0.02 else None
    if apart < 0.02: d.rectangle([cx - 62 * s, top + r * 0.9, cx + 62 * s, top + r * 0.9 + 16 * s], fill=(212, 164, 104))

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(180 - 30 * (1 - k))
    text(d, (W // 2, y), "Kintsugi Search", PIX(50), mix(INK, CREAM, k), "mm")
    n = int(760 * prog(t, 0.5, 0.6)); x0 = W // 2 - 380
    if n > 8: d.line([(x0 + i, y + 56 + (8 if (i // 38) % 2 else -4)) for i in range(0, n, 38)] + [(x0 + n, y + 56)], fill=GOLD, width=7)
    text(d, (W // 2, y + 118), typed("A shop search that mends what you typed", t, 0.9, 40), VT(44), YELLOW, "mm")
    text(d, (W // 2, y + 166), "Began during an internship at KnitSpace", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["Python", "Flask", "BM25", "SQLite"], y + 226, t, 2.3, size=32, filled=True, colors=[SKY, MINT, YELLOW, BLUSH])

def searchbar(d, y, s, t, start=0.2):
    box(d, 64, y, W - 128, 74, fill=CREAM, outline=INK)
    q = typed(s, t, start, 14)
    text(d, (92, y + 37), q + ("_" if int(t * 3) % 2 == 0 else ""), VT(44), INK, "lm")
    d.rectangle([W - 210, y + 10, W - 78, y + 64], fill=RED); text(d, (W - 144, y + 37), "Search", VT(32), CREAM, "mm")

def s_break(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    searchbar(d, 116, "blak bootz", t)
    broke = t > 2.0
    bowl(d, 400, 270, 200, ["blak", "bootz"], apart=ease((t - 2.0) / 0.35) if broke else 0)
    if t > 1.4:
        text(d, (720, 330), "0 found", PIX(34), RED if broke else CREAM, "lm")
        text(d, (720, 396), "when words must match exactly.", VT(36), CREAM, "lm")
    if t > 2.6: text(d, (720, 470), "The shop had black boots all along.", VT(36), YELLOW, "lm")

NEW = {(0, 3), (1, 4)}  # the letters that changed: blac-k and boot-s
FOUND = [("Kestrelle Willow 24 boots", "black", "7,549"), ("Kestrelle Dune 17 boots", "silver", "2,999"), ("Quillon Breeze 22 boots", "purple", "6,549")]

def s_mend(d, t):
    header(d, TITLE, "1  MEND", t)
    text(d, (64, 122), "It mends the words, and shows you where", VT(42), YELLOW)
    close = 1 - ease((t - 0.3) / 0.7) if t > 0.3 else 1
    done = t > 1.0
    bowl(d, 350, 230, 210, ["black", "boots"] if done else ["blak", "bootz"], apart=0 if done else max(close, 0.03),
         gold=clamp((t - 1.0) / 1.1), col=(lambda r, i: (176, 112, 8) if (r, i) in NEW else INK) if done else INK)
    for i, (a, b) in enumerate([("blak", "black"), ("bootz", "boots")]):
        if t < 1.6 + i * 0.4: continue
        y = 196 + i * 76
        box(d, 660, y, 556, 60, fill=FRAME, outline=GOLD)
        text(d, (690, y + 30), a, VT(38), GREY, "lm"); d.polygon([(842, y + 20), (866, y + 30), (842, y + 40)], fill=GOLD)
        text(d, (900, y + 30), b, VT(38), CREAM, "lm")
    if t > 2.7: text(d, (660, 372), "60 found. First three:", VT(30), NOTE, "lm")
    for i, (n, c, _) in enumerate(FOUND):
        if t < 2.9 + i * 0.25: continue
        y = 396 + i * 52
        d.rectangle([660, y, 1216, y + 44], fill=PANEL, outline=CREAM if i == 0 else FRAME, width=2)
        text(d, (682, y + 22), n, VT(30), CREAM, "lm"); text(d, (1196, y + 22), c, VT(30), YELLOW if i == 0 else NOTE, "rm")
    text(d, (64, 612), typed("One click searches for exactly what you typed instead.", t, 3.4, 55), VT(32), MINT)

SLIPS = [("Spelled by ear", "headfones", "headphones", True), ("Run together", "wirelessmouse", "wireless mouse", True),
         ("Typed apart", "key bord", "keyboard", True), ("Not sold here", "sofa", "left alone, and it says so", False)]

def s_slips(d, t):
    header(d, TITLE, "2  HOW", t)
    text(d, (64, 122), "Slips people really make count as small mistakes", VT(42), YELLOW)
    for i, (why, a, b, ok) in enumerate(SLIPS):
        if t < 0.3 + i * 0.6: continue
        y = 186 + i * 88; col = GOLD if ok else BLUSH
        box(d, 64, y, W - 128, 70, fill=FRAME, outline=col)
        text(d, (90, y + 35), why, VT(30), NOTE, "lm"); text(d, (380, y + 35), a, VT(40), CREAM, "lm")
        if t > 0.6 + i * 0.6:
            d.polygon([(700, y + 23), (728, y + 35), (700, y + 47)], fill=col); text(d, (764, y + 35), b, VT(40), col, "lm")
    text(d, (64, 580), "No list of typos. It compares each word with the shop's own words.", VT(34), CREAM)

def s_bench(d, t):
    header(d, TITLE, "3  TEST", t)
    on = t > 1.9
    text(d, (64, 122), "200 searches, each broken on purpose", VT(42), YELLOW)
    miss = 87; early = {31, 96, 158}
    lit = clamp((t - 2.0) / 1.3) * 25
    for i in range(200):
        c, r = i % 25, i // 25; x = 64 + c * 46.5; y = 184 + r * 35
        good = i in early or (on and c < lit and i != miss)
        d.pieslice([x, y - 13, x + 34, y + 21], 0, 180, fill=CREAM if good else FRAME)
        if good: d.line([(x + 17, y + 4), (x + 13, y + 10), (x + 20, y + 14), (x + 17, y + 20)], fill=(214, 150, 20), width=3)
    d.rectangle([64, 492, 134, 526], fill=GOLD if on else GREY); d.rectangle([(102 if on else 68), 496, (130 if on else 96), 522], fill=CREAM)
    text(d, (154, 509), "repair on" if on else "repair off", VT(36), CREAM, "lm")
    n = 3 if not on else 3 + round(196 * clamp((t - 2.0) / 1.3))
    text(d, (420, 509), f"{n} of 200", PIX(28), GOLD if on else CREAM, "lm")
    text(d, (760, 509), "put a right product first", VT(34), CREAM, "lm")
    text(d, (64, 584), typed("None of the 200 correctly typed searches was changed.", t, 3.3, 60), VT(34), MINT)
    text(d, (64, 630), "Measured on a made-up shop of 450 products.", VT(28), NOTE)

def s_urn(d, t):
    header(d, TITLE, "4  REMEMBER", t)
    text(d, (64, 122), "What people open moves up, gently", VT(42), YELLOW)
    half = lambda v: 78 + 92 * math.sin(math.pi * (0.08 + 0.78 * v)) + (26 * (1 - v / 0.1) if v < 0.1 else 0)
    side = [(half(i / 40), 200 + i / 40 * 340) for i in range(41)]
    pot = [(310 - x, y) for x, y in side] + [(310 + x, y) for x, y in side[::-1]]
    d.polygon(pot, fill=PANEL); d.line(pot, fill=CREAM, width=7, joint="curve")
    d.rectangle([310 - 104, 540, 310 + 104, 556], fill=(212, 164, 104))
    n = min(5, int(max(0, t - 0.9) / 0.4))
    spots = [(238 + i * 36, 518) for i in range(5)] + [(230 + i * 40, 482) for i in range(5)]
    for i in range(5 + n):
        x, y = spots[i]
        if i == 4 + n and n: y = int(240 + (y - 240) * clamp(((t - 0.9) % 0.4) / 0.25 if n < 5 else 1))
        d.ellipse([x - 17, y - 17, x + 17, y + 17], fill=GOLD if i > 4 else CREAM, outline=INK, width=2)
    rows = [("5 plain balls to start", "so one early click can't take over", CREAM), ("+1 for every click", "one per visitor, search and product", GOLD), ("At most half a score more", "matching the words still comes first", MINT)]
    for i, (a, b, col) in enumerate(rows):
        if t < 0.4 + i * 0.6: continue
        y = 214 + i * 116
        box(d, 580, y, 636, 96, fill=FRAME, outline=col)
        text(d, (606, y + 32), a, PIX(17), col, "lm"); text(d, (606, y + 70), b, VT(31), CREAM, "lm")

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 150), "Kintsugi Search", PIX(40), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 214), "Go on, spell it badly:", VT(38), mix(INK, YELLOW, prog(t, 0.3, 0.5)), "mm")
    if t > 0.5:
        x = W // 2 - 400
        box(d, x, 258, 800, 70, fill=CREAM, outline=INK)
        text(d, (W // 2, 293), "simran-kalkeri.github.io/search-engine", VT(36), INK, "mm")
        text(d, (W // 2, 362), "github.com/simran-kalkeri/search-engine", VT(30), NOTE, "mm")
    bowl(d, W // 2, 430, 110, [], gold=clamp((t - 0.7) / 0.8))
    text(d, (W // 2, 610), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.0, 0.5)), "mm")

main([(0.0, 3.7, s_title), (3.7, 7.8, s_break), (7.8, 13.2, s_mend), (13.2, 17.4, s_slips), (17.4, 22.9, s_bench), (22.9, 27.0, s_urn), (27.0, 30.0, s_end)])
