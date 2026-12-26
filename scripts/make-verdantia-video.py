# 30-second Verdantia explainer. Facts come from knowledge/verdantia.md; the station map and distances are
# the ones in the project's assets/plan.js, traced from the team's hand-drawn plan.
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-verdantia-video.py out.mp4  |  --frames dir
from functools import lru_cache
import math
from video_kit import *
set_tone("Software")  # cream, like the Software pages

TITLE = "Verdantia"
LINES = [
    [(17, 62, 722), (0, 190, 712), (13, 328, 735), (0, 410, 780), (9, 497, 882), (0, 560, 985), (5, 635, 1037), (0, 710, 1062), (1, 757, 1103)],
    [(1, 757, 1103), (2, 868, 1060), (0, 925, 1005), (6, 948, 960), (0, 990, 905), (10, 1042, 865), (0, 1105, 805), (14, 1147, 752), (0, 1180, 665), (18, 1282, 580), (0, 1420, 505), (21, 1505, 407), (0, 1545, 290), (24, 1595, 207)],
    [(1, 757, 1103), (0, 768, 1170), (3, 805, 1250), (7, 888, 1368), (0, 960, 1430), (11, 1055, 1445), (0, 1130, 1455), (15, 1213, 1435), (0, 1290, 1550), (19, 1408, 1672), (0, 1500, 1702), (22, 1610, 1695)],
    [(1, 757, 1103), (0, 690, 1130), (4, 632, 1162), (0, 582, 1215), (8, 577, 1298), (12, 607, 1437), (0, 640, 1540), (16, 650, 1625), (0, 645, 1750), (20, 575, 1865), (0, 480, 1888), (23, 370, 1868), (0, 190, 1868), (0, 75, 1830), (25, 28, 1735), (0, 32, 1630), (0, 100, 1530), (0, 200, 1492), (26, 290, 1490), (0, 335, 1430), (0, 310, 1330), (0, 230, 1250), (0, 140, 1205), (27, 62, 1195)]]
KM = {(1, 2): 1, (1, 3): 1, (1, 4): 1, (1, 5): 1, (2, 6): 2, (6, 10): 1.5, (10, 14): 2, (14, 18): 3, (18, 21): 5, (21, 24): 4, (3, 7): 1.5, (7, 11): 2, (11, 15): 3,
      (15, 19): 5, (19, 22): 4, (4, 8): 2, (8, 12): 1.5, (12, 16): 2, (16, 20): 3, (20, 23): 2, (23, 25): 4, (25, 26): 5, (26, 27): 6, (5, 9): 1.5, (9, 13): 2, (13, 17): 3}
MX, MY, MS = 720, 128, 0.262  # where the map sits
at = lambda x, y: (MX + x * MS, MY + y * MS)
STATIONS, LINKS = {}, {}
for line in LINES:
    last, pts = None, []
    for n, x, y in line:
        pts.append(at(x, y))
        if n:
            STATIONS[n] = at(x, y)
            if last: LINKS[tuple(sorted((last, n)))] = pts if last < n else pts[::-1]
            last, pts = n, [at(x, y)]

def prim():
    inside, order = {1}, []
    while len(inside) < 27:
        a, b = min((k for k in KM if (k[0] in inside) != (k[1] in inside)), key=lambda k: KM[k])
        order.append((a, b) if a in inside else (b, a)); inside |= {a, b}
    return order
ORDER = prim()

def shortest(a, b):
    dist, prev, todo = {a: 0}, {}, {a}
    done = set()
    while todo:
        u = min(todo, key=dist.get); todo.remove(u); done.add(u)
        if u == b: break
        for (p, q), km in KM.items():
            if u in (p, q):
                v = q if u == p else p
                if v not in done and dist[u] + km < dist.get(v, 1e9): dist[v] = dist[u] + km; prev[v] = u; todo.add(v)
    way = [b]
    while way[-1] != a: way.append(prev[way[-1]])
    return way[::-1], dist[b]

