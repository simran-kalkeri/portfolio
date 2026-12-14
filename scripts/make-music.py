# Original background tracks for the demo videos, synthesised from scratch (no samples, no loops from
# elsewhere). Every style is 30 seconds with a fade in and out, mixed quietly to sit under the visuals.
# Styles: lofi, ambient, upbeat, piano.
# Usage (needs numpy, scipy and imageio-ffmpeg):
#   python scripts/make-music.py <style> out.wav [video.mp4 video-with-music.mp4]
# With the two video paths it also muxes the track into the video (video stream copied, AAC audio).
import subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt

SR, DUR = 44100, 30.0
N = int(SR * DUR)
rng = np.random.default_rng(11)
L = np.zeros(N); R = np.zeros(N)

def hz(m): return 440.0 * 2 ** ((m - 69) / 12)
def ts(d): return np.arange(int(d * SR)) / SR
def filt(x, kind, f, order=2):
    return sosfilt(butter(order, f, kind, fs=SR, output="sos"), x)
def adsr(n, a, r, total):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.clip((total - t) / max(r, 1e-4), 0, 1)
def add(sig, start, pan=0.0, gain=1.0):
    i = int(start * SR)
    if i < 0: sig, i = sig[-i:], 0  # a note that starts before 0:00 keeps its tail
    if i >= N: return
    j = min(N, i + len(sig)); s = sig[: j - i] * gain
    L[i:j] += s * np.sqrt((1 - pan) / 2); R[i:j] += s * np.sqrt((1 + pan) / 2)

# ---- Instruments ----
def epiano(m, d):  # warm electric piano: detuned sines with a soft bell overtone
    t = ts(d); f = hz(m)
    s = np.sin(2*np.pi*f*t) + np.sin(2*np.pi*f*1.003*t) + 0.35*np.sin(2*np.pi*2*f*t)*np.exp(-t*6) + 0.12*np.sin(2*np.pi*4*f*t)*np.exp(-t*9)
    return s / 2.4 * np.exp(-t * 1.4) * adsr(len(t), 0.005, 0.15, d)
def piano(m, d):  # simple piano: harmonics that die away faster as they go up
    t = ts(d); f = hz(m); s = np.zeros_like(t)
    for k, a in enumerate([1, .5, .3, .18, .1, .06], 1):
        s += a * np.sin(2*np.pi*f*k*t*(1 + 0.0004*k*k)) * np.exp(-t * (1.1 + 0.9*k))
    return s / 1.6 * adsr(len(t), 0.003, 0.2, d)
def pad(m, d, bright=1800):  # soft pad: detuned saws, low-passed, slow swell
    t = ts(d); f = hz(m)
    s = sum(2*((t*f*det) % 1) - 1 for det in (0.995, 1.0, 1.005)) / 3
    return filt(s, "low", bright) * adsr(len(t), min(1.5, d/3), min(1.5, d/3), d)
def pluck(m, d):  # bright pluck: saw through a closing filter
    t = ts(d); f = hz(m); s = 2*((t*f) % 1) - 1
    return (filt(s, "low", 3200) * 0.6 + filt(s, "low", 900) * 0.4) * np.exp(-t * 7) * adsr(len(t), 0.002, 0.05, d)
def kick(soft=1.0):
    t = ts(0.35); f = 45 + 80*np.exp(-t*30)
    return np.sin(2*np.pi*np.cumsum(f)/SR) * np.exp(-t*9) * soft
def snare(d=0.18, tone=1800):
    t = ts(d); return filt(rng.uniform(-1, 1, len(t)), "band", [tone*0.6, tone*1.8]) * np.exp(-t*22)
def hat(d=0.05):
    t = ts(d); return filt(rng.uniform(-1, 1, len(t)), "high", 7000) * np.exp(-t*70)
def vinyl():
    n = rng.uniform(-1, 1, N) * 0.004
    clicks = np.zeros(N); idx = rng.choice(N, 120, replace=False); clicks[idx] = rng.uniform(-0.25, 0.25, 120)
    return filt(n, "low", 4000) + filt(clicks, "low", 2500)

# ---- Styles ----
def lofi():  # 80 BPM, jazzy seventh chords on e-piano, lazy drums, vinyl crackle
    beat = 60/80; bar = 4*beat
    chords = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]  # Fmaj7 Em7 Dm7 Cmaj7
    for b in range(11):
        ch = chords[b % 4]; st = b*bar
        for k, m in enumerate(ch): add(epiano(m + 12, bar*0.95), st + k*0.025, (k-1.5)*0.15, 0.22)
        add(epiano(ch[1] + 12, beat*1.4), st + 2.5*beat, 0.2, 0.12)
        if b >= 1:
            add(piano(ch[0] - 12, bar*0.9), st, 0, 0.22)
            for k in (0, 2.5): add(kick(0.8), st + k*beat, 0, 0.35)
            for k in (1, 3): add(filt(snare(0.22, 1500), "low", 3500), st + k*beat + 0.02, 0.1, 0.12)
            for k in range(8): add(hat(0.04), st + k*beat/2 + (0.04 if k % 2 else 0), -0.3, 0.05 if k % 2 else 0.035)
    add(vinyl(), 0, 0, 1.0)
    mel = [(3, 0, 72, 1.5), (3, 1.5, 74, .5), (3, 2, 76, 2), (4, 0, 74, 3), (5, 0, 72, 1.5), (5, 1.5, 71, .5), (5, 2, 69, 2),
           (6, 0, 71, 3), (7, 0, 72, 1.5), (7, 1.5, 74, .5), (7, 2, 77, 2), (8, 0, 76, 3), (9, 0, 74, 2), (9, 2, 72, 2)]
    for b, bt, m, ln in mel: add(epiano(m, ln*beat + 0.5), b*bar + bt*beat, -0.25, 0.14)

