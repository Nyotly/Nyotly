"""Diwali (diwali-001): an old lane on the new-moon night. Five houses wait in the dark; each touch lights one house: its windows, its
row of diyas and its akash kandil. Own motifs here: wada houses (dark and lit), akash kandil, small clay diya, faral plate, anar."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/diwali-001/assets/')
def ddark(a, w=11): return a.sym(path(f'M{-w/2} {-w*.34}Q{-w*.36} 0 0 0Q{w*.36} 0 {w/2} {-w*.34}Z', '#6B3A4A') + ell(0, -w * .34, w * .5, w * .1, '#2A1533'))
def dlit(a, w=11): return a.sym(circ(0, -w * .75, w * 1.35, a.rad(('#FFC860', 0, .8), ('#FF9A3A', .4, .28), ('#FF9A3A', 1, 0))) + path(f'M{-w/2} {-w*.34}Q{-w*.36} 0 0 0Q{w*.36} 0 {w/2} {-w*.34}Z', '#D97A3C') + ell(0, -w * .34, w * .5, w * .1, '#8A3D16') + at(0, -w * .3, flame(w * .9)))
def kandil(a, s=1, c=('#FF7A3D', '#D8325E', '#FFD66B'), lit=True):   # paper sky lantern, hangs from (0,0)
    top, mid, tr = c; k = '' if lit else None
    def f(x): return x if lit else {top: '#4A2D5E', mid: '#3D2553', tr: '#5B3C70'}[x]
    o = line('M0 0V9', '#1a0f2a' if not lit else '#8A5A3A', 1)
    if lit: o += at(0, 28, glow(a, 62, top, .62))
    G = (lambda x: a.rad(('#FFF0B0', 0), (x, .62), cy=.5, r=.75)) if lit else f
    o += path('M-10 9H10L18 20H-18Z', f(tr)) + path('M-18 20L0 20L-10 36L-18 36L-27 28Z', G(mid)) + path('M18 20L0 20L10 36L18 36L27 28Z', G(mid)) + path('M-11 20H11L16 28L11 37H-11L-16 28Z', G(top)) + path('M-18 37H18L10 47H-10Z', f(tr))
    o += line('M-18 20H18M-18 37H18M-16 28L-11 20M-16 28L-11 37M16 28L11 20M16 28L11 37', '#FFF1C9' if lit else '#6E4C84', .9, o=.9) + circ(0, 28.5, 4.2, 'none', stroke='#FFF1C9' if lit else '#6E4C84', sw=.9)
    o += ''.join(path(f'M{x} {46-abs(x)*.55}q{1.4 if i%2 else -1.4} 14 0 {30-abs(x)*.5}h3.4q{1.4 if i%2 else -1.4} -14 0 {-(30-abs(x)*.5)}Z', f((top, tr, mid)[i % 3])) for i, x in enumerate((-15, -10.6, -6.2, -1.8, 2.6, 7, 11.4)))
    return at(0, 0, o, s=s)
def win(a, w, h, lit):   # arched window with shutters, stands on (0,0)
    d = f'M{-w/2} 0V{-h*.66}Q{-w/2} {-h} 0 {-h}Q{w/2} {-h} {w/2} {-h*.66}V0Z'
    if lit: return path(d, a.lin('#FFF0B4', '#FFB648', '#F0822E')) + line(f'M0 0V{-h}M{-w/2} {-h*.6}H{w/2}M{-w/2} {-h*.3}H{w/2}', '#8A3A2A', 1.1, o=.85) + path(d, stroke='#FFD98A', sw=1)
    return ''.join(path(f'M{s*w/2} 1V{-h*.66}L{s*w*.92} {-h*.72}V5Z', '#33205A', stroke='#1B1038', sw=.6) for s in (-1, 1)) + path(d, '#120A28', stroke='#5B4387', sw=1.6)
def house(a, w, h, c, kind, seed, dw=11, kc=0, kx=None, ks=1):
    """returns (dark, lit). c = wall colours (light side, dark side). Stands on (0,0), centred."""
    r = random.Random(seed); L, T = -w / 2, -h; wood = '#24143F'; hi = '#7A5CA8'; base = h * .47; D = ''; G = ''
    D += rect(L, T, w, h, a.lin(*c, a=0)) + rect(L, T, w, h, a.lin(('#0E0722', 0, .0), ('#0E0722', 1, .45)))
    for _ in range(7): D += rect(L + r.uniform(.05, .85) * w, T + r.uniform(.12, .9) * h, r.uniform(7, 15), 3.2, '#fff', o=.05)
    wash = a.rad(('#FFB04A', 0, .75), ('#E86A3A', .5, .36), ('#E86A3A', 1, 0), cy=.62, r=.72); G += rect(L, T, w, h, wash)
    # roof
    if kind == 'tile':
        rt = a.tile(9, 7, rect(0, 0, 9, 7, '#2C1A4E') + path('M0 0Q4.5 8 9 0', '#3E2768') + line('M0 0Q4.5 8 9 0', '#1B1038', .7)); D += path(f'M{L-9} {T+4}L{L+w*.12} {T-h*.15}H{L+w*.88}L{-L+9} {T+4}Z', rt) + rect(L + w * .1, T - h * .165, w * .8, 5, '#4A3275', 2) + rect(L - 10, T + 2, w + 20, 5, wood); led = T - h * .165
    else:
        D += rect(L - 5, T - 6, w + 10, 9, '#4A3275', 1) + ''.join(path(f'M{L+w*(i+.5)/7-7} {T-6}v-7q7 -9 14 0v7Z', c[0]) for i in range(7)) + rect(L - 5, T - 7, w + 10, 2, hi, o=.5); led = T - 14
    n = max(4, int(w / 21)); 
    for i in range(n): x = L + w * (i + .5) / n * (.8 if kind == 'tile' else 1) + (w * .1 if kind == 'tile' else 0); D += at(x, led + (1 if kind == 'tile' else 0), ddark(a, dw)); G += at(x, led + (1 if kind == 'tile' else 0), dlit(a, dw))
    # first floor: wooden gallery
    fy = -base; gh = h - base; k = 3
    for i in range(k): x = L + w * (i + .5) / k; D += at(x, fy - gh * .2, win(a, w * .15, gh * .5, 0)); G += at(x, fy - gh * .2, win(a, w * .15, gh * .5, 1))
    D += rect(L - 7, fy - 4, w + 14, 8, wood, 1) + rect(L - 7, fy - 4, w + 14, 1.6, hi, o=.6) + ''.join(path(f'M{L+w*i/k} {fy+4}h{7 if i<k else -7}q-1 8 {-7 if i<k else 7} 13Z', wood) for i in range(k + 1))
    D += ''.join(rect(L + w * i / k - 2.4 + (2.4 if i == 0 else -2.4 if i == k else 0), T + 5, 4.8, gh - 9, wood) for i in range(k + 1)) + ''.join(path(f'M{L+w*i/k} {T+6}h{w/k}q-3 9 {-w/k*.5} 10q{-w/k*.42} -1 {-w/k*.5} -10Z', wood) for i in range(k)) + rect(L, fy - gh * .24, w, 3, wood) + ''.join(rect(L + 3 + i * 6.2, fy - gh * .22, 2, gh * .2, wood) for i in range(int(w / 6.2)))
    m = max(5, int(w / 19)); 
    for i in range(m): x = L + w * (i + .5) / m; D += at(x, fy - 4, ddark(a, dw)); G += at(x, fy - 4, dlit(a, dw))
    # ground floor: door, side windows, plinth
    dh, dwid = base * .72, w * .23
    def door(l): d = f'M{-dwid/2} 0V{-dh*.7}Q{-dwid/2} {-dh} 0 {-dh}Q{dwid/2} {-dh} {dwid/2} {-dh*.7}V0Z'; return (path(d, a.lin('#FFF4C4', '#FFBE55', '#EE7F2C')) + path(f'M{-dwid/2} 0V{-dh*.68}L{-dwid*.24} {-dh*.6}V0Z', '#A8482A') + path(f'M{dwid/2} 0V{-dh*.68}L{dwid*.24} {-dh*.6}V0Z', '#A8482A')) if l else path(d, '#1B1038', stroke='#5B4387', sw=3) + line(f'M0 0V{-dh}', '#5B4387', 1) + ''.join(circ(s * dwid * .24, -dh * (.16 + .15 * i), 1, '#7A5CA8') for s in (-1, 1) for i in range(5))
    pl = base * .1; D += at(0, -pl, door(0)); G += at(0, -pl, door(1))
    tor = lambda l: ''.join(at(-dwid * .62 + dwid * 1.24 * i / 8, -pl - dh * 1.02 + 5 * (1 - ((i - 4) / 4) ** 2), circ(0, 0, 3, ('#FFB02E' if i % 2 else '#FF7A3D') if l else '#4E366F') if i % 2 == 0 else path('M0 -1Q-3 4 0 9Q3 4 0 -1Z', '#5E9A4C' if l else '#3A2A5C')) for i in range(9)); D += tor(0); G += tor(1)
    for s in (-1, 1): D += at(s * w * .32, -pl - base * .18, win(a, w * .13, base * .42, 0)); G += at(s * w * .32, -pl - base * .18, win(a, w * .13, base * .42, 1))
    D += rect(L - 3, -pl, w + 6, pl, '#2A1A4A') + rect(L - 3, -pl, w + 6, 1.8, hi, o=.6) + rect(-dwid * .7, -pl * .55, dwid * 1.4, pl * .55 + 3, '#3E2A66')
    for i in range(m):
        x = L + w * (i + .5) / m
        if abs(x) > dwid * .62: D += at(x, -pl, ddark(a, dw)); G += at(x, -pl, dlit(a, dw))
    cs = (('#FF7A3D', '#D8325E', '#FFD66B'), ('#35B7B0', '#2A6FC9', '#FFE08A'), ('#F2549B', '#8A3FC0', '#FFD66B'), ('#FFC23D', '#EE6A2C', '#FF8FB0'), ('#8ED15A', '#1F9E8A', '#FFE08A'))[kc]
    kx = kx if kx is not None else w * .32; ky = fy + 6; D += line(f'M{kx} {ky-8}v8', '#8A6A9E', 1.4) + at(kx, ky, kandil(a, ks, cs, False)); G += g('kd', at(kx, ky, kandil(a, ks, cs)))
    return D, G
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#0F0828', ('#1F1147', .3), ('#40226A', .56), '#1A0F36')), stars(a, 80, 400, 330, '#E9DCFF'))
    # far town and hill temple; its windows light at the end
    a.add(hills(400, 452, 70, '#241551', 3)); a.rng.seed(5); far = ''; fl = ''
    for i in range(17): x = i * 25 - 6; h = a.rng.uniform(26, 74); far += rect(x, 470 - h, 24, h + 60, '#2C1A59' if i % 2 else '#33205F'); fl += ''.join(rect(x + 5 + k * 8, 470 - h + 9 + j * 13, 4, 6, '#FFC860') for k in range(2) for j in range(int(h / 15)) if a.rng.random() > .3) + ''.join(circ(x + 2 + 5 * k, 470 - h - 1, 1.3, '#FFE7A8') for k in range(5))
    a.add(far, g('far', fl))
    a.add(g('dawn', rect(0, 300, 400, 330, a.rad(('#FF9A4A', 0, .55), ('#E8569A', .45, .2), ('#E8569A', 1, 0), r=.55))))
    # lane
    a.add(path('M166 520H238L470 830H-70Z', a.lin('#2A1950', '#3A2766', '#1C1140'))); lane = ''
    for j in range(13): y = 524 + (j ** 1.62) * 5.2; q = (y - 520) / 310; lane += line(f'M{166-236*q:.0f} {y:.0f}Q200 {y+5*q+1:.1f} {238+232*q:.0f} {y:.0f}', '#1A0F38', .8 + q * 2, o=.8); lane += ''.join(line(f'M{200+(i-4+(j%2)*.5)*(9+52*q):.0f} {y:.0f}l{(i-4+(j%2)*.5)*(1+3.4*q):.1f} {5+22*q:.1f}', '#1A0F38', .7 + q * 1.4, o=.7) for i in range(9))
    a.add(lane)
    HIT = dict(h4=(136, 340, 128, 186), h2=(16, 335, 108, 140), h3=(276, 385, 108, 75), h0=(16, 480, 104, 262), h1=(284, 470, 100, 282))   # the visible part of each house
    H = [('h4', 200, 526, 128, 178, ('#3C2A78', '#33246A'), 'flat', 9, 3, 0, .62, 8), ('h2', 58, 604, 146, 236, ('#54327F', '#3F2768'), 'tile', 3, 1, 50, .82, 10), ('h3', 346, 612, 142, 226, ('#46307F', '#5A3685'), 'flat', 5, 2, -48, .82, 10),
         ('h0', 26, 742, 168, 258, ('#5E3787', '#482C75'), 'flat', 13, 0, 52, 1.12, 13), ('h1', 378, 752, 172, 250, ('#4A3390', '#64398A'), 'tile', 17, 4, -56, 1.12, 13)]
    for n, x, y, w, h, c, k, sd, kc, kx, ks, dw in H:
        d, l = house(a, w, h, c, k, sd, dw, kc, kx, ks); hx, hy, hw, hh = HIT[n]
        a.add(at(x, y, ell(0, 1, w * .56, 7, '#0E0722', o=.6)), g('home', at(x, y, d)), g(f'touch {n}', rect(hx, hy, hw, hh, '#fff', fo=0), tap=True), g('lit', at(x, y, ell(0, 8, w * .7, 24, a.rad(('#FFB04A', 0, .6), ('#FFB04A', 1, 0))) + l)))
    # rangoli and lamps in the lane
    pet = ('#E8569A', '#FFC23D', '#35B7B0', '#FFF1D0'); a.add(at(202, 694, g('rang', f'<g transform="scale(1 .36)">{circ(0,0,74,"#2A1950",o=.55)}{ring(16,58,petal(20,7,pet[0]))}{ring(16,58,petal(14,5,pet[1]),11.25)}{circ(0,0,46,"none",stroke=pet[3],sw=2.4)}{ring(12,24,petal(20,8,pet[2]))}{circ(0,0,20,pet[1])}{ring(8,2,petal(17,5,pet[0]))}{ring(24,50,circ(0,0,2.2,pet[3]))}</g>')))
    ds = [(202 + 80 * math.cos(math.radians(t)), 696 + 29 * math.sin(math.radians(t))) for t in range(0, 360, 36)]; a.add(*(at(x, y, ddark(a, 14)) for x, y in ds), g('lanelit', ell(202, 696, 150, 62, a.rad(('#FFB04A', 0, .5), ('#FFB04A', 1, 0))), *(at(x, y, dlit(a, 14)) for x, y in sorted(ds, key=lambda p: p[1]))))
    a.save(OUT + 'scene.svg')
def plate(a, s=1):   # faral: chakli, karanji, laddoo, shankarpali on a brass plate
    m = a.lin('#8A5A12', '#F6D36B', '#A8701A', a=0); o = ell(0, 8, 74, 15, '#0E0722', o=.5) + ell(0, 2, 72, 15, m) + ell(0, -1, 64, 11, '#7A4C0E')
    lad = lambda: circ(0, 0, 12, a.rad('#FFD97A', '#D98A1E', cx=.35, cy=.3)) + ''.join(circ(x, y, 1.2, '#A85F10', o=.8) for x, y in ((-5, 2), (3, -5), (4, 4), (-2, -3), (-4, 7), (7, 0))) + path('M-2 -11q2 -4 4 0Z', '#8FB23A')
    ck = ''.join(line('M' + 'L'.join(f'{math.cos(t*.34)*(2+t*.36):.1f} {math.sin(t*.34)*(2+t*.36)*.62:.1f}' for t in range(36)), c, w, dash=d) for c, w, d in (('#8A4A12', 5.4, None), ('#E0953A', 4, None), ('#FFD08A', 1.2, '.1 2.6')))
    kj = path('M-20 4Q0 -26 20 4Q0 9 -20 4Z', a.lin('#FBE3B0', '#D99A45')) + line('M-20 4' + ''.join(f'q2.2 5 5 0' for _ in range(8)), '#A8661E', 1.4)
    return at(0, 0, o + at(-10, -16, lad()) + at(10, -16, lad()) + at(0, -31, lad()) + at(42, -10, ck, s=.95) + at(-40, -8, kj) + at(-32, -3, kj, s=.9) + ''.join(at(x, y, path('M0 -5L7 0L0 5L-7 0Z', '#E8A850', stroke='#A8661E', sw=.7)) for x, y in ((14, -2), (24, 1), (6, 2), (-6, 3))), s=s)
def cover():
    a = Art(400, 820); BG = '#1B0F3A'; a.add(rect(0, 0, 400, 820, a.lin('#130A2E', (BG, .3), (BG, .56), ('#4A2468', .84), '#2A1546')), stars(a, 60, 400, 520, '#E9DCFF'))
    a.rng.seed(3); o = ''   # the lit town beyond the terrace
    for i in range(15): x = i * 30 - 12; h = a.rng.uniform(24, 92) * (.55 + abs(i - 7) / 9); o += rect(x, 690 - h, 29, h + 60, '#33205F' if i % 2 else '#3D2770') + ''.join(rect(x + 5 + k * 8, 690 - h + 9 + j * 14, 4.6, 7, '#FFC860', o=.9) for k in range(3) for j in range(int(h / 17)) if a.rng.random() > .35) + ''.join(circ(x + 3 + 6 * k, 690 - h - 1.5, 1.7, '#FFE7A8') for k in range(5))
    a.add(rect(0, 560, 400, 260, a.rad(('#FF9A4A', 0, .5), ('#E8569A', .5, .16), ('#E8569A', 1, 0))), o)
    a.add(at(64, 0, line('M0 -40V0', '#8A5A3A', 1.2) + kandil(a, 1.42)), at(338, 0, line('M0 -40V0', '#8A5A3A', 1.2) + kandil(a, 1.1, ('#F2549B', '#8A3FC0', '#FFD66B'))))
    a.add(rect(0, 716, 400, 104, a.lin('#5E3787', '#2A1546')), rect(0, 712, 400, 7, '#8A5CB0'), ''.join(at(x, 738, path(cusped(26, 58, 5), '#1B0F3A') + path(cusped(26, 58, 5), 'none', stroke='#8A5CB0', sw=1)) for x in ()))
    a.add(*(at(20 + i * 40, 772, path(cusped(26, 42, 5), '#241348', stroke='#8A5CB0', sw=1.2)) for i in range(10)))
    a.add(at(200, 712, ell(0, 6, 210, 34, a.rad(('#FFB04A', 0, .6), ('#FFB04A', 1, 0)))), *(at(x, 717, diya(a, 40)) for x in (24, 88, 312, 372)), at(200, 714, plate(a, .95)))
    a.save(OUT + 'cover.svg')
def wide():   # laptop: the lit lane on the left, open sky for the words on the right
    a = Art(1440, 900); a.add(rect(0, 0, 1440, 900, a.lin('#0F0828', ('#1B0F3A', .45), ('#40226A', .86), '#2A1546')), stars(a, 170, 1440, 640, '#E9DCFF')); a.rng.seed(8); o = ''
    for i in range(44): x = i * 34 - 10; h = a.rng.uniform(30, 104); o += rect(x, 800 - h, 33, h + 60, '#33205F' if i % 2 else '#3D2770') + ''.join(rect(x + 6 + k * 9, 800 - h + 10 + j * 15, 5, 8, '#FFC860', o=.85) for k in range(3) for j in range(int(h / 18)) if a.rng.random() > .4) + ''.join(circ(x + 3 + 7 * k, 800 - h - 1.5, 1.7, '#FFE7A8') for k in range(5))
    a.add(rect(-200, 520, 1840, 560, a.rad(('#FF9A4A', 0, .42), ('#E8569A', .5, .14), ('#E8569A', 1, 0))), o, rect(0, 806, 1440, 94, a.lin('#3A2766', '#1C1140')))
    for x, y, w, h, c, k, sd, kc, kx, ks, dw in ((400, 806, 236, 330, ('#3C2A78', '#33246A'), 'flat', 9, 3, 74, 1.2, 13), (118, 850, 300, 480, ('#5E3787', '#482C75'), 'tile', 13, 0, 104, 1.8, 17), (640, 842, 236, 350, ('#46307F', '#5A3685'), 'tile', 5, 2, -78, 1.4, 14)):
        d, l = house(a, w, h, c, k, sd, dw, kc, kx, ks); a.add(at(x, y, ell(0, 8, w * .7, 30, a.rad(('#FFB04A', 0, .6), ('#FFB04A', 1, 0))) + d + l))
    a.add(*(at(x, 880 + (i % 2) * 6, dlit(a, 22)) for i, x in enumerate(range(24, 1440, 58)))); a.save(OUT + 'wide.svg')
scene(); cover(); wide()
a = Art(260, 46); a.add(line('M8 40Q130 52 252 40', '#7A5CA8', 1.4), *(at(20 + i * 27.5, 41 + 4 * (1 - ((i - 4) / 4) ** 2), dlit(a, 15 if i != 4 else 24)) for i in range(9))); a.save(OUT + 'divider.svg')
