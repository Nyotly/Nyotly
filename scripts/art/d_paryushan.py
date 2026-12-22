"""Paryushan (paryushan-001): an eight-petalled lotus of marble opens in a carved Jain torana, one petal for each day; the samayik things wait below."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/paryushan-001/assets/')
G = '#B98A3E'; D = '#8A5F2A'
def jain_swastik(s, c, w): return line(f'M0 {-s}V{s}M{-s} 0H{s}M0 {-s}H{s}M{s} 0V{s}M0 {s}H{-s}M{-s} 0V{-s}', c, w)
def hand(a, h=60, f='#FFFDF8', c=D, word=False):   # the open hand of ahimsa with the wheel of 24 spokes; stands on (0,0)
    s = h / 100; sk = dict(stroke=c, sw=2.4, join='round')
    o = path('M-24 0V-20C-30-30-31-44-29-58L-28.500-84Q-28-90-23-90Q-18-90-18-84V-62H-15.500V-94Q-15-100-9.500-100Q-4-100-4-94V-62H-1.500V-96Q-1-102 4-102Q9-102 9.500-96V-62H12V-88Q12-94 17-94Q22-94 22-88V-50C25-54 29-62 35-66Q41-69 42-63C41-52 34-38 27-22L24 0Z'.replace('.500', '.5'), f, **sk) + line('M-24-1H24', c, 2.4)
    o += line('M-16.8-62V-56M-2.8-62V-56M10.8-62V-56', c, 2) + circ(-2, -34, 17, '#fff', stroke=c, sw=2) + ''.join(line(f'M{-2+pt(10.5 if word else 5,d)[0]:.1f} {-34+pt(10.5 if word else 5,d)[1]:.1f}L{-2+pt(16,d)[0]:.1f} {-34+pt(16,d)[1]:.1f}', c, .9) for d in range(0, 360, 15)) + circ(-2, -34, 10.5 if word else 4.5, '#fff', stroke=c, sw=1.1)
    if word: o += f'<text x="-2" y="-31.600" font-family="Noto Sans Devanagari,Kohinoor Devanagari,Nirmala UI,Mangal,sans-serif" font-weight="700" font-size="6.400" text-anchor="middle" fill="{c}">अहिंसा</text>'.replace('.600', '.6').replace('.400', '.4')
    return at(0, 0, o, s=s)
def prateek(a, h=220):   # the common Jain emblem (1975): loka outline, siddhashila, three jewels, swastik, hand of ahimsa; stands on (0,0)
    s = h / 200; o = path('M-34-200H34L66-150L26-104L76 0H-76L-26-104L-66-150Z', a.lin('#FFFFFF', '#FFF8EA'), stroke=G, sw=5, join='round') + path('M-31-194H31L58.500-150L19-104L66.500-6H-66.500L-19-104L-58.500-150Z'.replace('.500', '.5'), 'none', stroke=G, sw=1, so=.7)
    o += path('M-17-187Q0-172 17-187Q0-164-17-187Z', D) + circ(0, -185.5, 2.6, D) + ''.join(circ(x, -168, 3.4, c) for x, c in ((-13, '#C4452E'), (0, '#D99A1F'), (13, '#2F7A4D')))
    return at(0, 0, o + at(0, -138, jain_swastik(17, '#B5462B', 5)) + at(1, -9, hand(a, 80, '#FFF3DC', D, True)), s=s)
def lpetal(a, l, w, kind=0):   # a marble petal, growing up from (0,0)
    f = a.lin(('#F0D9B0', 0), ('#FFFDF7', .45), ('#FFFFFF', 1), a=270) if kind != 2 else a.lin('#E9C283', '#FFF4DC', a=270)
    return path(f'M0 0C{-w*.5} {-l*.1} {-w*1.02} {-l*.42} {-w*.78} {-l*.68}C{-w*.6} {-l*.86} {-w*.16} {-l*.92} 0 {-l}C{w*.16} {-l*.92} {w*.6} {-l*.86} {w*.78} {-l*.68}C{w*1.02} {-l*.42} {w*.5} {-l*.1} 0 0Z', f, stroke=G, sw=1.3) + path(f'M0 0C{w*.5} {-l*.1} {w*1.02} {-l*.42} {w*.78} {-l*.68}C{w*.6} {-l*.86} {w*.16} {-l*.92} 0 {-l}Q{w*.3} {-l*.5} 0 0Z', '#D9B177', o=.2) + ''.join(line(f'M0 {-l*.12}Q{x*w} {-l*.45} {x*w*.62} {-l*.8}', '#CFA561', .7, o=.65) for x in (-.62, -.3, 0, .3, .62))
def pillar(a, x, y0, y1, w=36):   # turned marble pillar as in the Rajasthan temples
    m = a.lin('#CDBFA9', '#FFFFFF', '#F3EBDD', '#BBAA90', a=0); o = rect(x - w * .36, y0, w * .72, y1 - y0, m); L = '#A9977B'
    for k, y in enumerate(range(int(y0) + 34, int(y1) - 60, 46)):
        o += rect(x - w * .46, y, w * .92, 7, m, 3) + rect(x - w * .4, y + 8, w * .8, 3, m, 1.5) + line(f'M{x-w*.4} {y+12}H{x+w*.4}', L, .8, o=.7) + ''.join(at(x + i * w * .19, y + 42, path('M-3.200 0Q-3.200-9 0-13Q3.200-9 3.200 0Z'.replace('.200', '.2'), '#E3D7C2', stroke=L, sw=.5)) for i in (-1.4, -.47, .47, 1.4))
    o += path(f'M{x-w*.36} {y0+26}L{x-w*.8} {y0}H{x+w*.8}L{x+w*.36} {y0+26}Z', m) + ''.join(at(x + i * w * .3, y0 + 14, petal(-11, 5, '#EADFCB', stroke=L, sw=.5)) for i in (-1.4, -.5, .5, 1.4)) + rect(x - w * .85, y0 - 7, w * 1.7, 8, m, 2)
    return o + rect(x - w * .5, y1 - 50, w, 10, m, 3) + rect(x - w * .62, y1 - 40, w * 1.24, 26, m, 2) + rect(x - w * .74, y1 - 14, w * 1.48, 14, m, 2) + line(f'M{x-w*.62} {y1-14}H{x+w*.62}M{x-w*.5} {y1-40}H{x+w*.5}', L, .8) + at(x, y1 - 27, ring(8, 0, petal(9, 3, '#DCCDB4', stroke=L, sw=.4)))
def hourglass(a, h=62):   # the sand clock that measures one samayik, 48 minutes
    w = a.lin('#7A4A22', '#C98D52', '#7A4A22', a=0); return shadow(h * .34, o=.22) + ''.join(rect(-h * .3, y, h * .6, h * .09, w, 2) for y in (-h * .09, -h)) + ''.join(rect(x * h - h * .025, -h * .92, h * .05, h * .84, w, 1) for x in (-.25, .25)) + path(f'M{-h*.17} {-h*.9}C{-h*.17} {-h*.62} {-h*.03} {-h*.58} {-h*.03} {-h*.5}C{-h*.03} {-h*.42} {-h*.17} {-h*.38} {-h*.17} {-h*.1}H{h*.17}C{h*.17} {-h*.38} {h*.03} {-h*.42} {h*.03} {-h*.5}C{h*.03} {-h*.58} {h*.17} {-h*.62} {h*.17} {-h*.9}Z', '#F4FAFA', o=.8, stroke='#A9B7B4', sw=1) + path(f'M{-h*.115} {-h*.7}Q0 {-h*.66} {h*.115} {-h*.7}Q{h*.04} {-h*.58} 0 {-h*.5}Q{-h*.04} {-h*.58} {-h*.115} {-h*.7}Z', '#D9964A') + line(f'M0 {-h*.5}V{-h*.2}', '#D9964A', 1.2) + path(f'M{-h*.16} {-h*.1}Q{-h*.08} {-h*.16} 0 {-h*.27}Q{h*.08} {-h*.16} {h*.16} {-h*.1}Z', '#D9964A')
def charvalo(a, l=96):   # the lay person's soft woollen broom: head at the right of (0,0), handle to the left
    r = a.rng; w = a.lin('#8A5528', '#D9A468', '#8A5528'); o = rect(-l * .62, -3, l * .66, 6, w, 3) + ''.join(rect(-l * x, -4, 3, 8, '#7A4520', 1.5) for x in (.6, .5, .04)) + rect(0, -4.6, 8, 9.2, '#C4452E', 2)
    return ell(l * .02, 11, l * .5, 4, '#5b3a1c', o=.2) + o + ''.join(line(f'M7 {k*.55:.1f}Q{l*.2} {k*1.1-1:.1f} {l*r.uniform(.36,.43):.1f} {k*2.0+3:.1f}', c, 2.2) for k in range(-4, 5) for c in ('#E2D8C6', '#FFFFFF')[k % 2:k % 2 + 1])
def pothi(a, w=128):   # Kalpa Sutra folios on a folding stand
    wd = a.lin('#7A4520', '#B97B43'); o = shadow(w * .4, o=.2) + ''.join(path(f'M{-s*w*.3} 0H{-s*w*.21}L{s*w*.27} {-w*.3}H{s*w*.18}Z', wd, stroke='#6B3A18', sw=.6) for s in (-1, 1)); y = -w * .3
    o += path(f'M{-w*.52} {y+3}H{w*.52}L{w*.46} {y-w*.27}H{-w*.46}Z', '#C4452E') + ''.join(path(f'M{-w*.49+k} {y-k*1.4}H{w*.49-k}L{w*.44-k} {y-w*.24-k*1.4}H{-w*.44+k}Z', c, stroke='#C9A25E', sw=.6) for k, c in ((0, '#EED9AE'), (1, '#F6E6C3'), (2, '#FFF6E0')))
    o += ''.join(line(f'M{-w*.36+q} {y-10-i*5.4}H{-w*.09}M{w*.09} {y-10-i*5.4}H{w*.36-q}', '#6B4A2A', 1.5, dash='7 1.6 4 1.6 9 2', o=.8) for i in range(4) for q in (i * .8,)) + circ(0, y - 18, 3.2, '#C4452E') + ''.join(circ(s * w * .41, y - 18, 2.4, '#C4452E') for s in (-1, 1))
    return o
def mala(rx=34, ry=11, n=44): return ''.join(circ(rx * math.cos(t) * (1 + .1 * math.sin(3 * t)), ry * math.sin(t), 2.1, '#E9D9BC' if i % 9 else '#C4452E', stroke='#A98B5C', sw=.5) for i, t in enumerate(2 * math.pi * k / n for k in range(n))) + line(f'M{rx*1.0} 2q6 2 9 6', '#C4452E', 1.6) + path(f'M{rx+8} 7l-2 9h8Z', '#C4452E')
def muhapatti(): return path('M-20 0L16-3L22 8L-14 11Z', '#D9CDB6') + path('M-20 0L16-3L19 2.500L-17 5.600Z'.replace('.500', '.5').replace('.600', '.6'), '#FFFFFF', stroke='#CFC5B0', sw=.6) + line('M-18.500 3L17.500 0'.replace('.500', '.5'), '#D9CFBB', .7)
def marble(a, w, h): r = a.rng; return rect(0, 0, w, h, a.lin('#FBFAF6', '#F4F0E7')) + ''.join(line(f'M{(x:=r.uniform(-20,w)):.0f} {(y:=r.uniform(0,h)):.0f}q{r.uniform(10,40):.0f} {r.uniform(4,26):.0f} {r.uniform(50,90):.0f} {r.uniform(10,40):.0f}t{r.uniform(20,60):.0f} {r.uniform(4,30):.0f}', '#D9D3C6', r.choice((.6, 1, 1.6)), o=.38) for _ in range(20))
def torana(a, x0, x1, top, base):   # carved scalloped arch between two pillars
    w = x1 - x0; cx = (x0 + x1) / 2; L = '#B7A588'; arch = at(cx, base, path(cusped(w, base - top, 9), a.rad(('#FFE7B8', 0), ('#E9BC7C', .5), ('#B77F46', 1), cy=.5, r=.72)))
    o = arch + at(cx, base, path(cusped(w, base - top, 9), 'none', stroke='#FFFDF6', sw=9)) + at(cx, base, path(cusped(w, base - top, 9), 'none', stroke=L, sw=1)) + at(cx, base, path(cusped(w + 13, base - top + 8, 9), 'none', stroke=L, sw=1))
    return o
def lamp(a, h=70):   # small standing ghee lamp
    m = a.lin('#8A5A12', '#F6D98B', '#B8791F', '#7A4C0E', a=0); return shadow(h * .3, o=.2) + path(f'M{-h*.26} 0Q{-h*.22} {-h*.12} {-h*.05} {-h*.14}V{-h*.55}H{h*.05}V{-h*.14}Q{h*.22} {-h*.12} {h*.26} 0Z', m) + ell(0, -h * .32, h * .09, h * .05, m) + path(f'M{-h*.24} {-h*.72}Q{-h*.16} {-h*.5} 0 {-h*.5}Q{h*.16} {-h*.5} {h*.24} {-h*.72}Z', m) + ell(0, -h * .72, h * .24, h * .045, '#7A4C0E') + ell(0, -h * .715, h * .19, h * .03, '#F0C25A') + g('flame', at(0, -h * .73, glow(a, h * .6, '#FFD98A') + flame(h * .34)))
def scene(a):
    a.add(marble(a, 400, 820))
    a.add(rect(0, 214, 400, 30, a.lin('#FFFFFF', '#E3D8C5')), rect(0, 210, 400, 5, '#FFFFFF'), line('M0 214H400M0 244H400', '#B7A588', .9), *(at(10 + i * 20, 229, a.sym(ring(8, 0, petal(8.5, 3, '#F8F2E6', stroke='#B7A588', sw=.5)) + circ(0, 0, 1.7, G))) for i in range(20)))
    a.add(rect(0, 244, 400, 400, a.lin('#F2EADC', '#E4D8C3')), rect(0, 244, 400, 16, a.lin(('#7a5a34', 0, .28), ('#7a5a34', 1, 0))))
    for s in (-1, 1): a.add(*(at(200 + s * x, y, a.sym(ring(8, 0, petal(r, r * .36, '#FBF6EC', stroke='#B7A588', sw=.6)) + circ(0, 0, r * .2, '#EAD9B8', stroke='#B7A588', sw=.6)), r=11) for x, y, r in ((124, 282, 17), (92, 268, 9), (138, 316, 9))))
    a.add(torana(a, 64, 336, 262, 640))
    a.add(at(200, 414, g('pr-glow', glow(a, 172, '#FFF3CF', .95))))
    for x in (36, 364): a.add(pillar(a, x, 252, 648))
    a.add(rect(0, 640, 400, 180, a.lin('#EFE7D8', '#D9CBB2')), rect(0, 638, 400, 5, '#FFFFFF'), line('M0 643H400M0 712H400M80 643L40 712M200 643V712M320 643L360 712M-10 790L20 712M130 712L110 830M270 712L290 830', '#BCA986', .9, o=.8))
    # the lotus: eight petals, one for each day
    c = ''.join(at(0, 0, g(f'pr-p pr-b b{i}', lpetal(a, 100, 26, 1)), r=i * 45 + 22.5) for i in range(8))
    num = '१२३४५६७८'
    c += ''.join(at(0, 0, g(f'pr-p p{i}', a.sym(lpetal(a, 130, 40)), g('pr-n', at(0, -91, circ(0, 0, 13, '#FFF7E6', stroke=G, sw=1) + f'<g transform="rotate({-i*45})"><text y="6" font-family="Tiro Devanagari Hindi,Noto Serif Devanagari,serif" font-size="17" text-anchor="middle" fill="{D}">{num[i]}</text></g>'))), r=i * 45) for i in range(8))
    c += ''.join(at(0, 0, g(f'pr-p pr-c c{i}', a.sym(lpetal(a, 66, 19, 2))), r=i * 45 + 22.5) for i in range(8))
    c += g('pr-heart', circ(0, 0, 38, a.rad('#FFFDF4', '#F6DDA8'), stroke=G, sw=1.6) + ''.join(circ(*pt(33.5, i * 15), 1.5, G) for i in range(24)) + at(0, 25, hand(a, 50)))
    a.add(at(200, 414, circ(0, 0, 60, '#fff', fo=0) + c))
    # low table with the Kalpa Sutra, and what one takes to samayik
    a.add(at(200, 652, rect(-92, -20, 184, 12, a.lin('#D9A468', '#A86D38'), 3) + rect(-84, -8, 13, 22, '#8F5A2C') + rect(71, -8, 13, 22, '#8F5A2C') + rect(-92, -20, 184, 3, '#F0CB97', 1.5)), at(200, 632, pothi(a, 118)))
    a.add(path('M96 690L306 690L326 736L74 736Z', a.lin('#FFFFFF', '#EDE6D8'), stroke='#CDBFA6', sw=.8), path('M100 696L302 696L318 730L82 730Z', 'none', stroke='#C4452E', sw=1.6, so=.75))
    a.add(at(136, 712, charvalo(a, 94)), at(214, 706, muhapatti()), at(272, 713, mala(26, 9, 36)), at(352, 728, hourglass(a, 62)))
def cover(a):
    B = '#F3E3C8'; a.add(rect(0, 0, 400, 480, a.lin(('#F6E8CD', 0), ('#F8EFDD', .55), ('#FBFAF6', 1))), at(200, 228, glow(a, 250, '#FFFFFF', .95)))
    a.add(circ(200, 228, 214, 'none', stroke=G, sw=1, so=.45))
    a.add(*(at(*(lambda q: (200 + q[0], 228 + q[1]))(pt(207, i * 15)), circ(0, 0, 2.4, G, o=.6)) for i in range(24)))
    big = a.sym(lpetal(a, 186, 58)); mid = a.sym(lpetal(a, 158, 40, 2)); a.add(at(200, 228, ring(24, 168, a.sym(petal(30, 13, '#FFFDF7', stroke=G, sw=.9))) + circ(0, 0, 171, a.lin('#FBF3E2', '#EBCF9E'), stroke=G, sw=1.2)), at(200, 228, ring(8, 0, mid, 22.5) + ring(8, 0, big, 0), s=.9))
    a.add(at(200, 228, circ(0, 0, 101, '#8a5a2a', o=.12, t='translate(0 5)') + circ(0, 0, 98, a.rad('#FFFFFF', '#FFF5E0'), stroke=G, sw=2) + circ(0, 0, 92, 'none', stroke=G, sw=.8)), at(200, 298, prateek(a, 142)))
for n, h, f in (('scene', 820, scene), ('cover', 480, cover)): a = Art(400, h, 5); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(line('M8 20H92M148 20H232', G, 1), *(at(x, 20, petal(9, 3.4, G), r=s * 90) for x, s in ((92, 1), (148, -1))), at(120, 20, ring(8, 0, petal(18, 5.4, '#FFFDF7', stroke=G, sw=1.2))), circ(120, 20, 3.4, '#B5462B')); a.save(OUT + 'divider.svg')