def ambient():  # slow and spacious: long pads, soft high bells, no drums
    chords = [[48, 55, 62, 64], [45, 52, 59, 60], [41, 48, 55, 57], [43, 50, 55, 62], [48, 55, 62, 64], [41, 48, 57, 64]]
    seg = DUR / 6
    for i, ch in enumerate(chords):
        for k, m in enumerate(ch): add(pad(m, seg + 2.5, 1400), i*seg - 0.8, (k-1.5)*0.3, 0.16)
        add(pad(ch[0] - 12, seg + 2, 500), i*seg - 0.8, 0, 0.18)
    for i, (t0, m) in enumerate([(3, 76), (5.5, 79), (8, 74), (11, 72), (13.5, 76), (16, 81), (18.5, 79), (21, 76), (23.5, 74), (26, 72)]):
        add(piano(m, 3.5), t0, 0.4 if i % 2 else -0.4, 0.11)
        add(piano(m, 3.0), t0 + 0.375, -0.4 if i % 2 else 0.4, 0.04)  # soft echo

def upbeat():  # 112 BPM, bright plucks, four-on-the-floor kick, claps: a tech-launch feel
    beat = 60/112; bar = 4*beat
    chords = [[48, 52, 55], [43, 47, 50], [45, 48, 52], [41, 45, 48]]  # C G Am F
    for b in range(14):
        ch = chords[b % 4]; st = b*bar
        for k, m in enumerate(ch): add(pad(m + 12, bar, 2200), st, (k-1)*0.3, 0.07)
        if b >= 1:
            seq = [0, 1, 2, 1, 2, 1, 0, 2]
            for k, idx in enumerate(seq): add(pluck(ch[idx] + 24, beat/2), st + k*beat/2, 0.3 if k % 2 else -0.3, 0.09)
        if b >= 2:
            for k in range(4): add(kick(0.7), st + k*beat, 0, 0.32)
            for k in range(4): add(filt(pluck(ch[0] - 12, beat*0.45), "low", 400), st + k*beat + beat/2, 0, 0.35)
            for k in range(8): add(hat(0.03), st + k*beat/2 + beat/4, 0.2, 0.05)
        if b >= 4:
            for k in (1, 3): add(snare(0.15, 2200), st + k*beat, -0.1, 0.12)
    mel = [72, 74, 76, 79, 76, 74, 72, 71]
    for b in range(6, 13):
        for k in range(2): add(pluck(mel[(b*2 + k) % 8] + 12, beat*1.8), b*bar + k*2*beat, 0, 0.1)

def piano_style():  # gentle solo piano: rolling arpeggios with a simple melody on top
    beat = 60/96; bar = 4*beat
    chords = [[45, 52, 57, 60, 64], [41, 48, 53, 57, 60], [48, 55, 60, 64, 67], [43, 50, 55, 59, 62]]  # Am F C G
    for b in range(12):
        ch = chords[b % 4] if b < 11 else [45, 52, 57, 60, 64]; st = b*bar
        add(piano(ch[0] - 12, bar), st, -0.2, 0.3)
        order = [0, 1, 2, 3, 4, 3, 2, 1]
        for k, idx in enumerate(order): add(piano(ch[idx] + 12, beat*1.5), st + k*beat/2, (idx-2)*0.15, 0.13 if k else 0.17)
    mel = [(2, 0, 76, 2), (2, 2, 74, 1), (2, 3, 72, 1), (3, 0, 74, 4), (4, 0, 76, 2), (4, 2, 79, 2), (5, 0, 77, 2), (5, 2, 76, 2),
           (6, 0, 72, 2), (6, 2, 74, 2), (7, 0, 74, 4), (8, 0, 76, 2), (8, 2, 81, 2), (9, 0, 79, 2), (9, 2, 77, 2), (10, 0, 76, 3), (11, 0, 76, 4)]
    for b, bt, m, ln in mel: add(piano(m + 12, ln*beat + 1), b*bar + bt*beat, 0.1, 0.2)

STYLES = {"lofi": lofi, "ambient": ambient, "upbeat": upbeat, "piano": piano_style}

style, out = sys.argv[1], sys.argv[2]
STYLES[style]()
mix = np.stack([L, R], axis=1)
fade = np.ones(N); fade[:SR] = np.linspace(0, 1, SR); tail = int(2.5*SR); fade[-tail:] = np.linspace(1, 0, tail) ** 1.5
mix *= fade[:, None]
mix = filt(mix.T, "high", 30).T  # remove rumble
# Same loudness for every style (about -24 dB RMS), with the peaks kept below -3 dB.
mix *= min(10 ** (-24 / 20) / np.sqrt(np.mean(mix ** 2)), 0.7 / np.max(np.abs(mix)))
with wave.open(out, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype("<i2").tobytes())
print("wrote", out)

if len(sys.argv) >= 5:
    import imageio_ffmpeg
    subprocess.run([imageio_ffmpeg.get_ffmpeg_exe(), "-y", "-loglevel", "error", "-i", sys.argv[3], "-i", out,
                    "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "96k",
                    "-shortest", "-movflags", "+faststart", sys.argv[4]], check=True)
    print("wrote", sys.argv[4])
