# 30-second DC-SAM (domain-bed repository) explainer. Facts and results come from the README of the domain-bed repository (checked 2026-12-21).
# Usage (needs Pillow and imageio-ffmpeg): python scripts/make-dc-sam-video.py out.mp4  |  --frames dir
from video_kit import *
set_tone("AI / ML")  # pale pink, like the AI / ML pages

TITLE = "DC-SAM"

def s_title(d, t):
    k = prog(t, 0.1, 0.6); y = int(190 - 30 * (1 - k))
    text(d, (W // 2, y), "DC-SAM", PIX(60), mix(INK, CREAM, k), "mm")
    d.rectangle([W // 2 - 220, y + 48, W // 2 - 220 + int(440 * prog(t, 0.5, 0.6)), y + 54], fill=RED)
    text(d, (W // 2, y + 100), "Domain-Consistent Sharpness-Aware Minimization", VT(36), mix(INK, ACC(), k), "mm")
    text(d, (W // 2, y + 156), typed("Train on some domains. Work on one it never saw.", t, 0.9, 45), VT(40), CREAM, "mm")
    chips(d, ["PyTorch", "DomainBed", "ResNet-18", "PACS + VLCS"], y + 220, t, 2.4, size=32, filled=True, colors=[BLUSH, SKY, MINT, YELLOW])

DOMAINS = [("Photo", SKY), ("Art painting", MINT), ("Cartoon", YELLOW), ("Sketch", BLUSH)]

def s_problem(d, t):
    header(d, TITLE, "THE PROBLEM", t)
    text(d, (64, 130), typed("Domain shift: a new style breaks the model.", t, 0.2, 50), VT(44), CREAM)
    for i, (name, col) in enumerate(DOMAINS):
        k = prog(t, 0.7 + i * 0.3, 0.35)
        if k <= 0: continue
        x = 64 + i * 290; y = 200
        unseen = i == 3
        box(d, x, y, 268, 120, fill=mix(INK, FRAME if unseen else BLUSH, k), outline=mix(INK, col if unseen else INK, k))
        d.rectangle([x + 18, y + 22, x + 46, y + 50], fill=mix(INK, col, k), outline=INK, width=2)
        text(d, (x + 62, y + 36), name, PIX(15), mix(INK, col if unseen else INK, k), "lm")
        text(d, (x + 18, y + 88), "never seen" if unseen else "trained on", VT(30), mix(INK, col if unseen else FRAME, k), "lm")
    text(d, (64, 360), typed("PACS: trained on three styles, tested on the fourth.", t, 2.0, 55), VT(32), NOTE)
    k = prog(t, 3.0, 0.4)
    if k > 0:
        box(d, 64, 420, W - 128, 120, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (W // 2, 460), "SAM looks for flat, safe spots. CORAL lines features up.", VT(38), INK, "mm")
        text(d, (W // 2, 504), "Are the two better together?", VT(38), INK, "mm")

STEPS = [("One batch", "32 images from every training domain", SKY),
         ("Loss", "cross-entropy, averaged over the domains", MINT),
         ("CORAL", "match feature mean and covariance across domains", YELLOW),
         ("SAM step 1", "nudge weights by rho = 0.05 uphill", BLUSH),
         ("SAM step 2", "recompute there, restore, then update", RED)]

def s_step(d, t):
    header(d, TITLE, "ONE TRAINING STEP", t)
    text(d, (64, 120), "CORAL's loss, trained with SAM's two steps", VT(38), ACC())
    for i, (a, b, col) in enumerate(STEPS):
        k = prog(t, 0.4 + i * 0.75, 0.4)
        if k <= 0: continue
        y = 180 + i * 84
        box(d, 64, y, 300, 64, fill=mix(INK, ACC(), k), outline=INK)
        d.rectangle([78, y + 18, 106, y + 46], fill=col, outline=INK, width=2)
        text(d, (92, y + 32), str(i + 1), PIX(14), INK, "mm")
        text(d, (122, y + 32), a, PIX(15), INK, "lm")
        d.polygon([(380, y + 22), (404, y + 32), (380, y + 42)], fill=mix(INK, col, k))
        text(d, (420, y + 32), b, VT(32), mix(INK, CREAM, k), "lm")
    text(d, (64, 640), typed("With no CORAL it is plain SAM. With rho = 0 it is plain CORAL. Tests check both.", t, 4.4, 70), VT(28), MINT)

RES = [("PACS", [("ERM", 80.0), ("CORAL", 80.1), ("DC-SAM", 81.2), ("SAM", 82.0)]),
       ("VLCS", [("ERM", 74.7), ("CORAL", 73.8), ("DC-SAM", 75.5), ("SAM", 76.2)])]
LO, HI = 70.0, 85.0

def s_results(d, t):
    header(d, TITLE, "RESULTS", t)
    text(d, (64, 104), "96 runs: 4 methods, 2 datasets, 3 seeds each", VT(38), ACC())
    for gi, (name, rows) in enumerate(RES):
        y0 = 160 + gi * 200
        text(d, (64, y0), name, PIX(18), CREAM)
        text(d, (W - 64, y0 - 2), "average accuracy on the unseen domain, %", VT(26), NOTE, "ra")
        for i, (m, v) in enumerate(rows):
            kk = prog(t, 0.4 + gi * 0.6 + i * 0.2, 0.8)
            y = y0 + 32 + i * 37
            ours = m == "DC-SAM"
            text(d, (64, y + 14), m, VT(30), ACC() if ours else NOTE, "lm")
            x0, full = 220, 860
            d.rectangle([x0, y, x0 + full, y + 28], fill=PANEL)
            d.rectangle([x0, y, x0 + int(full * (v - LO) / (HI - LO) * kk), y + 28], fill=ACC() if ours else (MINT if m == "SAM" else GREY))
            text(d, (x0 + full + 16, y + 14), f"{LO + (v - LO) * kk:.1f}", VT(30), ACC() if ours else CREAM, "lm")
    k = prog(t, 2.8, 0.4)
    if k > 0:
        box(d, 64, 562, W - 128, 62, fill=mix(INK, ACC(), k), outline=INK)
        text(d, (W // 2, 593), "Plain SAM came first. DC-SAM came second, ahead of ERM and CORAL.", VT(36), INK, "mm")
    text(d, (64, 642), "Bars start at 70%. Same ResNet-18 and 5,000 steps. The top two are within seed-to-seed noise.", VT(26), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "DC-SAM", PIX(48), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 245), "Python · PyTorch · DomainBed · ResNet-18 · PACS · VLCS", VT(34), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 760; x = W // 2 - bw // 2
        box(d, x, 310, bw, 70, fill=mix(INK, ACC(), kb), outline=INK)
        text(d, (W // 2, 345), "simran-kalkeri.github.io/domain-bed", VT(36), INK, "mm")
    text(d, (W // 2, 450), "A team project built on Facebook Research's DomainBed", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 520), "Simran Kalkeri", PIX(16), mix(INK, ACC(), prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.5, s_problem), (9.5, 17.5, s_step), (17.5, 27.0, s_results), (27.0, 30.0, s_end)])
