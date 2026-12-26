# 30-second One Shelf explainer. Facts come from knowledge/one-shelf.md (the README, the tests and
# bench/reorder.json in the one-shelf repo). Colours follow the project site: salmon, plum, kite pink, mustard.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-one-shelf-video.py out.mp4  |  --frames dir
import random
from video_kit import *
set_tone("Software")

TITLE = "One Shelf"
SALMON = (250, 168, 150); KITE = (236, 72, 146); PLUM = (176, 128, 214); MUSTARD = (246, 196, 72)
PEOPLE = [(232, 92, 60), (70, 160, 110), (246, 196, 72), (110, 140, 220), (236, 72, 146), (241, 230, 210), (176, 128, 214)]

def kite(d, x, y, s=16, fill=KITE):
    d.polygon([(x, y - s), (x + s * 0.75, y), (x, y + s), (x - s * 0.75, y)], fill=fill)
    d.line([(x, y - s), (x, y + s)], fill=PANEL, width=2); d.line([(x - s * 0.75, y), (x + s * 0.75, y)], fill=PANEL, width=2)

def person(d, x, y, col, s=1.0, dim=False):
    c = mix(col, PANEL, 0.7) if dim else col
    d.ellipse([x - 5 * s, y - 16 * s, x + 5 * s, y - 6 * s], fill=mix((120, 80, 50), PANEL, 0.7) if dim else (120, 80, 50))
    d.rectangle([x - 6 * s, y - 5 * s, x + 6 * s, y + 10 * s], fill=c)

