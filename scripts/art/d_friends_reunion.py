"""Friends reunion (friends-reunion-001): a Delhi auto. The guest pulls it along the road; three friends climb in, one by one, with all their luggage."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/friends-reunion-001/assets/')
Y, YD, G, GD, K, W = '#FFC91F', '#F0A500', '#138A4B', '#0A5A32', '#1B1A17', '#FFF7DC'
# four friends: skin, hair, top, extra
F = [('#8A5230', '#1E1512', '#E4452E', 'curly'), ('#C98A5A', '#2A1A14', '#F6F0E0', 'bun'), ('#A9683E', '#17110F', '#2F6FD0', 'cap'), ('#DDA273', '#3A2218', '#E84A8A', 'long')]
def head(i, r=14):
    sk, hr, tp, k = F[i]; u = r/14; o = ''
    if k == 'long': o += path('M-16 -4C-18 -22 18 -22 16 -4L18 20Q10 24 8 12H-8Q-10 24 -18 20Z', hr)
    if k == 'bun': o += circ(3, -19, 7, hr)
    o += rect(-4.5, 9, 9, 10, sk) + circ(0, 0, 14, sk) + circ(-13.5, 1, 3, sk) + circ(13.5, 1, 3, sk)
    o += {'curly': ''.join(circ(*pt(13, -170 + j*20), 5.4, hr) for j in range(9)) + path('M-13 -4Q-10 -13 0 -12T13 -4Q14 -16 0 -16T-13 -4Z', hr), 'bun': path('M-14.5 0C-16 -20 16 -20 14.5 0Q10 -8 0 -9T-14.5 0Z', hr), 'cap': path('M-14.5 -3C-15 -20 14 -20 14.5 -4Z', Y) + path('M8 -7Q24 -8 25 -3Q16 -3 6 -3Z', YD) + path('M-11 5Q-10 15 0 15T11 5Q10 9 5 8H-5Q-10 9 -11 5Z', hr), 'long': path('M-14.5 2C-17 -20 17 -20 14.5 2Q12 -8 2 -10Q-8 -6 -14.5 2Z', hr)}[k]
    o += circ(-5, 0, 1.7, K) + circ(5, 0, 1.7, K) + (path('M-5.5 5Q0 13 5.5 5Z', '#fff') if k != 'cap' else path('M-4.5 7Q0 13 4.5 7Z', '#fff'))
    if k == 'curly': o += circ(-5, 0, 4.6, 'none', stroke=K, sw=1.4) + circ(5, 0, 4.6, 'none', stroke=K, sw=1.4) + line('M-.6 0H.6', K, 1.4)
    if k in ('bun', 'long'): o += circ(-13.5, 6, 1.8, Y) + circ(13.5, 6, 1.8, Y)
    return at(0, 0, o, s=u)
def bust(i): sk, hr, tp, k = F[i]; return path('M-19 46V30Q-18 17 -6 15H6Q18 17 19 30V46Z', tp) + (path('M-5 15L0 24L5 15Z', sk)) + head(i)
def stand(i, item=''):   # on 0,0; one arm up to stop the auto
    sk, hr, tp, k = F[i]; kurta = k in ('bun', 'long')
    legs = (path('M-13 -62L-15 -6H-4L0 -50L4 -6H15L13 -62Z', {'bun': '#C93E6E', 'long': '#2A3F86'}.get(k, '#33506E')) + rect(-17, -7, 14, 7, K, 3) + rect(3, -7, 14, 7, K, 3))
    b = path(f'M-17 {-46 if kurta else -60}L-16 -92Q-15 -101 -5 -103H5Q15 -101 16 -92L{19 if kurta else 17} {-40 if kurta else -60}H{-19 if kurta else -17}Z', tp)
    return ell(0, 0, 26, 5, '#000', o=.22) + item + line('M-13 -94L-21 -72L-17 -58', sk, 7) + legs + b + line('M13 -94L29 -108L33 -128', tp, 8) + line('M30 -111L33 -130', sk, 7) + circ(33.4, -133, 5, sk) + at(0, -119, head(i))
def suitcase(c='#C5402B'): return rect(-22, -34, 44, 34, c, 5) + rect(-22, -23, 44, 4, '#7E2217') + line('M-7 -34V-41H7V-34', '#7E2217', 3) + rect(-14, -27, 5, 10, Y, 1) + rect(9, -27, 5, 10, Y, 1)
def guitar(a): return path('M0 0C-22 0 -24 -20 -17 -30C-14 -36 -19 -52 0 -52C19 -52 14 -36 17 -30C24 -20 22 0 0 0Z', a.rad('#F2B25E', '#A9542A', cx=.4, cy=.35, r=.8), stroke='#5B2A12', sw=1.6) + circ(0, -31, 6, '#2A130A') + rect(-3, -96, 6, 60, '#3F2113') + rect(-5, -108, 10, 14, '#7A3B1B', 2) + rect(-7, -15, 14, 3, '#3A1A0C')
def carrom(a): return rect(-34, -34, 68, 68, '#5B2A12', 4) + rect(-28, -28, 56, 56, '#F0C98A') + ''.join(circ(x, y, 4.4, K) for x in (-24, 24) for y in (-24, 24)) + rect(-18, -18, 36, 36, 'none', stroke=K, sw=1) + circ(0, 0, 9, 'none', stroke='#C5402B', sw=1.6) + ''.join(circ(*pt(4, j*72), 2, (K, W, '#C5402B')[j % 3]) for j in range(5))
def wheel(r=25): return circ(0, 0, r, '#15140F') + circ(0, 0, r*.62, '#C9CDD2') + circ(0, 0, r*.5, '#7D848C') + ring(6, r*.34, rect(-2, -3.4, 4, 6.8, '#33373C', 1.5)) + circ(0, 0, r*.16, '#ECEFF2')
def rose_(s=1): return at(0, 0, ''.join(at(-17*k, 4, leaf(16, 5, W, W), r=-70*k) for k in (-1, 1)) + ring(6, 0, petal(14, 6, '#E84A8A')) + circ(0, 0, 4.4, Y), s=s)
def auto(a):   # side view, facing right, wheels on y = 0
    body = a.lin('#1FA45C', G, GD); o = ell(0, 2, 142, 9, '#000', o=.3)
    o += rect(-104, -176, 190, 118, '#20301F', 4) + path('M-104 -110H16V-60H-104Z', '#2B5236') + rect(-98, -112, 112, 12, '#7E2217', 5)
    # driver, seen from the side
    drv = path('M22 -62V-104Q24 -122 38 -122Q52 -122 53 -104V-62Z', '#B98A4A') + line('M42 -108L60 -92L78 -96', '#B98A4A', 9) + circ(80, -96, 4.6, '#8A5230') + circ(40, -138, 13, '#8A5230') + path('M27 -138C24 -158 54 -158 53 -140Q46 -148 40 -146Q34 -140 32 -132Z', '#2A2320') + line('M49 -132q4 0 5 -3', K, 1.4) + path('M44 -131Q50 -127 54 -131L50 -129Z', K) + circ(48, -139, 1.5, K)
    o += ''.join(g(f'fra-in{n}', at(x, y, bust(i), s=1.06)) for n, i, x, y in ((0, 0, -84, -136), (1, 1, -58, -141), (2, 2, -28, -135), (3, 3, -2, -140))) + drv
    o += path('M-134 -34C-141 -66 -140 -96 -134 -114H-96V-64H18V-34Z', body) + path('M50 -34H86Q126 -38 125 -62Q123 -88 100 -118H84L62 -62H18V-34Z', body)
    o += path('M-136 -112C-142 -182 -128 -206 -86 -208H46Q70 -208 78 -188L84 -170H-98V-110Z', a.lin('#FFDF62', Y, YD)) + ''.join(line(f'M{x} -207V-171', '#C98700', 1.6, o=.7) for x in (-60, -20, 20)) + line('M-98 -170H84', '#C98700', 3) + path('M84 -170L104 -116L98 -114L78 -170Z', K) + path('M80 -164L99 -116H84Z', '#DFF3EE', o=.55) + rect(12, -170, 6, 110, K)
    o += rect(-134, -58, 152, 5, Y) + path('M62 -57H124L125 -52H60Z', Y) + at(-117, -86, rose_(.86)) + line('M-104 -44q10 -8 20 0t20 0t20 0t20 0t20 0', W, 2) + circ(118, -80, 10, '#C9CDD2') + circ(121, -80, 8, '#FFF6CF') + rect(58, -112, 14, 16, K, 2) + rect(60, -109, 10, 6, '#E4452E', 1)
    o += path('M-116 -28A36 36 0 0 1 -44 -28Z', GD) + path('M66 -22A34 34 0 0 1 134 -30L126 -20Z', a.lin('#1FA45C', GD)) + at(-80, -25, g('fra-w', wheel())) + at(100, -25, g('fra-w', wheel(24)))
    return o + line('M-136 -110q-14 14 -9 34M-136 -110q-6 16 -2 40', K, 3) + circ(-138, -60, 4, '#E4452E')
def neem(a, h=150): return tree(a, h, ('#4FA052', '#2E7B3D'), '#5B4426')
def block(a, w, h, c, d, r):
    o = rect(0, -h, w, h, c) + rect(0, -h, 8, h, '#000', o=.06) + rect(-3, -h-6, w+6, 8, d)
    for i in range(int(w/34)):
        for j in range(int((h-30)/40)):
            x, y = 12 + i*34, -h + 18 + j*40; o += rect(x, y, 18, 22, d, 1) + rect(x+2, y+2, 6, 18, W, o=.65) + (rect(x-3, y+17, 24, 8, d) + ''.join(rect(x-2+q*4, y+18, 1.4, 6, c) for q in range(6)) if r.random() > .45 else '')
    return o + (rect(w*.55, -h-28, 26, 22, K, 3) if r.random() > .4 else line(f'M{w*.4} {-h}v-26m-9 5h18m-15 7h12', d, 2))
def dhaba(a):   # the end of the road: tea, a charpai, and lights over the yard
    o = rect(0, -150, 250, 150, '#F7E3B0') + rect(0, -44, 250, 44, '#C5402B') + path('M-18 -150H268L252 -186H0Z', GD) + ''.join(path(f'M{-18+i*28.6} -150h28.6v12q-14.3 14 -28.6 0Z', (Y, W)[i % 2]) for i in range(10))
    o += rect(22, -124, 92, 68, '#4A3320') + rect(16, -58, 104, 8, '#8E5630') + ''.join(rect(28+i*17, -84, 12, 24, c, 3) for i, c in enumerate(('#E4452E', Y, '#1FA45C', W, '#E84A8A'))) + line('M22 -92H114', '#8E5630', 4) + ''.join(circ(34+i*18, -102, 6, W) for i in range(4))
    o += rect(150, -112, 62, 112, '#6B3B20') + rect(155, -107, 52, 107, '#8E5630') + at(181, -66, rose_(1.1))
    return o
def scene(a):
    r = a.rng; a.add(rect(0, 0, 400, 820, a.lin('#FFD84A', Y, ('#FFB51F', 1))), at(200, 352, circ(0, 0, 118, '#FFE88A', o=.8) + circ(0, 0, 84, '#FFF3B8', o=.9)))
    far = ''; x = -20
    while x < 760: w, h = r.randint(44, 90), r.randint(70, 190); far += rect(x, 560-h, w, h+20, '#F0A71A') + (rect(x+w*.3, 548-h, 18, 14, '#F0A71A') if r.random() > .5 else line(f'M{x+w*.6} {560-h}v-20m-8 5h16', '#F0A71A', 2)); x += w + r.choice((0, 4, 14))
    a.add(g('fra-far', far))
    near = ''; x = -30
    for w, h, c, d in ((104, 170, '#F6E8C4', '#B9603C'), (0, 0, 0, 0), (120, 208, '#EFB29A', '#8E3B2A'), (96, 150, '#CFE5D0', '#3E7B5A'), (0, 0, 0, 0), (132, 190, '#F6E8C4', '#33506E'), (0, 0, 0, 0), (104, 160, '#EFB29A', '#8E3B2A')):
        if w: near += at(x, 590, block(a, w, h, c, d, r)); x += w + 12
        else: near += at(x + 44, 592, neem(a, 150)); x += 92
    near += at(822, 592, neem(a, 170)) + at(876, 592, dhaba(a)) + at(1180, 592, neem(a, 190))
    fr = [(1, 430, suitcase()), (2, 640, guitar(a)), (3, 850, carrom(a))]
    folk = ''.join(at(X, 612, g(f'fra-out{i}', stand(i, at(-34, 0, it, s=1 if i != 3 else .62) if i != 3 else at(-36, -22, it, s=.62)))) for i, X, it in fr)
    wires = line('M-40 330Q120 372 260 330Q420 372 560 330Q720 372 860 330Q1000 372 1160 330', K, 1.4, o=.55) + line('M-40 342Q120 390 260 342Q420 390 560 342Q720 390 860 342Q1000 390 1160 342', K, 1.4, o=.4) + ''.join(rect(X-3, 322, 6, 280, '#4A4338') + rect(X-18, 334, 36, 5, '#4A4338') for X in (260, 560, 860))
    bl = [at(X, 356 + abs(((X-820) % 90) - 45)*-.3, circ(0, 0, 15, a.rad(('#FFF3B8', 0, .95), ('#FFE07A', .5, .4), ('#FFE07A', 1, 0))) + circ(0, 0, 4.6, '#fff')) for X in range(866, 1190, 22)]
    a.add(g('fra-world', near, wires, rect(-40, 590, 1300, 26, '#D9CDB4'), ''.join(rect(X, 604, 30, 12, (K, Y)[(X//30) % 2]) for X in range(-60, 1260, 30)), folk, line('M860 356Q940 392 1020 356T1190 356', '#5B4426', 1.6), g('fra-lit', *bl)))
    a.add(rect(0, 616, 400, 210, a.lin('#3A3833', '#23221E')), g('fra-dash', ''.join(path(f'M{X} 742h70l-10 10h-70Z', W) for X in range(-20, 1500, 130))), rect(0, 616, 400, 6, '#000', o=.25))
    lug = lambda: g('fra-l1', at(-92, -207, suitcase())) + g('fra-l2', at(-58, -224, guitar(a), r=90)) + g('fra-l3', at(36, -230, carrom(a), s=.66))
    a.add(g('fra-auto', g('fra-hop', at(196, 700, lug() + auto(a), s=1.08))), g('fra-honk', at(350, 610, line('M0 -12L18 -22M4 0H26M0 12L18 22', K, 5))))
def rear(a, s=1):   # back view, standing on 0,0, about 230 wide
    body = a.lin('#1FA45C', G, GD); o = ell(0, 0, 124, 10, '#000', o=.35) + rect(-96, -30, 30, 32, '#15140F', 8) + rect(66, -30, 30, 32, '#15140F', 8)
    o += path('M-108 -128C-112 -236 -92 -262 0 -264C92 -262 112 -236 108 -128Z', a.lin('#FFDF62', Y, YD)) + ''.join(line(f'M{x} -260Q{x*1.5} -200 {x*1.6} -130', '#C98700', 1.6, o=.6) for x in (-34, 34)) + rect(-78, -218, 156, 74, K, 16) + rect(-72, -212, 144, 62, '#3B5B45', 12)
    o += f'<g clip-path="{a.clip(rect(-72, -290, 144, 140, "#fff", 12))}">' + ''.join(at(x, y, bust(i), s=1.12) for i, x, y in ((0, -52, -184), (1, -18, -190), (2, 20, -183), (3, 52, -190))) + '</g>' + rect(-78, -218, 156, 74, 'none', 16, stroke=K, sw=6)
    o += path('M-112 -130H112L118 -50Q118 -24 96 -24H-96Q-118 -24 -118 -50Z', body) + rect(-115, -128, 230, 8, Y) + rect(-117, -44, 234, 7, Y)
    o += at(0, -82, rose_(2)) + ''.join(at(k*64, -80, ell(0, 0, 20, 9, W, t=f'rotate({-24*k})') + path(f'M{-14*k} 6Q{-26*k} 2 {-28*k} -14L{-8*k} -4Z', '#7FD3C6') + circ(k*13, -9, 6, W) + path(f'M{k*18} -11l{k*8} 3l{-k*8} 2Z', '#E4452E') + circ(k*14, -10, 1.3, K)) for k in (-1, 1))
    o += ''.join(circ(k*101, -100, 8, '#E4452E') + circ(k*101, -100, 4, '#FFB08F') + circ(k*102, -62, 7, Y) + line(f'M{k*106} -132q{k*12} 18 {k*4} 44M{k*106} -132q{k*4} 20 {-k*3} 40', K, 3.4) for k in (-1, 1)) + rect(-34, -40, 68, 20, Y, 3) + rect(-31, -37, 62, 14, 'none', 2, stroke=K, sw=1.4) + ''.join(circ(-22+i*11, -30, 1.8, K) for i in range(5))
    return at(0, 0, at(62, -232, guitar(a), r=24, s=.95) + at(-52, -248, suitcase(), s=1.1) + at(12, -276, carrom(a), s=.8) + o, s=s)
def cover(a, w, h, wide=False):
    r = a.rng; H = 648 if not wide else 680; cx = 200 if not wide else 390; a.add(rect(0, 0, w, h, a.lin('#FFD84A', Y, ('#FFB51F', 1))), at(cx, H-40, circ(0, 0, 190 if wide else 150, '#FFE88A', o=.75) + circ(0, 0, 136 if wide else 108, '#FFF3B8', o=.9)))
    x = -10
    while x < w: bw, bh = r.randint(34, 70), r.randint(30, 110 if not wide else 150); a.add(rect(x, H-bh, bw, bh+4, '#EFA31A')); x += bw + r.choice((0, 0, 8))
    a.add(rect(0, H, w, h-H, '#7FB05A'), path(f'M{cx-26} {H}H{cx+26}L{cx+(520 if wide else 330)} {h}H{cx-(520 if wide else 330)}Z', a.lin('#3A3833', '#1B1A17')), *(path(f'M{cx-1-q*3} {H+q*q*7}h{2+q*6}l{q*.8} {q*9}h{-2-q*7.6}Z', W) for q in range(1, 7)), rect(0, h-60, w, 60, a.lin((K, 0, 0), (K, 1))))
    for x, y, s in (((28, H+14, .8), (374, H+18, .9), (84, H+6, .45), (322, H+6, .45)) if not wide else ((70, H+40, 1.7), (760, H+44, 1.6), (210, H+10, .8), (600, H+10, .8), (860, H+8, .7), (1010, H+14, .95), (1190, H+8, .7), (1390, H+20, 1.25))): a.add(at(x, y, neem(a, 130), s=s))
    a.add(at(cx, h-26 if not wide else h-50, rear(a, .78 if not wide else 1.75)))
a = Art(400, 820, 4); scene(a); a.save(OUT+'scene.svg'); a = Art(400, 820, 4); cover(a, 400, 820); a.save(OUT+'cover.svg'); a = Art(1440, 900, 4); cover(a, 1440, 900, True); a.save(OUT+'wide.svg')
a = Art(240, 34); a.add(rect(0, 8, 240, 18, K, 4), ''.join(rect(8+i*39, 15, 24, 4, Y, 1) for i in range(6))); a.save(OUT+'divider.svg')
