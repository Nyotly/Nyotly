"""Temple anniversary / Patotsav (temple-anniversary-001): a measured drawing of a pink sandstone temple that takes on colour as the dhwaja climbs."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/temple-anniversary-001/assets/')
LINE, DEEP, SAF = '#9A4636', '#6E2219', '#F0701C'
class Pen:   # one drawing, two finishes: ruled line only, or the same shapes washed with stone colours
    def __init__(s, a, paint):
        s.a, s.p = a, paint; s.stone = a.lin('#D07F68', '#F7C9B2', '#EFAE94', '#BC6A55', a=0); s.pale = a.lin('#FCE0D0', '#F0B49B'); s.mid = a.lin('#EDA58A', '#D58870'); s.dark = a.lin('#7A3226', '#A8503E')
    def __call__(s, d, f='stone', w=1.1): return path(d, getattr(s, f, f) if s.p else 'none', stroke=LINE if s.p else LINE, sw=w, join='round')
    def box(s, x, y, w, h, f='stone', lw=1): return s(f'M{x:.1f} {y:.1f}h{w:.1f}v{h:.1f}h{-w:.1f}Z', f, lw)
    def ln(s, d, w=.8, o=.75): return line(d, LINE, w, o=o)
def curve(w, h, t): return w * (1 - .80 * t ** 2.1)   # half width of a shikhara at height t (0–1)
def tower(q, x, y, w, h, bands=9, spine=True, top=True):   # curvilinear latina spire standing on (x,y), half width w
    n = 14; L = [(x - curve(w, h, i / n), y - h * i / n) for i in range(n + 1)]; Rr = [(2 * x - a, b) for a, b in reversed(L)]
    o = q('M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in L + Rr) + 'Z')
    for u in (.72, .42): o += ''.join(q.ln('M' + 'L'.join(f'{x+s*curve(w,h,i/n)*u:.1f} {y-h*i/n:.1f}' for i in range(n + 1)), .9) for s in (-1, 1))
    for i in range(1, bands): t = i / bands; c = curve(w, h, t); yy = y - h * t; o += q.ln(f'M{x-c:.1f} {yy:.1f}Q{x-c*.86:.1f} {yy+h*.016:.1f} {x-c*.72:.1f} {yy:.1f}M{x+c:.1f} {yy:.1f}Q{x+c*.86:.1f} {yy+h*.016:.1f} {x+c*.72:.1f} {yy:.1f}M{x-c*.7:.1f} {yy:.1f}H{x-c*.44:.1f}M{x+c*.7:.1f} {yy:.1f}H{x+c*.44:.1f}', .8)
    if spine:   # the lattice of horseshoe gavakshas up the central band
        for i in range(bands * 2 - 1): t = (i + .5) / (bands * 2); c = curve(w, h, t) * .36; yy = y - h * t; o += q(f'M{x-c:.1f} {yy+h*.02:.1f}C{x-c:.1f} {yy-h*.01:.1f} {x-c*.4:.1f} {yy-h*.012:.1f} {x:.1f} {yy-h*.024:.1f}C{x+c*.4:.1f} {yy-h*.012:.1f} {x+c:.1f} {yy-h*.01:.1f} {x+c:.1f} {yy+h*.02:.1f}Z', 'pale', .7) + (circ(x, yy + h * .004, c * .24, '#A8503E' if q.p else 'none', stroke=LINE, sw=.6))
    if top:   # neck, ribbed amalaka, kalash
        r = w * .34; yt = y - h; o += q.box(x - r * .55, yt - r * .28, r * 1.1, r * .3, 'mid') + q(f'M{x-r:.1f} {yt-r*.62:.1f}C{x-r*1.02:.1f} {yt-r*.95:.1f} {x+r*1.02:.1f} {yt-r*.95:.1f} {x+r:.1f} {yt-r*.62:.1f}C{x+r*1.02:.1f} {yt-r*.2:.1f} {x-r*1.02:.1f} {yt-r*.2:.1f} {x-r:.1f} {yt-r*.62:.1f}Z') + ''.join(q.ln(f'M{x+k*r*.2:.1f} {yt-r*.86:.1f}Q{x+k*r*.27:.1f} {yt-r*.6:.1f} {x+k*r*.2:.1f} {yt-r*.32:.1f}', .8) for k in range(-4, 5))
        g_ = q.a.lin('#B8791F', '#FCE28A', '#C98B22', a=0); o += path(f'M{x-r*.34:.1f} {yt-r*.86:.1f}C{x-r*.62:.1f} {yt-r*1.2:.1f} {x-r*.2:.1f} {yt-r*1.36:.1f} {x-r*.14:.1f} {yt-r*1.42:.1f}C{x-r*.2:.1f} {yt-r*1.6:.1f} {x-r*.02:.1f} {yt-r*1.8:.1f} {x:.1f} {yt-r*2.05:.1f}C{x+r*.02:.1f} {yt-r*1.8:.1f} {x+r*.2:.1f} {yt-r*1.6:.1f} {x+r*.14:.1f} {yt-r*1.42:.1f}C{x+r*.2:.1f} {yt-r*1.36:.1f} {x+r*.62:.1f} {yt-r*1.2:.1f} {x+r*.34:.1f} {yt-r*.86:.1f}Z', g_ if q.p else 'none', stroke=LINE, sw=1)
    return o
def pillar(q, x, y, h, w=13):   # base, bell, ringed shaft, pot, bracket
    o = q.box(x - w * .75, y - 9, w * 1.5, 9, 'mid') + q.box(x - w * .58, y - 15, w * 1.16, 6, 'pale') + q.box(x - w * .4, y - h + 20, w * .8, h - 35) + q(f'M{x-w*.4:.1f} {y-h+34}C{x-w*.8:.1f} {y-h+30} {x-w*.8:.1f} {y-h+22} {x-w*.4:.1f} {y-h+20}H{x+w*.4:.1f}C{x+w*.8:.1f} {y-h+22} {x+w*.8:.1f} {y-h+30} {x+w*.4:.1f} {y-h+34}Z', 'pale') + q(f'M{x-w*.5:.1f} {y-h+20}L{x-w:.1f} {y-h+8}V{y-h}H{x+w:.1f}V{y-h+8}L{x+w*.5:.1f} {y-h+20}Z', 'mid')
    return o + ''.join(q.ln(f'M{x-w*.4:.1f} {y-k}H{x+w*.4:.1f}', .8) for k in (28, 31, 48, 51))
def moulding(q, x0, x1, y, h, kind):   # one course of the platform
    o = q.box(x0, y, x1 - x0, h, 'mid' if kind == 'petal' else 'stone'); n = int((x1 - x0) / 11)
    if kind == 'petal': st = (x1 - x0) / n; o += ''.join(q(f'M{x0+i*st+.8:.1f} {y+.6}V{y+h*.45:.1f}Q{x0+(i+.5)*st:.1f} {y+h*1.25:.1f} {x0+(i+1)*st-.8:.1f} {y+h*.45:.1f}V{y+.6}Z', 'pale', .6) for i in range(n))
    if kind == 'dent': o += ''.join(q.box(x0 + i * 11 + 3, y + h * .28, 5, h * .44, 'dark', .5) for i in range(n))
    return o
def temple(a, paint):   # front elevation, ground line y=690, centre x=200; returns (base, hall, spire)
    q = Pen(a, paint); sp = ''.join(tower(q, 200 + s * 62, 508, 27, 92, 6, False) for s in (-1, 1)) + ''.join(tower(q, 200 + s * 46, 508, 28, 138, 8, False) for s in (-1, 1)) + tower(q, 200, 512, 66, 212, 12) + tower(q, 200, 512, 30, 84, 6, True)
    hall = ''.join(tower(q, 200 + s * 126, 556, 25, 88, 7) + q.box(200 + s * 126 - 27, 556, 54, 84) + q.box(200 + s * 126 - 31, 552, 62, 7, 'pale') + at(200 + s * 126, 632, q(cusped(28, 56, 5), 'dark')) + q.box(200 + s * 126 - 20, 632, 40, 8, 'mid') for s in (-1, 1))
    hall += q.box(104, 532, 192, 108, 'dark') + at(200, 640, q(cusped(46, 92, 7), 'dark', 1.4)) + (at(200, 612, glow(a, 40, '#FFC46B', .9)) + at(200, 640, path(cusped(38, 84, 7), a.rad(('#FFE9B0', 0), ('#F6A64A', .7), ('#B4501A', 1), cy=.7, r=.8), o=.95)) if paint else '')
    hall += ''.join(q.box(x, 616, 28, 24, 'mid') + ''.join(q.box(x + 3 + k * 6, 621, 3, 14, 'dark', .5) for k in range(4)) + q.box(x - 1, 612, 30, 5, 'pale') for x in (121, 251)) + ''.join(pillar(q, x, 640, 108) for x in (112, 162, 238, 288))
    hall += q.box(100, 521, 200, 12, 'pale') + ''.join(q.ln(f'M{104+i*12} 524l6 6l6 -6', .7) for i in range(16)) + q('M86 521Q96 508 112 506H288Q304 508 314 521Z', 'mid') + ''.join(q.ln(f'M{100+i*12.5:.1f} 519L{108+i*11.5:.1f} 508', .7) for i in range(17))
    base = moulding(q, 60, 340, 640, 10, 'plain') + moulding(q, 52, 348, 650, 11, 'petal') + moulding(q, 58, 342, 661, 13, 'dent') + moulding(q, 44, 356, 674, 16, 'plain') + q.box(146, 640, 108, 50, 'mid') + ''.join(q.box(146 - i * 5, 640 + i * 10, 108 + i * 10, 10, 'pale' if i % 2 else 'stone') for i in range(5)) + ''.join(q(f'M{200+s*54} 636H{200+s*66}Q{200+s*72} 660 {200+s*90} 690H{200+s*76}Q{200+s*60} 664 {200+s*54} 640Z', 'stone') for s in (-1, 1))
    return base, hall, sp
def dhwaja(a, w=104):   # long saffron pennant with a sun, hoisted edge at x=0
    f = a.lin('#FF9A3D', SAF, '#E2551A', '#FF8A2C', '#D9480F', a=0); h = w * .5
    return path(f'M0 0C{w*.2} {-h*.1} {w*.32} {h*.24} {w*.52} {h*.18}C{w*.7} {h*.12} {w*.82} {h*.32} {w} {h*.44}C{w*.8} {h*.5} {w*.7} {h*.52} {w*.52} {h*.68}C{w*.32} {h*.84} {w*.2} {h*.8} 0 {h}Z', f, stroke='#A8330F', sw=1) + line(f'M3 {h*.08}C{w*.2} {h*.02} {w*.32} {h*.32} {w*.52} {h*.27}M3 {h*.92}C{w*.2} {h*.74} {w*.32} {h*.76} {w*.52} {h*.6}', '#FFE0A8', 1.4) + at(w * .24, h * .5, ring(12, h * .17, path(f'M-1.6 0L0 {-h*.12}L1.6 0Z', '#FFE9B0')) + circ(0, 0, h * .15, '#FFE9B0'))
def lota(a, h=60):   # copper abhishek pot with mango leaves and coconut
    return kalash(a, h, ('#7A3414', '#F0A070', '#B4581F'), 'none') + line(f'M{-h*.36} {-h*.3}Q0 {-h*.2} {h*.36} {-h*.3}', '#FFE0C0', 1.2) + at(0, -h * .15, swastik(h * .055, '#FFE9B0', h * .02))
def drafting(a):   # the surveyor's marks: grid, axis, levels and compass arcs
    c = '#B9604C'; o = ''.join(line(f'M{x} 0V820', c, .5, o=.16) for x in range(0, 401, 20)) + ''.join(line(f'M0 {y}H400', c, .5, o=.16) for y in range(0, 821, 20))
    o += path('M200 214V712', stroke=c, sw=.9, dash='12 4 2 4', o=.7) + ''.join(line(f'M24 {y}H{x}', c, .7, o=.6, dash='5 4') + circ(24, y, 4, '#FCEBDF', stroke=c, sw=.9) + line(f'M24 {y-7}V{y+7}', c, .7) for y, x in ((640, 58), (521, 86), (300, 176), (690, 44)))
    o += ''.join(path(f'M{200+s*66} 512A236 236 0 0 {0 if s>0 else 1} {200+s*4} 282', stroke=c, sw=.7, dash='3 3', o=.6) for s in (-1, 1)) + line('M24 700V726M376 700V726M24 716H376', c, .8, o=.6) + path('M24 716l8 -3v6ZM376 716l-8 -3v6Z', c, o=.7)
    return o
def sky(a, H): return rect(0, 0, 400, H, a.lin(('#FCE3D0', 0), ('#FBC9A8', .45), ('#F9B07E', .8), ('#F7D3B4', 1)))
def scene(a):
    a.add(rect(0, 0, 400, 820, '#FCEBDF'), g('draft', drafting(a)))
    a.add(g('wash w0', sky(a, 820), at(200, 400, glow(a, 200, '#FFF1C4', .9)), at(200, 392, circ(0, 0, 118, '#FFE3B0', o=.6)), path('M0 640Q50 604 104 628T210 616T320 626T400 606V700H0Z', '#EFA98C', o=.7), *(at(x, 690, tree(a, h, ('#8E9A5A', '#6E7F48'), '#7A4A34')) for x, h in ((14, 92), (388, 104)))))
    a.add(g('ln', *temple(a, False))); b, h, s = temple(a, True); a.add(g('wash w1', s), g('wash w2', h), g('wash w3', b))
    a.add(g('wash w3', mala(a), rect(0, 690, 400, 130, a.lin('#EFB79C', '#D88F76')), *(line(f'M{200+(x-200)*.5:.0f} 690L{x} 820', '#B9604C', 1, o=.5) for x in range(-280, 681, 60)), line('M0 712H400M0 748H400M0 800H400', '#B9604C', 1, o=.5)), line('M0 690H400', LINE, 1.6))
    # flagstaff on the spire, rope and pulley, flag
    a.add(rect(230, 226, 4.4, 128, a.lin('#8A5A12', '#F6D36B', '#8A5A12', a=0), 2), circ(232, 224, 4.6, '#F6D36B', stroke=LINE, sw=1), *(rect(224, y, 16, 4, '#C98B22', 1.5) for y in (318, 342)), line('M237 230V676', '#7A3A2A', 1.1), line('M241 230V676', '#7A3A2A', .8, o=.6), g('dhwaja', at(236, 230, g('cloth', dhwaja(a))), circ(238, 232, 3, '#7A3A2A'), circ(238, 279, 3, '#7A3A2A')))
    for i, x in enumerate((52, 126, 200, 274, 348)): a.add(g(f'lota l{abs(i-2)}', at(x, 726, lota(a, 66))))
def mala(a): return garland(a, 100, 524, 200, 524, 16, 12, lambda i: marigold(a, 5.6)) + garland(a, 200, 524, 300, 524, 16, 12, lambda i: marigold(a, 5.6)) + ''.join(at(x, 526, string_of(a, 30, 9, marigold(a, 5))) for x in (112, 162, 238, 288)) + at(200, 536, bell(a, 22))
def cover(a):
    a.add(sky(a, 480), at(180, 200, circ(0, 0, 150, '#FFE3B0', o=.65) + glow(a, 210, '#FFF1C4', .8)), *(at(x, y, line(f'M{-w} {-w*.3}Q{-w*.4} {-w*.7} 0 0Q{w*.4} {-w*.7} {w} {-w*.3}', '#A8503E', 1.6)) for x, y, w in ((60, 92, 9), (84, 76, 7), (46, 118, 6), (340, 180, 7))))
    b, h, s = temple(a, True); a.add(f'<g transform="translate(-86 -262) scale(1.33)">', s, h, b, mala(a), rect(230, 226, 4.4, 128, a.lin('#8A5A12', '#F6D36B', '#8A5A12', a=0), 2), circ(232, 224, 4.6, '#F6D36B', stroke=LINE, sw=1), *(rect(224, y, 16, 4, '#C98B22', 1.5) for y in (318, 342)), at(236, 230, dhwaja(a, 112)), '</g>')
if __name__ == '__main__':
    a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(240, 44); q = Pen(a, True); a.add(line('M6 38H234', LINE, 1.4), at(0, 0, ''.join(tower(q, x, 38, w, h, 5, False) for x, w, h in ((88, 7, 14), (152, 7, 14), (102, 8, 18), (138, 8, 18), (120, 11, 24)))), *(line(f'M{x} 34V42', LINE, 1) for x in (6, 234)), *(path(f'M{x} 38l{d*8} -3v6Z', LINE) for x, d in ((6, 1), (234, -1)))); a.save(OUT + 'divider.svg')
