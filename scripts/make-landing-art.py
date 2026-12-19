"""Draws the landing page pixel art: the valley, its clouds and mini Simran.

    python scripts/make-landing-art.py [out folder, default public/assets/landing]

Everything is generated (no source images). The valley is loosely based on the Western Ghats.
Mini Simran is a small block model, rendered from a few angles into one sprite sheet.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(sys.argv[1] if len(sys.argv) > 1 else "public/assets/landing")
W, H = 640, 300
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 - 0.47
YY, XX = np.mgrid[0:H, 0:W].astype(float)
rng = np.random.default_rng(7)


def rgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float)


def pal(s):
    return np.array([rgb(h) for h in s.split()])


def rand2(i, j, seed=0):
    n = np.sin(i * 127.1 + j * 311.7 + seed * 74.7) * 43758.5453
    return n - np.floor(n)


def noise(x, y, seed=0):
    i, j = np.floor(x), np.floor(y)
    f, g = x - i, y - j
    u, v = f * f * (3 - 2 * f), g * g * (3 - 2 * g)
    a = rand2(i, j, seed) * (1 - u) + rand2(i + 1, j, seed) * u
    b = rand2(i, j + 1, seed) * (1 - u) + rand2(i + 1, j + 1, seed) * u
    return a * (1 - v) + b * v


def fbm(x, y, octaves=4, seed=0):
    total, amp, norm = 0, 0.5, 0
    for k in range(octaves):
        total = total + amp * noise(x * 2.03 ** k, y * 2.03 ** k, seed + k)
        norm += amp
        amp /= 2
    return total / norm


def ramp(colours, t, dither=1.0):
    """Shade t (0 to 1) as one of the colours, with ordered dithering between neighbours."""
    n = len(colours) - 1
    d = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]
    return colours[np.clip(np.round(np.clip(t, 0, 1) * n + d * dither), 0, n).astype(int)]


def canopy(size, seed):
    """Clumpy tree tops: each cell is one rounded crown, lit from the upper left."""
    warp = (fbm(XX / 11, YY / 9, 3, seed + 5) - 0.5) * 9
    gx, gy = (XX + warp) / size, (YY + (fbm(XX / 12, YY / 10, 3, seed + 9) - 0.5) * 11) / (size * 0.78)
    best, shade = np.full((H, W), 9.0), np.zeros((H, W))
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            ci, cj = np.floor(gx) + dx, np.floor(gy) + dy
            px, py = ci + 0.2 + 0.6 * rand2(ci, cj, seed), cj + 0.2 + 0.6 * rand2(ci, cj, seed + 1)
            vx, vy = gx - px, gy - py
            d = vx * vx + vy * vy
            s = 0.55 - 0.45 * vx - 0.75 * vy + 0.28 * (rand2(ci, cj, seed + 2) - 0.5) - 0.35 * d
            near = d < best
            best, shade = np.where(near, d, best), np.where(near, s, shade)
    return shade


class Scene:
    def __init__(self):
        self.px = np.zeros((H, W, 3))
        self.sky = np.ones((H, W), bool)

    def fill(self, mask, colours):
        self.px[mask] = colours[mask] if colours.ndim == 3 else colours
        self.sky &= ~mask

    def dot(self, x, y, colour, w=1, h=1):
        x, y = int(round(x)), int(round(y))
        if x + w <= 0 or y + h <= 0:
            return
        self.px[max(0, y):y + h, max(0, x):x + w] = colour
        self.sky[max(0, y):y + h, max(0, x):x + w] = False


def valley():
    s = Scene()
    xs = np.arange(W)
    s.px[:] = ramp(pal("#6fb4f2 #7fc0f5 #93ccf7 #abd8f8 #c6e3f6 #e2e6ee #f7dfdc #ffd9c4 #ffdcb4"), YY / 190, 0.8)

    # distant ridges, hazier the further away they are
    def ridge(base, amp, scale, seed, colours, dip=0.0, haze=60):
        line = base - amp * (fbm(xs / scale, np.zeros(W) + seed, 5, seed) - 0.5) * 2 - dip * np.abs((xs - W / 2) / (W / 2)) ** 1.5
        depth = YY - line
        slope = np.gradient(line)
        light = 0.62 - 0.22 * np.tanh(slope * 1.4) + (fbm(XX / 13 + YY / 9, YY / 16, 4, seed + 3) - 0.5) * 1.1 + depth / haze * 0.35
        s.fill(depth >= 0, ramp(colours, light))
        return line

    ridge(146, 34, 92, 11, pal("#8fa9d6 #9eb6de #b1c5e6 #c6d4ec"), 16)
    ridge(165, 24, 64, 23, pal("#6f97b9 #7fa7c0 #94b8c8 #aecbd2"), 26)
    ridge(182, 15, 46, 31, pal("#4f8b92 #5f9c96 #78b09b #9ac7a4"), 22)

    # a still lake in the gap, reflecting the warm horizon
    lake = (YY >= 186) & (YY < 207) & (np.abs(XX - 318) < 118 + 10 * np.sin(YY / 2.2))
    water = ramp(pal("#6ea9cf #8dc0dc #b4d5e2 #f3dccf #ffe9d2"), 0.75 - (YY - 186) / 30 + (noise(XX / 14, YY * 1.1, 5) - 0.5) * 0.7)
    s.fill(lake, water)

    # wooded slopes framing the view
    trees = pal("#17493f #1f5d48 #2f7650 #489256 #6cae5c #9aca6a")
    far = canopy(7, 41)
    for side, seed in ((-1, 3), (1, 8)):
        edge = xs if side < 0 else W - 1 - xs
        line = 62 + 148 * (np.clip(edge, 0, 262) / 262) ** (1.75 if side < 0 else 1.35) + (fbm(xs / 22, np.zeros(W), 4, seed) - 0.5) * 22
        line = np.where(edge > 262, 999, line) + np.round(rand2(xs // 3, 0, seed) * 4)
        s.fill((YY >= line) & (YY < 214), ramp(trees, far * 0.8 + (fbm(XX / 34, YY / 26, 3, seed) - 0.5) * 0.9 + 0.08))

    # a tall waterfall in several strands, on a bare rock face to the left
    rock = pal("#5c5a68 #77727a #958d8c #b5aa9f #d0c5b2")
    top, foot = 132, 198
    centre = 156 + 2.5 * np.sin(YY / 9)
    half = 20 + (YY - top) * 0.10 + (fbm(XX / 9, YY / 7, 3, 60) - 0.5) * 12
    face = (YY > top) & (YY < foot) & (np.abs(XX - centre) < half)
    s.fill(face, ramp(rock, fbm(XX / 3.2, YY / 17, 4, 61) * 1.15 - 0.08 + (YY < top + 4) * 0.4))
    for x0, width, start in ((144, 3, 134), (152, 2, 137), (160, 5, 133), (170, 2, 139)):
        wob = x0 + np.round(1.2 * np.sin(YY / 11 + x0))
        strand = (YY > start) & (YY < foot + 2) & (np.abs(XX - wob) <= width / 2 + (YY - start) / 45)
        s.fill(strand, ramp(pal("#a9cfe4 #cfe6f0 #f3fafb #ffffff"), noise(XX * 0.9, YY / 5, 63) * 0.8 + 0.25))
    mist = ((XX - 158) / 31) ** 2 + ((YY - foot) / 8) ** 2
    s.fill((mist < 1) & (fbm(XX / 6, YY / 4, 3, 64) > 0.25 + mist * 0.4), rgb("#e9f5f4"))
    # trees spill over the rock so the falls sit inside the hillside
    brow = top + 2 + (fbm(xs / 6, np.zeros(W), 3, 67) - 0.5) * 12 + np.where(np.abs(xs - 158) < 17, -5, np.abs(xs - 158) * 0.55 - 8)
    s.fill((YY > top - 9) & (YY < brow) & (np.abs(XX - 156) < 36) & ~s.sky, ramp(trees, far * 0.8 + 0.18))
    front = canopy(8, 47)
    line = 197 + (fbm(xs / 14, np.zeros(W), 3, 66) - 0.5) * 10
    s.fill((YY >= line) & (YY < 216) & (XX < 246), ramp(trees, front * 0.85 + 0.1))

    # paddy terraces stepping down the right side
    for k in range(6):
        y0 = 170 + k * 7.4
        curve = y0 + 5 * np.sin(XX / 33 + k * 0.75) + (XX - 520) * -0.035
        reach = (XX > 436 - k * 13 + 8 * np.sin(k * 2.1)) & (XX < 604 + k * 6)
        band = (YY >= curve) & (YY < curve + 8) & reach
        s.fill(band, ramp(pal("#5fa04d #7dbb55 #a3d162 #c9e37c"), 0.72 - (YY - curve) / 13 + (noise(XX / 5, YY, 70 + k) - 0.5) * 0.5))
        s.fill((YY >= curve + 5.6) & (YY < curve + 8) & reach, ramp(pal("#4d6a3c #6d7f45 #8f9350"), noise(XX / 4, YY, 75 + k)))
        s.fill((YY >= curve + 1) & (YY < curve + 2) & reach & (noise(XX / 9, YY * 0 + k, 77) > 0.52), rgb("#d9eef0"))

    # the meadow
    top = 205 + 4 * np.sin(XX / 70 + 1) + 2 * np.sin(XX / 23) - 4 * np.exp(-((XX - 320) / 170) ** 2)
    near = np.clip((YY - top) / (H - 205), 0, 1)
    blades = fbm(XX / (5 + 8 * near), YY / (1.2 + 1.8 * near), 3, 80)
    swell = fbm(XX / 95 + YY / 60, YY / 15, 3, 81)
    grass = pal("#4c9a45 #66b04a #84c44f #a4d557 #c3e36a #deee8c")
    s.fill(YY >= top, ramp(grass, 0.24 + swell * 0.72 + (blades - 0.5) * 0.65 - near * 0.12 - 0.25 * ((XX - 320) / 320) ** 2 * near))

    # a worn path, where mini Simran walks
    path = np.abs(YY - (250 + 2.5 * np.sin(XX / 60))) / 8.5 + (fbm(XX / 7, YY / 3, 3, 84) - 0.5) * 1.2
    s.fill((path < 0.62) & (YY > 235), ramp(pal("#b98a55 #cfa268 #e2bb7f #f0d29b"), blades * 0.8 + 0.2))

    def house(x, y, w, h):
        wall, roof = pal("#e9cfae #fff3dd"), pal("#9c3b25 #bd4e2e #d96c3f")
        s.dot(x, y - h, wall[1], w, h)
        s.dot(x + w - 4, y - h, wall[0], 4, h)
        for r in range(6):
            s.dot(x - 3 + r, y - h - r, roof[2 - r % 2], w + 6 - 2 * r, 1)
        s.dot(x - 3, y - h + 1, roof[0], w + 6, 1)
        s.dot(x + w // 2 - 1, y - 5, rgb("#6d4632"), 3, 5)
        for wx in (x + 3, x + w - 6):
            s.dot(wx, y - 6, rgb("#3e6b7c"), 2, 3)

    house(224, 211, 19, 9)
    house(252, 208, 14, 7)
    house(402, 209, 18, 8)

    def palm(x, y, size, lean):
        trunk, leaf = pal("#5d4030 #7d5a3f #a27c55"), pal("#1c5a40 #2c7a49 #4d9c50 #86bf5a")
        for t in np.linspace(0, 1, int(size * 2)):
            tx, ty = x + lean * t ** 1.7, y - size * t
            wide = 3 if size > 60 else 2
            s.dot(tx, ty, trunk[1], wide, 1)
            s.dot(tx + wide - 1, ty, trunk[0])
            if int(t * size) % 4 == 0:
                s.dot(tx, ty, trunk[2], wide - 1, 1)
        hx, hy = x + lean + 1, y - size
        reach = size * 0.42
        for i, a in enumerate(np.linspace(-0.35, np.pi + 0.35, 10)):
            for t in np.linspace(0, 1, int(reach * 1.6)):
                fx = hx + np.cos(a) * reach * t
                fy = hy - np.sin(a) * reach * 0.62 * t + reach * 0.62 * t * t
                drop = int(1 + 5.5 * np.sin(np.pi * min(1, t * 1.05)) * size / 80)
                shade = leaf[np.clip(int(1.1 + np.sin(a) * 1.5 + (i % 2) - t), 0, 3)]
                s.dot(fx, fy, shade, 1, max(1, drop))
                if i % 2 and t < 0.8:
                    s.dot(fx, fy, leaf[3])
        for dx, dy in ((-2, 1), (1, 2), (3, 0)):
            s.dot(hx + dx, hy + dy, rgb("#c98a3a"), 2, 2)

    for p in ((214, 213, 24, 4), (274, 209, 19, -3), (394, 210, 22, -4), (428, 212, 27, 5), (70, 240, 96, 18), (104, 236, 66, -9), (578, 240, 100, -18), (546, 236, 70, 8)):
        palm(*p)

    # grass tufts, then flowers, thicker towards the bottom corners
    for _ in range(900):
        x, y = rng.uniform(0, W), 214 + 84 * rng.random() ** 0.7
        if abs(y - 250) < 8:
            continue
        s.dot(x, y, grass[rng.choice([0, 0, 1, 5])], 1, 1 + int((y - 205) / 30))
    blooms = [pal(c) for c in ("#e0407a #ff8fb4", "#f29a1f #ffd04d", "#e4e0f5 #ffffff", "#7c5ccf #ab92f0", "#ff6b4a #ffa585")]
    for _ in range(1500):
        x, y = rng.uniform(0, W), 222 + 76 * rng.random() ** 0.6
        density = 0.10 + 0.75 * abs((x - W / 2) / (W / 2)) ** 1.4 + 0.55 * max(0, (y - 272) / 28)
        patch = noise(np.array(x / 26), np.array(y / 14), 90)
        if abs(y - 250) < 9 or rng.random() > density * (0.25 + 1.2 * patch):
            continue
        dark, lit = blooms[int(noise(np.array(x / 44), np.array(y / 30), 91) * 4.99 + rng.random() * 0.6) % 5]
        big = y > 262 and rng.random() < 0.45
        s.dot(x, y + 1, grass[0], 1, 4 if big else 2)
        if big:
            s.dot(x - 1, y, lit, 3, 1)
            s.dot(x, y - 1, lit, 1, 3)
            s.dot(x, y, rgb("#ffe27a") if lit[2] > 120 else dark)
        else:
            s.dot(x, y, lit, 2, 1)
            s.dot(x, y + 1, dark)
    return s


def to_dark(scene):
    """Dark mode: the same valley in phosphor green. The sky is left clear so the binary rain shows."""
    lum = scene.px @ np.array([0.3, 0.59, 0.11]) / 255
    lum = np.clip((lum - 0.2) / 0.72, 0, 1) ** 1.5
    far = np.clip((YY - 110) / 120, 0.25, 1)
    return ramp(pal("#000d04 #00220c #003c15 #005c20 #00862d #12b845 #5cf088"), lum * 0.92 * far)


def save_scene(name, px, alpha):
    # the last rows break up into the page below
    fade = np.clip((H - YY) / 26, 0, 1)
    d = np.tile(BAYER, (H // 4 + 1, W // 4 + 1))[:H, :W]
    alpha = alpha & (fade + d * 1.02 > 0.5)
    out = np.dstack([px, np.where(alpha, 255, 0)]).astype(np.uint8)
    out[~alpha] = 0
    Image.fromarray(out, "RGBA").quantize(255, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE).save(OUT / name, optimize=True)


def clouds():
    out = np.zeros((H, W, 4), np.uint8)
    cols = pal("#c9d3ea #e3e5f1 #fff1ec #ffffff")
    for cx, cy, size in ((92, 40, 46), (236, 22, 22), (548, 34, 52), (20, 92, 20)):
        blobs = [(cx + (rng.random() - 0.5) * size * 1.7, cy - rng.random() * size * 0.28, size * (0.16 + 0.17 * rng.random())) for _ in range(11)]
        field, light = np.zeros((H, W), bool), np.full((H, W), -9.0)
        for bx, by, r in blobs:
            # wrap sideways, so the layer can drift in a loop
            dx = (XX - bx + W / 2) % W - W / 2
            d = (dx / 1.35) ** 2 + (YY - by) ** 2
            inside = (d < r * r) & (YY < cy + size * 0.06)
            field |= inside
            light = np.where(inside, np.maximum(light, 0.62 - (YY - by) / r * 0.42 - dx / r * 0.12), light)
        under = (np.abs((XX - cx + W / 2) % W - W / 2) < size * (1.05 - np.abs(YY - cy) / size * 4)) & (np.abs(YY - cy - size * 0.05) < size * 0.05)
        light = np.where(under & ~field, 0.12, light)
        field |= under
        c = ramp(cols, light + (noise(XX / 4, YY / 2, 33) - 0.5) * 0.3)
        out[field] = np.dstack([c, np.full((H, W), 255)])[field]
    return out[:130]


# ---------- mini Simran ----------
CELL_W, CELL_H, GROUND = 72, 84, 80


class Model:
    """Coloured voxels grouped into parts that can swing. x: to the viewer's right, y: up, z: towards the viewer."""

    def __init__(self):
        self.parts = {}

    def put(self, part, pts, colour):
        d = self.parts.setdefault(part, {})
        for p in pts:
            d[tuple(int(v) for v in p)] = colour(p) if callable(colour) else colour

    def box(self, part, x0, x1, y0, y1, z0, z1, colour, round_=True):
        pts = []
        for x in range(x0, x1 + 1):
            for y in range(y0, y1 + 1):
                for z in range(z0, z1 + 1):
                    if round_ and (x in (x0, x1)) and (z in (z0, z1)):
                        continue
                    pts.append((x, y, z))
        self.put(part, pts, colour)

    def ball(self, part, c, r, colour, keep=None):
        R = int(np.ceil(r)) + 1
        base = np.round(c).astype(int)
        pts = []
        for dx in range(-R, R + 1):
            for dy in range(-R, R + 1):
                for dz in range(-R, R + 1):
                    p = base + (dx, dy, dz)
                    if ((p - c) ** 2).sum() < r * r and (keep is None or keep(p)):
                        pts.append(tuple(p))
        self.put(part, pts, colour)


