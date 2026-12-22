"""Fancy dress (fancy-dress-001): a costume trunk in a candy-striped tent. One tap and hats, wings, masks and a cape jump out on springs."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/fancy-dress-001/assets/')
PINK, RED, YEL, AQ, VIO, INK, CRM = '#FF5FA2', '#E93A56', '#FFC72E', '#25B7B7', '#7A4BD0', '#3A1D57', '#FFF6E9'
def spring(a, x0, y0, x1, y1, n=9, w=13):   # a steel coil from the trunk up to a costume
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; bk, fr = '', ''; N = n * 14; P = []
    for i in range(N + 1): t = i / N; th = t * n * 2 * math.pi; q = t * L + 5 * math.sin(th); c = w * math.cos(th); P.append((x0 + ux * q - uy * c, y0 + uy * q + ux * c, math.sin(th)))
    d = lambda f: ''.join(('M' if i == 0 or f(P[i-1]) != f(P[i]) else 'L') + f'{p[0]:.1f} {p[1]:.1f}' for i, p in enumerate(P) if f(p))
    return line(d(lambda p: p[2] < .05), '#7C6B96', 3.2) + line(d(lambda p: p[2] >= -.05), '#D9D3E8', 4.2) + line(d(lambda p: p[2] >= -.05), '#fff', 1.2, o=.8)
def tophat(a, w=92):   # stands on (0,0)
    f = a.lin('#8E5FE0', '#5A2FB0', '#3E1D86', a=0); h = w * .72
    return ell(0, -6, w * .62, w * .17, '#3E1D86') + ell(0, -9, w * .62, w * .16, f) + path(f'M{-w*.36} {-h}C{-w*.3} {-h*.5} {-w*.33} {-h*.3} {-w*.36} -12Q0 2 {w*.36} -12C{w*.33} {-h*.3} {w*.3} {-h*.5} {w*.36} {-h}Z', f) + path(f'M{-w*.345} -26Q0 -12 {w*.345} -26L{w*.36} -12Q0 2 {-w*.36} -12Z', YEL) + ell(0, -h, w * .36, w * .1, '#A67BEF') + ell(0, -h, w * .27, w * .065, '#4A2596') + at(w * .16, -21, star5(9, RED)) + line(f'M{-w*.24} {-h+14}C{-w*.2} {-h*.6} {-w*.22} -38 {-w*.23} -32', '#fff', 3, o=.45)
def turban(a, w=104):   # a Rajasthani-style pagdi with a jewelled brooch and plume; stands on (0,0)
    cols = ['#FF7A2E', '#FFC72E', '#F0436F', '#FF7A2E', '#FFC72E', '#F0436F']; o = path(f'M{w*.36} -14C{w*.6} -4 {w*.56} 26 {w*.7} 44L{w*.48} 50C{w*.42} 26 {w*.36} 10 {w*.2} -6Z', a.lin('#F0436F', '#B7214E')) + line(f'M{w*.5} 47L{w*.69} 41', YEL, 4)
    base = f'M{-w*.5} -20C{-w*.56} -66 {-w*.2} -84 0 -82C{w*.24} -84 {w*.56} -62 {w*.5} -20C{w*.4} 4 {-w*.4} 4 {-w*.5} -20Z'; cl = a.clip(path(base)); o += path(base, '#FF7A2E') + f'<g clip-path="{cl}">'
    for i in range(6): y = -86 + i * 15; o += path(f'M{-w*.66} {y+34}C{-w*.3} {y-2} {w*.2} {y+30} {w*.66} {y-16}V{y+2}C{w*.2} {y+46} {-w*.3} {y+14} {-w*.66} {y+50}Z', cols[i], stroke='#C7352F', sw=1, so=.5)
    for i in range(6): y = -80 + i * 15; o += ''.join(circ(-w * .4 + j * w * .16, y + 24 - 9 * math.sin(j * .9 + .4), 1.7, '#fff', o=.8) for j in range(6))
    o += ell(-w * .2, -60, w * .2, 12, '#fff', o=.18) + '</g>' + line(f'M{-w*.49} -18Q0 10 {w*.49} -18', '#C7352F', 1.6, o=.6)
    return o + at(0, -46, path('M0 -6C-10 -24 -8 -44 6 -58C14 -42 12 -22 0 -6Z', AQ) + path('M2 -8C-2 -24 0 -40 6 -52', 'none', stroke='#E9FFFD', sw=1.6) + circ(5.5, -46, 4.4, VIO) + ring(8, 11, circ(0, 0, 3.4, '#FFF6E9')) + circ(0, 0, 9.4, '#E2A21A') + circ(0, 0, 6, RED) + circ(-2, -2, 1.8, '#fff', o=.8) + path('M0 13L-4 20Q0 27 4 20Z', '#FFF6E9'))
def helmet(a, r=48):   # an astronaut's helmet; centre at (0,-r)
    return at(0, -r, path(f'M{-r*.72} {r*.62}H{r*.72}V{r*.96}Q0 {r*1.2} {-r*.72} {r*.96}Z', '#B9C6DA') + rect(-r * .76, r * .7, r * 1.52, r * .2, RED, 4) + circ(0, 0, r, a.rad(('#FFFFFF', 0), ('#EEF2FA', .6), ('#B4C2DA', 1), cx=.36, cy=.3, r=.8)) + rect(-r * 1.12, -r * .26, r * .26, r * .56, '#8DA0C0', 5) + rect(r * .86, -r * .26, r * .26, r * .56, '#8DA0C0', 5)
        + ell(0, r * .04, r * .74, r * .6, '#7D90B2') + ell(0, r * .04, r * .67, r * .53, a.lin('#2C3E8F', '#6D4BD0', '#FF8FB8', a=60)) + path(f'M{-r*.5} {-r*.1}Q{-r*.38} {-r*.36} {-r*.06} {-r*.38}', 'none', stroke='#fff', sw=5, cap='round', o=.85) + at(r * .24, r * .1, star5(6, YEL)) + circ(-r * .1, r * .24, 2, '#fff') + line(f'M{r*.6} {-r*.8}L{r*.8} {-r*1.2}', '#8DA0C0', 3) + circ(r * .82, -r * 1.24, 5, RED))
def wings(a, w=150):   # butterfly wings with elastic loops; centre at (0,0)
    k = w / 150; up = 'M4 -4C18 -54 62 -74 74 -52C84 -30 60 2 8 8Z'; lo = 'M6 6C40 4 62 22 54 44C44 66 14 44 5 14Z'
    half = path(up, a.lin('#FF8AC0', PINK, '#E2307F', a=0), stroke='#B31D63', sw=2.4) + path(lo, a.lin('#FFD65A', '#FF9A2E'), stroke='#B31D63', sw=2.4) + path('M20 -14C32 -42 56 -56 64 -46C70 -34 50 -10 20 -4Z', '#FFD9EC', o=.75) + circ(56, -40, 6.4, VIO) + circ(42, -22, 5, AQ) + circ(30, -12, 3, '#fff') + circ(40, 34, 6, RED) + circ(26, 24, 3.6, '#fff') + ''.join(circ(x, y, 2, '#fff') for x, y in ((71, -34), (66, -22), (56, -10), (52, 46), (44, 52)))
    return at(0, 0, half + at(0, 0, half, sx=-1) + path('M-6 -14Q0 -22 6 -14L5 26Q0 34 -5 26Z', INK) + line('M-3 -18C-6 -34 -14 -40 -20 -38M3 -18C6 -34 14 -40 20 -38', INK, 2.6) + circ(-20, -38, 3.6, YEL) + circ(20, -38, 3.6, YEL), s=k)
def tigermask(a, w=100):   # a paper tiger mask on an elastic; centre at (0,0)
    r = w / 2; f = a.rad(('#FFC25A', 0), ('#FF9022', .7), ('#EE7512', 1), cy=.4, r=.65); e = lambda s: at(s * r * .66, -r * .66, circ(0, 0, r * .32, '#F07C16') + circ(0, 2, r * .18, '#FFD9E6'))
    o = e(-1) + e(1) + path(f'M{-r} {-r*.1}C{-r} {-r*.8} {-r*.4} {-r*.94} 0 {-r*.94}C{r*.4} {-r*.94} {r} {-r*.8} {r} {-r*.1}C{r} {r*.5} {r*.5} {r*.9} 0 {r*.92}C{-r*.5} {r*.9} {-r} {r*.5} {-r} {-r*.1}Z', f)
    st = ''.join(path(d, INK) for d in (f'M-5 {-r*.92}L0 {-r*.42}L5 {-r*.92}Z', f'M{-r*.4} {-r*.86}L{-r*.22} {-r*.5}L{-r*.22} {-r*.9}Z', f'M{r*.4} {-r*.86}L{r*.22} {-r*.5}L{r*.22} {-r*.9}Z', *(f'M{s*r} {y*r}L{s*r*.6} {(y+.1)*r}L{s*r*.97} {(y+.2)*r}Z' for s in (-1, 1) for y in (-.12, .18))))
    o += st + ''.join(at(s * r * .4, -r * .12, ell(0, 0, r * .25, r * .28, '#fff') + ell(0, 2, r * .15, r * .19, INK) + circ(-r * .05, -r * .05, r * .055, '#fff')) for s in (-1, 1)) + ell(-r * .2, r * .42, r * .3, r * .24, CRM) + ell(r * .2, r * .42, r * .3, r * .24, CRM) + path(f'M{-r*.16} {r*.2}Q0 {r*.12} {r*.16} {r*.2}Q{r*.08} {r*.36} 0 {r*.38}Q{-r*.08} {r*.36} {-r*.16} {r*.2}Z', RED)
    return o + line(f'M0 {r*.38}V{r*.48}Q{-r*.08} {r*.6} {-r*.22} {r*.54}M0 {r*.48}Q{r*.08} {r*.6} {r*.22} {r*.54}', INK, 2.2) + ''.join(circ(s * r * x, r * y, 1.5, INK) for s in (-1, 1) for x, y in ((.28, .38), (.4, .44), (.32, .5)))
def cape(a, w=96, h=110, c=(RED, '#B3183A')):   # a hero's cape with its eye mask; hangs from (0,0)
    return path(f'M{-w*.16} 0C{-w*.3} {h*.3} {-w*.54} {h*.7} {-w*.52} {h}Q{-w*.36} {h*.88} {-w*.26} {h*1.02}Q{-w*.12} {h*.9} 0 {h*1.03}Q{w*.12} {h*.9} {w*.26} {h*1.02}Q{w*.36} {h*.88} {w*.52} {h}C{w*.54} {h*.7} {w*.3} {h*.3} {w*.16} 0Z', a.lin(*c)) + ''.join(line(f'M{x*w*.1} 12C{x*w*.18} {h*.4} {x*w*.3} {h*.7} {x*w*.29} {h*.92}', '#8E0F2C', 2, o=.5) for x in (-1, 1)) + circ(0, h * .52, w * .2, YEL) + at(0, h * .53, star5(w * .15, VIO)) + path(f'M{-w*.24} -6Q0 12 {w*.24} -6L{w*.18} 10Q0 24 {-w*.18} 10Z', YEL) + circ(0, 8, 5.6, AQ)
def eyemask(c=VIO): return path('M-34 -4C-34 -18 -14 -18 0 -9C14 -18 34 -18 34 -4C34 14 12 18 0 6C-12 18 -34 14 -34 -4Z', c) + ell(-16, -2, 8, 6, CRM) + ell(16, -2, 8, 6, CRM) + line('M-28 -10Q-18 -15 -8 -10', '#fff', 1.8, o=.6)
def tent(a, W, H, cx, cy, n=28, cs=('#CDF3F0', '#E6FAF6')):   # canvas stripes meeting at the top of the tent
    o = rect(0, 0, W, H, cs[1])
    for i in range(0, n, 2): p, q = pt(1300, 360 * i / n), pt(1300, 360 * (i + 1) / n); o += path(f'M{cx} {cy}L{cx+p[0]:.0f} {cy+p[1]:.0f}L{cx+q[0]:.0f} {cy+q[1]:.0f}Z', cs[0])
    return o
def trunk(a, W=262, H=128):   # front of the trunk, stands on (0,0)
    f = a.lin('#FF6FAE', '#E8407F'); b = lambda x, w=20: rect(x, -H, w, H, a.lin('#FFD75E', '#EFA714')) + ''.join(circ(x + w / 2, y, 3, '#A86404') for y in (-H + 12, -H * .5, -12))
    o = ell(0, 3, W * .56, 13, '#8A4A78', o=.35) + rect(-W / 2, -H, W, H, f, 9) + ''.join(rect(-W / 2 + 12, y, W - 24, 2, '#B92862', o=.35) for y in (-H * .66, -H * .33)) + b(-W * .36) + b(W * .36 - 20) + ''.join(path(f'M{s*W/2} {y}h{-s*24}q0 {q*18} {s*24} {q*24}Z', '#FFC72E', stroke='#A86404', sw=1) + circ(s * (W / 2 - 8), y + q * 7, 2.4, '#A86404') for s in (-1, 1) for y, q in ((-H, 1), (0, -1)))
    o += at(-56 + 14, -H * .42, circ(0, 0, 17, '#fff') + at(0, 1, star5(13, AQ)), r=-10) + at(48, -H * .34, rect(-19, -13, 38, 26, CRM, 4) + eyemask(VIO).replace('<path', '<path', 1), s=.9, r=8) + at(4, -H * .3, circ(0, 0, 11, YEL) + circ(-4, -2, 1.6, INK) + circ(4, -2, 1.6, INK) + line('M-5 3Q0 8 5 3', INK, 1.8), r=-6)
    return o + rect(-W / 2 - 4, -H - 7, W + 8, 13, a.lin('#FFE08A', '#F0AB1C'), 5)
def lid(a, W=262, H=70):   # the closed lid, its lower edge on (0,0)
    f = a.lin('#FF9AC8', '#F25592'); d = f'M{-W/2-2} 0V{-H*.42}Q{-W/2} {-H} {-W*.36} {-H}H{W*.36}Q{W/2} {-H} {W/2+2} {-H*.42}V0Z'
    return path(d, f) + f'<g clip-path="{a.clip(path(d))}">' + rect(-W * .36, -H, 20, H, '#FFCE45') + rect(W * .36 - 20, -H, 20, H, '#FFCE45') + rect(-W / 2, -H, W, 9, '#fff', o=.35) + '</g>' + rect(-W / 2 - 4, -8, W + 8, 11, a.lin('#FFE08A', '#F0AB1C'), 5) + rect(-17, -14, 34, 30, a.lin('#FFF0B8', '#E9A01A'), 6, stroke='#A86404', sw=1.4) + circ(0, -2, 4.4, INK) + path('M-2 0H2L3 9H-3Z', INK)
def lidopen(a, W=262, H=92):   # the lid seen from inside, standing up behind the trunk
    d = f'M{-W/2-2} 0V{-H*.6}Q{-W/2} {-H} {-W*.34} {-H}H{W*.34}Q{W/2} {-H} {W/2+2} {-H*.6}V0Z'; i = f'M{-W/2+10} 0V{-H*.56}Q{-W/2+12} {-H+11} {-W*.33} {-H+11}H{W*.33}Q{W/2-12} {-H+11} {W/2-10} {-H*.56}V0Z'
    return path(d, a.lin('#F0AB1C', '#FFD75E')) + path(i, '#7A2A6E') + f'<g clip-path="{a.clip(path(i))}">' + ''.join(rect(-W / 2 + k * 26, -H, 13, H, '#FF9AC8') for k in range(11)) + rect(-W / 2, -22, W, 22, '#5A1A55', o=.35) + '</g>'
def garlandbulbs(a, y, sag): return bulbs(a, 0, y, 400, y, sag, 13, ('#FFF3C0', '#FFB829'))
def ringfence(a, y, W=400):   # the low painted wall round a circus ring
    o = path(f'M0 {y}Q{W/2} {y-34} {W} {y}V{y+38}Q{W/2} {y+4} 0 {y+38}Z', '#fff')
    for i in range(10):
        x0, x1 = i * W / 10, (i + 1) * W / 10; q = lambda x, d: y + d - 34 * 2 * (x / W) * (1 - x / W); o += path(f'M{x0:.0f} {q(x0,0):.1f}L{x1:.0f} {q(x1,0):.1f}V{q(x1,38):.1f}L{x0:.0f} {q(x0,38):.1f}Z', (AQ, YEL)[i % 2]) + at((x0 + x1) / 2, q((x0 + x1) / 2, 19), star5(9, '#fff'))
    return o + path(f'M0 {y}Q{W/2} {y-34} {W} {y}V{y-8}Q{W/2} {y-42} 0 {y-8}Z', RED)
def scene(a):
    TY, TB = 566, 694
    a.add(tent(a, 400, 820, 200, -70), ell(200, 330, 230, 200, '#fff', o=.4), g('fd-ray', at(200, 420, ''.join(path('M0 0L-24 -420H24Z', a.lin(('#FFD84F', 0, 0), ('#FFD84F', 1, .75)), t=f'rotate({i*30})') for i in range(12)) + circ(0, 0, 430, '#fff', fo=0))))
    a.add(ringfence(a, 612), path('M0 648Q200 614 400 648V820H0Z', a.lin('#FFB3CF', '#FF8AB5')), *(at(x, y, star5(s, '#fff', .5), r=q) for x, y, s, q in ((46, 706, 13, 10), (356, 690, 11, -8), (92, 786, 15, 20), (318, 792, 13, 5), (24, 770, 9, 0), (378, 756, 9, 14))), garlandbulbs(a, 14, 14))
    a.add(bunting(a, 400, 226, 26, 11, (PINK, YEL, AQ, VIO, RED)))
    a.add(g('fd-open', at(200, TY - 2, lidopen(a))), rect(76, TY - 26, 248, 30, '#4A1548', cls='fd-in'))
    it = [(200, 294, wings(a, 158), 200, 318, 0), (78, 378, turban(a, 96), 84, 380, -8), (322, 376, helmet(a, 43), 318, 380, 8), (66, 506, tophat(a, 86), 80, 502, -10), (338, 418, at(0, -14, eyemask()) + cape(a, 88, 100), 330, 505, 5), (200, 440, tigermask(a, 108), 200, 484, 0)]
    for i, (x, y, art, sx, sy, r) in enumerate(it):
        bx = 200 + (x - 200) * .46; a.add(g(f'fd-it', g('fd-w', spring(a, bx, TY + 20, sx, sy, 6 if i > 2 else 11, 10), at(x, y, art, r=r), st=f'--i:{i}'), st=f'--i:{i};--x:{(200-x)*.62:.0f}px;--y:{TY+30-y:.0f}px'))
    a.add(g('fd-trunk', at(200, TB, trunk(a)), g('fd-peek', at(292, TY - 2, path('M-10 0C-4 16 16 18 24 34C30 46 22 56 12 52', 'none', stroke='#FF9022', sw=9, cap='round') + ''.join(line(d, INK, 3) for d in ('M4 8l-4 8', 'M17 15l-7 7', 'M28 30l-10 2'))), at(104, TY - 2, path('M-18 0H22C20 22 14 34 -2 46C-6 28 -18 20 -18 0Z', RED) + at(3, 16, star5(8, YEL)))), g('fd-lid', at(200, TY + 2, lid(a)), at(150, TY - 66, path('M0 0C-12 -18 -10 -38 4 -52C12 -36 10 -16 0 0Z', AQ) + line('M1 -4C-3 -18 -2 -34 4 -46', '#fff', 1.4)))))
def hanger(): return line('M0 0V-8C0 -14 8 -13 7 -19C6 -25 -3 -25 -5 -19', '#6D5B8A', 2.6) + line('M-26 12L0 0L26 12', '#B9793D', 5)
def suit(a, c, c2, tail=False, belly=None):   # an all-in-one costume on a hanger, hangs from (0,0), about 170 long
    d = 'M-12 4C-26 8 -34 18 -40 44L-46 78Q-38 86 -30 82L-24 58V104C-26 124 -26 142 -26 158H-4L0 116L4 158H26C26 142 26 124 24 104V58L30 82Q38 86 46 78L40 44C34 18 26 8 12 4Q0 12 -12 4Z'; o = (path('M20 104C44 108 54 128 46 150C42 162 50 168 56 162', 'none', stroke=c, sw=9, cap='round') if tail else '') + path(d, a.lin(c, c2, a=20)) + (path('M-4 158h-26q-4 -10 6 -10h20ZM4 158h26q4 -10 -6 -10h-20Z', '#fff'))
    return o + (belly or '')
def cover(a):
    a.add(tent(a, 400, 480, 200, -160, 40, ('#FFC9DE', '#FFE3EE')), garlandbulbs(a, 30, 12))
    a.add(rect(26, 124, 348, 12, a.lin('#F2B870', '#B9793D'), 4), rect(26, 136, 348, 4, '#8A5522', o=.35), *(path(f'M{x} 140h12l-6 20h-6Z', '#B9793D') for x in (56, 332)))
    a.add(at(92, 124, turban(a, 84)), at(196, 126, tophat(a, 80)), at(306, 122, helmet(a, 34)))
    a.add(rect(18, 186, 364, 7, a.lin('#FFFFFF', '#B7A9CF'), 3.5), circ(18, 189, 8, YEL), circ(382, 189, 8, YEL))
    ast = suit(a, '#FFFFFF', '#C9D5E8', belly=rect(-15, 40, 30, 24, '#6D8BC9', 5) + circ(-7, 48, 3, RED) + circ(2, 48, 3, YEL) + rect(-9, 55, 18, 4, '#fff', 2) + ''.join(line(d, '#E93A56', 4) for d in ('M-42 60l13 4', 'M42 60l-13 4', 'M-25 134h21', 'M25 134h-21')) + at(26, 34, star5(6, VIO)))
    tig = suit(a, '#FFA436', '#F27F1A', True, ell(0, 62, 15, 30, CRM) + ''.join(path(q, INK) for q in ('M-24 60l12 3l-12 5Z', 'M24 60l-12 3l12 5Z', 'M-25 82l12 3l-12 5Z', 'M25 82l-12 3l12 5Z', 'M-37 34l11 6l-13 2Z', 'M37 34l-11 6l13 2Z', 'M-26 122l12 3l-12 5Z', 'M26 122l-12 3l12 5Z')))
    for i, (x, art) in enumerate(((64, tig), (152, at(0, 6, cape(a, 90, 122))), (248, ast), (338, line('M0 8V26', '#6D5B8A', 2.4) + at(0, 62, wings(a, 104))))): a.add(at(x, 212, g(f'fc{i}', hanger() + art)))
    a.add(path('M0 398Q200 380 400 398V480H0Z', a.lin('#FF9DC1', '#FF7FAE')))
    boot = lambda c, c2: path('M-9 -44H11V-14C22 -13 30 -10 30 0H-9Z', a.lin(c, c2)) + rect(-11, -48, 24, 9, '#fff', 4) + rect(-10, -2, 41, 5, INK, 2)
    jutti = path('M-24 0C-26 -10 -18 -16 -8 -14C2 -4 14 -4 24 -8C32 -12 34 -20 28 -24C38 -24 42 -10 34 0Z', a.lin('#FFC72E', '#F08A1E')) + ell(-13, -12, 9, 3.4, '#8E1F4A') + at(12, -2.5, circ(0, 0, 2, RED) + circ(-7, -.5, 1.4, RED) + circ(7, -1, 1.4, RED))
    a.add(ell(122, 416, 48, 6, '#B3376E', o=.35), at(96, 414, boot(RED, '#B3183A')), at(128, 418, boot(RED, '#B3183A')), ell(290, 418, 56, 6, '#B3376E', o=.35), at(262, 416, jutti), at(312, 420, jutti))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(230, 46); a.add(line('M8 24H78M152 24H222', PINK, 3, dash='1 8'), at(115, 22, eyemask(), s=1.05), at(82, 24, star5(8, YEL)), at(148, 24, star5(8, YEL))); a.save(OUT + 'divider.svg')
