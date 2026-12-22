"""Hariyali Teej (teej-001): a flower-wound rope swing on a neem branch in the rain; pull it, the clouds part and a peacock opens its tail."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/teej-001/assets/'); os.makedirs(OUT, exist_ok=True)
LEH = ('#1F7A45', '#F7F3C9', '#5DAE4C', '#F2C233', '#1F7A45', '#E0457B')
def lehar(u=60, cs=LEH, n=6):   # leheriya: diagonal wavy stripes; the tile repeats without a seam
    s = u / n; o = rect(0, 0, u, u, cs[0]); f = lambda x: x + 3.2 * math.sin(math.tau * x / u * 2)
    for k in range(-n, n + 1): c = cs[k % len(cs)]; o += path('M' + 'L'.join(f'{x*u/30-1:.1f} {f(x*u/30)+k*s:.1f}' for x in range(-1, 33)), 'none', stroke=c, sw=s * (.8 if k % 2 else .62))
    return o
def neem(a, l=70):   # drooping neem leaf with toothed leaflets
    lf = a.sym(path('M0 0Q-6 -5 -5 -12L-6.6 -13L-4 -18L-5 -20L0 -29Q3.4 -19 1.8 -14L3 -11.6L1 -8Z', '#57A03C') + line('M0 -1Q-2.6 -12 -.4 -25', '#CBEBA0', .7)); dk = a.sym(path('M0 0Q-6 -5 -5 -12L-6.6 -13L-4 -18L-5 -20L0 -29Q3.4 -19 1.8 -14L3 -11.6L1 -8Z', '#2F7A34')); o = line(f'M0 0Q4 {l*.5} 0 {l}', '#4C6B22', 1.6); n = 7
    for i in range(n): y = l * (.08 + .125 * i); q = 1.05 - i * .05; o += at(2, y, dk if i % 2 else lf, r=120 + i * 6, s=q) + at(2, y, lf if i % 2 else dk, r=-120 - i * 6, sx=-1, s=q)
    return a.sym(o + at(0, l, lf, r=180))
def leaves(a, x0, x1, y, n, seed, s0=.7, s1=1.15, fy=lambda x: 0):
    r = random.Random(seed); return ''.join(at(x0 + (x1 - x0) * i / max(1, n - 1) + r.uniform(-6, 6), y + fy(x0 + (x1 - x0) * i / max(1, n - 1)) + r.uniform(-5, 5), neem(a), s=round(r.uniform(s0, s1), 2), r=round(r.uniform(-32, 32))) for i in range(n))
def fort(a, c='#7FA98F', d='#5F8E78'):   # far hill fort: long wall, bastions and chhatris; stands on (0,0), about 300 wide
    ch = lambda x, y, s: at(x, y, rect(-12, -4, 24, 4, c) + ''.join(rect(q, -18, 2.4, 15, c) for q in (-10, -4, 2, 8)) + path('M-13 -18C-12 -30 -4 -33 0 -40C4 -33 12 -30 13 -18Z', c) + line('M0 -39V-46', c, 1.4), s=s)
    o = path('M0 0V-34L40 -40V-62H110V-54H168V-74H236V-48L300 -40V0Z', c) + ''.join(rect(x, y - 5, 5, 6, c) for x, y in [(2 + i * 9, -34 - i * 1.4) for i in range(4)] + [(40 + i * 9, -62) for i in range(8)] + [(112 + i * 9, -54) for i in range(6)] + [(168 + i * 9, -74) for i in range(8)] + [(240 + i * 9, -47) for i in range(6)])
    return o + ch(52, -62, .9) + ch(96, -62, .9) + ch(182, -74, 1) + ch(222, -74, 1) + ''.join(at(x, y, path(pointed(9, 17), d)) for x, y in ((62, -26), (78, -26), (128, -22), (146, -22), (190, -34), (206, -34), (222, -34)))
def rope(a, x0, y0, x1, y1, n=26):   # twisted rope wound with jasmine and marigold
    o = line(f'M{x0} {y0}L{x1} {y1}', '#8A6232', 6.5) + line(f'M{x0} {y0}L{x1} {y1}', '#D9B26A', 4.4, dash='4 3'); j = jasmine(a, 7.5); m = marigold(a, 8); lf = a.sym(leaf(15, 4.4, '#6DB14A', '#2F7A34'))
    for i in range(n): t = (i + .6) / n; x, y = x0 + (x1 - x0) * t + 5 * math.sin(i * 1.5), y0 + (y1 - y0) * t; o += (at(x, y, lf, r=(-1) ** i * 70) if i % 2 else '') + at(x, y, m if i % 4 == 0 else j, r=i * 31)
    return o
def ghewar(a, r=30):   # round lattice sweet with rabdi, pistachio and rose, seen from the front
    q = random.Random(4); o = path(f'M{-r} 0V{r*.3}A{r} {r*.42} 0 0 0 {r} {r*.3}V0Z', a.lin('#E8A23C', '#A85F14')) + ''.join(line(f'M{x*r:.1f} {math.sqrt(max(0, 1-x*x))*r*.42:.1f}v{r*.27:.1f}', '#8A4A0C', 1, o=.6) for x in [i / 9 - 1 for i in range(1, 18)]) + ell(0, 0, r, r * .42, '#F2BC5A') + ''.join(ell(*[(math.cos(t) * r * k), math.sin(t) * r * k * .42], r * .05, r * .026, '#C07A1E') for k, n in ((.92, 26), (.78, 22)) for t in [math.tau * i / n for i in range(n)])
    return o + ell(0, -1, r * .66, r * .27, '#FFF6DC') + ell(0, -2, r * .2, r * .085, '#F2BC5A') + ''.join(ell(q.uniform(-.55, .55) * r, q.uniform(-.2, .16) * r - 1, 2, 1.1, c) for c in ('#5DAE4C', '#E0457B', '#5DAE4C', '#D98A2A') * 6)
def bangles(a, cs=('#1F7A45', '#F2C233', '#5DAE4C', '#1F7A45', '#E0457B', '#1F7A45', '#5DAE4C'), r=22): return ''.join(at(0, -i * 5, ell(0, 0, r, r * .36, 'none', stroke=c, sw=4.6) + path(f'M{-r*.9} {r*.12}A{r} {r*.36} 0 0 0 {r*.2} {r*.35}', 'none', stroke='#fff', sw=1.3, so=.6, cap='round')) for i, c in enumerate(cs))
def mehndi(a, r=20): return path(f'M{-r} 0C{-r} {r*1.1} {r} {r*1.1} {r} 0Z', a.lin('#8A5A12', '#F6D36B', '#A8701A', a=0)) + ell(0, 0, r, r * .34, '#6B430C') + ell(0, -1, r * .86, r * .26, '#4A5A1C') + ell(-r * .2, -2, r * .34, r * .09, '#7E8F34') + at(r * .5, -4, path('M0 0L-3 -34H7Z', a.lin('#E8C45A', '#C98B22', a=0)) + rect(-4, -40, 12, 7, '#E0457B', 2), r=24)
def seat(a, w=128, thali=True):   # plank with a leheriya odhni thrown over it; plank top at (0,0)
    t = a.tile(60, 60, lehar()); f = lambda d: path(d, t); sh = '#0E3A22'
    o = f(f'M{-w*.42} -3C{-w*.46} 30 {-w*.62} 58 {-w*.5} 92C{-w*.4} 98 {-w*.3} 88 {-w*.2} 95C{-w*.12} 60 {-w*.1} 30 {-w*.06} -3Z') + path(f'M{-w*.42} -3C{-w*.46} 30 {-w*.62} 58 {-w*.5} 92C{-w*.4} 60 {-w*.36} 30 {-w*.32} -3Z', sh, o=.28) + path(f'M{-w*.2} 95C{-w*.12} 60 {-w*.1} 30 {-w*.06} -3H{-w*.14}C{-w*.18} 30 {-w*.26} 60 {-w*.2} 95Z', sh, o=.22) + line(f'M{-w*.5} 92C{-w*.4} 98 {-w*.3} 88 {-w*.2} 95', '#F2C233', 4.5)
    o += rect(-w * .5 - 8, 0, w + 16, 11, a.lin('#B9783A', '#6E3D16'), 4) + rect(-w * .5 - 8, 0, w + 16, 3, '#E0A868', 2) + f(f'M{-w*.42} -6Q0 -16 {w*.44} -6V13Q0 4 {-w*.42} 13Z') + path(f'M{-w*.42} 8Q0 -1 {w*.44} 8V13Q0 4 {-w*.42} 13Z', '#F2C233')
    if thali: o += at(4, -9, ell(0, 0, 44, 8, a.lin('#8A5A12', '#FCE28A', '#A8701A', a=0)) + at(-10, -15, ghewar(a, 25)) + at(26, -8, bangles(a, r=13), s=.9))
    return o
def swing(a, l=318, top=13, w=128, thali=True): return rope(a, -top, 0, -w / 2, l) + rope(a, top, 0, w / 2, l) + at(0, l, seat(a, w, thali)) + at(-top, 0, circ(0, 0, 7, '#8A6232')) + at(top, 0, circ(0, 0, 7, '#8A6232'))
def feather_t(a, h=128):   # one tail feather, base at (0,0)
    o = path(f'M0 0Q-1.6 {-h*.4} 0 {-h*.8}Q1.6 {-h*.4} 0 0Z', '#C9B95A', stroke='#8FA63A', sw=1) + ''.join(line(f'M0 {-h*(.26+.055*i):.1f}q{s*7} -5 {s*(8+i*.7):.1f} -15', '#3E9A56' if i % 2 else '#8DBF45', 1.5) for i in range(10) for s in (-1, 1))
    return a.sym(o + at(0, -h * .86, ell(0, 0, 13.5, 17.5, '#4C9E4A') + ell(0, .8, 10.8, 14, '#D9A63A') + ell(0, 1.6, 8.2, 10.6, '#1FA3A8') + path('M0 8.6C-7.6 4 -5.6 -5 0 -1.6C5.6 -5 7.6 4 0 8.6Z', '#1A2C7A')))
def fan(a, moving=True):   # the open tail, 17 feathers in two rows, base at (0,0)
    f = feather_t(a); o = ''
    for n, s, off in ((10, 1.04, 0), (9, .8, 0), (8, .58, 0)):
        for i in range(n): d = -84 + 168 * i / (n - 1); art = at(0, 0, f, s=s); o += at(0, 0, g('fth', art, svg_origin=True, st=f'--f:{104-d:.0f}deg') if moving else art, r=d)
    return o
def peacock(a):   # body, facing left; feet at (0,0)
    b = a.lin('#2FB6C4', '#1565A8', '#143B86', a=70)
    return line('M-6 -22L-9 0M-9 0l-6 2M-9 0l3 3M8 -22L7 0M7 0l-6 2M7 0l4 3', '#8A6A4A', 2.6) + path('M26 -36C20 -14 -12 -12 -22 -30C-30 -46 -22 -58 -24 -74C-26 -88 -30 -92 -31 -99C-32 -109 -20 -113 -14 -105C-8 -94 -12 -80 -4 -68C8 -58 28 -56 26 -36Z', b) + path('M22 -44C8 -58 -8 -46 2 -30C12 -22 26 -26 22 -44Z', a.lin('#E9D9A8', '#9A7A48')) + ''.join(line(f'M{2+i*4} {-46+i*2.4}q6 6 3 14', '#6B4F2A', 1.2) for i in range(5)) + path('M-31 -103L-41 -98L-30 -97Z', '#C9B79A') + ell(-25, -103, 5, 3, '#fff') + circ(-25.6, -103, 1.8, '#101A2A') + ''.join(line(f'M-20 -110L{-26+i*5} {-125+abs(i-2)*1.4}', '#1565A8', 1.3) + circ(-26 + i * 5, -126 + abs(i - 2) * 1.4, 2.4, '#1FA3A8') for i in range(5)) + ''.join(path(f'M{-25+i*2.6} {-70+i*10}q5 4 10 1', 'none', stroke='#7FE3E0', sw=1.2, so=.7) for i in range(4))
def rain(a, w=460, h=900, n=70, seed=5): r = random.Random(seed); return ''.join((lambda x, y, l: line(f'M{x:.0f} {y:.0f}l{-l*.16:.1f} {l:.0f}', '#EAFBF0', 1.4, o=round(r.uniform(.25, .6), 2)))(r.uniform(-20, w), r.uniform(-60, h), r.uniform(12, 26)) for _ in range(n))
def cloudbank(a, w, c, d, seed):   # one rain cloud: round tops, level base
    r = random.Random(seed); B = [(w * (i / 7 - .5) * .86, r.uniform(-6, 4) - 14 * math.sin(math.pi * i / 7), w * (.075 + .06 * math.sin(math.pi * i / 7)) * r.uniform(.9, 1.15)) for i in range(8)]
    b = lambda f, k, dy: ''.join(circ(x, y + dy, q * k, f) for x, y, q in B) + rect(-w * .5, -4 + dy, w, w * .085, f, w * .042)
    return b(d, 1, 0) + b(c, .88, 6)
def meadow(a, W, y, c, d, seed, n=60):
    r = random.Random(seed); t = a.sym(line('M0 0Q-2 -8 -7 -12M0 0Q0 -9 1 -15M0 0Q2 -7 7 -11', d, 1.7)); return path(f'M0 {y}Q{W*.3} {y-16} {W*.55} {y}T{W} {y-6}V{y+300}H0Z', c) + ''.join(at(r.uniform(0, W), y + 6 + r.uniform(0, 1) ** 1.4 * 130, t, s=round(r.uniform(.8, 1.4), 1)) for _ in range(n))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(('#16493C', 0), ('#2F7257', .24), ('#7FB693', .46), ('#D6EBC4', .68))), g('clear', at(250, 330, glow(a, 230, '#FFF3B8', .95))))
    a.add(at(64, 520, fort(a), s=1.05), path('M0 522Q90 486 200 512T400 498V640H0Z', '#8DBD84'), path('M0 560Q120 528 240 552T400 540V660H0Z', '#5FA35C'))
    a.add(*(at(x, y, tree(a, h, ('#4E9446', '#2C6A38'))) for x, y, h in ((350, 566, 84), (384, 574, 62), (52, 574, 58))))
    a.add(g('cloud cl', at(96, 182, cloudbank(a, 250, '#4E8570', '#5F9881', 3), s=1)), g('cloud cr', at(318, 214, cloudbank(a, 240, '#5F9881', '#73AA92', 6))))
    a.add(meadow(a, 400, 640, a.lin('#4C9A48', '#1F6636', '#123F26'), '#7CC257', 9), ell(96, 758, 66, 11, '#A9D9C0', o=.55), ell(96, 756, 40, 5, '#E4F6E4', o=.5))
    a.add(at(300, 632, fan(a)))
    tr = a.lin('#4A3522', '#7A5A3A', '#3A2818', a=0); a.add(path('M-30 720C-6 640 -14 420 -22 300L-30 -20H26C24 90 26 180 44 232C120 236 230 244 330 232L420 220V234C330 252 220 262 120 260C70 262 44 268 36 300C32 460 40 640 74 706Z', tr) + ''.join(line(d, '#2A1C10', 1.6, o=.55) for d in ('M4 300C6 420 6 560 26 690', 'M18 120C16 200 22 260 20 380', 'M60 246C140 252 240 254 330 242', 'M-6 520C0 600 6 650 20 700')))
    a.add(g('jhula', at(214, 248, swing(a, 312)), svg_origin=True))
    fy = lambda x: -abs(x - 200) * .04
    a.add(g('lv l1', leaves(a, 60, 392, 238, 13, 3, fy=fy)), g('lv l2', leaves(a, 6, 396, -10, 15, 8, .7, 1.05)))
    a.add(at(300, 706, peacock(a), s=1.04)); a.add(at(84, 690, chowki(a)))
    a.add(g('rain', rain(a)))
def chowki(a): return shadow(62, 10, .35, '#0B2616') + rect(-52, -20, 104, 11, a.lin('#D8543A', '#A3301E'), 3) + rect(-52, -20, 104, 3, '#F2C233', 2) + ''.join(rect(x, -10, 9, 12, '#7E2416', 2) for x in (-48, 39)) + at(-22, -37, mehndi(a, 17)) + at(22, -28, bangles(a, r=18))
def cover(a):   # near view after the rain: the seat with ghewar and bangles, leheriya flying, the peacock's tail behind
    a.add(rect(0, 0, 400, 480, a.lin(('#1F5C48', 0), ('#6FAE88', .5), ('#EEF6DF', 1)))); a.add(at(200, 236, glow(a, 230, '#FFF6C4', .95)))
    a.add(at(200, 330, at(0, 0, fan(a, False), s=1.72))); a.add(rect(0, 300, 400, 180, a.lin(('#EEF6DF', 0, 0), ('#EEF6DF', .86, 1))))
    a.add(at(200, -150, rope(a, -26, 0, -112, 462, 34) + rope(a, 26, 0, 112, 462, 34)), at(200, 312, seat(a, 224, False)), at(180, 296, ell(0, 0, 78, 13, a.lin('#8A5A12', '#FCE28A', '#A8701A', a=0)) + at(0, -24, ghewar(a, 52))), at(284, 296, bangles(a, r=22)))
    a.add(leaves(a, 4, 396, -12, 15, 8, .8, 1.3)); r = random.Random(2)
    a.add(*(at(r.uniform(20, 380), r.uniform(110, 300), path('M0 -6C-4 0 -3 4 0 4C3 4 4 0 0 -6Z', '#F4FFF6', o=.75), s=round(r.uniform(.6, 1.1), 1)) for _ in range(16)))
if __name__ == '__main__':
    a = Art(); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(60, 60); a.add(lehar()); a.save(OUT + 'lehar.svg')
    a = Art(240, 48); a.add(rope(a, 14, 8, 104, 8, 9), rope(a, 136, 8, 226, 8, 9), at(120, 40, bangles(a, r=16), s=.95)); a.save(OUT + 'divider.svg')
