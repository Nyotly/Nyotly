"""Mata ki Chowki (mata-ki-chowki-001): the darbar. The guest offers a chunri, the shringar and the flame of the jyot.
The Devi is shown the way homes do it: a kalash with a coconut, dressed in a red chunri and a golden mukut. No face, no figure."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/mata-ki-chowki-001/assets/')
BR = ('#8A5A12', '#FBE08A', '#C98B22', '#7A4C0E')
def gota(a, w, h=14):                         # zigzag gota lace, from (0,0) to the right
    n = max(1, round(w / 12)); s = w / n; z = 'M0 0' + ''.join(f'L{(i+.5)*s:.1f} {h} L{(i+1)*s:.1f} 0' for i in range(n))
    return path(z + 'Z', a.lin('#FFF0B8', '#D9A02E')) + line('M0 0' + z[4:], '#A8701A', .7) + rect(0, -5, w, 6, a.lin('#FFF0B8', '#D9A02E', '#A8701A')) + ''.join(circ((i + .5) * s, h * .36, 1.5, '#C3142E') for i in range(n)) + ''.join(circ((i + .5) * s, h + 3, 2.4, a.rad('#FFF6CC', '#B8791F', cx=.35, cy=.3)) for i in range(n))
def swag(a, x1, x2, y, d, c=('#F0355E', '#B30D3C', '#7E0A2C')):   # one hung fold of chunri with buttis and a gota edge
    w = x2 - x1; m = (x1 + x2) / 2; o = path(f'M{x1} {y}Q{m} {y+d*2} {x2} {y}Z', a.lin(*c)); r = a.rng
    for k in (.3, .52, .74): o += line(f'M{x1+4} {y}Q{m} {y+d*2*k} {x2-4} {y}', '#5A0620', 3, o=.28) + line(f'M{x1+6} {y}Q{m} {y+d*2*k-6} {x2-6} {y}', '#FF8FA8', 1.2, o=.4)
    b = a.sym(ring(4, 1, petal(4, 1.6, '#FFDC7A')) + circ(0, 0, 1, '#FFF6CC'))
    for k, n in ((.16, 5), (.42, 5), (.64, 3), (.86, 3)):
        for i in range(n): t = (i + 1) / (n + 1); o += at(x1 + w * t, y + d * 4 * t * (1 - t) * k + 3, b)
    P = [(x1 + w * i / 14, y + d * 4 * (i / 14) * (1 - i / 14)) for i in range(15)]
    return o + line(f'M{x1} {y}Q{m} {y+d*2} {x2} {y}', '#A8701A', 7) + line(f'M{x1} {y}Q{m} {y+d*2} {x2} {y}', '#FFE08A', 4.4) + ''.join(circ(px, py + 7, 2.6, a.rad('#FFF6CC', '#B8791F', cx=.35, cy=.3)) for px, py in P[1:-1])
def mukut(a, w=80):                           # the golden crown, standing on (0,0)
    f = a.lin(*BR, a=0); g2 = a.lin('#FFF3BE', '#D99B28'); h = w * .86; o = path(f'M{-w*.5} 0Q0 {-w*.14} {w*.5} 0L{w*.46} {-w*.16}Q0 {-w*.3} {-w*.46} {-w*.16}Z', f)
    for x, hh, r_ in ((-.4, .44, -16), (.4, .44, 16), (-.22, .64, -8), (.22, .64, 8), (0, .92, 0)): o += at(w * x, -w * .16, petal(w * hh, w * .17, g2, stroke='#8A5A12', sw=1.2) + at(0, -w * hh * .36, petal(w * hh * .36, w * .07, '#C3142E')) + circ(0, -w * hh - 1, w * .032, '#FFF6CC', stroke='#A8701A', sw=.8), r=r_)
    return o + path(f'M{-w*.47} {-w*.13}Q0 {-w*.27} {w*.47} {-w*.13}', 'none', stroke='#FFF6CC', sw=w * .03, dash=f'.1 {w*.052:.1f}', cap='round') + ''.join(circ(x * w, -w * (.085 + .045 * (1 - abs(x) * 2)), w * .034, c, stroke='#8A5A12', sw=.8) for x, c in ((-.36, '#1F8A5B'), (-.18, '#C3142E'), (0, '#1F8A5B'), (.18, '#C3142E'), (.36, '#1F8A5B')))
def worn(a, h):                               # the chunri once it is offered: over the coconut and down both sides
    w = h * .5; f = a.lin('#8E0A30', '#F0355E', '#B30D3C', '#F0355E', '#8E0A30', a=0)
    d = f'M0 {-h*1.05}C{-w*.5} {-h*1.06} {-w*.62} {-h*.8} {-w*.72} {-h*.6}C{-w*.96} {-h*.4} {-w*1.12} {-h*.16} {-w*1.2} 0L{-w*.62} 0C{-w*.74} {-h*.3} {-w*.5} {-h*.56} {-w*.36} {-h*.7}Q0 {-h*.96} {w*.36} {-h*.7}C{w*.5} {-h*.56} {w*.74} {-h*.3} {w*.62} 0L{w*1.2} 0C{w*1.12} {-h*.16} {w*.96} {-h*.4} {w*.72} {-h*.6}C{w*.62} {-h*.8} {w*.5} {-h*1.06} 0 {-h*1.05}Z'
    o = path(d, f); inner = f'M{-w*.62} 0C{-w*.74} {-h*.3} {-w*.5} {-h*.56} {-w*.36} {-h*.7}Q0 {-h*.96} {w*.36} {-h*.7}C{w*.5} {-h*.56} {w*.74} {-h*.3} {w*.62} 0'
    for s in (-1, 1): o += ''.join(line(f'M{s*w*(.5+.08*i)} {-h*(.72-.03*i)}C{s*w*(.72+.08*i)} {-h*.46} {s*w*(.8+.1*i)} {-h*.2} {s*w*(.72+.14*i)} -4', '#5A0620', 3, o=.3) for i in range(3)) + ''.join(at(s * w * x, -h * y, a.sym(ring(5, 1, petal(4.4, 1.8, '#FFDC7A')) + circ(0, 0, 1.2, '#FFF6CC'))) for x, y in ((.56, .74), (.78, .5), (.74, .28), (1, .3), (.84, .1), (1.06, .1)))
    return o + line(inner, '#A8701A', 7.4) + line(inner, '#FFE08A', 4.6) + line(inner, '#C3142E', 1.2, dash='.1 5') + line(f'M{-w*1.2} -3H{-w*.62}M{w*.62} -3H{w*1.2}', '#FFE08A', 6)
def charan(a, s=1):                           # small golden charan on a plate
    m = a.lin('#FFF3BE', '#D99B28', '#A8701A'); foot = path('M-3 0C-9 -2 -9 -12 -7 -19C-8 -28 -9 -36 -2 -39C6 -40 9 -33 7 -25C5 -17 6 -11 5 -6Q3 1 -3 0Z', m, stroke='#8A5A12', sw=.8) + ''.join(circ(x, y, r, m, stroke='#8A5A12', sw=.6) for x, y, r in ((-7.4, -40.5, 2), (-4, -43, 2.1), (.2, -44.4, 2.4), (5.8, -43.6, 3.4))) + circ(-1, -20, 2.2, '#C3142E')
    return at(0, 0, ell(0, 0, 44, 10, a.lin(*BR, a=0)) + ell(0, -2, 38, 8, '#E5B548') + at(-10, 0, foot) + at(10, 0, foot, sx=-1, s=1), s=s)
def bangles(a):                               # red chooda and gold kangan, stacked, with a sindoor box and a mehndi cone
    def st(x, y, n, rx, cs): return ''.join(ell(x, y - i * 5, rx, rx * .34, 'none', stroke=cs[i % len(cs)], sw=4.4) + ell(x, y - i * 5 - 1, rx, rx * .34, 'none', stroke='#fff', sw=.8, so=.45) for i in range(n))
    return st(-12, 2, 6, 19, ('#C3142E', '#E8B04A', '#E4305F', '#C3142E', '#FFE08A')) + st(20, 6, 3, 14, ('#1F8A5B', '#E8B04A', '#1F8A5B')) + rect(9, -20, 22, 11, a.lin(*BR, a=0), 3) + ell(20, -20, 11, 4, '#FFE9A0') + ell(20, -20, 8, 2.6, '#C3142E')
def folded(a):                                # the folded chunri, on its tray
    f = a.lin('#F0355E', '#9A0C34'); return ''.join(path(f'M{-34+i*2} {-i*8}Q0 {-i*8+6} {34-i*2} {-i*8}V{-i*8-9}Q0 {-i*8-3} {-34+i*2} {-i*8-9}Z', f, stroke='#6E0626', sw=.8) for i in range(3)) + path('M-30 -26Q0 -20 30 -26L24 -36Q0 -31 -24 -36Z', '#F0355E') + at(-15, -31, ring(5, 1, petal(4, 1.6, '#FFDC7A'))) + at(6, -29, ring(5, 1, petal(4, 1.6, '#FFDC7A'))) + path('M8 -34L20 -36L24 2L12 4Z', a.lin('#FFF0B8', '#D9A02E')) + line('M10 -28l11 -2M11 -20l11 -2M12 -12l11 -2M13 -4l11 -2', '#C3142E', 1.4)
def tray(a, w=48): return shadow(w * 1.05, w * .26, .4) + ell(0, 0, w, w * .28, a.lin(*BR, a=0)) + ell(0, -3, w * .9, w * .22, '#E5B548') + ell(0, -3, w * .78, w * .17, '#C98B22', o=.6)
def jyot(a, h=96, cls='jot'):                 # akhand jyot: a deep brass lamp on a stand, inside an open brass arch
    m = a.lin(*BR, a=0); o = shadow(h * .34) + path(f'M{-h*.3} 0Q{-h*.28} {-h*.1} {-h*.06} {-h*.12}V{-h*.3}H{h*.06}V{-h*.12}Q{h*.28} {-h*.1} {h*.3} 0Z', m) + ell(0, -h * .2, h * .1, h * .03, m)
    o += path(f'M{-h*.36} {-h*.48}Q{-h*.3} {-h*.28} 0 {-h*.28}Q{h*.3} {-h*.28} {h*.36} {-h*.48}Z', m) + ell(0, -h * .48, h * .36, h * .07, '#6B430C') + ell(0, -h * .475, h * .3, h * .05, '#F4D37A') + ''.join(circ(h * x, -h * (.36 - abs(x) * .14), h * .022, '#C3142E') for x in (-.2, -.1, 0, .1, .2))
    return o + g(cls, at(0, -h * .5, glow(a, h * 1.05, '#FFC24A', .85) + flame(h * .62)))
def throne(a):                                # the golden arch behind the kalash, standing on (0,0)
    m = a.lin('#FFE9A0', '#D99B28', '#8A5A12'); o = path(cusped(268, 322, 9), '#6E0626') + path(cusped(256, 314, 9), m) + path(cusped(222, 292, 9), a.lin('#7E0A2C', '#5A0620')) + path(cusped(212, 286, 9), a.rad(('#FFD98A', 0), ('#F0903A', .42), ('#A3122F', 1), cy=.62, r=.62))
    r = 119; top = -304 + r
    for i in range(17): ang = math.pi * i / 16; o += at(-math.cos(ang) * r, top - math.sin(ang) * r * 1.13, a.sym(ring(6, 0, petal(7, 2.8, '#C3142E')) + circ(0, 0, 2.2, '#FFF6CC')))
    for s in (-1, 1): o += rect(s * 119 - 10, -190, 20, 190, a.lin(*BR, a=0)) + ''.join(ell(s * 119, y, 13, 5, m) for y in (-190, -130, -70, -8)) + ''.join(at(s * 119, y, ring(4, 0, petal(8, 3.4, '#C3142E')) + circ(0, 0, 2, '#FFF6CC')) for y in (-160, -100, -40))
    return o + at(0, -322, path('M-20 6Q-22 -12 0 -16Q22 -12 20 6Z', m) + circ(0, -20, 6, m))
def chowki(a, w=316, h=64):                   # the low seat, covered in red with gota
    n = 11; s = w / n; o = rect(-w / 2, 0, w, h, a.lin('#D1143F', '#7E0A2C')) + ''.join(rect(-w / 2 + i * s, 0, s * .45, h, '#5A0620', o=.2) for i in range(n)) + path(f'M{-w/2+16} -16H{w/2-16}L{w/2} 0H{-w/2}Z', a.lin('#F0355E', '#C3142E')) + at(-w / 2, 4, gota(a, w, 15)) + rect(-w / 2, h - 7, w, 7, a.lin('#FFF0B8', '#A8701A'))
    return o + ''.join(at(-w / 2 + (i + .5) * w / 9, h * .62, a.sym(ring(6, 1.4, petal(7, 2.6, '#FFDC7A')) + circ(0, 0, 1.8, '#FFF6CC'))) for i in range(9))
def pleats(a, H):
    f = a.lin('#7A0A34', '#B0104A', '#C8185A', '#8E0C3C', a=0); return ''.join(rect(i * 40, 0, 40.6, H, f) for i in range(10)) + rect(0, 0, 400, H, a.tile(40, 52, at(20, 13, ring(4, 1.2, petal(5, 2, '#FFDC7A', o=.5))) + at(0, 39, ring(4, 1.2, petal(5, 2, '#FFDC7A', o=.5))) + at(40, 39, ring(4, 1.2, petal(5, 2, '#FFDC7A', o=.5)))))
def trident(a, h):                             # a slim standing trishul with a red cloth tied below the prongs, on (0,0)
    m = a.lin('#8A5A12', '#FFE9A0', '#A8701A', a=0); o = shadow(13, 4, .4) + ell(0, 0, 12, 4, m) + rect(-2.4, -h * .74, 4.8, h * .74, m, 2)
    for s in (-1, 1): o += path(f'M0 {-h*.7}C{s*13} {-h*.71} {s*15} {-h*.78} {s*14} {-h*.86}C{s*14} {-h*.9} {s*16} {-h*.93} {s*11} {-h*.97}C{s*7} {-h*.93} {s*9.4} {-h*.89} {s*9} {-h*.85}C{s*9} {-h*.79} {s*6} {-h*.755} 0 {-h*.75}Z', m, stroke='#8A5A12', sw=.6)
    o += path(f'M0 {-h}C6 {-h*.94} 5 {-h*.9} 2.4 {-h*.86}V{-h*.7}H-2.4V{-h*.86}C-5 {-h*.9} -6 {-h*.94} 0 {-h}Z', m, stroke='#8A5A12', sw=.6) + ell(0, -h * .7, 6.4, 3, m)
    return o + path(f'M-3 {-h*.66}Q-13 {-h*.55} -10 {-h*.44}L-3 {-h*.5}L1 {-h*.42}L10 {-h*.47}Q4 {-h*.58} 3 {-h*.66}Z', a.lin('#F0355E', '#B30D3C')) + rect(-4, -h * .67, 8, 4, '#FFE08A', 2)
def scene(a):
    a.add(pleats(a, 640), rect(0, 60, 400, 160, a.lin(('#6E0830', 0, 0), ('#6E0830', .5, .62), ('#6E0830', 1, 0))), rect(0, 628, 400, 192, a.lin('#8E1230', '#4A0618')), *(line(f'M0 {y}H400', '#FFDC7A', 1, o=.25) for y in (646, 700, 768)))
    a.add(at(200, 720, f'<g transform="scale(1 .3)">{mandala(a, 190, ("#E4305F", "#F2A71B", "#8E0C3C", "#FFF1D0"))}</g>'))
    a.add(g('lit', at(200, 440, glow(a, 250, '#FFB24A', .85))), at(200, 566, throne(a)))
    for s, x in ((1, 32), (-1, 368)): a.add(at(x, 232, string_of(a, 180, 15, marigold(a, 7.5)) + at(0, 192, bell(a, 26))), at(x + s * 26, 606, trident(a, 222)))
    a.add(at(200, 556, g('devi', kalash(a, 176, mark='swastik'))), g('worn', at(200, 552, worn(a, 178))), g('crown', at(200, 374, mukut(a, 74))))
    a.add(at(200, 566, chowki(a)))
    for x, s in ((92, 1), (308, 1)): a.add(at(x, 560, lamp_samai(a, 108, 'flame')))
    a.add(at(200, 562, charan(a, .74)), garland(a, 118, 556, 282, 556, 9, 20, lambda i: marigold(a, 5.2) if i % 3 else at(0, 0, hibiscus(a, 6))))
    a.add(g('dusk', rect(0, 0, 400, 820, '#2A0414', o=.42)))
    a.add(at(200, 690, jyot(a, 88)))
    for i, (x, art) in enumerate(((74, at(0, -5, folded(a), s=1.05)), (326, at(0, -8, bangles(a), s=1.05)))):
        a.add(at(x, 700, tray(a)), g(f'offer o{i}', at(x, 700, circ(0, -14, 44, '#fff', fo=0) + art), tap=True))
    a.add(g('offer o2', at(200, 728, circ(0, -4, 40, '#fff', fo=0) + diya(a, 48, cls='seed')), tap=True))
    for i, (x1, x2, d) in enumerate(((-30, 110, 34), (290, 430, 34), (90, 310, 26))): a.add(swag(a, x1, x2, 0, d))
    for x in (100, 300): a.add(at(x, 2, at(0, 0, path('M-13 0C-16 16 -20 28 -17 40Q0 50 17 40C20 28 16 16 13 0Z', a.lin('#8E0A30', '#F0355E', '#8E0A30', a=0)) + line('M-5 4C-6 18 -8 30 -7 42M5 4C6 18 8 30 7 42', '#5A0620', 2, o=.4) + line('M-17 39Q0 49 17 39', '#FFE08A', 5)) + marigold(a, 12)))
def cover(a):                                 # an invitation edged in chunri and gota; the darbar at its foot
    a.add(rect(0, 0, 400, 820, '#8A0B34'))
    ed = a.lin('#C3143F', '#7E0A2C', a=0); a.add(rect(0, 0, 24, 820, ed), rect(376, 0, 24, 820, ed))
    b = a.sym(ring(5, 1, petal(5, 2, '#FFDC7A')) + circ(0, 0, 1.4, '#FFF6CC'))
    a.add(*(at(x, y, b) for x in (11, 389) for y in range(20, 820, 30)), f'<g transform="translate(24 0) rotate(90) scale(1 -1)">{gota(a, 820, 11)}</g>', f'<g transform="translate(376 0) rotate(90)">{gota(a, 820, 11)}</g>')
    a.add(swag(a, -30, 112, 0, 40), swag(a, 288, 430, 0, 40), swag(a, 92, 308, 0, 30), at(200, 134, glow(a, 74, '#FFC24A', .5) + mukut(a, 76)))
    a.add(at(200, 740, glow(a, 200, '#FF9A3A', .6)), at(200, 800, chowki(a, 360, 40)), rect(0, 812, 400, 8, '#8A0B34'))
    a.add(at(200, 792, charan(a, .9)), at(118, 792, jyot(a, 70, 'j')), at(282, 792, jyot(a, 70, 'j')), at(58, 794, bangles(a), s=.8), at(346, 794, folded(a), s=.8), garland(a, 148, 796, 252, 796, 5, 14, lambda i: marigold(a, 5)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(at(8, 14, gota(a, 78, 11)), at(154, 14, gota(a, 78, 11)), at(120, 42, mukut(a, 44))); a.save(OUT + 'divider.svg')
