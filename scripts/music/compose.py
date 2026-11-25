"""NYOTLY original background music — composed and synthesised entirely in code.

No samples, loops or third-party recordings are used: every sound is generated
from mathematical waveforms in this file. NYOTLY owns all rights in the output.
See docs/MUSIC_LICENCE.md.

Usage:  python3 scripts/music/compose.py <out_dir>     (writes <id>.wav; encode with encode.sh)
"""
import sys, os, wave
import numpy as np

SR = 44100
rng = np.random.default_rng(2026)

def midi(n): return 440.0 * 2 ** ((n - 69) / 12)
def env_adsr(n, a=.01, d=.1, s=.7, r=.3, dur=None):
    t = np.arange(n) / SR; dur = dur or n / SR
    e = np.ones(n) * s
    ai = int(a * SR); di = int(d * SR); ri = int(r * SR)
    e[:ai] = np.linspace(0, 1, max(ai, 1))[:len(e[:ai])]
    e[ai:ai + di] = np.linspace(1, s, max(di, 1))[:len(e[ai:ai + di])]
    rel_start = max(0, int(dur * SR) - ri)
    if rel_start < n: e[rel_start:] *= np.linspace(1, 0, n - rel_start)
    return e

# ───── instruments ─────
def pluck(f, dur, bright=.5, decay=.996):
    """Karplus–Strong string (harp / santoor)."""
    n = int(dur * SR); p = max(2, int(SR / f))
    a = .5 + .3 * bright; b = 1 - a                 # brighter = less smoothing
    z = np.zeros(n + 1); z[1:p + 1] = rng.uniform(-1, 1, p)[:n]
    for s in range(p + 1, n + 1, p):                 # one string period at a time
        e = min(s + p, n + 1)
        z[s:e] = decay * (a * z[s - p:e - p] + b * z[s - p - 1:e - p - 1])
    out = z[1:]
    return out * np.linspace(1, .0, n) ** .3

