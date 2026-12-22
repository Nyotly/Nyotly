"""Annaprashan, Bengali mukhe bhaat (annaprashan-001): on a red oxide floor each object of the tray game blooms into white alpona, then the silver spoon lifts the first payesh."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/annaprashan-001/assets/')
RED, DK, W, SV = '#B5121B', '#7E0A12', '#FFFDF8', ('#7F8792', '#FFFFFF', '#C6CCD5', '#8E96A2')
def kolka(l, c=W, w=2):   # a paisley (kolka) with a curl, growing up from (0,0)
    return line(f'M0 0C{-l*.44} {-l*.2} {-l*.38} {-l*.78} {l*.08} {-l*.9}C{l*.34} {-l*.96} {l*.4} {-l*.66} {l*.18} {-l*.64}M0 0C{l*.3} {-l*.12} {l*.34} {-l*.4} {l*.12} {-l*.5}', c, w) + ''.join(circ(x * l, y * l, w * .75, c) for x, y in ((-.06, -.2), (-.12, -.38), (-.08, -.56)))
def dhan(l, c=W): return line(f'M0 0V{-l}', c, 1.5) + ''.join(at(0, -l * (.2 + .13 * i), petal(l * .24, l * .075, c), r=s * 42) for i in range(6) for s in (-1, 1)) + at(0, -l, petal(l * .22, l * .07, c))   # ear of paddy
def alpona(a, r, n=12, big=True, c=W):   # round alpona, seen from above
    o = circ(0, 0, r * .42, 'none', stroke=c, sw=2.2) + circ(0, 0, r * .48, 'none', stroke=c, sw=1.2) + ring(n, r * .5, path(f'M{-r*.12} 0Q{-r*.13} {-r*.2} 0 {-r*.26}Q{r*.13} {-r*.2} {r*.12} 0Z', c)) + ring(n, r * .5, circ(0, -r * .1, r * .03, RED)) + ring(n, r * .82, circ(0, 0, r * .026, c), 180 / n)
    if big: o += ring(n, r * .8, a.sym(kolka(r * .24, c, 1.7))) + ring(n, r * 1.05, circ(0, 0, 2.2, c), 180 / n)
    return o
def disc(a, r): return ell(0, 5, r, r * .36, '#4A060B', o=.3) + ell(0, 0, r, r * .36, a.lin(*SV, a=0)) + ell(0, -2, r * .9, r * .31, a.rad('#FFFFFF', '#C9CFD8', '#A9B0BB', r=.7)) + ell(0, -2, r * .84, r * .285, 'none', stroke='#8E96A2', sw=.8)
def bati(a, w):   # silver bowl of payesh with raisins and a bay leaf
    return shadow(w * .4, w * .08) + path(f'M{-w*.5} {-w*.44}Q{-w*.46} {-w*.06} {-w*.16} 0H{w*.16}Q{w*.46} {-w*.06} {w*.5} {-w*.44}Z', a.lin(*SV, a=0)) + line(f'M{-w*.44} {-w*.27}Q0 {-w*.12} {w*.44} {-w*.27}', '#8E96A2', 1) + ell(0, -w * .44, w * .5, w * .13, '#EEF1F5', stroke='#9AA2AE', sw=1) + ell(0, -w * .43, w * .43, w * .1, a.lin('#FFF6E0', '#F6DEB4')) + ''.join(ell(x * w, y * w, 2.6, 1.7, c) for x, y, c in ((-.26, -.44, '#8A3F1C'), (-.08, -.39, '#8A3F1C'), (.14, -.46, '#8A3F1C'), (.27, -.41, '#A9C46C'), (-.15, -.48, '#A9C46C'), (.04, -.45, '#FFFDF5'), (.2, -.4, '#FFFDF5'))) + at(-w * .04, -w * .43, leaf(w * .22, w * .045, '#7F9A4B', '#54702D'), r=70)
def spoon(a, l=96, full=True): return line(f'M0 0L{l*.66} {-l*.46}', '#7F8792', 5.4) + line(f'M0 -1L{l*.66} {-l*.47}', '#F4F6F9', 2.6) + circ(l * .68, -l * .475, 5, '#C6CCD5') + ell(-9, 5, 17, 10, a.lin(*SV, a=0), t='rotate(-34 -9 5)') + (path('M-24 12C-22 -4 -6 -12 6 -4C6 4 -10 18 -24 12Z', '#FFF3D6') + circ(-10, 2, 1.9, '#8A3F1C') if full else '')
def topor(a, h):   # the white shola-pith crown a Bengali baby boy wears
    f = a.lin('#D9D5CC', '#FFFFFF', '#F3F0E8', '#CFCBC0', a=0); w = h * .5
    o = path(f'M{-w*.5} 0C{-w*.44} {-h*.34} {-w*.2} {-h*.62} 0 {-h*.9}C{w*.2} {-h*.62} {w*.44} {-h*.34} {w*.5} 0Q0 {h*.09} {-w*.5} 0Z', f, stroke='#BDB8AC', sw=.8)
    for y, k in ((.14, .45), (.3, .37), (.46, .27), (.61, .17)): o += line(f'M{-w*k} {-h*y}Q0 {-h*(y-.06)} {w*k} {-h*y}', '#C9C4B8', 1) + ''.join(at(w * k * x * .86, -h * (y - .055 * (1 - x * x)) - 1, ring(6, 0, petal(h * .046, h * .02, W, stroke='#C9C4B8', sw=.4)) + circ(0, 0, h * .012, '#E8B02E')) for x in (-1, -.5, 0, .5, 1))
    o += path(f'M{-w*.54} {h*.005}Q0 {h*.12} {w*.54} {h*.005}V{-h*.075}Q0 {h*.03} {-w*.54} {-h*.075}Z', W, stroke='#BDB8AC', sw=.8) + ''.join(circ(w * .5 * x, h * (.045 * (1 - x * x) - .02) , h * .018, RED) for x in (-.84, -.56, -.28, 0, .28, .56, .84))
    o += circ(0, -h * .92, h * .05, W, stroke='#C9C4B8', sw=.6) + at(0, -h * .92, ring(9, h * .045, a.sym(petal(h * .05, h * .018, W, stroke='#C9C4B8', sw=.4))))
    for s in (-1, 1): o += line(f'M{s*w*.5} {h*.02}q{s*5} {h*.16} {s*1} {h*.3}', '#CFCBC0', 1.2) + ''.join(circ(s * (w * .5 + 3.4 - abs(i - 1.4)), h * (.09 + .075 * i), h * .024, W, stroke='#C9C4B8', sw=.5) for i in range(4)) + circ(s * (w * .5 + 1), h * .345, h * .032, RED)
    return o
def kadam(a, r): return a.sym(circ(0, 0, r, '#F1EEE6') + ring(18, r * .72, petal(r * .42, r * .1, W, stroke='#D2CDC1', sw=.4)) + ring(11, r * .3, petal(r * .4, r * .1, W, stroke='#D2CDC1', sw=.4)) + circ(0, 0, r * .16, '#E8B02E'))
def piri(a): return ell(0, 9, 104, 24, '#4A060B', o=.35) + path('M-92 -12H92L102 6H-102Z', a.lin('#9A5A2B', '#7A4018')) + rect(-102, 6, 204, 9, '#5C2D10', 2) + line('M-78 -3H78', W, 1.6, dash='.1 7') + ''.join(at(x, 2, kolka(11, W, 1.2), r=r) for x, r in ((-88, 60), (88, -60)))
def boi(): return path('M-34 6L-6 -22L36 -8L8 22Z', '#1F6E6A') + path('M-34 6L8 22V30L-34 14Z', '#FFFDF2', stroke='#C9C4B8', sw=.6) + path('M8 22L36 -8V0L8 30Z', '#E9E3D3') + path('M-34 14L8 30V33L-34 17Z', '#174F4C') + line('M-20 5L-4 -11L24 -2', '#F2C14E', 1.6) + '<text transform="matrix(.94 .34 -.62 .66 -3 9)" font-family="Atma,Noto Sans Bengali,Hind Siliguri,sans-serif" font-weight="600" font-size="21" text-anchor="middle" fill="#FFF3D0">অ</text>'
def kolom(a): return line('M-34 14L24 -16', '#1B2F5B', 9) + line('M-32 11L22 -17', '#5877B8', 2) + path('M-3.5 -7.6L1.8 -10.8L7 -1.8L1.7 1.4Z', '#E9C15A') + path('M24 -20L40 -24L28 -11Z', '#D9DEE6', stroke='#7F8792', sw=.8) + line('M30 -18L39 -23.6', '#1B2F5B', 1)
def mati(a): return path('M-30 -6Q-28 14 -12 16H12Q28 14 30 -6Z', a.lin('#C96F3C', '#8C3F1A')) + ell(0, -6, 30, 9, '#8C3F1A') + path('M-26 -7Q-10 -25 2 -22Q18 -22 26 -7Q0 4 -26 -7Z', a.rad('#8A6242', '#52341F', cx=.4, cy=.2, r=.9)) + ''.join(circ(x, y, 1.5, '#B98C64') for x, y in ((-10, -13), (4, -17), (12, -10), (-2, -8))) + at(6, -20, line('M0 0V-9', '#4E9A4A', 1.8) + at(0, -9, leaf(10, 4, '#77B255', '#3E8E41'), r=-48) + at(0, -9, leaf(10, 4, '#77B255', '#3E8E41'), r=48))
def taka(a): c = lambda: ell(0, 4, 21, 13, '#7F8792') + ell(0, 0, 21, 13, a.lin(*SV, a=20)) + ell(0, 0, 16.5, 10, 'none', stroke='#8E96A2', sw=1) ; return at(-10, 9, c()) + at(12, 5, c()) + at(0, -8, c() + at(0, 5, dhan(11, '#7F8792')))
def scene():
    a = Art(seed=4); a.add(rect(0, 0, 400, 400, a.lin('#FFFFFF', '#F4F2EE', '#E6E3DD')), at(200, 170, glow(a, 220, '#FFFFFF', 1)))
    # lal-paar cotton curtains and shola kadam garlands
    for s, x0 in ((1, 0), (-1, 400)): a.add(f'<g transform="translate({x0} 0) scale({s} 1)">' + path('M0 0H54Q46 160 58 318Q28 326 0 318Z', a.lin('#E3E0DA', '#FFFFFF', '#EDEAE4', '#FFFFFF', '#D8D4CC', a=0)) + path('M54 0Q46 160 58 318L44 321Q32 160 41 0Z', RED) + line('M35 0Q26 160 38 321', RED, 1.6) + '</g>')
    a.add(*(at(x, 0, line(f'M0 0V{l}', '#CFCBC0', 1) + ''.join(at(0, y, kadam(a, 6.5 if y < l - 8 else 9)) for y in range(10, l + 1, 15)) + at(0, l + 14, petal(-13, 4, RED))) for x, l in ((82, 40), (112, 25), (142, 25), (258, 25), (288, 25), (318, 40))))
    a.add(rect(0, 334, 400, 20, '#D9D4CB'), rect(0, 350, 400, 5, DK))
    # red oxide floor with a polished sheen
    a.add(rect(0, 354, 400, 466, a.lin('#C41D22', '#B0121A', '#8C0C14')), ell(200, 420, 190, 100, a.rad(('#FF8A78', 0, .5), ('#FF8A78', .5, .18), ('#FF8A78', 1, 0))))
    a.add(''.join(line(f'M{x} 362q10 9 20 0', W, 1.8, o=.9) + circ(x + 10, 373, 1.7, W, o=.9) for x in range(0, 400, 20)))
    fl = lambda art: f'<g transform="scale(1 .42)">{art}</g>'
    a.add(at(200, 598, fl(circ(0, 0, 92, 'none', stroke=W, sw=2, so=.45) + circ(0, 0, 86, 'none', stroke=W, sw=1.2, so=.45))))
    a.add(g('grand', at(200, 598, fl(alpona(a, 128, 16)))))
    S = ((78, 512), (322, 512), (78, 678), (322, 678)); a.add(*(g(f'bloom w{i}', at(x, y + 8, fl(alpona(a, 60, 10)))) for i, (x, y) in enumerate(S)))
    a.add(at(200, 452, piri(a)), at(200, 443, path('M-58 -6Q-66 -26 -46 -24Q0 -32 46 -24Q66 -26 58 -6Q0 6 -58 -6Z', a.lin('#E0353C', '#9A0F18')) + ''.join(circ(x, -7, 2.4, '#F2C14E') for x in (-60, 60))), g('shine', at(200, 345, glow(a, 120, '#FFE9B0', .95))), g('topor', at(200, 420, topor(a, 148))))
    a.add(at(200, 606, disc(a, 84)), at(200, 604, bati(a, 78)), g('spoon', at(246, 590, spoon(a))))
    a.add(at(144, 604, line('M0 0q-3-9 3-15', '#4E9A4A', 1.6) + line('M4 1q0-9 7-13', '#6DB04E', 1.6)), at(150, 607, a.sym(ell(0, 0, 3, 1.5, '#E3B53E') + ell(5, 2, 3, 1.5, '#E3B53E') + ell(-4, 3, 3, 1.5, '#E3B53E'))))   # dhan-durba on the plate
    for i, ((x, y), art) in enumerate(zip(S, (boi(), kolom(a), mati(a), taka(a)))): a.add(f'<g data-tap="" class="it t{i}">' + at(x, y, circ(0, 0, 44, '#fff', fo=0) + ell(0, 17, 38, 8, '#4A060B', o=.35) + at(0, 0, art, s=1.08)) + '</g>')
    a.save(OUT + 'scene.svg')
def frame(w, h, name, u):   # alpona painted all round the red floor; the middle stays quiet
    a = Art(w, h, 6); a.add(rect(0, 0, w, h, a.rad('#C2171F', '#A80F18', '#8E0B14', r=.75)))
    k = a.sym(kolka(30 * u, W, 2)); m = 15 * u; o = []
    for i in (0, 5): o.append(rect(m + i * u, m + i * u, w - 2 * (m + i * u), h - 2 * (m + i * u), 'none', stroke=W, sw=2.6 if i else 1.2, rx=20 * u))
    nx, ny = round((w - 150 * u) / (30 * u)), round((h - 170 * u) / (30 * u))
    pet = a.sym(path(f'M{-9*u} 0Q{-10*u} {-14*u} 0 {-18*u}Q{10*u} {-14*u} {9*u} 0Z', W) + circ(0, -7 * u, 2.4 * u, RED) + circ(0, -23 * u, 1.7 * u, W))
    for i in range(nx + 1): x = 75 * u + (w - 150 * u) * i / nx; o += [at(x, m + 6 * u, pet, r=180), at(x, h - m - 6 * u, pet)]
    for i in range(ny + 1): y = 85 * u + (h - 170 * u) * i / ny; o += [at(m + 6 * u, y, pet, r=90), at(w - m - 6 * u, y, pet, r=270)]
    for x, y, r in ((0, 0, 135), (w, 0, 225), (0, h, 45), (w, h, 315)):   # corners: quarter alpona with ears of paddy
        o.append(at(x, y, circ(0, 0, 76 * u, '#A80F18') + circ(0, 0, 72 * u, 'none', stroke=W, sw=2.4) + circ(0, 0, 65 * u, 'none', stroke=W, sw=1.2) + ring(24, 41 * u, a.sym(kolka(21 * u, W, 1.7))) + circ(0, 0, 38 * u, 'none', stroke=W, sw=2) + ring(16, 20 * u, a.sym(petal(15 * u, 5 * u, W))) + circ(0, 0, 15 * u, W) + ring(24, 78 * u, circ(0, 0, 2 * u, W))) + at(x + math.sin(math.radians(r)) * 82 * u, y - math.cos(math.radians(r)) * 82 * u, at(0, 0, dhan(40 * u), r=0) + at(0, 0, dhan(30 * u), r=-34) + at(0, 0, dhan(30 * u), r=34), r=r))
    a.add(*o)
    t = 1.0 if h > w else 1.15; a.add(at(w / 2, 158 if h > w else 190, topor(a, 84 * t)))
    y = h - 78 if h > w else h - 92; a.add(at(w / 2, y, disc(a, 58 * t)), at(w / 2, y - 2, bati(a, 56 * t)), at(w / 2 + 36 * t, y - 16, spoon(a, 74 * t)))
    s = a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.svg = lambda: s; a.save(OUT + name)
scene(); frame(400, 820, 'cover.svg', 1); frame(1440, 900, 'wide.svg', 1.5)
a = Art(260, 44); a.add(*(at(130 + s * 34, 24, kolka(22, RED, 1.8), r=s * 72) for s in (-1, 1)), at(130, 24, alpona(a, 24, 10, False, RED)), line('M8 24H64M196 24H252', '#9AA2AE', 1.6), circ(70, 24, 2.4, RED), circ(190, 24, 2.4, RED)); a.save(OUT + 'divider.svg')