def shelf(d, x, y, w, n, label, col):
    for k in range(2):
        d.rectangle([x, y + k * 90 + 70, x + w, y + k * 90 + 80], fill=PLUM)
    d.rectangle([x, y, x + 10, y + 180], fill=PLUM); d.rectangle([x + w - 10, y, x + w, y + 180], fill=PLUM)
    for i in range(n):
        kite(d, x + 34 + (i % 5) * (w - 60) / 4.6, y + 40 + (i // 5) * 90, 18)
    text(d, (x + w // 2, y + 214), label, VT(34), col, "mm")

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(180 - 30 * (1 - k))
    text(d, (W // 2, y), "One Shelf", PIX(60), mix(INK, CREAM, k), "mm")
    for i in range(int(10 * prog(t, 0.5, 0.8))): kite(d, W // 2 - 270 + i * 60, y + 66, 14, [KITE, MUSTARD][i % 2])
    text(d, (W // 2, y + 140), typed("The shop and its stock room, on one count.", t, 0.9, 40), VT(44), SALMON, "mm")
    text(d, (W // 2, y + 188), "so it never sells what isn't there", VT(34), mix(INK, CREAM, prog(t, 2.0, 0.4)), "mm")
    chips(d, ["React", "Node.js", "MongoDB", "WebSockets"], y + 250, t, 2.4, size=32, filled=True, colors=[SALMON, MUSTARD, MINT, PLUM])

def s_one(d, t):
    header(d, TITLE, "ONE COUNT", t)
    text(d, (64, 122), typed("Buy one in front, and it's gone in the back", t, 0.2, 45), VT(44), SALMON)
    n = 10 - (t > 1.6) - (t > 2.6)
    shelf(d, 110, 220, 420, n, "the shop", SALMON); shelf(d, 750, 220, 420, n, "the stock room", MUSTARD)
    for x in (320, 960): text(d, (x, 520), f"{n} kites", PIX(22), CREAM, "mm")
    if 1.3 < t < 3.0: person(d, 90, 300, PEOPLE[(t > 2.2) + 3], 2.2)
    d.line([(560, 340), (720, 340)], fill=GREY, width=3)
    text(d, (640, 310), "same shelf", VT(28), NOTE, "mm")
    if t > 3.2: text(d, (W // 2, 590), "Shoppers see In stock, Only 3 left or Sold out. Staff see the count.", VT(32), CREAM, "mm")

random.seed(7); CROWD = [random.choice(PEOPLE) for _ in range(200)]; LUCKY = set(random.sample(range(200), 10))
def s_rush(d, t):
    header(d, TITLE, "1  THE LAST 10", t)
    text(d, (64, 122), "10 kites. 200 people press buy at once.", VT(44), MUSTARD)
    left = 10 - int(10 * clamp((t - 1.4) / 1.6))
    for i in range(10): kite(d, 90 + i * 44, 210, 15, KITE if i < left else FRAME)
    text(d, (560, 210), f"{left} left", PIX(20), CREAM, "lm")
    k = clamp((t - 1.4) / 1.6)
    for i, c in enumerate(CROWD):
        x = 84 + (i % 25) * 45; y = 300 + (i // 25) * 34
        won = i in LUCKY and k >= (sorted(LUCKY).index(i) + 1) / 10
        person(d, x, y, c, 1.0, dim=k >= 1 and not won)
        if won: kite(d, x + 12, y - 16, 7, MUSTARD)
    if t > 3.3:
        box(d, 64, 584, 1150, 66, fill=CREAM, outline=INK)
        text(d, (90, 617), "Exactly 10 get one, never 11. The tests check it on every run.", VT(34), INK, "lm")

STEPS = ["set the kite aside", "save the count and why", "copy it to the ledger", "send the order"]
def s_plug(d, t):
    header(d, TITLE, "2  PULL THE PLUG", t)
    text(d, (64, 122), "What if the power goes out mid-order?", VT(44), SALMON)
    off = 1.7 < t < 2.6
    x = 1060; d.line([(x, 150), (x, 210)], fill=GREY, width=3)
    d.pieslice([x - 60, 200, x + 60, 300], 180, 360, fill=PLUM)
    if not off: d.polygon([(x - 50, 252), (x + 50, 252), (x + 140, 520), (x - 140, 520)], fill=mix(PANEL, MUSTARD, 0.25)); d.ellipse([x - 18, 236, x + 18, 272], fill=MUSTARD)
    else: d.ellipse([x - 18, 236, x + 18, 272], fill=FRAME)
    for i, s in enumerate(STEPS):
        y = 220 + i * 76; done = t > 0.6 + i * 0.5 and not (i >= 2 and t < 3.0)
        cut = i == 2 and 1.7 < t < 3.0
        box(d, 64, y, 600, 58, fill=FRAME, outline=RED if cut else (MINT if done else GREY))
        text(d, (90, y + 29), s, VT(34), CREAM if done else NOTE, "lm")
        if done: text(d, (630, y + 29), "ok", VT(32), MINT, "rm")
        if cut: text(d, (630, y + 29), "power cut", VT(32), RED, "rm")
    if t > 2.6: text(d, (64, 560), "Start again: it picks up where it stopped.", VT(34), CREAM)
    if t > 3.4: text(d, (64, 604), "A test cuts it at every write, then checks the ledger adds up.", VT(30), MINT)

def s_line(d, t):
    header(d, TITLE, "3  A FAIR LINE", t)
    text(d, (64, 122), "Sold out? Press Notify me and join the line.", VT(44), MUSTARD)
    d.rectangle([64, 470, W - 64, 476], fill=PLUM)
    got = 2 if t > 1.6 else 0; moved = t > 3.0
    for i in range(6):
        x = 220 + i * 150; c = PEOPLE[i]
        person(d, x, 420, c, 3.0, dim=(i == 1 and moved))
        text(d, (x, 506), str(i + 1), PIX(18), CREAM, "mm")
        keep = (i < got and not (i == 1 and moved)) or (i == 2 and moved)
        if keep:
            kite(d, x, 300, 20)
            text(d, (x, 548), "kept 24 h", VT(28), MINT, "mm")
    if t > 1.0: text(d, (64, 220), "2 kites come back", VT(34), CREAM)
    if moved: text(d, (64, 600), "Number 2 didn't buy in 24 hours, so it went to number 3.", VT(32), SALMON)
    else: text(d, (64, 600), "Whoever asked first gets the next one.", VT(32), CREAM)

WAYS = [("fewer than 10 left", 307, 20, GREY), ("18 days of it left", 23, 21, SALMON), ("One Shelf's advice", 12, 27, MINT)]
def s_order(d, t):
    header(d, TITLE, "4  WHEN TO ORDER", t)
    text(d, (64, 122), "Who went home with nothing?", VT(44), SALMON)
    text(d, (64, 168), "Out of 1,000 people over a year of invented sales, 400 products", VT(30), NOTE)
    for j, (name, n, vans, col) in enumerate(WAYS):
        x0 = 64 + j * 400; k = prog(t, 0.5 + j * 0.5, 1.0); shown = int(n * k)
        for i in range(shown):
            px = x0 + 10 + (i % 26) * 13; py = 470 - (i // 26) * 18
            d.rectangle([px, py - 10, px + 7, py + 4], fill=PEOPLE[i % 7]); d.ellipse([px, py - 16, px + 7, py - 9], fill=(120, 80, 50))
        d.rectangle([x0, 480, x0 + 350, 486], fill=PLUM)
        text(d, (x0, 530), f"{shown}", PIX(32), col); text(d, (x0, 586), "order when " + name if j < 2 else name, VT(30), CREAM)
        if t > 3.0: text(d, (x0, 620), f"{vans} deliveries a year", VT(28), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 170), "One Shelf", PIX(48), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 240), "Send 200 people after 10 kites:", VT(38), mix(INK, SALMON, prog(t, 0.3, 0.5)), "mm")
    if t > 0.5:
        box(d, W // 2 - 400, 290, 800, 70, fill=CREAM, outline=INK)
        text(d, (W // 2, 325), "simran-kalkeri.github.io/one-shelf", VT(38), INK, "mm")
        text(d, (W // 2, 395), "github.com/simran-kalkeri/one-shelf   npm run demo", VT(30), NOTE, "mm")
    for i in range(10): kite(d, W // 2 - 270 + i * 60, 470, 12, [KITE, MUSTARD][i % 2])
    text(d, (W // 2, 550), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.1, 0.5)), "mm")

main([(0.0, 3.6, s_title), (3.6, 8.0, s_one), (8.0, 13.2, s_rush), (13.2, 18.4, s_plug), (18.4, 22.8, s_line), (22.8, 27.0, s_order), (27.0, 30.0, s_end)])
