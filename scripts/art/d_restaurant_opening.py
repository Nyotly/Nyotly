"""Restaurant Opening (restaurant-opening-001): the chef's pass; one ring of the bell, the tandoor flares, plates arrive and the neon comes on."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/restaurant-opening-001/assets/')
TOM, TOMD, OLI, OLD, CRM = '#D9412B', '#9E2415', '#7A8436', '#3E4720', '#FFF3DC'
def cement(a, s=36, base=CRM, c1=TOM, c2=OLI):   # an encaustic floor-tile pattern
    q = ''.join(path(f'M{x} {y}m{sx*s*.36} 0A{s*.36} {s*.36} 0 0 {1 if sx*sy>0 else 0} {-sx*s*.36} {sy*s*.36}L0 0Z'.replace('L0 0Z', f'L{x} {y}Z'), c2) for x, y, sx, sy in ((0, 0, 1, 1), (s, 0, -1, 1), (0, s, 1, -1), (s, s, -1, -1)))
    return a.tile(s, s, rect(0, 0, s, s, base) + q + at(s / 2, s / 2, ring(4, 0, petal(s * .4, s * .13, c1), 45) + circ(0, 0, s * .07, base)) + rect(.4, .4, s - .8, s - .8, 'none', stroke='#C9B690', sw=.8, o=.7))
def subway(a, w=32, h=16, c=CRM, g_='#D8C7A4'): return a.tile(w, h * 2, rect(0, 0, w, h * 2, g_) + ''.join(rect(x + .8, y + .8, w - 1.6, h - 1.6, a.lin('#FFFBF0', c), 1.5) for x, y in ((0, 0), (-w / 2, h), (w / 2, h))))
def tomato(a, r=20): return shadow(r * .9, r * .18, .28) + ell(0, -r * .86, r, r * .88, a.rad('#FF7A55', '#D9412B', '#9E2415', cx=.36, cy=.3, r=.85)) + ell(-r * .4, -r * 1.25, r * .2, r * .12, '#fff', o=.6, t=f'rotate(-30 {R(-r*.4)} {R(-r*1.25)})') + at(0, -r * 1.62, ring(5, 0, petal(r * .55, r * .13, '#5E7A2E'), 20)) + line(f'M0 {-r*1.62}q2 {-r*.2} 5 {-r*.3}', '#5E7A2E', r * .12)
def oliv(a, r=8, c=('#A9B455', '#5E6B26')): return a.sym(ell(0, 0, r, r * .8, a.rad(c[0], c[1], cx=.35, cy=.3, r=.85)) + circ(r * .55, 0, r * .24, TOM) + ell(-r * .35, -r * .3, r * .22, r * .12, '#fff', o=.6))
def coriander(a, s=12): return a.sym(line(f'M0 0Q2 {-s*.6} 0 {-s}', '#4F7A2E', 1.3) + ''.join(circ(x * s, y * s, s * .24, c) for x, y, c in ((0, -1.1, '#6FA03E'), (-.3, -.86, '#4F7A2E'), (.3, -.9, '#5E8E36'), (-.16, -1.24, '#5E8E36'), (.2, -1.2, '#4F7A2E'))))
def plate(a, w): return ell(0, 5, w * 1.02, w * .33, '#3a1a08', o=.28) + ell(0, 1, w, w * .32, '#D9CBB0') + ell(0, -2, w, w * .32, a.lin('#FFFFFF', '#F3E7CF')) + ell(0, -2, w * .92, w * .285, 'none', stroke=OLI, sw=1.6) + ell(0, -1, w * .72, w * .215, a.lin('#EADDC2', '#FFFDF6'))
def naan(a, l=44): r = a.rng; return path(f'M0 0C{-l*.5} {-l*.02} {-l*.42} {-l*.5} 0 {-l}C{l*.36} {-l*.56} {l*.5} {-l*.04} 0 0Z', a.rad('#FCE6B8', '#EFC47C', '#C98B45', r=.65), stroke='#B87B3A', sw=.8) + ''.join(ell(x * l, y * l, l * q, l * q * .7, '#8E5526', o=.65) for x, y, q in ((-.1, -.25, .06), (.12, -.4, .05), (.02, -.62, .045), (-.16, -.46, .035), (.17, -.18, .04), (.0, -.1, .03)))
def katori(a, w, fill, cream=True): return path(f'M{-w} {-w*.62}C{-w*.9} {w*.06} {-w*.5} {w*.12} 0 {w*.12}C{w*.5} {w*.12} {w*.9} {w*.06} {w} {-w*.62}Z', a.lin('#7A3414', '#F2A06A', '#B5562C', '#7A3414', a=0)) + ell(0, -w * .62, w, w * .3, '#F6B98A') + ell(0, -w * .6, w * .88, w * .24, a.rad(fill[0], fill[1])) + (line(f'M{-w*.4} {-w*.62}Q{-w*.1} {-w*.78} {w*.24} {-w*.64}T{-w*.1} {-w*.5}', '#FFF6E4', 2.6, o=.95) if cream else '') + at(w * .38, -w * .54, coriander(a, w * .4))
def tikka(a, l=100):   # a skewer of paneer, tomato and capsicum, left to right from (0,0)
    o = line(f'M-14 0H{l+16}', '#8592A0', 2.4) + circ(-16, 0, 3.4, 'none', stroke='#8592A0', sw=2); x = 4
    for i, k in enumerate('PTPGPTP'):
        w = 14 if k == 'P' else 7; o += rect(x, -8, w, 16, a.lin('#FFB45E', '#E0702A') if k == 'P' else a.lin('#E5482F', '#A8291A') if k == 'T' else a.lin('#8FAE46', '#54752A'), 3) + (line(f'M{x+3} -7l4 13M{x+8} -7l3 11', '#5B260D', 1.8, o=.75) if k == 'P' else ''); x += w + 1.4
    return o
def dish(a, k, w=56):
    if k == 'dal': return plate(a, w) + at(w * .42, 3, naan(a, w * .92), r=62, s=1) .replace('scale(1)', '') + at(-w * .22, -w * .02, katori(a, w * .42, ('#8A3A1C', '#4A1A0C'))) + at(w * .36, 5, coriander(a, 10))
    if k == 'tikka': return plate(a, w) + at(-w * .56, -13, tikka(a, 76), s=w / 62) + at(-w * .6, -2, tikka(a, 76), s=w / 62) + at(w * .52, 2, path('M-11 0A11 11 0 0 1 11 0Z', '#C6D85A') + path('M-8 -1.500A8 8 0 0 1 8 -1.500Z', '#EEF5B8'), r=-8) + at(-w * .1, 11, coriander(a, 11)) + at(w * .1, 12, oliv(a, 4.5)) + at(w * .22, 11, oliv(a, 4.5))
    return plate(a, w) + ''.join(at(x * w, 2, naan(a, w * .86), r=r) for x, r in ((-.06, -52), (.08, 50), (0, -16), (.04, 18))) + path(f'M{-w*.52} {-w*.04}Q0 {w*.3} {w*.52} {-w*.04}L{w*.42} {w*.12}Q0 {w*.3} {-w*.42} {w*.12}Z', a.lin('#FFF', '#E9D9BC')) + line(f'M{-w*.48} {w*.02}Q0 {w*.3} {w*.48} {w*.02}', TOM, 2, dash='5 4')
def steam(): return ''.join(line(f'M{x} -22q-7 -12 0 -22t0 -22', '#FFF8EA', 3.4, o=.5) for x in (-16, 2, 20))
def callbell(a, w=62):
    m = a.lin('#8A5A12', '#FFE9A8', '#D9A441', '#7A4C0E', a=0); return ell(0, 3, w * .66, w * .14, '#3a1a08', o=.4) + rect(-w * .56, -9, w * 1.12, 11, a.lin('#4A3A34', '#1F1512'), 4) + path(f'M{-w*.48} -9C{-w*.48} {-w*.72} {w*.48} {-w*.72} {w*.48} -9Z', m) + rect(-w * .52, -13, w * 1.04, 5, m, 2) + path(f'M{-w*.3} -20C{-w*.28} {-w*.44} {-w*.12} {-w*.52} {-w*.04} {-w*.54}', 'none', stroke='#fff', sw=2.6, o=.8, cap='round')
def knob(a, w=62): return rect(-3, -w * .74, 6, 14, '#8A5A12') + ell(0, -w * .76, 9, 4.5, a.lin('#FFE9A8', '#B8791F'))
def pan(a, r=26): return line('M0 0V16', '#5B3A1C', 5) + circ(0, 2, 4, 'none', stroke='#3b2a1c', sw=2) + circ(0, 16 + r, r, a.lin('#F2A06A', '#B5562C', '#7A3414', a=40)) + circ(0, 16 + r, r * .82, a.rad('#E88B55', '#9A4520', cx=.4, cy=.35, r=.8)) + path(f'M{-r*.55} {16+r*.7}A{r*.66} {r*.66} 0 0 1 {r*.1} {16+r*.36}', stroke='#FFD9B8', sw=2.4, o=.8, cap='round')
def ladle(a, l=64): return line(f'M0 0V{l}', '#B9BEC6', 3.4) + circ(0, 2, 3.5, 'none', stroke='#B9BEC6', sw=2) + path(f'M-11 {l}H11Q10 {l+14} 0 {l+14}T-11 {l}Z', a.lin('#F4F6FA', '#8592A0'))
OPEN = 'M-47 -4A15 15 0 1 1 -77 -4A15 15 0 1 1 -47 -4M-34 -19V28M-34 -4A15 15 0 1 1 -4 -4A15 15 0 1 1 -34 -4M12 -4H41A14.500 15 0 1 0 36 7M56 11V-19M56 -5Q58 -19 69 -19Q80 -19 80 -5V11'
def neon(a):
    def t(c, w, **k): return path(OPEN, stroke=c, sw=w, cap='round', join='round', **k)
    cap = lambda c, w, **k: rect(-104, -39, 210, 82, 'none', 41, stroke=c, sw=w, **k)
    return rect(-112, -47, 226, 98, '#26140E', 49) + rect(-112, -47, 226, 98, 'none', 49, stroke='#5B3A2A', sw=2) + cap('#5A6130', 4) + t('#7A4438', 5) + g('neon', at(0, 0, f'<g transform="scale(1 .6)">{glow(a, 190, "#FF6A4A", .6)}</g>') + cap('#B9E05A', 11, o=.25) + cap('#E9FFB0', 4) + t('#FF5A3A', 15, o=.32) + t('#FF7A5A', 7) + t('#FFF0E4', 2.8))
def tandoor(a, w=170, h=132):   # tiled block with the clay mouth, stands on (0,0)
    r = a.rng; o = rect(-w / 2, -h, w, h, cement(a, 34, '#F7E7C4')) + rect(-w / 2, -h, w, h, a.lin(('#3a1a08', 0, .28), ('#3a1a08', .5, 0), ('#3a1a08', 1, .3), a=0)) + rect(-w / 2 - 6, -h - 8, w + 12, 12, a.lin('#D9CBB0', '#A8957A'), 2)
    o += ell(0, -h - 8, w * .4, w * .1, '#6B2E14') + ell(0, -h - 12, w * .39, w * .098, a.lin('#D98A55', '#A8522A')) + ell(0, -h - 12, w * .3, w * .068, a.rad('#FFD36B', '#F0702A', '#7A1F0C'))
    fl = ''.join(at(x, -h - 9, flame(z), s=1) for x, z in ((-34, 44), (33, 48), (-15, 74), (17, 66), (0, 92)))
    o += g('fire', at(0, -h - 30, glow(a, 104, '#FFB04A', .8)), fl) + ''.join(at(x, -h - 6, at(-108, 0, tikka(a, 76), s=1.04), r=q) for x, q in ((-22, 68), (24, 112)))
    return o + path(f'M{-w*.3} {-h-12}A{w*.3} {w*.068} 0 0 0 {w*.3} {-h-12}L{w*.39} {-h-12}A{w*.39} {w*.098} 0 0 1 {-w*.39} {-h-12}Z', a.lin('#D98A55', '#8E3F1C'))
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 310, a.lin('#343C1A', '#4C5628')), rect(0, 0, 400, 310, a.tile(70, 70, path('M8 30q12 -8 24 0M40 58q9 -6 20 0', stroke='#A9B455', sw=1, o=.16))))
    a.add(rect(0, 306, 400, 250, subway(a)), rect(0, 300, 400, 8, a.lin('#F2A06A', '#8E3F1C')), rect(0, 306, 400, 250, a.lin(('#3a1a08', 0, .25), ('#3a1a08', .4, 0))))
    a.add(at(200, 252, neon(a)))
    a.add(rect(8, 322, 116, 4, '#8592A0', 2), rect(276, 322, 116, 4, '#8592A0', 2), at(36, 322, pan(a, 25)), at(88, 322, pan(a, 19)), at(118, 322, ladle(a, 46)), at(364, 322, pan(a, 25)), at(312, 322, pan(a, 19)), at(284, 322, ladle(a, 46)))
    # back counter with tandoor and mise en place
    a.add(at(200, 556, tandoor(a, 168, 118)), rect(0, 500, 108, 60, a.lin('#B9793F', '#7A4A20')), rect(0, 494, 110, 9, '#D9A05E', 2), rect(292, 500, 108, 60, a.lin('#B9793F', '#7A4A20')), rect(290, 494, 110, 9, '#D9A05E', 2))
    a.add(at(30, 495, tomato(a, 16)), at(64, 495, tomato(a, 14)), at(47, 474, tomato(a, 14)), at(92, 495, rect(-10, -34, 20, 34, a.lin('#A9B455', '#5E6B26', a=0), 4) + rect(-4, -48, 8, 16, '#7A8436', 2) + rect(-4.500, -53, 9, 7, '#C98B45', 1) + rect(-10, -25, 20, 13, CRM) + oliv(a, 4)))
    a.add(at(346, 495, ''.join(ell(0, -3 - i * 5, 28, 5, a.lin('#fff', '#D9CBB0')) for i in range(8))), at(388, 495, path('M-13 -20H13L10 0H-10Z', TOM) + ''.join(at(x, -18, coriander(a, 24), r=x * 2.4) for x in (-9, -3, 3, 9))), at(306, 495, rect(-8, -20, 16, 20, '#EAF1F2', 3, o=.8) + rect(-6.500, -13, 13, 12, '#D9412B', 2) + rect(-8, -24, 16, 5, '#8592A0', 1)))
    a.add(g('warm', rect(0, 306, 400, 250, a.rad(('#FFB04A', 0, .5), ('#FFB04A', 1, 0), cy=.45, r=.7))), g('dim', rect(0, 0, 400, 556, a.lin(('#1d120a', 0, 0), ('#1d120a', .35, .3), ('#1d120a', 1, .34)))))
    # the pass
    a.add(path('M0 548H400V648H0Z', a.lin('#E9DAB8', '#FFF9EA', '#F1E2C2')), *(path(d, stroke='#D3BE94', sw=1.2, o=.6) for d in ('M10 566Q90 588 150 570T300 610', 'M250 556Q320 586 400 572', 'M0 624Q70 604 130 632')), rect(0, 544, 400, 5, '#8592A0'), rect(0, 646, 400, 14, a.lin('#FFF9EA', '#CDB88C')), rect(0, 660, 400, 160, cement(a, 40, CRM, TOM, OLI)), rect(0, 660, 400, 160, a.lin(('#3a1a08', 0, .34), ('#3a1a08', .18, .04), ('#3a1a08', 1, .3))))
    for c, k, x, y, w in (('pc', 'tikka', 200, 578, 60), ('pl', 'dal', 74, 606, 60), ('pr', 'naan', 326, 606, 60)): a.add(g(c, at(x, y, dish(a, k, w))), g('steam', at(x - (10 if k == 'dal' else 0), y, steam())))
    a.add(g('bell', at(200, 648, callbell(a, 66))), g('knob', at(200, 648, knob(a, 66))), g('ding', at(200, 616, ''.join(line(f'M{s*44} {y}Q{s*(50+abs(y)*.1)} {y-7} {s*46} {y-15}M{s*55} {y+4}Q{s*63} {y-7} {s*57} {y-20}', TOM, 3) for s in (-1, 1) for y in (-6,)))))
    a.save(OUT + 'scene.svg')
def frame(name, W, H, t):   # a table seen from above its edge: tiles all round, food at the foot, tomatoes on the vine above
    a = Art(W, H); BG = '#FFF6E6'; a.add(rect(0, 0, W, H, BG)); z = t; nx, ny = round(W / z), round(H / z); sx, sy = W / nx, H / ny
    T = a.sym(rect(0, 0, z, z, cement(a, z)));
    for i in range(nx):
        for j in range(ny):
            if i in (0, nx - 1) or j in (0, ny - 1): a.add(f'<g transform="translate({i*sx:.1f} {j*sy:.1f}) scale({sx/z:.3f} {sy/z:.3f})">{T}</g>')
    a.add(rect(sx + 3, sy + 3, W - 2 * sx - 6, H - 2 * sy - 6, 'none', stroke=TOMD, sw=2), rect(sx + 8, sy + 8, W - 2 * sx - 16, H - 2 * sy - 16, 'none', stroke=OLI, sw=1))
    def vine(l, n): return line(f'M0 0Q{l*.5} {l*.16} {l} 0', '#5E7A2E', 3) + ''.join(at(l * (i + .5) / n, 6 + 22 * (1 - abs(i - n / 2 + .5) / n), tomato(a, 11 + (i % 2) * 3) ) for i in range(n)) + ''.join(at(l * q, l * .06, leaf(24, 8, '#7A9A3E', '#4F6B26'), r=r) for q, r in ((.1, 150), (.5, 200), (.92, 160)))
    if W < 500:
        a.add(at(200, H - 62, dish(a, 'tikka', 84)), at(92, H - 46, tomato(a, 22)), at(62, H - 38, tomato(a, 17)), at(306, H - 44, at(0, 0, katori(a, 34, ('#8A3A1C', '#4A1A0C')))), at(346, H - 34, oliv(a, 10)), at(328, H - 28, oliv(a, 9)), at(126, H - 32, oliv(a, 9)))
        a.add(at(150, 62, callbell(a, 58), s=1) .replace('translate(150 62)', 'translate(200 104)'), at(200, 104, knob(a, 58)))
    else:
        a.add(at(290, H - 150, dish(a, 'dal', 190)), at(W - 290, H - 150, dish(a, 'naan', 180)), at(128, H - 86, tomato(a, 44)), at(196, H - 72, tomato(a, 34)), at(W - 124, H - 84, tomato(a, 42)), *(at(x, y, oliv(a, 15)) for x, y in ((430, H - 86), (464, H - 76), (W - 470, H - 82), (W - 186, H - 82))))
        a.add(at(W / 2, H - 70, callbell(a, 112)), at(W / 2, H - 70, knob(a, 112)), at(120, 96, vine(330, 8)), at(W - 450, 96, vine(330, 8)))
    s = a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); s = re.sub(r'(?<=[\d ,(\-"MLCQSAZa-z])(-?\d+\.\d\d)\d+', r'\1', s); open(OUT + name, 'w').write(s); print(name, len(s) // 1024, 'KB')
scene(); frame('cover.svg', 400, 820, 30); frame('wide.svg', 1440, 900, 50)
a = Art(240, 40); a.add(line('M6 28H92M148 28H234', OLI, 1.8), at(120, 35, tomato(a, 14)), *(at(x, 28, oliv(a, 6.5)) for x in (84, 156)), at(96, 26, leaf(17, 5, '#7A9A3E', '#4F6B26'), r=-60), at(144, 26, leaf(17, 5, '#7A9A3E', '#4F6B26'), r=60)); a.save(OUT + 'divider.svg')