def leg(a, b): p = LINKS[tuple(sorted((a, b)))]; return p if a < b else p[::-1]
def part(pts, k):
    """The first share k of a line, and its end point."""
    L = [math.dist(p, q) for p, q in zip(pts, pts[1:])]; s = k * sum(L); out = [pts[0]]
    for (p, q), l in zip(zip(pts, pts[1:]), L):
        if s <= l: f = s / l if l else 0; out.append((p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f)); break
        out.append(q); s -= l
    return out

def stations(d, lit, size=12):
    for n, (x, y) in STATIONS.items():
        on = n in lit
        d.ellipse([x - size, y - size, x + size, y + size], fill=CREAM if on else FRAME, outline=RED if on else GREY, width=2)
        text(d, (x, y), str(n), VT(20), INK if on else NOTE, "mm")

def board(d):
    d.rectangle([MX - 26, MY - 6, MX + 1668 * MS + 26, MY + 1928 * MS + 6], fill=PANEL, outline=GREY, width=2)
    d.line([at(*q) for q in [(1700, 1190), (1560, 1260), (1440, 1390), (1370, 1540), (1270, 1640), (1104, 1735), (880, 1800), (640, 1890), (575, 1920)]], fill=(44, 74, 96), width=22, joint="curve")  # the river in assets/city.js

