"""Exhibition (exhibition-001): striped partitions slide apart on a dark hall with everyday objects in glass cubes."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/exhibition-001/assets/')
K, OR, W = '#121212', '#FF6A1A', '#F6F6F4'
STEEL = ('#5E6468', '#F4F7F8', '#A9B0B4', '#4A5054')
def tiffin(a, h=96):   # three-tier steel lunch carrier
    m = a.lin(*STEEL, a=0); w = h * .52; o = ''
    for i in range(3): y = -i * h * .25; o += rect(-w / 2, y - h * .24, w, h * .235, m, 4) + rect(-w / 2 - 2, y - h * .25, w + 4, 4, m, 2)
    o += path(f'M{-w/2} {-h*.75}Q0 {-h*.88} {w/2} {-h*.75}Z', m) + ''.join(rect(s * (w / 2 + 1) - 2, -h * .82, 4, h * .8, m, 1) for s in (-1, 1)) + path(f'M{-w/2-1} {-h*.8}V{-h*.92}Q0 {-h*1.06} {w/2+1} {-h*.92}V{-h*.8}', 'none', stroke='#C9CFD2', sw=5) + rect(-w * .2, -h * 1.02, w * .4, 7, OR, 3)
    return o
def lota(a, h=78):   # round brass water pot
    m = a.lin('#7A4C0E', '#F6D36B', '#B8791F', '#6B400A', a=0); w = h * .5
    return path(f'M{-w*.5} 0H{w*.5}L{w*.42} {-h*.07}C{w*1.15} {-h*.2} {w*1.1} {-h*.62} {w*.44} {-h*.72}L{w*.4} {-h*.82}Q{w*.5} {-h*.94} {w*.74} {-h*.98}H{-w*.74}Q{-w*.5} {-h*.94} {-w*.4} {-h*.82}L{-w*.44} {-h*.72}C{-w*1.1} {-h*.62} {-w*1.15} {-h*.2} {-w*.42} {-h*.07}Z', m) + ell(0, -h * .98, w * .74, h * .06, '#FCE28A') + ell(0, -h * .98, w * .6, h * .04, '#5a3509') + ''.join(path(f'M{-w*q} {-h*y}Q0 {-h*(y-.07)} {w*q} {-h*y}', 'none', stroke='#7A4C0E', sw=1.2, o=.7) for q, y in ((.97, .5), (.99, .45), (.44, .74)))
def moodha(a, h=74):   # cane stool
    o = ell(0, -h * .92, h * .46, h * .1, '#C98A4A') ; c = a.lin('#8A5524', '#E9B877', '#8A5524', a=0)
    for i in range(-5, 6): x = i * h * .085; o += line(f'M{x*1.05:.1f} {-h*.86}L{-x*.55-(i%2)*2:.1f} {-h*.45}L{x*1.05:.1f} {-h*.05}', '#D9A05F', 2.4) + line(f'M{x*1.05:.1f} {-h*.86}L{x*.5+3:.1f} {-h*.45}L{x*1.05:.1f} {-h*.05}', '#A86F35', 1.6)
    return o + rect(-h * .46, -h * .93, h * .92, h * .1, c, 4) + ell(0, -h * .93, h * .46, h * .1, '#E9B877') + ell(0, -h * .93, h * .37, h * .075, OR) + rect(-h * .26, -h * .5, h * .52, h * .07, c, 3) + rect(-h * .48, -h * .08, h * .96, h * .08, c, 3)
def kettle(a, h=70):   # aluminium tea-stall kettle
    m = a.lin('#6B7175', '#EEF2F3', '#9CA4A8', '#565C60', a=0)
    return path(f'M{h*.38} {-h*.36}Q{h*.62} {-h*.4} {h*.7} {-h*.66}L{h*.82} {-h*.7}Q{h*.72} {-h*.22} {h*.34} {-h*.12}Z', m) + path(f'M{-h*.4} 0H{h*.4}Q{h*.56} {-h*.36} {h*.24} {-h*.62}H{-h*.24}Q{-h*.56} {-h*.36} {-h*.4} 0Z', m) + ell(0, -h * .62, h * .26, h * .05, '#DDE3E5') + path(f'M{-h*.2} {-h*.63}Q0 {-h*.78} {h*.2} {-h*.63}Z', m) + circ(0, -h * .77, h * .05, OR) + path(f'M{-h*.34} {-h*.52}C{-h*.4} {-h*1.12} {h*.4} {-h*1.12} {h*.34} {-h*.52}', 'none', stroke='#8E979B', sw=4) + path(f'M{-h*.44} {-h*.2}Q0 {-h*.12} {h*.44} {-h*.2}', 'none', stroke=OR, sw=3)
def pankha(a, h=88):   # hand fan of woven palm leaf
    o = line(f'M{-h*.3} 0V{-h*.98}', '#8A5524', 5); st = h * .078
    for i in range(8):
        for j in range(8):
            if (i + j) % 2 == 0: o += rect(-h * .28 + 3 + i * st, -h * .96 + j * st, st, st, OR if (i in (0, 7) or j in (0, 7)) else '#E9B877')
            else: o += rect(-h * .28 + 3 + i * st, -h * .96 + j * st, st, st, '#F6E6C9' if (i in (0, 7) or j in (0, 7)) else '#C98A4A')
    return at(-h * .02, 0, o, r=0)
def cube(a, w, h, art, plinth, lit=1, cls=None):   # glass case on a white plinth, floor at (0,0)
    d = w * .16; pf = a.lin('#FFFFFF', '#CFCFCB') ; t = -plinth
    o = ell(d / 2, 2, w * .72, 9, '#000', o=.55) + path(f'M{w/2} 0l{d} {-d*.7}V{t-d*.7}L{w/2} {t}Z', '#8C8C88') + rect(-w / 2, t, w, plinth, pf) + path(f'M{-w/2} {t}l{d} {-d*.7}H{w/2+d}L{w/2} {t}Z', '#FFFFFF')
    o += path(f'M{-w/2+d} {t-d*.7}V{t-h-d*.7}H{w/2+d}V{t-d*.7}', 'none', stroke='#fff', sw=1, o=.35) + ell(d / 2, t - d * .3, w * .34, 5, '#000', o=.28) + at(d / 2, t - d * .3, art)
    o += rect(-w / 2, t - h, w, h, a.lin(('#fff', 0, .16), ('#fff', .5, .03), ('#fff', 1, .09), a=20)) + path(f'M{w/2} {t}l{d} {-d*.7}v{-h}L{w/2} {t-h}Z', '#fff', o=.1) + path(f'M{-w/2} {t-h}l{d} {-d*.7}H{w/2+d}L{w/2} {t-h}Z', '#fff', o=.2) + path(f'M{-w/2} {t}V{t-h}H{w/2}V{t}M{w/2} {t-h}l{d} {-d*.7}M{-w/2} {t-h}l{d} {-d*.7}H{w/2+d}V{t-d*.7}', 'none', stroke='#fff', sw=1.5, o=.85) + path(f'M{-w*.36} {t-h*.08}L{-w*.1} {t-h*.92}H{w*.02}L{-w*.24} {t-h*.08}Z', '#fff', o=.12)
    return o + rect(-w * .13, t + plinth * .34, w * .26, 3, OR) + rect(-w * .13, t + plinth * .34 + 7, w * .18, 2, '#9A9A96')
def beam(a, x, y, w, l): return at(x, y, rect(-7, -12, 14, 14, '#2E2E2E', 2) + path(f'M-5 2L{-w/2} {l}H{w/2}L5 2Z', a.lin(('#FFF3E4', 0, .5), ('#FFF3E4', 1, .02))))
def hall(a, w, h, fl):
    a.add(rect(0, 0, w, h, a.lin('#1A1A1A', '#2A2927', '#1C1B1A')), rect(0, fl, w, h - fl, a.lin('#3A3836', '#121212')), rect(0, fl, w, 1.6, '#55524F'))
def stripes(a, w, seed):   # barcode-like upright bars filling w
    r = random.Random(seed); o = rect(0, 0, w, 820, W); x = 0
    while x < w - 6:
        b = r.choice((3, 5, 8, 12, 18, 26)); gap = r.choice((3, 4, 6, 9, 13)); b = min(b, w - x)
        o += rect(x, 0, b, 820, OR if r.random() < .09 else K); x += b + gap
    return o
def scene():
    a = Art(400, 820); hall(a, 400, 820, 590)
    a.add(rect(0, 236, 400, 7, '#0A0A0A')); beams = g('beams', *(beam(a, x, 250, w, l) for x, w, l in ((66, 110, 330), (200, 150, 420), (336, 110, 330))))
    a.add(at(62, 604, cube(a, 78, 96, at(0, 0, lota(a, 62)), 92)), at(330, 604, cube(a, 78, 96, moodha(a, 60), 92)))
    a.add(beams, at(192, 676, cube(a, 122, 150, tiffin(a, 116), 128)), at(62, 752, cube(a, 88, 78, kettle(a, 54), 62)), at(332, 752, cube(a, 88, 84, pankha(a, 74), 62)))
    # partitions: two behind, two in front; each has a shadow edge
    def panel(w, seed, edge): return stripes(a, w, seed) + rect(w if edge > 0 else -14, 0, 14, 820, a.lin(('#000', 0, .55 if edge > 0 else 0), ('#000', 1, 0 if edge > 0 else .55), a=0)) + rect(0, 0, w, 820, a.lin(('#000', 0, .0), ('#000', .75, .04), ('#000', 1, .28)))
    a.add(g('pt pl2', at(0, 0, panel(150, 5, 1))), g('pt pr2', at(250, 0, panel(150, 11, -1))), g('pt pl1', at(0, 0, panel(104, 23, 1))), g('pt pr1', at(296, 0, panel(104, 37, -1))), g('pt pc', at(136, 0, panel(128, 41, 1) + rect(-14, 0, 14, 820, a.lin(('#000', 0, 0), ('#000', 1, .5), a=0)))))
    a.add(g('hand', circ(200, 470, 34, OR), line('M178 470H222M212 460L222 470L212 480', K, 4.5)))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); hall(a, 400, 480, 372); r = random.Random(4); x = 0
    a.add(rect(0, 0, 400, 5, '#0A0A0A'), beam(a, 200, 16, 220, 330), beam(a, 44, 16, 100, 290), beam(a, 356, 16, 100, 290))
    a.add(at(40, 396, cube(a, 82, 104, lota(a, 68), 96)), at(350, 396, cube(a, 82, 104, moodha(a, 64), 96)), at(192, 440, cube(a, 150, 190, tiffin(a, 146), 120)))
    a.add(rect(0, 400, 400, 80, a.lin((K, 0, 0), (K, .8, 1)))); a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 30); r = random.Random(9); x = 0
    while x < 236: b = r.choice((1.5, 2.5, 4, 6, 9)); a.add(rect(x, 0, min(b, 240 - x), 30, OR if 96 < x < 112 else W)); x += b + r.choice((2, 3, 5))
    a.save(OUT + 'divider.svg')
scene(); cover(); divider()