def piano(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    s = np.zeros(n)
    for k, a in enumerate([1, .55, .32, .2, .12, .07], 1):
        fk = f * k * (1 + .0004 * k * k)
        s += a * np.sin(2 * np.pi * fk * t) * np.exp(-t * (1.2 + .9 * k) * (f / 400) ** .3)
    hammer = rng.normal(0, 1, n) * np.exp(-t * 60) * .05
    return (s + hammer) * env_adsr(n, .004, .1, 1, .25, dur)

def pad(freqs, dur, warmth=.6):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in freqs:
        for det in (-.12, 0, .12):
            ff = f * 2 ** (det / 12)
            s += np.sin(2 * np.pi * ff * t + rng.uniform(0, 6.28)) + warmth * .3 * np.sin(4 * np.pi * ff * t)
    s /= max(1, len(freqs) * 3)
    return s * env_adsr(n, min(1.2, dur * .4), .3, .85, min(1.5, dur * .5), dur)

def flute(f, dur, vib=5.2):
    n = int(dur * SR); t = np.arange(n) / SR
    v = 1 + .006 * np.sin(2 * np.pi * vib * t) * np.clip(t / .4, 0, 1)
    ph = 2 * np.pi * np.cumsum(f * v) / SR
    s = np.sin(ph) + .18 * np.sin(2 * ph) + .06 * np.sin(3 * ph)
    breath = np.convolve(rng.normal(0, 1, n), np.ones(30) / 30, 'same') * .05
    return (s + breath) * env_adsr(n, .09, .1, .85, .25, dur)

def bell(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    mod = 3.5 * np.exp(-t * 2) * np.sin(2 * np.pi * f * 1.4 * t)
    return np.sin(2 * np.pi * f * t + mod) * np.exp(-t * 1.6)

def marimba(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30)) * np.exp(-t * 6)

def shaker(dur=.08):
    n = int(dur * SR); s = rng.normal(0, 1, n); s = s - np.convolve(s, np.ones(4) / 4, 'same')
    return s * np.exp(-np.arange(n) / SR * 45) * .25

def drum(f0, dur=.35, noise=.3):
    n = int(dur * SR); t = np.arange(n) / SR
    f = f0 * (1 + 1.5 * np.exp(-t * 30)); ph = 2 * np.pi * np.cumsum(f) / SR
    return (np.sin(ph) * np.exp(-t * 9) + noise * rng.normal(0, 1, n) * np.exp(-t * 40))

def tanpura(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for k in range(1, 12):
        s += (1 / k ** .9) * np.sin(2 * np.pi * f * k * t + .3 * np.sin(2 * np.pi * .7 * t * k)) * (1 + .25 * np.sin(2 * np.pi * (.15 + k * .03) * t))
    return s / 4 * np.exp(-t * .5)

# ───── mixing helpers ─────
class Track:
    def __init__(self, seconds): self.n = int(seconds * SR); self.L = np.zeros(self.n + SR * 6); self.R = np.zeros(self.n + SR * 6)
    def add(self, sig, at, gain=1., pan=0.):
        i = int(at * SR)
        if i >= self.n: return                       # note would start after the loop ends
        j = min(len(self.L), i + len(sig)); sig = sig[:j - i] * gain
        self.L[i:j] += sig * np.cos((pan + 1) * np.pi / 4); self.R[i:j] += sig * np.sin((pan + 1) * np.pi / 4)
    def render(self, reverb=.25):
        out = []
        for ch, seed in ((self.L, 1), (self.R, 2)):
            r = np.random.default_rng(seed); ir_n = int(2.6 * SR); t = np.arange(ir_n) / SR
            ir = r.normal(0, 1, ir_n) * np.exp(-t * 2.4); ir[:int(.012 * SR)] = 0; ir /= np.sqrt((ir ** 2).sum())
            N = 1 << int(np.ceil(np.log2(len(ch) + ir_n)))
            wet = np.fft.irfft(np.fft.rfft(ch, N) * np.fft.rfft(ir, N), N)[:len(ch)]
            mixed = ch + reverb * wet
            # seamless loop: fold the tail back onto the start
            body = mixed[:self.n].copy(); tail = mixed[self.n:]
            body[:len(tail)] += tail[:self.n]
            out.append(body)
        st = np.stack(out, 1)
        for c in range(2):
            X = np.fft.rfft(st[:, c]); f = np.fft.rfftfreq(len(st), 1 / SR)
            X *= 1 / np.sqrt(1 + (f / 4500) ** 4)          # warm top end (no harsh hiss on phone speakers)
            X *= 1 / np.sqrt(1 + (60 / np.maximum(f, 1)) ** 4)  # remove rumble
            st[:, c] = np.fft.irfft(X, len(st))
        fade = int(.015 * SR); ramp = np.linspace(0, 1, fade)[:, None]
        st[:fade] *= ramp; st[-fade:] *= ramp[::-1]        # click-free loop point
        return st / (np.abs(st).max() + 1e-9) * .89

def write(path, st):
    data = (np.clip(st, -1, 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(data.tobytes())

# ───── compositions ─────
def romantic():
    bpm = 74; beat = 60 / bpm; bar = 4 * beat; bars = 20; tr = Track(bars * bar)
    # D major with raised 4th (Yaman colour). Progression: D – Bm – G – A
    chords = [[50, 54, 57, 62], [47, 50, 54, 59], [43, 47, 50, 55], [45, 49, 52, 57]]
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * bar
        tr.add(pad([midi(n) for n in ch[:3]], bar + .4), t0, .32)
        for i, n in enumerate([ch[0], ch[1], ch[2], ch[3] + 12, ch[2] + 12, ch[1] + 12, ch[2], ch[3]]):
            tr.add(pluck(midi(n), 2.2, .35), t0 + i * beat / 2, .3, pan=-.35 + .1 * (i % 3))
        tr.add(pluck(midi(ch[0] - 12), 3.0, .3, .998), t0, .42, pan=0)
    melody = [(74, 2), (76, 1), (78, 1), (80, 2), (78, 2), (76, 2), (74, 2), (73, 4),
              (71, 2), (74, 1), (76, 1), (78, 3), (76, 1), (74, 2), (76, 2), (78, 4),
              (81, 2), (80, 1), (78, 1), (76, 2), (74, 2), (78, 3), (76, 1), (74, 4)]
    t = 4 * bar
    for rep in range(2):
        for n, d in melody:
            if t + d * beat > tr.n / SR - bar: break
            tr.add(flute(midi(n), d * beat * .96), t, .2, pan=.2); t += d * beat
        t += 2 * bar
    return tr.render(.32)

def cheerful():
    bpm = 112; beat = 60 / bpm; bar = 4 * beat; bars = 32; tr = Track(bars * bar)
    chords = [[60, 64, 67], [57, 60, 64], [65, 69, 72], [67, 71, 74]]  # C – Am – F – G
    mel = [72, 74, 76, 79, 76, 74, 72, 74, 76, 77, 79, 81, 79, 77, 76, 74]
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * bar
        tr.add(marimba(midi(ch[0] - 12), .6), t0, .5); tr.add(marimba(midi(ch[0] - 5), .5), t0 + 2 * beat, .4)
        for i in range(8):
            tr.add(shaker(), t0 + i * beat / 2, .18 if i % 2 else .1, pan=.4)
        if b >= 2:
            for i in range(4):
                tr.add(marimba(midi(mel[(b * 4 + i) % 16] + (0 if b % 8 < 4 else 2)), .5), t0 + i * beat, .42, pan=-.2)
        if b % 2 == 1:
            tr.add(bell(midi(ch[2] + 24), 1.5), t0 + 3.5 * beat, .1, pan=.5)
        tr.add(drum(110, .25, .5), t0 + beat, .18); tr.add(drum(110, .25, .5), t0 + 3 * beat, .18)
    return tr.render(.18)

def devotional():
    tr = Track(64.0); sa = 48  # C
    for t0 in np.arange(0, 64, 4.0):
        for k, n in enumerate([sa + 7, sa + 12, sa + 12, sa]):
            tr.add(tanpura(midi(n), 4.5), t0 + k, .35, pan=-.3 + .2 * k)
    for t0 in (0.5, 16.5, 32.5, 48.5):
        tr.add(bell(midi(84), 5), t0, .22, pan=.4); tr.add(bell(midi(91), 4), t0 + 1.2, .12, pan=-.4)
    # Bhairav-coloured phrases: C Db E F G Ab B
    phrase = [(60, 2.5), (61, 1.5), (64, 2), (65, 1.5), (67, 3), (68, 1.5), (67, 2), (65, 1.5), (64, 2.5), (61, 1.5), (60, 4)]
    t = 6.0
    for rep in range(3):
        for n, d in phrase:
            tr.add(flute(midi(n + 12), d * .95, 4.5), t, .22, pan=.15); t += d
        t += 3.5
    return tr.render(.4)

def elegant():
    bpm = 84; beat = 60 / bpm; bar = 4 * beat; bars = 22; tr = Track(bars * bar)
    chords = [[53, 57, 60, 64], [50, 53, 57, 60, 64], [46, 50, 53, 57], [48, 52, 55, 57, 62]]  # Fmaj7 Dm9 Bbmaj7 C6/9
    top = [72, 74, 69, 67, 72, 76, 74, 72]
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * bar
        tr.add(pad([midi(n) for n in ch], bar + .5, .4), t0, .22)
        tr.add(piano(midi(ch[0] - 12), bar), t0, .5)
        for i, n in enumerate(ch[1:]):
            tr.add(piano(midi(n), bar * .9), t0 + beat * (1 + i * .5), .22, pan=-.2 + .15 * i)
        if b >= 2:
            tr.add(piano(midi(top[b % 8]), beat * 2), t0 + 2 * beat, .3, pan=.25)
            tr.add(piano(midi(top[(b + 3) % 8] - 2), beat * 1.5), t0 + 3.5 * beat, .2, pan=.3)
    return tr.render(.3)

def festive():
    bpm = 118; beat = 60 / bpm; bar = 4 * beat; bars = 32; tr = Track(bars * bar)
    chords = [[55, 59, 62], [60, 64, 67], [62, 66, 69], [55, 59, 62]]  # G C D G
    for b in range(bars):
        ch = chords[b % 4]; t0 = b * bar
        pattern = [(0, 70, .45), (.75, 140, .2), (1, 200, .25), (1.5, 70, .35), (2, 70, .4), (2.75, 140, .2), (3, 200, .28), (3.5, 140, .22)]
        for off, f0, g in pattern: tr.add(drum(f0, .3, .25), t0 + off * beat, g, pan=-.1 if f0 < 100 else .2)
        for i in range(8):
            n = ch[i % 3] + 12 + (12 if i in (3, 7) else 0)
            tr.add(pluck(midi(n), .9, .45, .994), t0 + i * beat / 2, .24, pan=.3)
            tr.add(pluck(midi(n), .5, .45, .992), t0 + i * beat / 2 + beat / 4, .1, pan=.35)
        tr.add(pluck(midi(ch[0] - 12), 1.5, .3, .997), t0, .35)
        if b % 4 == 3: tr.add(bell(midi(ch[0] + 24), 2), t0 + 3 * beat, .12, pan=-.4)
    return tr.render(.2)

TRACKS = {'romantic-raag': romantic, 'cheerful-day': cheerful, 'devotional-dawn': devotional, 'elegant-evening': elegant, 'festive-lights': festive}

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for name, fn in TRACKS.items():
        st = fn(); write(os.path.join(out, name + '.wav'), st); print(name, round(len(st) / SR, 1), 's')
