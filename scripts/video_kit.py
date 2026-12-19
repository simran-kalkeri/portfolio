# Shared drawing helpers for the 30-second project videos (pixel style, 1280x720, 30 fps).
# A video script defines scenes as (start, end, draw(d, t)) and calls render().
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

W, H, FPS, DUR = 1280, 720, 30, 30.0
INK = (13, 12, 10); FRAME = (48, 47, 43); CREAM = (241, 230, 210); YELLOW = (240, 217, 135)
RED = (191, 45, 12); GREY = (150, 146, 134); NOTE = (206, 200, 182); GREEN = (120, 200, 120); PANEL = (22, 21, 18)
BLUSH = (242, 213, 207)
# Supporting colours for small touches; the area's accent stays the main colour.
SKY = (150, 185, 222)
MINT = (140, 205, 150)
# Each area's accent, matching its colour on the site in light mode (Data butter yellow, AI / ML pale pink,
# Software cream, Hardware the board red, since its own dark grey would vanish on the dark video).
TONES = {"Data": YELLOW, "AI / ML": BLUSH, "Software": CREAM, "Hardware": RED}
_accent = [YELLOW]
def set_tone(track): _accent[0] = TONES[track]
def ACC(): return _accent[0]

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "node_modules", "@fontsource")
def _font(family, size): return ImageFont.truetype(os.path.join(FONTS, family, "files", f"{family}-latin-400-normal.woff"), size)
def PIX(s): return _font("press-start-2p", s)
def VT(s): return _font("vt323", s)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return 1 - (1 - x) ** 3
def prog(t, start, dur): return ease((t - start) / dur)
def mix(c1, c2, k):
    # Things appearing out of the background pop on in one step: slow fades from black look like the video blurring.
    if c1 == INK: return c2 if k >= 0.3 else INK
    return tuple(int(a + (b - a) * k) for a, b in zip(c1, c2))
def typed(s, t, start, cps=40): return s[: int(max(0, t - start) * cps)]
def text(d, xy, s, f, fill, anchor="la"): d.text(xy, s, font=f, fill=fill, anchor=anchor)

def box(d, x, y, w, h, fill=FRAME, outline=CREAM, shadow=True, border=3):
    if shadow: d.rectangle([x + 6, y + 6, x + w + 6, y + h + 6], fill=(0, 0, 0))
    d.rectangle([x, y, x + w, y + h], fill=fill, outline=outline, width=border)

def background(d, t):
    d.rectangle([0, 0, W, H], fill=INK)
    for x in range(0, W, 32): d.line([x, 0, x, H], fill=(24, 23, 20))
    for y in range(0, H, 32): d.line([0, y, W, y], fill=(24, 23, 20))
    for i in range(18):
        x = (i * 211 + int(t * 6)) % W; y = (i * 137) % H
        d.rectangle([x, y, x + 6, y + 6], fill=(36, 34, 30))

def header(d, title, label, t):
    k = 1  # the header stays put from scene to scene
    text(d, (64, 48), title.upper(), PIX(14), mix(INK, ACC(), k))
    text(d, (W - 64, 48), label, PIX(14), mix(INK, GREY, k), "ra")
    d.rectangle([64, 76, 64 + int((W - 128) * k), 79], fill=FRAME)

def chips(d, labels, y, t, start, size=30, center=True, x0=64, filled=False, colors=None):
    widths = [len(c) * size // 2 + 40 for c in labels]
    x = W // 2 - (sum(widths) + 16 * (len(labels) - 1)) // 2 if center else x0
    for i, (c, w) in enumerate(zip(labels, widths)):
        k = prog(t, start + i * 0.12, 0.3)
        if k > 0:
            yy = y + int(20 * (1 - k))
            fillc = colors[i] if colors else ACC()
            box(d, x, yy, w, 44, fill=mix(INK, fillc if filled else FRAME, k), outline=INK if filled else mix(INK, CREAM, k), shadow=filled, border=2)
            text(d, (x + w // 2, yy + 22), c, VT(size), INK if filled else mix(INK, CREAM, k), "mm")
        x += w + 16

WIPE = 0.4  # seconds
def wipe(new, old, p):
    """Pixel wipe: 80px tiles of the old scene flip to the new one from left to right. Nothing is dimmed or blended."""
    for ty in range(0, H, 80):
        for tx in range(0, W, 80):
            if 0.7 * tx / W + 0.3 * ((tx * 7 + ty * 13) // 80 % 10) / 10 > p:
                new.paste(old.crop((tx, ty, tx + 80, ty + 80)), (tx, ty))
    return new

def render(scenes, out, sample_frames_dir=None):
    def frame(t):
        img = Image.new("RGB", (W, H)); d = ImageDraw.Draw(img)
        background(d, t)
        for i, (start, end, fn) in enumerate(scenes):
            if start <= t < end:
                fn(d, t - start)
                if i > 0 and t - start < WIPE:
                    old = Image.new("RGB", (W, H)); od = ImageDraw.Draw(old); background(od, t)
                    scenes[i - 1][2](od, start - scenes[i - 1][0])
                    img = wipe(img, old, (t - start) / WIPE)
                break
        ImageDraw.Draw(img).rectangle([0, H - 6, int(W * t / DUR), H], fill=RED)
        return img
    if sample_frames_dir:
        os.makedirs(sample_frames_dir, exist_ok=True)
        for start, end, _ in scenes:
            t = end - 0.5
            frame(t).save(os.path.join(sample_frames_dir, f"t{t:04.1f}.png"))
        return
    proc = subprocess.Popen([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
                             "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "20",
                             "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for i in range(int(DUR * FPS)): proc.stdin.write(frame(i / FPS).tobytes())
    proc.stdin.close(); proc.wait()
    print("wrote", out, os.path.getsize(out) // 1024, "KB")

def main(scenes):
    """python scripts/<video>.py out.mp4   or   python scripts/<video>.py --frames dir"""
    if sys.argv[1] == "--frames": render(scenes, None, sys.argv[2])
    else: render(scenes, sys.argv[1])
