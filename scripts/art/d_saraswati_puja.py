"""Saraswati Puja (saraswati-puja-001): a veena on a white lotus by a mustard field; its strings ripple out into palash and mustard blossom."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/saraswati-puja-001/assets/')
BLUE = '#1F3F7A'
def mustard(a, r=9): return a.sym(ring(4, 0, path(f'M0 0C{-r*.5} {-r*.3} {-r*.62} {-r} 0 {-r*.94}C{r*.62} {-r} {r*.5} {-r*.3} 0 0Z', a.lin('#E39A00', '#FFD21F', '#FFE765', a=270), stroke='#E0A100', sw=.4)) + circ(0, 0, r * .16, '#8FA62B') + ring(6, r * .26, circ(0, 0, r * .07, '#B87800')))
def palash(a, r=16):   # flame of the forest: a curved keel, two wings and a raised standard, from a dark velvet cup; grows up from (0,0)
    f, f2 = a.lin('#FF9A3D', '#E8481A', '#B72A0C'), a.lin('#FFB45C', '#F0591E')
    return a.sym(path(f'M0 0C{r*.5} {-r*.2} {r*1.0} {-r*.62} {r*1.02} {-r*1.3}C{r*.74} {-r*.98} {r*.3} {-r*.86} 0 {-r*.3}Z', f) + path(f'M0 0C{-r*.7} {-r*.25} {-r*1.0} {-r*.9} {-r*.62} {-r*1.32}C{-r*.4} {-r*.9} {r*.1} {-r*.7} {r*.12} {-r*.2}Z', f) + path(f'M{-r*.05} 0C{-r*.5} {-r*.6} {-r*.25} {-r*1.4} {r*.42} {-r*1.62}C{r*.26} {-r*1.1} {r*.52} {-r*.5} {r*.1} 0Z', f2, stroke='#C93A10', sw=.5) + path(f'M{-r*.24} {r*.05}Q0 {-r*.32} {r*.24} {r*.05}Q0 {r*.4} {-r*.24} {r*.05}Z', '#4A3226'))
def bough(a, flip=1, n=9):   # a leafless palash branch reaching down and in from a top corner (palash flowers when it has no leaves)
    p = [(0, 0), (30, 16), (60, 40), (84, 72), (98, 110)]; o = path('M-6 -10Q36 6 64 36Q90 66 99 116L95 116Q84 72 58 44Q30 18 -8 6Z', a.lin('#7A5B47', '#4C3327', a=0)) + line('M32 14Q56 10 82 20M62 40Q92 38 112 50M22 12Q24 34 14 56', '#5E4334', 3)
    spots = [(16, 58, 200), (82, 20, 70), (112, 50, 100), (98, 116, 170), (34, 14, 20), (62, 40, 215), (86, 74, 120), (58, 12, 10), (92, 92, 210), (44, 27, 200), (98, 44, 40), (20, 36, 260)]
    for i, (x, y, r) in enumerate(spots): o += at(x, y, circ(0, 0, 3.2, '#4A3226') + path('M-3 0Q-3 -9 1 -11Q5 -8 3 0Z', '#C9461A') + g(f'pal d{i%4}', palash(a, 15), at(1, 0, palash(a, 12), r=62), at(-1, 0, palash(a, 12), r=-58)), r=r)
    return at(0, 0, o, sx=flip)
def veena(a):   # Saraswati veena seen from the front, 300 long, lying along x: bowl on the right, yali head on the left
    w, w2 = a.lin('#8E4A1E', '#C9793A', '#6E3412'), a.lin('#5B2A10', '#8A4A22', '#3E1A08'); gold = a.lin('#FCE28A', '#C98B22')
    o = circ(-92, 24, 31, a.rad('#E9A23B', '#B4481C', '#6E1F0C', cx=.36, cy=.3, r=.8))
    o += at(-92, 24, ring(12, 15, petal(9, 3.2, '#FFE7A0', o=.85)) + circ(0, 0, 23, 'none', stroke='#FFE7A0', sw=1, so=.7) + circ(0, 0, 11, 'none', stroke='#FFE7A0', sw=1, so=.7))
    o += path('M46 -12C58 -46 120 -58 142 -22C156 2 146 38 112 46C78 52 54 34 46 12Z', a.rad('#D98B45', '#9A4E1E', '#5B2508', cx=.5, cy=.35, r=.75)) + ''.join(line(f'M50 {y1}Q100 {y2} 143 {y3}', '#4A1E08', .8, o=.4) for y1, y2, y3 in ((10, 58, 20), (12, 48, 10)))
    o += ell(100, -5, 42, 38, a.rad('#F6CF97', '#DDA05C', cx=.4, cy=.35, r=.8), stroke='#FFF6E0', sw=2.4) + ''.join(at(x, y, circ(0, 0, 6, '#5B2508') + ring(8, 4, circ(0, 0, .9, '#F6CF97'))) for x, y in ((80, -26), (80, 17)))
    o += path('M-128 -9L62 -11V9L-128 7Z', w2) + path('M-128 -9L62 -11V-8L-128 -6.4Z', '#FFF6E0', o=.9) + path('M-128 7L62 9V6L-128 4.4Z', '#FFF6E0', o=.9)
    o += ''.join(rect(-120 + 176 * (1 - .945 ** i) / (1 - .945 ** 24), -9.6, 2, 18, gold, 1) for i in range(24))
    o += path('M-126 -11C-146 -15 -164 -8 -167 8C-169 22 -158 32 -148 28C-154 26 -157 20 -154 14C-150 5 -140 8 -126 9Z', gold, stroke='#8A5A12', sw=1) + path('M-160 -4Q-152 -20 -140 -13M-148 28Q-140 26 -141 19Q-147 21 -148 28Z', '#B3261E', stroke='#8A5A12', sw=.8) + circ(-156, 2, 2.6, '#1E5B3A') + circ(-156, 2, 1, '#fff')   # yali
    o += ''.join(rect(-122 + i * 9, y, 3.4, 13, gold, 1.6) + circ(-120.3 + i * 9, y + (0 if y < 0 else 13), 3.2, '#5B2508') for i, y in ((0, -23), (2, -23), (1, 8), (3, 8)))
    o += rect(108, -17, 6, 24, '#3E1A08', 2) + rect(107, -18, 8, 3, '#FFF6E0', 1) + path('M128 -10L142 -6L128 -1Z', gold)
    o += ''.join(g(f'str r{i}', line(f'M-124 {-6+i*3.6}L112 {-13+i*5.4}L132 {-7+i*1}', '#FFFBEA' if i else '#FFE28A', 1.1)) for i in range(4))
    return o + g('hit', circ(100, -5, 60, '#fff', fo=0))
def white_lotus(a, w=230):
    out, inn = a.lin('#FFFFFF', '#F4F6FB', '#C9D3E6'), a.lin('#FFFFFF', '#FFFDF2', '#F3E3A8'); o = ''
    P = lambda l, wd, f, r: at(0, 0, path(f'M0 0C{-wd} {-l*.3} {-wd*.92} {-l*.76} 0 {-l}C{wd*.92} {-l*.76} {wd} {-l*.3} 0 0Z', f, stroke='#9DB0CF', sw=.9, so=.8) + line(f'M0 {-l*.12}V{-l*.82}M{-wd*.24} {-l*.2}Q{-wd*.36} {-l*.5} {-wd*.14} {-l*.76}M{wd*.24} {-l*.2}Q{wd*.36} {-l*.5} {wd*.14} {-l*.76}', '#B9C6DD', .7, o=.6), r=r)
    for l, wd, f, rs in ((.62, .13, out, (-82, 82)), (.6, .15, out, (-66, 66)), (.58, .16, out, (-48, 48)), (.54, .16, out, (-30, 30, -10, 10)), (.44, .15, inn, (-56, 56, -36, 36)), (.38, .15, inn, (-18, 18)), (.36, .16, inn, (0,)), (.3, .12, out, (-74, 74, -46, 46)), (.27, .13, out, (-22, 22, 0))): o += ''.join(P(l * w, wd * w * .8, f, r) for r in rs)
    return o
def pad(a, w=70): return ell(0, 0, w, w * .2, a.lin('#8CC07A', '#3F8A5E')) + path(f'M0 0L{w*.3} {w*.2}L{w*.1} {w*.21}Z', '#CFE4E8') + ''.join(line(f'M0 0L{x*w} {y*w*.2}', '#B7DB8A', .8, o=.7) for x, y in ((-.9, 0), (-.6, -.7), (0, -.95), (.6, -.7), (.9, 0), (-.6, .7), (-.1, .9)))
def swan(a, s=1):   # facing right, floating on (0,0)
    b = a.lin('#FFFFFF', '#F6F8FC', '#BFCDE2')
    o = path('M40 -26C47 -40 34 -52 33 -68C32 -84 45 -94 56 -88C63 -84 65 -78 62 -74C57 -77 51 -78 48 -72C45 -62 60 -48 54 -28C50 -12 40 -6 36 -8Z', b, stroke='#A9BAD4', sw=.8)
    o += path('M59 -84.5C64 -84 72 -79 75 -75C69 -75 64 -73 60 -74.5Z', '#F08A24') + path('M57 -86Q62 -84 62 -76Q58 -78 57 -86Z', '#2A2A35') + circ(54.6, -82.6, 1.6, '#1B2B4B')
    o += path('M-62 -30C-58 -10 -40 3 -4 3C32 3 58 -10 53 -30C40 -46 10 -36 -8 -34C-30 -32 -48 -36 -62 -30Z', b, stroke='#A9BAD4', sw=.8)
    for d, c in (('M-74 -44C-50 -54 -16 -62 22 -38C30 -26 14 -10 -10 -12C-36 -14 -58 -26 -74 -44Z', '#FFFFFF'), ('M-66 -34C-44 -38 -20 -42 10 -28C16 -20 4 -8 -12 -8C-34 -10 -52 -18 -66 -34Z', '#F2F6FC')): o += path(d, c, stroke='#A9BAD4', sw=.9)
    return at(0, 0, o + line('M-52 -42C-32 -46 -10 -46 10 -34M-40 -28Q-20 -30 0 -22M-34 -21Q-18 -22 -4 -16', '#C3D0E4', 1), s=s)
def books(a):   # a stack with a slate, sitting on (0,0)
    o = ''
    for x, y, w, c, d in ((0, 0, 104, '#1F3F7A', '#142A55'), (-5, -17, 92, '#D9541E', '#9A3410'), (4, -34, 84, '#F2B705', '#B98200')): o += rect(x - w / 2, y - 16, w, 16, a.lin(c, d), 3) + rect(x - w / 2 + 5, y - 13, w - 6, 10, '#FFFDF2', 1) + line(f'M{x-w/2+7} {y-10}H{x+w/2-3}M{x-w/2+7} {y-6.6}H{x+w/2-3}', '#D9CDAE', .8) + rect(x - w / 2, y - 16, 12, 16, c, 3) + line(f'M{x-w/2+3} {y-12}V{y-4}M{x-w/2+8} {y-12}V{y-4}', '#FFE9A8', 1)
    return shadow(60, 8, .22) + o
def inkpot(a, h=46): f = a.lin('#FFFFFF', '#E3EAF5', '#AEBFD9', a=0); return shadow(h * .5) + path(f'M{-h*.42} 0C{-h*.56} {-h*.2} {-h*.46} {-h*.52} {-h*.2} {-h*.56}V{-h*.68}H{h*.2}V{-h*.56}C{h*.46} {-h*.52} {h*.56} {-h*.2} {h*.42} 0Z', f, stroke='#8FA3C4', sw=1) + ell(0, -h * .68, h * .24, h * .06, BLUE) + line(f'M{-h*.44} {-h*.26}H{h*.44}', BLUE, 2.4) + ''.join(circ(-h * .34 + i * h * .115, -h * .15, 1.4, BLUE) for i in range(7)) + at(h * .02, -h * .66, path('M-2 0L-3 -56Q0 -60 3 -56L2 0Z', a.lin('#D9B36A', '#9A6A26', a=0)) + line('M-3 -40H3M-2.8 -24H2.8', '#6B430C', 1), r=22)
def field(a, y0, y1, big=False):   # mustard field in bloom: rows of flower heads that grow towards us
    r = a.rng; o = rect(0, y0, 400, y1 - y0, a.lin('#F9D84A', '#EFC21C', '#7FA03A')); n = 7
    for k in range(n):
        t = k / (n - 1); y = y0 + 4 + (y1 - y0 - 8) * t ** 1.5; s = 1.6 + 5.2 * t; x = r.uniform(-8, 0)
        while x < 404: 
            yy = y + r.uniform(-2, 2) * (1 + t * 2); o += (line(f'M{x:.1f} {yy:.1f}v{s*3:.1f}', '#5E8A35', .5 + t) if k > 1 else '') + circ(x, yy, s * .5, '#FFE24D' if r.random() > .4 else '#F5B800') + (circ(x + s * .5, yy + s * .4, s * .4, '#FFD21F') + circ(x - s * .5, yy + s * .5, s * .4, '#E9A800') if k > 2 else ''); x += s * r.uniform(1.5, 2.2)
    return o
def wave(k, y, amp, ph, x0=-10, x1=410): return [(x, y + math.sin((x / 400 * 2.2 + ph) * math.pi) * amp * (.35 + abs(x - 200) / 260)) for x in range(x0, x1 + 1, 14)]
def ripples(a, ys, amp, dots=True):   # the four strings, flowing out over the page; blossoms sit on them
    o = ''
    for k, y in enumerate(ys):
        p = wave(k, y, amp, k * .16); o += g(f'wav w{k}', line('M' + 'L'.join(f'{x} {v:.1f}' for x, v in p), '#E0A100' if k % 2 else '#FFFFFF', 2.2 if k % 2 else 3, o=.95))
        for i, (x, v) in enumerate(p):
            if (i + k * 2) % 3 == 0 and dots: d = min(5, int(abs(x - 200) / 36)); o += at(x, v, g(f'blm e{d}', palash(a, 11) if (i + k) % 3 == 0 else mustard(a, 11 if (i + k) % 2 else 8)), r=(i * 71 + k * 40) % 360 if (i + k) % 3 else (i * 47) % 90 - 45)
    return o
def scene(a, cover=False):
    H = 480 if cover else 820; sky = a.lin('#FFDD55', '#FFEFA6', '#FFFBE6') if not cover else a.lin('#FFDD55', '#FFF3BF', '#FFFDF2')
    a.add(rect(0, 0, 400, H, sky))
    if not cover:
        a.add(at(200, 400, glow(a, 230, '#FFFFFF', 1)), hills(400, 494, 34, '#D7DDA0', 3), hills(400, 502, 20, '#B4C67A', 4, seed=1), field(a, 500, 574), rect(0, 574, 400, 250, a.lin('#CFE4E8', '#9CC6D6', '#5F97B4')))
        a.add(*(line(f'M{x} {y}h{w}', '#fff', 1.6, o=.6) for x, y, w in ((20, 592, 60), (320, 588, 50), (110, 640, 40), (270, 652, 80), (18, 664, 44), (180, 708, 60), (300, 716, 70), (40, 742, 60), (230, 760, 70))))
        a.add(g('rip', ripples(a, (292, 326, 360, 394), 30)))
        a.add(at(208, 668, ell(0, 4, 128, 16, '#1F4F6E', o=.22)), at(116, 676, pad(a, 62)), at(292, 672, pad(a, 66)), at(210, 672, white_lotus(a, 240)))
        a.add(at(204, 498, g('veena', veena(a)), r=52, s=1.12), at(210, 674, lotus_front(a, 240)))
        a.add(at(56, 604, g('swan', ell(4, 3, 60, 7, '#1F4F6E', o=.2) + swan(a)), s=.66))
        a.add(path('M210 720Q300 690 400 696V820H0V782Q100 730 210 720Z', a.lin('#EADFC4', '#C9B68C')), path('M210 720Q300 690 400 696V702Q300 696 210 727Q100 738 0 790V782Q100 730 210 720Z', '#FFF8E2'))
        a.add(at(330, 712, books(a), s=.82), at(262, 722, inkpot(a, 40)))
        a.add(at(330, 670, mustard(a, 9)), at(344, 671, mustard(a, 7)), *(at(x, y, mustard(a, r), r=x) for x, y, r in ((40, 780, 8), (60, 776, 6), (372, 716, 7), (226, 734, 6))))
        a.add(at(-8, -14, bough(a), s=.88), at(408, -14, bough(a, -1), s=.88))
        return
    a.add(at(200, 230, glow(a, 230, '#FFFFFF', 1)), field(a, 316, 366), rect(0, 366, 400, 120, a.lin('#CFE4E8', '#A9D0DC')))
    a.add(ripples(a, (150, 182, 214, 246), 34))
    a.add(at(120, 418, pad(a, 74)), at(300, 414, pad(a, 70)), at(210, 418, white_lotus(a, 244)), at(204, 246, veena(a), r=52, s=1.12), at(210, 420, lotus_front(a, 244)))
    a.add(at(60, 392, ell(4, 3, 60, 7, '#1F4F6E', o=.2) + swan(a), s=.66), path('M170 450Q300 422 400 424V480H150Z', a.lin('#EADFC4', '#D9C9A2')), at(338, 438, books(a), s=.72), at(278, 446, inkpot(a, 36)), at(-14, -16, bough(a), s=.86), at(414, -16, bough(a, -1), s=.86))
def lotus_front(a, w):   # the near petals, drawn over the foot of the veena
    out = a.lin('#FFFFFF', '#F7F9FD', '#C3CFE4'); P = lambda l, wd, r: at(0, 0, path(f'M0 0C{-wd} {-l*.3} {-wd*.92} {-l*.76} 0 {-l}C{wd*.92} {-l*.76} {wd} {-l*.3} 0 0Z', out, stroke='#9DB0CF', sw=.9) + line(f'M0 {-l*.12}V{-l*.8}', '#B9C6DD', .8, o=.6), r=r)
    return ''.join(P(l * w, wd * w, r) for l, wd, r in ((.36, .1, -62), (.36, .1, 62), (.33, .11, -40), (.33, .11, 40), (.3, .11, -19), (.3, .11, 19), (.25, .11, 0)))
if __name__ == '__main__':
    for n, c in (('scene', False), ('cover', True)): a = Art(400, 480 if c else 820); scene(a, c); a.save(OUT + n + '.svg')
    a = Art(240, 44); a.add(*(line('M' + 'L'.join(f'{x} {22+math.sin((x/240*4+k*.12)*math.pi)*(9*math.sin(x/240*math.pi)):.1f}' for x in range(4, 238, 6)) , c, 1.5) for k, c in ((0, '#E0A100'), (1, '#1F3F7A'), (2, '#E0A100'), (3, '#1F3F7A'))), at(58, 26, mustard(a, 10)), at(182, 20, mustard(a, 10)), at(120, 34, palash(a, 15))); a.save(OUT + 'divider.svg')
