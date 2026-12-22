"""Family dinner (family-dinner-001): a Mysuru oota on a brass thali, seen from above on a red-oxide kitchen floor."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/family-dinner-001/assets/')
BR = ('#7A4C0E', '#F9DC84', '#C98E2B', '#FFE9A6', '#94600F')
def curryleaf(l=9): return leaf(l, l * .32, '#3F7F35', '#1F4F22')
def scatter(a, r, n, f, seed=3):   # n things spread evenly inside a circle
    q = random.Random(seed); return ''.join(at(*pt(r * math.sqrt((i + .5) / n), i * 137.5 + q.uniform(-14, 14)), f(i, q), r=q.uniform(0, 360)) for i in range(n))
def food(a, k, r):
    if k == 0: return circ(0, 0, r, a.rad('#E88A2E', '#B9521A')) + scatter(a, r * .8, 7, lambda i, q: rect(-7, -2.6, 14, 5.2, '#6F8F3A', 2.6) + line('M-5 0H5', '#B7C873', 1) if i % 3 == 0 else circ(0, 0, 4, '#D4442A') + circ(-1, -1, 1.4, '#F58E63') if i % 3 == 1 else curryleaf()) + ''.join(circ(*pt(r * .72, x), 1.6, '#FFC765', o=.8) for x in range(10, 360, 50))   # sambar
    if k == 1: return circ(0, 0, r, '#2F5F26') + scatter(a, r * .92, 52, lambda i, q: rect(-4, -1.9, 8, 3.8, ('#5F9A3C', '#7DB64B', '#477F2F')[i % 3], 1.9) if i % 4 else line('M-3 0Q0 -2 3 0', '#FFF8EA', 1.7))    # beans palya, coconut
    if k == 2: return circ(0, 0, r, '#D9A62B') + scatter(a, r * .92, 60, lambda i, q: ell(0, 0, 2.7, 1.9, ('#FFE27A', '#F6CC4A')[i % 2]) if i % 5 > 1 else rect(-2.2, -2.2, 4.4, 4.4, '#CFE59A', 1) if i % 5 else curryleaf(6)) + scatter(a, r * .7, 5, lambda i, q: circ(0, 0, 1.7, '#C3272B'), 8)   # kosambari
    if k == 3: return circ(0, 0, r, a.rad('#FFF3B8', '#EBC95C')) + scatter(a, r * .7, 6, lambda i, q: rect(-5, -4.5, 10, 9, '#FBFBEA', 2.5, stroke='#C9C184', sw=.7)) + scatter(a, r * .82, 6, lambda i, q: curryleaf(8) if i % 2 else circ(0, 0, 1.4, '#5A3517'), 9)   # majjige huli
    return circ(0, 0, r, a.rad('#FFFDF3', '#F1DDB4')) + scatter(a, r * .82, 20, lambda i, q: line('M-7 0Q0 -5 7 0', '#E3BE85', 1.1)) + scatter(a, r * .62, 5, lambda i, q: path('M-5 -2Q0 -7 5 -2Q3 0 0 -1Q-3 0 -5 -2Z', '#E9B565', stroke='#B97F34', sw=.6) if i % 2 else ell(0, 0, 3, 2.3, '#7B3A1C')) + ''.join(line(f'M{x} {y}l3 1.6', '#D9541E', 1) for x, y in ((-8, 9), (9, -8), (3, 13)))   # shavige payasa
def katori(a, k, r=31):
    m = a.lin(*BR, a=35); return ell(3, 6, r, r, '#2A1206', o=.3) + circ(0, 0, r, m) + circ(0, 0, r - 3.2, a.lin('#94600F', '#F9DC84', a=215)) + food(a, k, r - 5.5) + path(f'M{-r*.62} {-r*.36}A{r*.72} {r*.72} 0 0 1 {-r*.1} {-r*.7}', 'none', stroke='#fff', sw=2.6, so=.5, cap='round')
def rice(a):
    q = random.Random(5); g_ = a.sym(ell(0, 0, 3.6, 1.35, '#FFFFFF', stroke='#DCD2BC', sw=.4))
    return ell(3, 6, 47, 40, '#173A17', o=.35) + ell(0, 0, 47, 40, a.rad('#FFFFFF', '#E9E0CC', cx=.4, cy=.35)) + ''.join(at(x * 1.18, y, g_, r=q.uniform(0, 180)) for x, y in (pt(38 * math.sqrt(i / 90), i * 137.5) for i in range(90))) + path('M-24 4Q-20 -14 -6 -8Q4 -18 16 -10Q30 -6 22 4Q24 14 12 10Q8 22 2 12Q-8 18 -12 9Q-22 14 -24 4Z', '#F2C24A', o=.42) + at(4, 6, curryleaf(17), r=62) + at(-2, 4, curryleaf(14), r=-40)
def happala(a): return ell(2, 5, 31, 30, '#173A17', o=.35) + path('M-30 2Q-32 -18 -14 -27Q8 -34 24 -18Q34 -2 25 16Q12 32 -8 28Q-28 24 -30 2Z', a.rad('#FFE9A8', '#EDB552')) + scatter(a, 24, 20, lambda i, q: circ(0, 0, 2.6 - i % 3 * .6, '#FFF4CF', stroke='#D29A3A', sw=.6))
def holige(a): return path('M-35 6Q-32 -28 2 -29Q34 -27 36 6Q0 20 -35 6Z', '#173A17', o=.35, t='translate(2 5)') + path('M-35 6Q-32 -28 2 -29Q34 -27 36 6Q0 20 -35 6Z', a.lin('#FBD56C', '#DC9628')) + path('M-29 4Q-26 -22 2 -23Q28 -22 30 4', 'none', stroke='#B8701C', sw=1.2, so=.6) + ''.join(ell(x, y, 4, 2.4, '#B8661C', o=.55) for x, y in ((-15, -8), (2, -15), (17, -6), (-2, 0), (9, 5)))
def pickle(a): return ''.join(at(x, y, path('M-8 0A8 8 0 0 1 8 0Z', '#C23A12') + line('M-6 -1.6A6 6 0 0 1 6 -1.6', '#F6A63B', 1.6), r=r) for x, y, r in ((-5, 0, -20), (6, 4, 40), (1, -8, 170)))
def thali(a, r=158):
    k = r / 158; cp = a.clip(circ(0, 0, 131, '#000')); ribs = ''.join(line(f'M0 {y}Q{s*60} {y-6} {s*132} {y-34}', '#9CCB62', 1, o=.55) for y in range(-110, 170, 13) for s in (-1, 1))
    return at(0, 0, ell(5, 13, 160, 160, '#2A0A05', o=.45) + circ(0, 0, 158, a.lin(*BR, a=40)) + circ(0, 0, 151, 'none', stroke='#7A4C0E', sw=1.2, o=.7) + ring(60, 154.6, circ(0, 0, 1.7, '#7A4C0E')) + circ(0, 0, 146, a.lin('#8F5C12', '#E2B04A', '#FBE293', a=40)) + circ(0, 0, 137, a.lin('#F5D479', '#BC8226', a=40)) + f'<g clip-path="{cp}">' + circ(0, 0, 131, a.lin('#5FA83F', '#2F7D34', a=60)) + ribs + line('M0 -135V135', '#C7E38B', 5) + line('M1.5 -135V135', '#7FB34C', 1.4) + '</g>' + circ(0, 0, 131, 'none', stroke='#1F5A2A', sw=1.6, so=.5) + path('M-104 -96A142 142 0 0 1 -20 -140', 'none', stroke='#fff', sw=5, so=.55, cap='round'), s=k)
SPOT = [pt(90, 180 + i * 45) for i in range(5)]
def floor(a, W, H):
    a.add(rect(0, 0, W, H, a.lin('#9C3020', '#82231A', '#6B1812')))
    q = a.rng; a.add(*(ell(q.uniform(0, W), q.uniform(0, H), q.uniform(40, 120), q.uniform(8, 26), '#C0492F', o=.12) for _ in range(int(W / 28))))
def chalk(cx, cy, r, n=16):   # white rangoli petals around the plate
    w = '#FFF3E2'; return at(cx, cy, ring(n, r, path('M-14 0C-14 -16 -4 -22 0 -30C4 -22 14 -16 14 0', 'none', stroke=w, sw=2.2, so=.85, cap='round') + circ(0, -9, 2.6, w, o=.9)) + ring(n, r + 16, circ(0, 0, 2.2, w, o=.85), 180 / n))
def tumbler(a, r=27): return ell(4, 8, r, r, '#2A0A05', o=.4) + circ(0, 0, r, a.lin(*BR, a=40)) + circ(0, 0, r - 4, a.lin('#7A4C0E', '#D9A441', a=220)) + circ(0, 0, r - 6, a.rad('#E9F4F2', '#9DBDB6')) + path(f'M{-r*.45} {-r*.2}Q{-r*.2} {-r*.55} {r*.2} {-r*.45}', 'none', stroke='#fff', sw=2.4, cap='round')
def centre(a, moving=True):
    G = (lambda c, x: g(c, x)) if moving else (lambda c, x: x)
    return G('fdB b0', at(0, 16, rice(a))) + G('fdB b1', at(-73, 62, happala(a))) + G('fdB b2', at(72, 60, holige(a))) + G('fdB b3', at(0, 88, pickle(a), s=1.2))
a = Art(400, 820); floor(a, 400, 820)
a.add(rect(0, 0, 400, 820, 'none', stroke='#2A0E0B', sw=34), rect(24, 24, 352, 772, 'none', stroke='#FFF3E2', sw=1.4, so=.6))
a.add(g('fdChalk', chalk(200, 440, 176, 18)))
plank = rect(24, 592, 352, 92, '#2A0A05', 12, o=.4, t='translate(3 9)') + rect(24, 592, 352, 92, a.lin('#C98A4B', '#A4652F'), 12) + ''.join(line(f'M34 {y}Q140 {y+q} 220 {y}T366 {y}', '#7F4A1E', 1.2, o=.5) for y, q in ((606, 4), (622, -5), (640, 6), (656, -4), (671, 4))) + ''.join(circ(64 + i * 68, 638, 33, '#6B3A16', o=.4) for i in range(5))
a.add(g('fdPlank', plank))
ks = ''.join(g(f'fdK k{i}', at(200 + x, 400 + y, g('fdHop', katori(a, i), circ(0, 0, 35, '#fff', fo=0))), tap=True) for i, (x, y) in enumerate(SPOT))
steam = ''.join(g(f'fdSt t{i}', line(f'M{x} {y}q-12 -16 0 -32t0 -32', '#fff', 6, o=.35)) for i, (x, y) in enumerate(((112, 390), (200, 400), (290, 392))))
a.add(g('fdThali', at(200, 400, thali(a)), at(200, 400, centre(a)), ks, steam))
a.add(g('fdWater', at(52, 660, tumbler(a, 30)), at(346, 664, tumbler(a, 24))))
a.save(OUT + 'scene.svg')
def full(a, cx, cy, r):
    k = r / 158; a.add(at(cx, cy, thali(a) + centre(a, False) + ''.join(at(x, y, katori(a, i)) for i, (x, y) in enumerate(SPOT)), s=k))
a = Art(400, 820); floor(a, 400, 820); a.add(chalk(200, 772, 226, 24)); full(a, 200, 772, 208); a.save(OUT + 'cover.svg')
a = Art(1440, 900); floor(a, 1440, 900); a.add(chalk(360, 470, 372, 30)); full(a, 360, 470, 340); a.add(at(700, 800, tumbler(a, 60)), at(1330, 820, tumbler(a, 46))); a.save(OUT + 'wide.svg')
a = Art(240, 44); a.add(line('M14 22H86M154 22H226', '#A3301F', 1.6), *(circ(x, 22, 3, '#A3301F') for x in (10, 230)), at(120, 22, katori(a, 4, 17)), at(92, 22, curryleaf(16), r=-90), at(148, 22, curryleaf(16), r=90)); a.save(OUT + 'divider.svg')
