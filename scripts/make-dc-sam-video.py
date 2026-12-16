# 30-second DC-SAM (domain-bed repository) explainer. Facts come from knowledge/dc-sam.md.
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
        text(d, (W // 2, 460), "Plain SAM pools gradients over all domains,", VT(38), INK, "mm")
        text(d, (W // 2, 504), "so the hardest domains dominate the step.", VT(38), INK, "mm")

STEPS = [("One pass", "a minibatch from every domain, one forward pass", SKY),
         ("Balanced loss", "cross-entropy per domain, then averaged", MINT),
         ("CORAL", "align feature covariances across domains", YELLOW),
         ("SAM step 1", "nudge weights by rho = 0.05 uphill", BLUSH),
         ("SAM step 2", "recompute there, restore, then update", RED)]

def s_step(d, t):
    header(d, TITLE, "ONE TRAINING STEP", t)
    text(d, (64, 120), "Every domain counts equally, and features line up", VT(38), ACC())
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
    text(d, (64, 640), typed("Loss = balanced cross-entropy + lambda x CORAL  ->  a flat, domain-invariant minimum", t, 4.4, 70), VT(28), MINT)

RES = [("PACS", [("ERM", 83.23), ("ERM++", 84.11), ("DC-SAM", 85.59)], "+2.36"),
       ("VLCS", [("ERM", 76.04), ("ERM++", 76.65), ("DC-SAM", 77.65)], "+1.61")]
LO, HI = 70.0, 90.0

def s_results(d, t):
    header(d, TITLE, "RESULTS", t)
    text(d, (64, 120), "Average accuracy on the held-out domain (%)", VT(38), ACC())
    for gi, (name, rows, gain) in enumerate(RES):
        y0 = 190 + gi * 200
        text(d, (64, y0 + 4), name, PIX(20), CREAM)
        kg = prog(t, 2.4 + gi * 0.5, 0.4)
        if kg > 0: text(d, (W - 64, y0 + 4), f"{gain} over ERM", VT(32), mix(INK, MINT, kg), "rt")
        for i, (m, v) in enumerate(rows):
            kk = prog(t, 0.4 + gi * 0.6 + i * 0.2, 0.8)
            y = y0 + 44 + i * 46
            ours = m == "DC-SAM"
            text(d, (64, y + 16), m, VT(30), ACC() if ours else NOTE, "lm")
            x0, full = 220, 820
            d.rectangle([x0, y, x0 + full, y + 32], fill=PANEL)
            w = int(full * (v - LO) / (HI - LO) * kk)
            d.rectangle([x0, y, x0 + w, y + 32], fill=ACC() if ours else (SKY if m == "ERM" else GREY))
            text(d, (x0 + full + 16, y + 16), f"{LO + (v - LO) * kk:.2f}", VT(30), ACC() if ours else CREAM, "lm")
    text(d, (64, 600), "Bars start at 70%. ResNet-18 for every method, no AugMix, 5,000 steps,", VT(26), NOTE)
    text(d, (64, 630), "each domain held out in turn, one run per domain (README results).", VT(26), NOTE)

def s_end(d, t):
    k = prog(t, 0.1, 0.5)
    text(d, (W // 2, 180), "DC-SAM", PIX(48), mix(INK, CREAM, k), "mm")
    text(d, (W // 2, 245), "Python · PyTorch · DomainBed · ResNet-18 · PACS · VLCS", VT(34), mix(INK, NOTE, prog(t, 0.4, 0.5)), "mm")
    kb = prog(t, 0.8, 0.5)
    if kb > 0:
        bw = 760; x = W // 2 - bw // 2
        box(d, x, 310, bw, 70, fill=mix(INK, ACC(), kb), outline=INK)
        text(d, (W // 2, 345), "github.com/simran-kalkeri/domain-bed", VT(36), INK, "mm")
    text(d, (W // 2, 450), "A team project built on Facebook Research's DomainBed", VT(32), mix(INK, MINT, prog(t, 1.1, 0.5)), "mm")
    text(d, (W // 2, 520), "Simran Kalkeri", PIX(16), mix(INK, ACC(), prog(t, 1.3, 0.5)), "mm")

main([(0.0, 4.0, s_title), (4.0, 9.5, s_problem), (9.5, 17.5, s_step), (17.5, 27.0, s_results), (27.0, 30.0, s_end)])