SKIN, SKIN_D, BLUSH = "#f0b48c", "#d9946c", "#ee8a7c"
HAIR = ["#2b1a20", "#3a242b", "#4a2f36"]
PINK, YELLOW, TEAL, CREAM, TROUSER, GOLD = "#f0659a", "#f5b52c", "#3fb8ad", "#fbeed3", "#4b3439", "#f7c948"


def build():
    m, r = Model(), np.random.default_rng(5)
    for side, name in ((-1, "legA"), (1, "legB")):
        a, b = (-6, -1) if side < 0 else (1, 6)
        m.box(name, a, b, 6, 17, -3, 3, TROUSER)
        m.box(name, a, b, 3, 5, -2, 2, lambda p: PINK if p[1] == 4 else "#fff4e6")
        m.box(name, a, b, 0, 2, -3, 5, lambda p: "#d8c7a8" if p[1] == 0 else (PINK if p[2] in (1, 3) else "#fff8ea"))

    def jumper(p):
        n = float(noise(np.array(p[0] / 3.1 + 9), np.array(p[1] / 2.6 + p[2] / 5), 12))
        if n > 0.76:
            return [PINK, YELLOW, TEAL][int(rand2(np.floor(p[0] / 4 + 3), np.floor(p[1] / 4), 4) * 2.99)]
        return "#e6d3b0" if p[1] < 18 else CREAM

    m.box("torso", -7, 7, 16, 31, -4, 4, jumper)
    for name, x0 in (("armA", -11), ("armB", 8)):
        m.box(name, x0, x0 + 3, 18, 30, -2, 2, jumper)
        m.box(name, x0, x0 + 3, 15, 17, -2, 2, SKIN)
    # headphones resting round the neck
    for a in np.linspace(0.85, 2 * np.pi - 3.99, 2).tolist() + np.linspace(2.3, 2 * np.pi + 0.85, 70).tolist():
        m.ball("torso", np.array([8 * np.cos(a), 32, 1 + 6 * np.sin(a)]), 1.3, PINK)
    for x in (-6, 6):
        cup = [(x + a, 29 + b, z) for a in range(-3, 4) for b in range(-3, 4) for z in (5, 6, 7) if a * a + b * b < 11]
        m.put("torso", cup, lambda p, x=x: "#ffd3e0" if (p[0] - x) ** 2 + (p[1] - 29) ** 2 < 4 else "#e0447f")

    # head: a rounded cube
    cy = 43
    pts = [(x, y, z) for x in range(-10, 11) for y in range(cy - 10, cy + 11) for z in range(-9, 10)
           if abs(x / 10.6) ** 4 + abs((y - cy) / 10.4) ** 4 + abs(z / 9.6) ** 4 < 1]
    m.put("head", pts, SKIN)
    front = lambda x, y: next((z for z in range(10, 0, -1) if (x, y, z) in m.parts["head"]), 9)

    def paint(cells, colour):
        for x, y in cells:
            m.parts["head"][(x, y, front(x, y))] = colour

    # ears and earrings
    for x in (-11, 11):
        m.box("head", x, x, cy - 3, cy, -1, 1, SKIN_D, False)
        m.box("head", x, x, cy - 6, cy - 4, 0, 1, GOLD, False)

    # hair: a curly cap that leaves the face open
    hair = lambda p: HAIR[int(rand2(np.floor(p[0] / 2), np.floor(p[1] / 2) + p[2], 3) * 2.99)]
    streak = {3: YELLOW, 4: TEAL, 11: PINK, 12: YELLOW, 19: TEAL, 20: PINK}

    def open_face(p):
        x, y, z = p
        return not (z > 4 and y < cy + 5 - 0.028 * x * x and abs(x) < 10)

    # hair-coloured scalp, so no skin shows between the curls
    for p in list(m.parts["head"]):
        if abs(p[0]) < 11 and (p[2] < 3 or p[1] > cy + 6):
            m.parts["head"][p] = hair(p)
    for lat in np.linspace(-0.45, 1.5, 10):
        n = max(3, int(13 * np.cos(lat) + 2))
        for lon in np.linspace(0, 2 * np.pi, n, endpoint=False) + r.random():
            c = np.array([10.2 * np.cos(lat) * np.cos(lon), cy + 10.4 * np.sin(lat), 9.4 * np.cos(lat) * np.sin(lon)])
            if c[2] > 5 and c[1] < cy + 6:
                continue
            m.ball("head", c + r.normal(0, 0.5, 3), 2.7 + r.random() * 1.1, hair, open_face)
    # coloured streaks in the hair, swept back towards the ponytail
    for colour, x0, start in ((YELLOW, 5.0, 0.18), (TEAL, 7.4, 0.30), (PINK, -5.6, 0.22), (YELLOW, -8.6, 0.42)):
        for t in np.linspace(start, 1, 22):
            ang = 0.30 + 1.65 * t
            wave = x0 * (1 - 0.35 * t) + 0.7 * np.sin(t * 9)
            c = np.array([wave, cy + 12.6 * np.sin(ang) * (1 - 0.018 * abs(x0)), 11.6 * np.cos(ang)])
            m.ball("head", c, 1.25, colour, open_face)
    # loose curls in front of the ears
    for side in (-1, 1):
        for t in np.linspace(0, 1, 9):
            m.ball("head", np.array([side * (10.6 + 0.9 * np.sin(t * 9)), cy + 4 - 13 * t, 4.5 + np.cos(t * 9)]), 1.35, hair)

    # the high ponytail
    m.ball("tail", np.array([0, cy + 11.5, -7.0]), 3.6, hair)
    for a in np.linspace(0, 2 * np.pi, 40):
        m.ball("tail", np.array([3.6 * np.cos(a), cy + 12 + 1.2 * np.sin(a), -7 + 3.6 * np.sin(a)]), 1.3, PINK)
    for i, t in enumerate(np.linspace(0, 1, 26)):
        # it springs up, then falls behind one shoulder so it shows from the front too
        spine = np.array([-13.5 * np.sin(min(1, t * 1.3) * 1.5), cy + 14 + 6 * np.sin(t * 2.6) - 27 * t ** 1.5, -8 - 5 * np.sin(min(1, t * 1.5) * 1.5)])
        for j in range(3):
            c = spine + r.normal(0, 1, 3) * np.array([3.2, 1.2, 2.0]) * (1 - 0.35 * t)
            m.ball("tail", c, (3.6 - 1.4 * t) * (0.75 + 0.4 * r.random()), streak.get(i, hair) if j == 0 else hair)

    # face
    paint([(x, y) for x in (-5, -4, 4, 5) for y in range(cy - 4, cy)], "#2a1a1e")
    paint([(-5, cy - 1), (4, cy - 1)], "#ffffff")
    paint([(x, cy + 2) for x in (-6, -5, -4, 4, 5, 6)], "#3a242b")
    paint([(x, y) for x in (-8, -7, -6, 6, 7, 8) for y in (cy - 6, cy - 5)], BLUSH)
    paint([(7, cy - 7), (6, cy - 7), (6, cy - 8)], TEAL)
    paint([(0, cy - 4), (0, cy - 5)], SKIN_D)
    paint([(-2, cy - 7), (2, cy - 7), (-1, cy - 8), (0, cy - 8), (1, cy - 8)], "#b8433f")
    return m


