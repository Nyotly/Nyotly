"""Thank-you gathering (thank-you-gathering-001): three kraft parcels on a plum cloth. Each string is untied; the paper falls open on a thank-you card, homemade marmalade and a basket of marigolds."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/thank-you-gathering-001/assets/')
K, KD, KL, PL, PD, SG, SD, CR = '#C99A66', '#A5753F', '#E2BD8E', '#5B2A48', '#3D1830', '#A9BB9A', '#6F8A66', '#FBF5EA'
def fleck(a): r = a.rng; return a.tile(60, 60, ''.join(line(f'M{r.uniform(0,58):.0f} {r.uniform(0,58):.0f}l{r.uniform(-3,3):.1f} {r.uniform(-2,3):.1f}', r.choice((KD, '#F1D7B0')), .7, o=.5) for _ in range(20)))
def bow(c='#F4EBDD', d='#CDBBA2', s=1):   # a loose two-ply string bow
    o = ''
    for q, w in ((d, 5), (c, 3.2)): o += line('M0 0C-14 -22 -42 -22 -40 -5C-38 9 -14 6 0 0C14 -22 42 -22 40 -5C38 9 14 6 0 0M0 0C-8 12 -20 16 -24 32M0 0C6 14 18 14 20 34', q, w)
    return at(0, 0, o + ''.join(line(f'M{x} {y}l3 2', d, .9) for x, y in ((-36, -10), (-26, -17), (-14, -13), (12, -14), (24, -18), (35, -11), (-16, 13), (13, 15))) + ell(0, 0, 6, 5, c, stroke=d, sw=1.4), s=s)
def marig(a, r): return marigold(a, r)
def parcel(a, i, w, h, seal):   # front view, stands on (0,0); wrapped paper opens in two flaps (left, right) once the string is off
    f, fl = a.lin(KL, K, KD, a=20), fleck(a); o = ''
    pl = f'M{-w/2} {-h}H{w*.1}L{w*.02} 0H{-w/2}Z'; pr = f'M{w/2} {-h}H{-w*.06}L{w*.04} 0H{w/2}Z'
    o += g(f'typR typF', path(pr, a.lin(K, KD, a=0)) + path(pr, fl) + line(f'M{w*.36} {-h}V0', KD, 1, o=.5))
    o += g(f'typL typF', path(pl, f) + path(pl, fl) + path(f'M{w*.1} {-h}L{w*.02} 0H{w*.05}L{w*.14} {-h}Z', '#7A5228', o=.28) + line(f'M{-w*.38} {-h}V0', '#F3DCB9', 1, o=.55) + path(f'M{-w/2} {-h}H{w*.1}L{-w*.2} {-h*.72}Z', '#F0D2A6', o=.5))
    st = ''.join(line(d, c, q) for c, q in (('#CDBBA2', 4.6), ('#F4EBDD', 2.8)) for d in (f'M{-w/2} {-h*.52}Q0 {-h*.49} {w/2} {-h*.52}', f'M0 {-h}V0'))
    return o + g('typS', st) + g('typB', at(0, -h * .51, seal), at(0, -h * .51, bow(s=min(1.15, w / 118))))
def tag(txt=''): return path('M-7 0L0 -9L7 0V30Q0 33 -7 30Z', CR, stroke='#D9C6A8', sw=.8) + circ(0, -1, 1.8, KD) + ''.join(line(f'M-4 {y}H4', '#B79C78', .9) for y in (9, 14, 19))
def heart(s, c): return path(f'M0 {s*.9}C{-s*1.5} {-s*.1} {-s*.8} {-s*1.1} 0 {-s*.35}C{s*.8} {-s*1.1} {s*1.5} {-s*.1} 0 {s*.9}Z', c)
def jar(a, h=120):   # marmalade with a cloth cap, stands on (0,0)
    w = h * .36; o = shadow(w * 1.3, 6) + path(f'M{-w} {-h*.62}Q{-w*1.08} {-h*.7} {-w*.8} {-h*.74}H{w*.8}Q{w*1.08} {-h*.7} {w} {-h*.62}V{-h*.06}Q{w} 0 {w*.86} 0H{-w*.86}Q{-w} 0 {-w} {-h*.06}Z', a.lin('#C2570F', '#F7A531', '#FFC45C', '#D86E14', a=0))
    r = a.rng; o += ''.join(line(f'M{r.uniform(-w*.8,w*.7):.0f} {-h*r.uniform(.1,.62):.0f}q6 -5 10 1', '#FFE2A0', 2, o=.7) for _ in range(9)) + rect(-w * .62, -h * .48, w * 1.24, h * .3, CR, 3) + at(0, -h * .34, heart(h * .062, PL)) + rect(-w * .85, -h * .62, 5, h * .52, '#fff', 3, o=.45)
    cl = a.tile(12, 12, rect(0, 0, 12, 12, CR) + rect(0, 0, 6, 12, SG, o=.55) + rect(0, 0, 12, 6, SG, o=.55))
    return o + path(f'M{-w*.86} {-h*.76}Q{-w*.8} {-h} 0 {-h}Q{w*.8} {-h} {w*.86} {-h*.76}Z', cl) + path(f'M{-w*.86} {-h*.76}H{w*.86}L{w*1.12} {-h*.62}' + ''.join(f'q{-w*.14} {h*.05} {-w*.28} 0' for _ in range(8)) + 'Z', cl) + line(f'M{-w*.88} {-h*.755}H{w*.88}', PL, 3.4)
def card(a, w, h):   # the card that stands in the largest parcel: two marigolds, a plain border; no words, the name is set in type above
    o = rect(-w / 2, -h, w, h, a.lin('#FFFDF7', '#F4E8D4'), 4, stroke='#DCC8A8', sw=1) + rect(-w / 2 + 7, -h + 7, w - 14, h - 14, 'none', 2, stroke=SG, sw=1.2)
    o += at(0, -h * .28, sprig(a, h * .46, 8, (SG, SD)), r=-24) + at(0, -h * .28, sprig(a, h * .46, 8, (SG, SD)), r=24) + at(0, -h * .28, sprig(a, h * .5, 8, ('#8FA97C', SD)))
    return o + at(-w * .17, -h * .46, marigold(a, w * .12, ('#FFD98A', '#F2A13A', '#C96A1C'))) + at(w * .17, -h * .46, marigold(a, w * .12, ('#FFD98A', '#F2A13A', '#C96A1C'))) + at(0, -h * .62, marigold(a, w * .15)) + at(0, -h * .2, heart(w * .07, PL))
def vine(a, n=5):   # eucalyptus branch hanging down from (0,0)
    o = line(f'M0 0Q14 {n*14} 0 {n*30}', SD, 2)
    for i in range(n * 2): y = 14 + i * 15; o += at(6 * math.sin(i * .32), y, ell(-10 if i % 2 else 10, 3, 10 - i * .35, 7.5 - i * .3, a.lin('#D3DECB', SG) if i % 3 else a.lin(SG, '#8AA47E')))
    return o
def table(a, y, W, H):
    chk = a.tile(44, 26, rect(0, 0, 44, 26, PL) + rect(0, 0, 22, 26, '#6E3658', o=.55) + rect(0, 0, 44, 13, '#6E3658', o=.55))
    return rect(0, y, W, H - y, chk) + rect(0, y, W, H - y, a.lin((PD, 0, .1), (PD, 1, .8))) + rect(0, y, W, 3, '#8E5A78')
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#D9E1CF', '#C9D5BF', '#B7C6AB')), at(120, 200, glow(a, 330, '#FFF9E6', .8)))
    a.add(''.join(rect(x, 0, 1.6, 560, '#A9BA9C', o=.5) for x in range(26, 400, 58)), rect(0, 500, 400, 18, '#EEF0E3'), rect(0, 516, 400, 3, '#A3B395'))
    a.add(g('typV', ''.join(at(x, -8, vine(a, n), r=r) for x, n, r in ((14, 6, 4), (42, 3, -4), (362, 2, 6), (386, 6, -4)))))
    a.add(table(a, 528, 400, 820))
    a.add(g('typHalo', at(200, 440, glow(a, 230, '#FFF3CE', 1))))
    P = ((104, 584, 140, 128, jar(a, 122)), (262, 576, 176, 218, card(a, 138, 200)), (176, 676, 196, 104, ''))
    for i, (x, y, w, h, inside) in enumerate(P):
        if i == 2: inside = ''.join(at(dx, dy, marigold(a, r, c)) for dx, dy, r, c in ((-66, -52, 26, ('#FFC83A', '#F08A14', '#C9560C')), (64, -54, 27, ('#FFC83A', '#F08A14', '#C9560C')), (-24, -70, 28, ('#FFE08A', '#F6B02C', '#D07E10')), (24, -66, 28, ('#FFB85A', '#EE7A1C', '#B9480C')), (0, -44, 24, ('#FFE9A8', '#F7C043', '#D8921C')), (-44, -34, 20, ('#FFB85A', '#EE7A1C', '#B9480C')), (44, -32, 20, ('#FFE08A', '#F6B02C', '#D07E10')))) + ''.join(at(dx, -34, leaf(40, 10, SG, SD), r=r) for dx, r in ((-80, -62), (80, 62), (-40, -30), (42, 30))) + path(f'M-90 -44H90L80 0H-80Z', a.lin('#D9B27A', '#A87840')) + ''.join(line(f'M{-86+dy*.25} {-40+dy}H{86-dy*.25}', '#8A5E2C', 1.6, o=.55) for dy in (4, 13, 22, 31)) + ''.join(line(f'M{x} -43L{x*.9:.0f} -1', '#EBCB96', 2.2, o=.6) for x in range(-80, 81, 16))
        a.add(at(x, y, ell(4, 3, w * .56, 11, '#1F0A18', o=.42)), g(f'typI typI{i}', at(x, y, inside)))
        seal = at(-30 if i else 26, 18, tag(), r=22 if i else -20) + (at(-6, 0, sprig(a, 34, 5, (SG, SD)), r=-48) + at(6, 0, sprig(a, 34, 5, (SG, SD)), r=52) if i == 1 else '')
        a.add(g(f'typP typP{i}', at(x, y, parcel(a, i, w, h, seal)), tap=True))
    a.add(at(46, 742, g('', marigold(a, 11))), at(352, 726, marigold(a, 9)), at(336, 748, leaf(26, 7, SG, SD), r=70))
def cover(a):   # looking down on the opened parcel: paper spread like petals, everything in it, on the plum cloth
    a.add(table(a, -4, 400, 480), at(200, 230, ell(4, 12, 196, 178, '#1F0A18', o=.4)))
    fl = fleck(a)
    for r_, c in ((0, KL), (90, K), (180, '#BC8B55'), (270, '#D6AA76')):
        d = 'M-116 -96L-150 -196Q-60 -212 0 -204Q70 -214 152 -192L116 -96Z'; a.add(at(200, 236, path(d, c) + path(d, fl) + line('M-60 -96L-70 -204M58 -96L72 -205', KD, 1, o=.45) + path('M-116 -96H116L112 -112H-112Z', '#6B441C', o=.25), r=r_, s=.9))
    a.add(rect(96, 132, 208, 208, a.lin('#EBCB9E', '#D8AE78', a=40), 3), rect(96, 132, 208, 208, fl))
    a.add(at(156, 318, card(a, 118, 168), r=-7), at(262, 296, ell(4, 8, 45, 45, '#6B441C', o=.4) + circ(0, 0, 44, a.lin(CR, '#D9E3CE', a=45)) + ''.join(line(f'M{math.cos(t)*30:.1f} {math.sin(t)*30:.1f}L{math.cos(t)*43:.1f} {math.sin(t)*43:.1f}', SD, 1, o=.5) for t in [i * math.pi / 14 for i in range(28)]) + circ(0, 0, 30, 'none', stroke=PL, sw=2.6) + at(0, 0, heart(13, PL))))
    a.add(*(at(x, y, marigold(a, r, c)) for x, y, r, c in ((250, 164, 25, ('#FFC83A', '#F08A14', '#C9560C')), (288, 188, 21, ('#FFE08A', '#F6B02C', '#D07E10')), (234, 204, 19, ('#FFB85A', '#EE7A1C', '#B9480C')), (274, 224, 16, ('#FFE9A8', '#F7C043', '#D8921C')))))
    a.add(at(300, 168, leaf(38, 10, SG, SD), r=62), at(236, 146, leaf(34, 9, SG, SD), r=-34), at(110, 326, sprig(a, 74, 8, (SG, SD)), r=-116), at(64, 72, bow(s=1.25), r=-24), at(352, 414, marigold(a, 13)), at(332, 436, leaf(28, 8, SG, SD), r=120), at(36, 420, marigold(a, 11)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(*(line(d, c, w) for c, w in (('#8E6A45', 3.4), ('#D9BE9A', 1.8)) for d in ('M4 24Q50 14 96 23M144 23Q190 14 236 24',)), at(120, 22, bow('#D9BE9A', '#8E6A45', .62))); a.save(OUT + 'divider.svg')
