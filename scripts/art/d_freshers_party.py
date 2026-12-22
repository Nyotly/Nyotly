"""Freshers' Party (freshers-party-001): violet lockers. The guest pulls the door open; lime light and a pile of vinyl stickers burst out."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/freshers-party-001/assets/')
LIME, PINK, CYAN, ORG, YEL, VIO, DK, W = '#C8F53A', '#FF4C9F', '#2FD8EC', '#FF7F1F', '#FFD21F', '#6D38EE', '#23094F', '#FFFFFF'
E_ = dict(stroke=DK, sw=2.6, join='round', cap='round')
def die(d, art, r=9):   # a die-cut sticker: soft shadow, white border, picture
    return at(2, 5, path(d, DK, stroke=DK, sw=r, join='round', o=.3)) + path(d, W, stroke=W, sw=r + 1, join='round') + art
def cd(r): return f'M{-r} 0A{r} {r} 0 1 1 {r} 0A{r} {r} 0 1 1 {-r} 0Z'
def rr(w, h, q=6): x, y = w / 2, h / 2; return f'M{-x+q} {-y}H{x-q}Q{x} {-y} {x} {-y+q}V{y-q}Q{x} {y} {x-q} {y}H{-x+q}Q{-x} {y} {-x} {y-q}V{-y+q}Q{-x} {-y} {-x+q} {-y}Z'
def bolt(): d = 'M8 -44L-24 6H-4L-10 44L26 -10H5Z'; return die(d, path(d, YEL, **E_) + line('M2 -28L-10 -8', W, 3, o=.8))
def cool(): d = cd(32); return die(d, path(d, YEL, **E_) + path('M-27 -10H27V-4Q26 8 14 8Q4 8 2 -3H-2Q-4 8 -14 8Q-26 8 -27 -4Z', DK) + line('M-20 -5l6 8M8 -5l6 8', W, 2, o=.7) + line('M-14 16Q0 28 14 15', DK, 3.4))
def hi():   # block letters, so no font is needed
    d = 'M-46 -30H46V20H6L-10 38L-12 20H-46Z'; L = lambda x, y, w, h: rect(x, y, w, h, W)
    return die(d, path(d, PINK, **E_) + L(-32, -20, 9, 30) + L(-15, -20, 9, 30) + L(-24, -9, 10, 9) + L(2, -20, 9, 30) + L(21, -20, 9, 19) + L(21, 2, 9, 8))
def cassette(): d = rr(88, 56, 7); return die(d, path(d, CYAN, **E_) + rect(-34, -20, 68, 28, W, 3) + rect(-34, -20, 68, 7, ORG) + rect(-25, -8, 50, 13, DK, 6) + circ(-16, -1.5, 5, W) + circ(16, -1.5, 5, W) + path('M-24 28L-19 15H19L24 28Z', DK, o=.85))
def notes(): d = cd(30); return die(d, path(d, VIO, **E_) + line('M-9 13V-13L13 -18V8', LIME, 5) + ell(-14, 13, 7, 5.4, LIME) + ell(8, 8, 7, 5.4, LIME))
def star(): d = 'M' + 'L'.join('%.1f %.1f' % pt(38 if i % 2 == 0 else 18, -90 + i * 36) for i in range(10)) + 'Z'; return die(d, path(d, LIME, **E_) + circ(-7, -3, 2.8, DK) + circ(7, -3, 2.8, DK) + line('M-6 6Q0 12 6 6', DK, 2.8))
def samosa(): d = 'M0 -34Q9 -30 14 -20L36 22Q30 32 0 32Q-30 32 -36 22L-14 -20Q-9 -30 0 -34Z'; return die(d, path(d, '#F2A33A', **E_) + path('M0 -34Q9 -30 14 -20L36 22Q32 28 14 31Q14 -4 0 -34Z', '#C9701A', o=.55) + line('M-30 21q8 6 14 0t14 2t14 -2', DK, 2, o=.6) + circ(-9, 2, 2, '#FFE0A0') + circ(-15, 13, 1.7, '#FFE0A0') + circ(-2, -12, 1.7, '#FFE0A0'))
def chai(): d = 'M-20 -26H20L15 32H-15Z'; return die(d, path(d, '#F6EDE4', **E_) + path('M-18.6 -14H18.6L15 32H-15Z', '#C97B3B') + path('M-18.6 -14H18.6L18 -8H-18Z', '#E9A964') + line('M-7 -10L-5 29M7 -10L5 29', W, 2, o=.5) + path(d, 'none', **E_)) + line('M-7 -38q-5 -6 0 -11t0 -10M7 -38q-5 -6 0 -11t0 -10', W, 4)
def bloom(): d = 'M' + ''.join('%.1f %.1f' % pt(17, i * 60 - 30) + 'Q%.1f %.1f ' % pt(62, i * 60) for i in range(6)) + '%.1f %.1fZ' % pt(17, -30); return die(d, path(d, PINK, **E_) + circ(0, 0, 11, YEL, stroke=DK, sw=2.4) + circ(-3.6, -1, 1.6, DK) + circ(3.6, -1, 1.6, DK) + line('M-3.6 3.4Q0 6.6 3.6 3.4', DK, 1.8))
def idcard(): d = rr(56, 76, 6); return line('M-8 -40L-20 -66M8 -40L20 -66', ORG, 6) + die(d, path(d, W, **E_) + rect(-26.6, -36.6, 53, 16, VIO, 3) + rect(-7, -32, 14, 5, W, 2) + rect(-18, -14, 36, 28, CYAN, 3) + circ(0, -3, 7, DK) + path('M-13 14Q-12 4 0 4Q12 4 13 14Z', DK) + line('M-17 22H17M-17 29H6', DK, 3))
def polaroid(c=ORG): d = rr(60, 70, 3); return die(d, path(d, W, stroke=DK, sw=1.6) + rect(-24, -29, 48, 44, c) + path('M-24 15L-6 -8L6 4L12 -3L24 11V15Z', VIO) + circ(10, -17, 6.5, YEL), 3)
def squig(): d = 'M-38 6q10 -26 20 -4t20 -4'; return line('M-38 8q12 -28 24 0t24 0t22 -8', W, 17) + line('M-38 8q12 -28 24 0t24 0t22 -8', CYAN, 8)
def boombox(a, w=150):
    s = w / 150; sp = lambda x: circ(x, 6, 28, DK) + circ(x, 6, 23, '#4A2A8C') + circ(x, 6, 13, PINK) + circ(x, 6, 5, YEL) + line(f'M{x-15} -8A21 21 0 0 1 {x+3} -14', W, 2.4, o=.6)
    return at(0, 0, line('M-44 -42V-62H44V-42', DK, 9) + line('M-44 -42V-62H44V-42', '#FFB06B', 4.5) + path(rr(150, 86, 12), a.lin('#FF9A3D', ORG), **E_) + rect(-72, -39, 144, 9, '#FFC48C', 4, o=.8) + sp(-43) + sp(43) + rect(-13, -16, 26, 18, DK, 3) + rect(-10, -13, 20, 8, LIME, 1) + circ(-7, 14, 4, W) + circ(7, 14, 4, W) + rect(-12, 24, 24, 7, YEL, 3), s=s)
def sneaker(a, c=PINK, s=1, sx=None):   # stands on (0,0)
    return at(0, 0, path('M-46 -10C-50 -30 -46 -46 -40 -50Q-30 -40 -14 -48C-4 -30 14 -24 34 -20Q48 -16 48 -8Z', c, **E_) + path('M14 -26Q48 -22 48 -8L18 -8Q22 -18 14 -26Z', W, **E_) + path('M-46 -10C-49 -26 -47 -38 -44 -46L-28 -43Q-32 -24 -24 -10Z', LIME, **E_) + line('M-14 -40l10 -8M-6 -32l10 -8M3 -26l9 -8', W, 4) + path('M-49 -12H50Q53 0 46 0H-46Q-52 0 -49 -12Z', W, **E_) + line('M-40 -4H42', '#BFA8F5', 2.4), s=s, sx=sx)
def phones(c=CYAN): return line('M-30 8C-34 -44 34 -44 30 8', DK, 11) + line('M-30 8C-34 -44 34 -44 30 8', c, 6) + ''.join(path(f'M{x} -4q{s*13} 2 {s*13} 15t{-s*13} 15Z', PINK, **E_) for x, s in ((-28, -1), (28, 1)))
def bk(x, y, w, h, c): return rect(x, y, w, h, c, 2, stroke=DK, sw=2) + rect(x + 3, y + 7, w - 6, 5, W, o=.75)
def lock_front(a, w, h, num=True, hint=True):   # door face from (0,0)
    f = a.lin('#8B5BFF', '#6D38EE', '#5A28D6', a=20); o = rect(0, 0, w, h, f, 7, stroke='#34108A', sw=3) + path(f'M9 9H{w-9}V{h-9}H9Z', 'none', stroke='#A888FF', sw=2.2, so=.8) + path(f'M{w*.62} 10H{w*.82}L{w*.3} {h-10}H{w*.1}Z', W, o=.08)
    o += ''.join(rect(w * .3, 26 + i * 15, w * .4, 7, '#34108A', 3.5) + rect(w * .3, 31.5 + i * 15, w * .4, 1.6, '#B79CFF', o=.7) for i in range(4))
    return o
def digit1(x): return rect(x, -11, 6, 22, DK) + rect(x - 4, -11, 5, 5.5, DK)
def corridor(a):
    a.add(rect(0, 0, 400, 260, a.lin('#4A1CB4', '#6A35E0')), *(path(f'M{x-3} 0H{x+3}L{x+q+34} 216H{x+q-34}Z', a.lin((LIME, 0, .22), (LIME, 1, 0))) for x, q in ((70, 10), (330, -10))), rect(44, 0, 52, 5, LIME, 2), rect(304, 0, 52, 5, LIME, 2))
def floor(a, y=706):
    a.add(rect(0, y, 400, 830 - y, '#EDE4FF')); cx = 200; H = 116; n = 5
    ys = [y + H * (i / n) ** 1.55 for i in range(n + 1)]
    for r in range(n):
        for k in range(-9, 9):
            if (r + k) % 2: x = lambda j, yy: cx + j * 44 * (1 + (yy - y) / H * 1.1); a.add(path(f'M{x(k,ys[r]):.1f} {ys[r]:.1f}H{x(k+1,ys[r]):.1f}L{x(k+1,ys[r+1]):.1f} {ys[r+1]:.1f}H{x(k,ys[r+1]):.1f}Z', '#B9EE1E'))
    a.add(rect(0, y, 400, 22, a.lin((DK, 0, .45), (DK, 1, 0))))
def inside(a, w=208, h=462):   # locker interior from (0,0)
    o = rect(0, 0, w, h, a.lin('#E9FF8F', LIME, '#9FD414')) + path(f'M0 0H{w}L{w-20} 18H20Z', '#7FB30A', o=.55) + path(f'M0 0L20 18V{h-14}L0 {h}Z', '#8FC40E', o=.75) + path(f'M{w} 0L{w-20} 18V{h-14}L{w} {h}Z', '#A6DB1C', o=.6)
    for y in (118, 288): o += path(f'M20 {y-10}H{w-20}L{w} {y}H0Z', '#F6FFD0') + rect(0, y, w, 8, '#7FB30A') + rect(0, y + 8, w, 12, a.lin((DK, 0, .28), (DK, 1, 0)))
    o += bk(28, 62, 17, 50, PINK) + bk(45, 54, 15, 58, CYAN) + bk(60, 66, 20, 46, ORG) + at(138, 90, phones(CYAN)) + at(w / 2, 238, boombox(a, 150)) + at(80, h - 16, sneaker(a, PINK, .95)) + at(136, h - 8, sneaker(a, VIO, .95))
    return o
SPILL = [(bolt, 52, 262, -14, 1.05), (cool, 344, 292, 12, 1.05), (hi, 104, 352, -10, 1.05), (cassette, 296, 402, 9, 1.0), (star, 54, 452, -16, 1.0), (samosa, 346, 500, 14, .95), (chai, 100, 552, -8, .95), (bloom, 292, 600, 12, .98), (idcard, 54, 634, -14, .82), (notes, 196, 250, 6, .95), (polaroid, 346, 664, 16, .88), (squig, 176, 668, -6, 1), (bolt, 226, 474, 22, .62), (star, 168, 424, 12, .56)]
def scene(a):
    corridor(a); a.add(rect(0, 216, 400, 494, '#34108A'))
    for x, n in ((-54, 0), (316, 1)): a.add(at(x, 222, lock_front(a, 138, 482) + (rect(108, 210, 14, 44, '#D9CCFF', 5, stroke=DK, sw=2) if not n else rect(16, 210, 14, 44, '#D9CCFF', 5, stroke=DK, sw=2))))
    a.add(at(354, 380, bloom(), s=.5, r=-12), at(46, 560, cassette(), s=.42, r=14)); floor(a)
    a.add(rect(90, 222, 220, 482, '#1E0647', 7), at(96, 230, inside(a)), g('dim', rect(96, 230, 208, 462, DK)))
    a.add(g('rays', at(200, 460, ring(14, 0, path('M0 0L-24 -420H24Z', a.lin((LIME, 0, .0), (LIME, .8, .75), a=90))))))
    f = lock_front(a, 220, 482) + at(110, 116, rect(-26, -17, 52, 34, LIME, 5, stroke=DK, sw=2.4) + digit1(-9) + digit1(8)) + rect(12, 212, 18, 64, '#EFE8FF', 7, stroke=DK, sw=2.6) + rect(16, 218, 5, 52, W, 2.5) + at(21, 290, path('M-9 0V-9Q-9 -19 0 -19Q9 -19 9 -9V0', 'none', stroke=DK, sw=5) + path('M-9 0V-9Q-9 -19 0 -19Q9 -19 9 -9V0', 'none', stroke='#EFE8FF', sw=2) + rect(-13, -2, 26, 24, ORG, 5, stroke=DK, sw=2.4) + circ(0, 8, 3.4, DK))
    f += at(150, 216, cool(), s=.95, r=10) + at(84, 330, hi(), s=.8, r=-10) + at(168, 366, star(), s=.72, r=14) + at(100, 420, cassette(), s=.62, r=6) + at(176, 440, samosa(), s=.56, r=-12)
    a.add(g('door', at(90, 222, f), g('shade', rect(90, 222, 220, 482, DK, 7))))
    a.add(*(f'<g class="stk" style="--i:{i};--x:{200-x}px;--y:{450-y}px;--t:{(-1)**i*70}deg">{at(x, y, a.sym(fn()), s=s, r=r)}</g>' for i, (fn, x, y, r, s) in enumerate(SPILL)))
def cover(a):   # looking into the open locker: the door on the right carries the first stickers
    a.add(rect(0, 0, 400, 480, a.lin('#5A28D6', '#7440F2')), at(-16, 10, inside(a, 244, 462)), rect(228, 0, 14, 480, '#34108A'), rect(-10, 0, 250, 12, '#34108A'))
    a.add(path('M242 6L400 -40V500L242 474Z', a.lin('#7A48F6', '#9A73FF', a=0)), path('M256 24L400 -14V476L256 458Z', 'none', stroke='#C4AEFF', sw=2.4, so=.9), line('M242 6V474', '#34108A', 4), *(rect(238, y, 14, 34, '#D9CCFF', 4, stroke=DK, sw=2) for y in (70, 384)))
    a.add(at(300, 84, cool(), s=1.15, r=-10), at(362, 150, bolt(), s=1.05, r=14), at(302, 194, polaroid(ORG), s=1.1, r=-7), at(364, 258, samosa(), s=1.05, r=10), at(302, 300, hi(), s=.98, r=-8), at(364, 352, chai(), s=.95, r=8), at(294, 392, cassette(), s=.9, r=-12), at(212, 40, star(), s=.8, r=10), at(188, 424, bloom(), s=.9, r=-12), at(36, 150, notes(), s=.8, r=-10), at(214, 316, squig(), s=.7, r=-14), at(366, 440, star(), s=.85, r=16))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 56); a.add(at(56, 29, bolt(), s=.5, r=-12), at(98, 28, cassette(), s=.52, r=6), at(144, 28, star(), s=.58, r=-8), at(188, 28, hi(), s=.5, r=8)); a.save(OUT + 'divider.svg')