def surface(voxels):
    """Keep only voxels you can see, with a normal pointing out of the shape."""
    keys = set(voxels)
    pts, nrm, col = [], [], []
    for p, c in voxels.items():
        n = np.zeros(3)
        for dx in (-1, 0, 1):
            for dy in (-1, 0, 1):
                for dz in (-1, 0, 1):
                    if (p[0] + dx, p[1] + dy, p[2] + dz) not in keys:
                        n += (dx, dy, dz)
        if n.any():
            pts.append(p)
            nrm.append(n / np.linalg.norm(n))
            col.append(rgb(c))
    return np.array(pts, float), np.array(nrm), np.array(col)


def rot(axis, a):
    c, s = np.cos(a), np.sin(a)
    return np.array({"x": [[1, 0, 0], [0, c, -s], [0, s, c]], "y": [[c, 0, s], [0, 1, 0], [-s, 0, c]], "z": [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[axis])


PIVOT = {"legA": (-3, 17, 0), "legB": (3, 17, 0), "armA": (-9, 29, 0), "armB": (9, 29, 0), "tail": (0, 55, -7), "head": (0, 33, 0), "torso": (0, 16, 0)}


def render(parts, yaw, pose=None, lift=0.0, blink=False):
    pose = pose or {}
    P, N, C = [], [], []
    for name, (p, n, c) in parts.items():
        R = pose.get(name, np.eye(3))
        piv = np.array(PIVOT[name], float)
        q, m = (p - piv) @ R.T + piv, n @ R.T
        if name == "tail" and "head" in pose:
            hp = np.array(PIVOT["head"], float)
            q, m = (q - hp) @ pose["head"].T + hp, m @ pose["head"].T
        if blink and name == "head":
            c = c.copy()
            eyes = (p[:, 2] > 6) & (np.abs(np.abs(p[:, 0]) - 4.5) < 1) & (p[:, 1] >= 39) & (p[:, 1] < 43)
            c[eyes] = rgb(SKIN)
            c[eyes & (p[:, 1] == 40)] = rgb("#3a242b")
        P.append(q), N.append(m), C.append(c)
    P, N, C = np.concatenate(P), np.concatenate(N), np.concatenate(C)
    view = rot("x", 0.10) @ rot("y", yaw)
    n = N @ view.T
    light = np.array([-0.45, 0.7, 0.6]) / np.linalg.norm([-0.45, 0.7, 0.6])
    shade = np.round((0.80 + 0.30 * (n @ light)) * 9) / 9  # a few flat steps, like hand-set pixels
    sub = np.array([(a, b, c) for a in (-0.33, 0, 0.33) for b in (-0.33, 0, 0.33) for c in (-0.33, 0, 0.33)])
    pts = (P[:, None] + sub[None]).reshape(-1, 3) @ view.T
    cols = np.repeat(np.clip(C * shade[:, None], 0, 255), len(sub), 0)
    sx = np.round(pts[:, 0] + CELL_W / 2).astype(int)
    sy = np.round(GROUND - 1 - pts[:, 1] - lift).astype(int)
    ok = (sx >= 0) & (sx < CELL_W) & (sy >= 0) & (sy < CELL_H)
    order = np.argsort(pts[ok, 2], kind="stable")
    img = np.zeros((CELL_H, CELL_W, 4))
    img[sy[ok][order], sx[ok][order]] = np.c_[cols[ok][order], np.full(ok.sum(), 255)]
    # a dark outline keeps the figure clear of the grass
    solid = img[..., 3] > 0
    grow = np.zeros_like(solid)
    grow[1:] |= solid[:-1]
    grow[:-1] |= solid[1:]
    grow[:, 1:] |= solid[:, :-1]
    grow[:, :-1] |= solid[:, 1:]
    img[grow & ~solid] = [42, 26, 32, 255]
    return img.astype(np.uint8)


def mini():
    parts = {k: surface(v) for k, v in build().parts.items()}
    both = lambda a, b: a @ b
    rest = {"armA": rot("z", -0.10), "armB": rot("z", 0.10)}
    frames = [render(parts, 0.0, rest), render(parts, 0.0, rest, blink=True)]  # 0-1 facing you
    for a in (2.25, 2.6, 2.25, 1.9):  # 2-5 waving
        frames.append(render(parts, 0.0, {**rest, "armB": rot("z", a), "head": rot("z", -0.07), "tail": rot("z", (a - 2.35) * 0.4)}))
    for yaw in (0.35, 0.75):  # 6-7 turning
        frames.append(render(parts, yaw, rest))
    for i in range(8):  # 8-15 walking to the right
        a = 2 * np.pi * i / 8
        s = np.sin(a)
        pose = {"legA": rot("x", -0.62 * s), "legB": rot("x", 0.62 * s), "armA": both(rot("x", 0.55 * s), rot("z", -0.08)),
                "armB": both(rot("x", -0.55 * s), rot("z", 0.08)), "tail": both(rot("x", 0.12 + 0.10 * np.cos(2 * a)), rot("z", 0.10 * s))}
        frames.append(render(parts, 1.05, pose, lift=1.6 * abs(np.cos(a)) - 0.6))
    frames.append(render(parts, 0.0, {"armA": rot("z", -2.4), "armB": rot("z", 2.4), "legA": rot("z", -0.2), "legB": rot("z", 0.2), "tail": rot("x", -0.3)}))  # 16 jump
    sheet = np.concatenate(frames, 1)
    face = frames[0][10:54, 12:60]
    return sheet, face


def green(img):
    lum = img[..., :3] @ np.array([0.3, 0.59, 0.11]) / 255
    cols = pal("#001206 #00290e #004a1a #007029 #009a37 #12c650 #5cf088 #c8ffd6")
    out = img.copy()
    out[..., :3] = cols[np.clip(np.round(lum ** 0.95 * 7.6), 0, 7).astype(int)]
    return out


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    scene = valley()
    save_scene("valley.png", scene.px, np.ones((H, W), bool))
    save_scene("valley-dark.png", to_dark(scene), ~scene.sky)
    Image.fromarray(clouds(), "RGBA").save(OUT / "clouds.png", optimize=True)
    sheet, face = mini()
    for name, img in (("mini", sheet), ("mini-face", face)):
        Image.fromarray(img, "RGBA").save(OUT / f"{name}.png", optimize=True)
        Image.fromarray(green(img), "RGBA").save(OUT / f"{name}-dark.png", optimize=True)
    for f in sorted(OUT.glob("*.png")):
        print(f.name, Image.open(f).size, f"{f.stat().st_size / 1024:.0f} KB")
