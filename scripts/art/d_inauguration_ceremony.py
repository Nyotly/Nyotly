"""Inauguration ceremony (inauguration-ceremony-001): a five-wick brass samai on marble steps; hold to light it, the ribbon falls and the doors open."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/inauguration-ceremony-001/assets/')
MR, MD, ML = '#7A1730', '#4A0B1B', '#A93350'
def veins(a, x, y, w, h, n, c='#B9B1AA', o=.3):
    r = a.rng; s = ''
    for _ in range(n):
        px, py = r.uniform(x, x+w), r.uniform(y, y+h); d = f'M{px:.0f} {py:.0f}'; q = r.uniform(.35, 1)
        for _ in range(r.randint(3, 6)): px += r.uniform(12, 46); py += r.uniform(6, 40) * q; d += f'T{px:.0f} {py:.0f}' if 'Q' in d else f'Q{px-14:.0f} {py-18:.0f} {px:.0f} {py:.0f}'
        s += line(d, c, round(r.uniform(.6, 2), 1), o=round(r.uniform(.4, 1) * o, 2))
    return f'<g clip-path="{a.clip(rect(x, y, w, h, "#fff"))}">{s}</g>'
def column(a, w, h):   # fluted marble column, top left at (0,0)
    f = a.lin('#C9C2BB', '#FFFFFF', '#F2EEEA', '#B5ADA6', a=0); o = rect(6, 0, w-12, h, f)
    o += ''.join(rect(6 + (w-12)*(i+.5)/7 - 1.6, 34, 3.2, h-74, '#8f8780', 1.6, o=.26) for i in range(7))
    return o + rect(-3, 0, w+6, 12, f, 2) + rect(1, 12, w-2, 9, f, 4) + rect(4, 21, w-8, 5, '#B08A3E') + rect(1, h-30, w-2, 10, f, 5) + rect(-4, h-20, w+8, 20, f, 2)
def fl(a, i, h=30): return g(f'icFlame', at(0, 0, circ(0, -h*.5, h*1.3, a.rad(('#FFD27A', 0, .7), ('#FFB347', .5, .2), ('#FFB347', 1, 0))) + flame(h, ('#F0862A', '#FFC24A', '#FFF6D6'))), st=f'--n:{i}')
def samai(a, h=330, lit=False):   # brass, five wicks, plain finial; stands on (0,0)
    b = a.lin('#6E4710', '#E9BE5B', '#FFF0B8', '#C08A2A', '#6B430C', a=0); u = h / 330
    o = ell(0, 0, 74, 9, '#3a1a10', o=.28) + path('M-66 0Q-66 -9 -58 -11Q-30 -16 -22 -27H22Q30 -16 58 -11Q66 -9 66 0Z', b) + ell(0, -11, 57, 4, '#fff', o=.22)
    prof = [(-27, 17), (-36, 9), (-42, 17), (-50, 19), (-57, 11), (-64, 7), (-104, 6), (-110, 12), (-118, 15), (-126, 12), (-132, 6.5), (-172, 6), (-178, 11), (-185, 14), (-192, 11), (-198, 6), (-226, 7), (-236, 13), (-244, 22)]
    o += path('M' + 'L'.join(f'{-x} {y}' for y, x in prof) + 'L' + 'L'.join(f'{x} {y}' for y, x in reversed(prof)) + 'Z', b, stroke='#7A4C0E', sw=.5)
    o += ''.join(line(f'M{-x} {y}H{x}', '#6B430C', 1, o=.55) for y, x in ((-42, 16), (-57, 11), (-110, 12), (-126, 12), (-178, 11), (-192, 11), (-236, 13)))
    # the bowl with its five spouts
    o += path('M-9 -262Q-6 -300 0 -330Q6 -300 9 -262Z', b) + circ(0, -300, 8, b) + circ(0, -318, 5, b) + ell(0, -262, 60, 13, b) + ell(0, -263, 52, 9, '#5B3508') + ell(0, -262, 46, 6.5, '#D8A24A')
    sp = [(-74, -262), (-44, -250), (0, -245), (44, -250), (74, -262)]
    o += path('M-60 -262Q-54 -236 -14 -236H14Q54 -236 60 -262Q0 -240 -60 -262Z', b)
    for x, y in sp: s = 1 if x >= 0 else -1; o += (path(f'M{x*.6-9} {y+9}Q{x} {y+11} {x+8*s} {y-1}Q{x} {y-6} {x*.6+7} {y-3}Z', b, stroke='#7A4C0E', sw=.6) if x else path('M-10 -250Q-7 -234 0 -234Q7 -234 10 -250Z', b, stroke='#7A4C0E', sw=.6)) + line(f'M{x*.8} {y}L{x} {y-5}', '#FFF7E6', 3)
    o += ''.join(at(x, y - 4, fl(a, i)) for i, (x, y) in enumerate(sp))
    return at(0, 0, o, s=u)
def rosette(a, r=24):
    f = a.lin(ML, MR, MD); return ''.join(path(f'M{x*4} {r*.5}L{x*17-7} {r*2.9}L{x*17} {r*2.6}L{x*17+7} {r*2.9}Z', a.lin(MR, MD)) for x in (-1, 1)) + ring(14, 0, petal(r*1.12, r*.3, f)) + ring(10, 0, petal(r*.76, r*.24, a.lin('#C75A74', MR)), 12) + circ(0, 0, r*.26, '#D9AE55') + circ(-1.4, -1.6, r*.1, '#FFF0B8')
def doors(a, x, y, w, h):   # maroon double doors in a marble frame; light waits behind
    o = rect(x-22, y-20, w+44, h+20, '#8f8780', o=.35) + rect(x-26, y-26, w+52, h+26, a.lin('#FFFFFF', '#DCD5CE', a=0)) + rect(x-36, y-42, w+72, 17, a.lin('#fff', '#CFC7C0'), 2) + rect(x-30, y-25, w+60, 3, '#B08A3E') + rect(x-9, y-9, w+18, h+9, a.lin('#CFC7C0', '#F6F3F0', a=0))
    o += rect(x, y, w, h, a.rad(('#FFFDF2', 0), ('#FFE2A0', .5), ('#E9A548', 1), cy=.8, r=.9)) + path(f'M{x} {y+h}L{x+w*.3} {y+h*.76}H{x+w*.7}L{x+w} {y+h}Z', '#FFF6DC', o=.8) + rect(x + w*.3, y + h*.2, w*.4, h*.56, '#FFF9E6', o=.75) + line(f'M{x} {y}L{x+w*.3} {y+h*.2}V{y+h*.76}M{x+w} {y}L{x+w*.7} {y+h*.2}V{y+h*.76}M{x+w*.3} {y+h*.2}H{x+w*.7}', '#C98A3A', 1, o=.6) + ''.join(line(f'M{x+w*.04} {y+h*q}L{x+w*.27} {y+h*(.2+.56*(q-.06))}M{x+w*.96} {y+h*q}L{x+w*.73} {y+h*(.2+.56*(q-.06))}', '#A8661E', 3, o=.45) for q in (.18, .34, .5, .66, .82))
    for s in (0, 1):
        q = w / 2; m = a.lin(MR, MD, a=60); d = rect(0, 0, q, h, m) + ''.join(rect(10, yy*h, q-20, hh*h, a.lin('#8E2540', '#5d1024', a=30), 2, stroke='#D9AE55', sw=1.2) for yy, hh in ((.05, .4), (.51, .43)))
        d += rect(q-9 if s == 0 else 4, h*.45, 5, 44, a.lin('#8A5A12', '#FFF0B8', '#8A5A12', a=0), 2.5); o += g(f'icDoor icD{s}', at(x + s*q, y, d))
    return o
def scene():
    a = Art(400, 820, 21); a.add(rect(0, 0, 400, 820, a.lin('#FFFFFF', '#F3EFEB', '#E2DBD4')), veins(a, 0, 0, 400, 610, 26))
    a.add(*(line(d, '#A79E96', 1, o=.45) for d in ('M0 256H400', 'M0 420H60M340 420H400')), rect(0, 244, 400, 14, a.lin('#fff', '#CFC7C0')), rect(0, 256, 400, 2.4, '#B08A3E'))
    a.add(doors(a, 116, 316, 168, 292), g('icWarm', at(200, 470, glow(a, 250, '#FFD98A', .85))))
    a.add(at(20, 258, column(a, 52, 352)), at(328, 258, column(a, 52, 352)))
    for i, (y, h, m) in enumerate(((606, 24, 62), (630, 26, 34), (656, 28, 6), (684, 32, -26))): a.add(rect(m, y+h-2, 400-2*m, 5, '#6d625a', o=.3), rect(m, y, 400-2*m, h, a.lin('#EDE8E3', '#C9C0B8')), rect(m, y, 400-2*m, 9, '#FFFFFF'), veins(a, max(m, 0), y+9, min(400, 400-2*m), h-9, 5, o=.4))
    a.add(rect(0, 716, 400, 104, a.lin('#D9D1CA', '#B9AFA6')), veins(a, 0, 718, 400, 102, 9, '#8f8780', .5), g('icPool', ell(200, 718, 190, 40, a.rad(('#FFC766', 0, .75), ('#FFC766', 1, 0)))))
    br = a.lin('#6E4710', '#FFF0B8', '#8A5A12', a=0)
    a.add(g('icRib icR0', path('M58 520Q128 566 200 566V588Q124 588 58 542Z', a.lin(ML, MR, MD)), path('M58 526Q128 572 200 571', 'none', stroke='#D88196', sw=1.4, so=.7)), g('icRib icR1', path('M342 520Q272 566 200 566V588Q276 588 342 542Z', a.lin(ML, MR, MD)), path('M342 526Q272 572 200 571', 'none', stroke='#D88196', sw=1.4, so=.7)))
    for x in (58, 342): a.add(ell(x, 692, 24, 6, '#3a1a10', o=.3), rect(x-3.6, 508, 7.2, 180, br, 3), path(f'M{x-20} 690Q{x-18} 680 {x} 678Q{x+18} 680 {x+20} 690Z', br), circ(x, 502, 9, a.rad('#FFF6D0', '#B8791F', '#6E4710', cx=.35, cy=.3)), at(x, 531, rosette(a, 23)))
    a.add(rect(134, 694, 132, 22, a.lin('#8E2540', MD), 2), rect(128, 686, 144, 10, a.lin('#D9AE55', '#8A5A12'), 3), at(200, 688, samai(a, 318)))
    a.save(OUT + 'scene.svg')
def cover(w, h, name):
    a = Art(w, h, 5); wide = w > h; a.add(rect(0, 0, w, h, a.lin('#FFFFFF', '#F7F4F1') if not wide else '#FBF9F7'), veins(a, 0, 0, w, h, 24 if not wide else 60, o=.24))
    if wide:
        a.add(rect(0, 0, 640, h, a.lin(('#EFEAE5', 0), ('#FBF9F7', 1), a=0)), doors(a, 200, 130, 300, 640).replace('icDoor', 'icX'), at(66, 40, column(a, 96, 740)), at(538, 40, column(a, 96, 740)))
        a.add(rect(0, 770, 1440, 130, a.lin('#EFEAE5', '#D3CAC2')), rect(0, 770, 1440, 12, '#fff'), at(350, 560, glow(a, 420, '#FFD98A', .8)))
        a.add(rect(230, 836, 240, 40, a.lin('#8E2540', MD), 3), rect(218, 822, 264, 16, a.lin('#D9AE55', '#8A5A12'), 5), at(350, 824, samai(a, 610)))
    else:
        a.add(at(200, 690, glow(a, 300, '#FFD98A', .85)), at(-22, 0, column(a, 44, 860)), at(378, 0, column(a, 44, 860)))
        a.add(at(200, 1010, samai(a, 440)), path('M-10 742Q60 800 200 792Q340 800 410 742V776Q340 832 200 824Q60 832 -10 776Z', a.lin(ML, MR, MD)), path('M-10 750Q60 806 200 799Q340 806 410 750', 'none', stroke='#D88196', sw=1.6, so=.7))
    a.save(OUT + name)
scene(); cover(400, 820, 'cover.svg'); cover(1440, 900, 'wide.svg')
a = Art(240, 40); a.add(path('M4 17H94V23H4L10 20ZM236 17H146V23H236L230 20Z', MR), at(120, 17, rosette(a, 12), s=.95)); a.save(OUT + 'divider.svg')