@lru_cache
def plan(): return Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "verdantia-plan.webp")).convert("RGB").resize((415, 480))

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "Verdantia", PIX(60), mix(INK, CREAM, k), "mm")
    w = int(600 * prog(t, 0.5, 0.6)); x0 = W // 2 - 300
    d.rectangle([x0, y + 52, x0 + w, y + 55], fill=NOTE); d.rectangle([x0, y + 63, x0 + w, y + 66], fill=NOTE)
    for i in range(0, w, 20): d.rectangle([x0 + i, y + 49, x0 + i + 5, y + 69], fill=RED)
    text(d, (W // 2, y + 118), typed("We drew a city. Then we had to run it.", t, 0.9, 40), VT(44), YELLOW, "mm")
    text(d, (W // 2, y + 166), "A four-person project for our algorithms course, KLE Tech", VT(32), mix(INK, CREAM, prog(t, 1.9, 0.4)), "mm")
    chips(d, ["Dijkstra", "Prim", "Hashing", "Sorting"], y + 226, t, 2.3, size=32, filled=True, colors=[SKY, MINT, YELLOW, BLUSH])

def s_plan(d, t):
    header(d, TITLE, "THE PLAN", t)
    d._image.paste(plan(), (130, 128)); d.rectangle([126, 124, 549, 612], outline=CREAM, width=4)
    text(d, (337, 640), "our hand-drawn plan", VT(30), NOTE, "mm")
    text(d, (640, 150), typed("A made-up green city", t, 0.3, 40), VT(46), YELLOW)
    rows = [("20 lakh", "people to move", MINT), ("27", "metro stations", SKY), ("6", "railway problems", BLUSH)]
    for i, (a, b, col) in enumerate(rows):
        if t < 0.9 + i * 0.5: continue
        y = 226 + i * 106
        box(d, 640, y, 576, 86, fill=FRAME, outline=col)
        text(d, (668, y + 43), a, PIX(24), col, "lm"); text(d, (890, y + 43), b, VT(34), CREAM, "lm")
    if t > 2.7: text(d, (640, 574), "Each problem gets a classic algorithm.", VT(34), CREAM)

def s_prim(d, t):
    header(d, TITLE, "1  LAY THE TRACK", t)
    text(d, (64, 122), "Reach everyone with", VT(46), YELLOW); text(d, (64, 166), "the least track", VT(46), YELLOW)
    board(d)
    n = clamp((t - 0.6) / 2.9) * 26; lit = {1}; km = 0
    for i, (a, b) in enumerate(ORDER):
        k = clamp(n - i)
        if k <= 0: break
        d.line(part(leg(a, b), k), fill=RED, width=6, joint="curve")
        if k >= 1: lit.add(b); km += KM[tuple(sorted((a, b)))]
    stations(d, lit)
    text(d, (64, 256), "Start at station 1. Keep adding", VT(32), CREAM); text(d, (64, 292), "the shortest link to somewhere new.", VT(32), CREAM)
    text(d, (64, 376), f"{km:g} km", PIX(40), CREAM); text(d, (64, 440), f"of track, {len(lit)} of 27 stations", VT(34), NOTE)
    if t > 3.8:
        box(d, 64, 500, 560, 92, fill=CREAM, outline=INK)
        text(d, (88, 530), "Prim's algorithm gives back", VT(32), INK, "lm"); text(d, (88, 564), "the same 26 links we drew.", VT(32), INK, "lm")

ROUTE, ROUTE_KM = shortest(17, 22)
def s_route(d, t):
    header(d, TITLE, "2  FIND THE WAY", t)
    text(d, (64, 122), "The shortest way there", VT(46), YELLOW)
    board(d)
    for p in LINKS.values(): d.line(p, fill=GREY, width=4, joint="curve")
    n = clamp((t - 0.8) / 2.8) * (len(ROUTE) - 1); seen = {ROUTE[0]}; km = 0; train = STATIONS[17]
    for i, (a, b) in enumerate(zip(ROUTE, ROUTE[1:])):
        k = clamp(n - i)
        if k <= 0: break
        p = part(leg(a, b), k); d.line(p, fill=YELLOW, width=7, joint="curve"); train = p[-1]
        if k >= 1: seen.add(b); km += KM[tuple(sorted((a, b)))]
    stations(d, seen | {22})
    x, y = train; d.rectangle([x - 17, y - 12, x + 17, y + 10], fill=RED, outline=CREAM, width=2); d.rectangle([x - 11, y - 7, x - 3, y], fill=CREAM); d.rectangle([x + 3, y - 7, x + 11, y], fill=CREAM)
    for i, (a, b) in enumerate([("From", "17"), ("To", "22")]):
        box(d, 64 + i * 190, 196, 170, 100, fill=CREAM, outline=INK)
        text(d, (84 + i * 190, 220), a, VT(26), INK, "lm"); text(d, (84 + i * 190, 262), b, PIX(26), RED, "lm")
    text(d, (64, 340), f"{km:g} km", PIX(40), CREAM); text(d, (64, 404), f"{len(seen) - 1} of {len(ROUTE) - 1} stops", VT(34), NOTE)
    text(d, (64, 480), "Dijkstra's algorithm.", VT(36), MINT); text(d, (64, 520), "It also sets the fares and", VT(32), CREAM); text(d, (64, 554), "plans the supply routes.", VT(32), CREAM)

BOARD = [("09:05", 22), ("07:40", 13), ("10:20", 27), ("08:15", 24), ("07:10", 8)]
def s_station(d, t):
    header(d, TITLE, "3  KEEP ORDER", t)
    text(d, (64, 122), "Three more jobs, three more ideas", VT(46), YELLOW)
    k = ease((t - 1.0) / 0.9); order = sorted(BOARD)
    box(d, 64, 196, 366, 330, fill=PANEL, outline=YELLOW)
    text(d, (88, 226), "Sort the trains", VT(34), YELLOW, "lm")
    for i, r in enumerate(BOARD):
        y = 280 + (i + (order.index(r) - i) * k) * 48
        text(d, (88, y), r[0], VT(38), CREAM, "lm"); text(d, (216, y), f"Station {r[1]}", VT(38), YELLOW, "lm")
    box(d, 457, 196, 366, 330, fill=PANEL, outline=MINT)
    text(d, (481, 226), "Hash a name", VT(34), MINT, "lm")
    if t > 1.4: text(d, (481, 272), "Meera", VT(38), CREAM, "lm")
    if t > 1.8: text(d, (590, 272), "> 929", VT(38), CREAM, "lm")
    if t > 2.2: text(d, (700, 272), "> 6", VT(38), MINT, "lm")
    for i in range(12):
        x = 481 + i % 4 * 80; y = 304 + i // 4 * 70; on = i == 5 and t > 2.2
        d.rectangle([x, y, x + 70, y + 60], fill=CREAM if on else FRAME, outline=MINT, width=3 if on else 1); text(d, (x + 12, y + 18), str(i + 1), VT(26), INK if on else NOTE, "lm")
    box(d, 850, 196, 366, 330, fill=PANEL, outline=BLUSH)
    text(d, (874, 226), "Search lost and found", VT(34), BLUSH, "lm")
    tape = "left shoe, red umbrella, house keys"; w = VT(38).getlength("a"); hit = tape.index("umbrella")
    s = int(clamp((t - 2.0) / 1.6) * hit); shown = max(0, s - 7)
    text(d, (874, 326), tape[shown:shown + 20], VT(38), CREAM, "lm")
    x = 874 + (s - shown) * w; d.rectangle([x - 4, 300, x + 8 * w + 4, 352], outline=GREEN if s == hit else RED, width=4)
    text(d, (874, 404), "found: umbrella" if s == hit else "looking for umbrella", VT(34), GREEN if s == hit else NOTE, "lm")
    text(d, (874, 456), "Slide the word along and", VT(28), NOTE, "lm"); text(d, (874, 486), "check every place.", VT(28), NOTE, "lm")
    text(d, (64, 580), "The same name always opens the same locker.", VT(32), CREAM); text(d, (64, 620), "Train times are samples.", VT(28), NOTE)

BUDGET = [("Water", 3.8, SKY), ("Education", 21, YELLOW), ("Network", 2, BLUSH), ("Transport", 7, RED), ("Homes", 25, (226, 146, 78)), ("Law", 1.5, BLUSH), ("Health", 10, CREAM), ("Power", 4, YELLOW), ("Offices", 4, MINT)]
def s_budget(d, t):
    header(d, TITLE, "4  PAY FOR IT", t)
    text(d, (64, 122), "Rs 78,300 crore a year, as a skyline", VT(46), YELLOW)
    d.rectangle([64, 560, W - 64, 566], fill=MINT)
    for i, (n, v, col) in enumerate(BUDGET):
        k = prog(t, 0.3 + i * 0.1, 0.8); h = int(v * 13.4 * k); x = 70 + i * 128
        d.rectangle([x, 560 - h, x + 100, 560], fill=col)
        for wy in range(560 - h + 8, 552, 14):
            for wx in range(x + 9, x + 90, 17): d.rectangle([wx, wy, wx + 8, wy + 6], fill=PANEL)
        if k > 0.95: text(d, (x + 50, 560 - h - 18), f"{v:g}k", VT(32), CREAM, "mm")
        text(d, (x + 50, 586), n, VT(27), NOTE, "mm")
    text(d, (64, 622), "Our made-up budget. Education includes sports, arts and culture.", VT(28), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "Verdantia", PIX(48), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 250), "Tap a station and the train finds the way:", VT(38), mix(INK, YELLOW, prog(t, 0.3, 0.5)), "mm")
    if t > 0.5:
        box(d, W // 2 - 400, 300, 800, 70, fill=CREAM, outline=INK)
        text(d, (W // 2, 335), "simran-kalkeri.github.io/verdantia", VT(38), INK, "mm")
        text(d, (W // 2, 405), "github.com/simran-kalkeri/verdantia", VT(30), NOTE, "mm")
    text(d, (W // 2, 476), "Simran Kalkeri, Rishi P Kulkarni, Amaanali Doddamani, Sparsh S Naik", VT(30), mix(INK, MINT, prog(t, 0.9, 0.5)), "mm")
    text(d, (W // 2, 550), "Simran Kalkeri", PIX(16), mix(INK, CREAM, prog(t, 1.1, 0.5)), "mm")

main([(0.0, 3.7, s_title), (3.7, 7.6, s_plan), (7.6, 12.6, s_prim), (12.6, 17.2, s_route), (17.2, 22.6, s_station), (22.6, 26.8, s_budget), (26.8, 30.0, s_end)])
