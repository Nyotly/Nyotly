"""Makar Sankranti (makar-sankranti-001): the sun crosses from Dhanu into Makar over the Godavari ghats; til-gul is shared.
Everything is drawn like white print and thread on the black cloth people wear on this one day."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/makar-sankranti-001/assets/')
B, B2, W, OR, YE, CL = '#141014', '#231C22', '#F9F3E7', '#F26A1B', '#FFC247', '#FBF7EF'
def butti(a, s=30, o=.5): return a.tile(s, s * 2, at(s / 2, s / 2, circ(0, 0, 1.3, W, o=o)) + at(0, s * 1.5, circ(0, 0, 1.3, W, o=o)) + at(s, s * 1.5, circ(0, 0, 1.3, W, o=o)))
def border(a, y, w=400, h=22, bg=B, c=W, ac=OR):   # woven temple border
    n = 20; k = w / n; return rect(0, y, w, h, bg) + ''.join(path(f'M{i*k:.1f} {y+h-4}l{k/2} {-(h-9)}l{k/2} {h-9}Z', c if i % 2 else ac) + circ(i * k + k, y + 5.4, 1.5, c) for i in range(n)) + line(f'M0 {y+h-1.5}H{w}', c, 1.4) + line(f'M0 {y+1}H{w}', ac, 2)
def temple(a, h=120, c=W, f=B2):   # Nashik river temple as a white line drawing, stands on (0,0)
    w = h * .5; o = rect(-w * .62, -h * .3, w * 1.24, h * .3, f, stroke=c, sw=1.5)
    o += path(f'M{-w*.46} {-h*.3}C{-w*.42} {-h*.56} {-w*.24} {-h*.74} {-w*.1} {-h*.84}H{w*.1}C{w*.24} {-h*.74} {w*.42} {-h*.56} {w*.46} {-h*.3}Z', f, stroke=c, sw=1.6)
    for k in range(6): t = k / 6; hw = w * (.44 - .3 * t ** 1.25); o += line(f'M{-hw:.1f} {-h*(.36+.08*k):.1f}H{hw:.1f}', c, .9, o=.75)
    o += ''.join(line(f'M{x*w} {-h*.3}Q{x*w*.85} {-h*.62} {x*w*.24} {-h*.84}', c, .9, o=.8) for x in (-.26, -.09, .09, .26)) + ''.join(path(f'M{s*w*.62} {-h*.3}h{-s*w*.2}q0 {-h*.12} {-s*w*.1} {-h*.17}q{-s*w*.1} {h*.05} {-s*w*.1} {h*.17}', f, stroke=c, sw=1.2, t=f'translate({R(s*w*.12)} 0)') for s in (-1, 1))
    o += ell(0, -h * .865, w * .15, h * .024, OR) + path(f'M{-w*.05} {-h*.88}L0 {-h*.98}L{w*.05} {-h*.88}Z', YE) + line(f'M0 {-h*.96}V{-h*1.14}', c, 1.3) + g('msFlag', path(f'M0 {-h*1.14}L{h*.15} {-h*1.1}L0 {-h*1.05}Z', OR))
    return o + path(f'M{-w*.17} 0V{-h*.15}Q0 {-h*.28} {w*.17} {-h*.15}V0Z', OR, o=.9) + ''.join(path(f'M{x*w-3} {-h*.05}v{-h*.1}q3 -5 6 0v{h*.1}Z', c, o=.85) for x in (-.42, .42)) + line(f'M{-w*.66} {-h*.3}H{w*.66}', c, 2.2)
def ladoo(a, r=13):   # til-gul: sesame and jaggery
    rr = random.Random(3); o = circ(0, 0, r, a.rad('#E3A65A', '#B06F2C', '#6E3C12', cx=.36, cy=.3, r=.78))
    for i in range(34): q = r * .9 * math.sqrt((i + .5) / 34); x, y = pt(q, i * 137.5); o += ell(x, y, r * .125, r * .07, '#FFF4DA' if i % 4 else '#F1D9A6', t=f'rotate({rr.randint(0,180)} {R(x)} {R(y)})')
    return a.sym(o)
def parat(a, w=180): m = a.lin('#8A5A12', '#FFE79A', '#D9942B', '#FFE08A', '#8A5A12', a=0); return ell(0, 10, w * .5, w * .13, '#000', o=.22) + path(f'M{-w*.5} -6Q{-w*.44} {w*.13} 0 {w*.13}Q{w*.44} {w*.13} {w*.5} -6Z', m) + ell(0, -6, w * .5, w * .125, m) + ell(0, -5, w * .45, w * .105, '#7A4C0E') + ell(0, -3, w * .43, w * .095, '#B8791F')
def heap(a, r=13): L = ladoo(a, r); return ''.join(at(x * r, y * r, L) for x, y in ((-3.9, -.1), (-2, .35), (0, .5), (2, .35), (3.9, -.1), (-2.95, -1.2), (-1, -.95), (1, -.95), (2.95, -1.2), (-1.95, -2.35), (0, -2.35), (1.95, -2.35), (-.95, -3.6), (.95, -3.6), (0, -4.8)))
def dron(a, w=64): return ell(0, 3, w * .5, w * .12, '#000', o=.2) + path(f'M{-w*.5} {-w*.2}Q{-w*.34} {w*.12} 0 {w*.12}Q{w*.34} {w*.12} {w*.5} {-w*.2}Q0 {w*.02} {-w*.5} {-w*.2}Z', a.lin('#7BAA4A', '#3F6E2C')) + ell(0, -w * .2, w * .5, w * .13, '#2F5522') + ell(0, -w * .19, w * .44, w * .1, '#558A38') + line(f'M{-w*.36} {-w*.04}Q0 {w*.12} {w*.36} {-w*.04}', '#BFD98A', 1.1, o=.8)
def sugad(a, h=92, flip=1):   # small clay pot filled with the new harvest: cane, carrot, green chana, ber, wheat
    o = ''
    for x, r_, l in ((-9, -16, 78), (3, 3, 88), (13, 17, 74)): o += at(x * flip, -46, rect(-4, -l * .72, 8, l * .72, a.lin('#6B2A4A', '#A8527A', '#6B2A4A', a=0), 2) + ''.join(rect(-4.6, -l * .72 * k, 9.2, 2.2, '#F3D9A8') for k in (.3, .62)) + ell(0, -l * .72, 4, 1.8, '#F6EBC8'), r=r_ * flip)
    for x, r_ in ((-19, -40), (21, 38)): o += at(x * flip, -44, path('M-6 0C-6 -14 -3 -26 0 -34C3 -26 6 -14 6 0Z', a.lin('#FF9A4A', '#E4571B')) + ''.join(line(f'M0 -34Q{q} -46 {q*1.6} -52', '#4E9A4A', 2) for q in (-6, 0, 6)) + line('M-4 -12h4M0 -20h3', '#B93E0E', 1), r=r_ * flip + 0)
    for x, r_ in ((-24, -66), (27, 62)): o += at(x * flip * .8, -44, line('M0 0Q2 -16 0 -28', '#8FA83A', 1.6) + ''.join(ell(s * 3.4, -14 - i * 5, 2.4, 4.6, '#E8B84A', t=f'rotate({s*26} {s*3.4} {-14-i*5})') for i in range(5) for s in (-1, 1)), r=r_ * flip)
    o += at(0, 0, matki(a, 66, ('#C9602E', '#6E2810')))
    o += ''.join(circ(x, -50 - y, 5, c) + circ(x - 1.6, -51.6 - y, 1.3, '#fff', o=.6) for x, y, c in ((-13, 1, '#A8321A'), (-4, 3, '#7FA83A'), (5, 2, '#C9571F'), (13, 1, '#7FA83A')))
    return o + line('M-6 -40V-30M0 -42V-30M6 -40V-30', YE, 2.4) + circ(0, -24, 3, '#C4211F')
def arc(r, a1, a2): (x1, y1), (x2, y2) = pt(r, a1), pt(r, a2); return f'M{x1:.1f} {y1:.1f}A{r} {r} 0 0 1 {x2:.1f} {y2:.1f}'
def dial(a, R1=96, R2=134):   # half of the zodiac wheel; Makar stands at the top
    o = path(arc(R2, 180, 360) + 'Z', B2, stroke=W, sw=1.8) + path(arc(R1, 180, 360), stroke=W, sw=1.4) + path(arc(R2 + 28, 180, 360), stroke=W, sw=1.2, dash='1 7')
    o += ''.join(line('M%.1f %.1fL%.1f %.1f' % (*pt(R1, d), *pt(R2, d)), W, 1.4) for d in (216, 252, 288, 324)) + ''.join(circ(*pt(R1 - 7, 180 + i * 6), 1.2, W, o=.8) for i in range(1, 30))
    f = 'font-family="Tiro Devanagari Hindi,Noto Serif Devanagari,Noto Sans Devanagari,serif" text-anchor="middle"'
    hot = g('hot', path(arc(R2, 252, 288) + ' L%.1f %.1f' % pt(R1, 288) + f'A{R1} {R1} 0 0 0 %.1f %.1fZ' % pt(R1, 252), OR), f'<text {f} x="0" y="{-(R1+R2)/2+6}" font-size="20" fill="{B}">मकर</text>')
    for d, t in ((198, 'मीन'), (234, 'कुंभ'), (270, 'मकर'), (306, 'धनु'), (342, 'वृश्चिक')): x, y = pt((R1 + R2) / 2 - 5, d); o += f'<text {f} transform="translate({x:.1f} {y:.1f}) rotate({d-270})" font-size="{15 if len(t)>5 else 18}" fill="{W}">{t}</text>'
    return o + hot
def suraj(a, r=29, rays=16): return glow(a, r * 2.5, OR, .55) + g('rays', ring(rays, r * 1.2, path(f'M{-r*.1} 0L0 {-r*.36}L{r*.1} 0Z', YE))) + circ(0, 0, r, a.rad('#FFE08A', '#FF9A2B', '#F26A1B', cx=.42, cy=.38, r=.7)) + circ(0, 0, r * .74, 'none', stroke='#FFF3C4', sw=1.4, dash='.1 4.600', cap='round')
def river(a, y0, y1, seed=2):
    r = random.Random(seed); o = rect(0, y0, 400, y1 - y0, a.lin('#1B161C', '#0E0B0E')); y = y0 + 9
    while y < y1 - 4:
        x = r.uniform(-20, 10); l = 16 + (y - y0) * .28; d = ''
        while x < 400: d += f'M{x:.0f} {y:.0f}q{l*.25:.1f} {-l*.16:.1f} {l*.5:.1f} 0t{l*.5:.1f} 0'; x += l * r.uniform(1.3, 2.4)
        o += line(d, W, 1 + (y - y0) * .006, o=.5); y += 9 + (y - y0) * .06
    return o
def ghat(a, y):   # the town along the river: steps, small shrines, umbrellas, two boats
    o = ''
    for x, h in ((8, 74), (40, 104), (360, 104), (392, 74)): o += at(x, y - 10, temple(a, h))
    o += at(200, y - 10, temple(a, 74))
    for i in range(3): o += rect(-6, y - 10 + i * 6, 412, 6, B2, stroke=W, sw=1.1)
    for x in (150, 250): o += at(x, y - 10, line('M0 0V-26', W, 1.6) + path('M-17 -20Q0 -40 17 -20Q12.700 -24 8.500 -20Q4 -24 0 -20Q-4 -24 -8.500 -20Q-12.700 -24 -17 -20Z', OR, stroke=W, sw=1))
    return o
def boat(c=W): return path('M-24 -5Q0 3 26 -8Q20 6 8 7H-10Q-20 5 -24 -5Z', B2, stroke=c, sw=1.4) + line('M-4 0V-20M-4 -20L14 -4', c, 1.2) + path('M-3 -19L12 -5L-3 -3Z', OR)
def scene(a):
    a.add(rect(0, 0, 400, 820, B), rect(0, 0, 400, 480, butti(a)), rect(0, 0, 400, 300, a.lin((B, 0, .92), (B, .72, .85), (B, 1, 0))))
    C = (200, 466)
    a.add(at(*C, dial(a)))
    a.add(at(*C, g('daylight', path(arc(95, 180, 360) + 'Z', a.rad((OR, 0, .95), (YE, .55, .55), (OR, 1, .05), cy=1, r=1)))))
    a.add(ghat(a, 476), river(a, 494, 596))
    a.add(g('glint', ''.join(rect(200 - w, 500 + i * 11, w * 2, 3.4, OR if i % 2 else YE, 2) for i, w in enumerate((46, 34, 40, 26, 32, 20, 26, 14)))), at(92, 548, boat()), at(318, 530, boat(), sx=-1))
    a.add(at(*C, g('orbit', circ(0, 0, 200, '#fff', fo=0), at(0, -166, g('suraj', suraj(a))))))
    a.add(rect(0, 594, 400, 230, a.lin('#FFFDF8', '#EFE5D2')), rect(0, 614, 400, 210, a.tile(26, 26, circ(13, 13, 1.2, B, o=.2))), border(a, 592))
    a.add(at(56, 706, sugad(a)), at(344, 706, sugad(a, flip=-1)))
    for i, x in enumerate((128, 200, 272)): a.add(at(x, 722 - (6 if i != 1 else 0), dron(a, 62)))
    a.add(at(200, 668, parat(a, 176)), at(200, 660, heap(a, 13)))
    a.add(*(at(200 + dx, 660 + dy, g(f'lad t{i}', ladoo(a, 13))) for i, (dx, dy) in enumerate(((-38, -16), (0, -62), (38, -16)))))
def halwa(a, w, drop, n, r=4.4):   # a necklace of sugar beads (halwyache dagine), hung from (-w,0) to (w,0)
    bead = a.sym(circ(0, 0, r, a.rad('#FFFFFF', '#F3E9DA', '#CDBFAE', cx=.36, cy=.3, r=.8)) + ''.join(circ(*pt(r, k * 45), r * .24, '#fff') for k in range(8)))
    P = lambda t: (-w + 2 * w * t, drop * (1 - (2 * t - 1) ** 2) ** .8); o = line('M' + 'L'.join('%.1f %.1f' % P(i / 40) for i in range(41)), YE, 1)
    for i in range(n + 1):
        x, y = P(i / n); o += at(x, y, bead)
        if i % 4 == 2: o += at(x, y + r * 1.7, ''.join(at(*pt(r * 1.15, k * 72 - 90), bead, s=.7) for k in range(5)) + circ(0, 0, r * .55, OR))
    return o
def cover(a):   # sugar-bead jewellery on black cloth, and the brass plate ready to share
    a.add(rect(0, 0, 400, 480, B), rect(0, 0, 400, 480, butti(a, 30, .42)), at(200, 236, glow(a, 210, OR, .5)))
    a.add(at(200, -8, halwa(a, 176, 184, 44)), at(200, -8, halwa(a, 128, 130, 32)))
    a.add(at(200, 178, circ(0, 0, 33, B2, stroke=YE, sw=1.4) + ring(14, 27, circ(0, 0, 3.6, W)) + ring(8, 15, circ(0, 0, 3.4, '#FFE0B0')) + circ(0, 0, 8, OR) + ''.join(at(x, 38, line('M0 0V9', YE, 1) + circ(0, 13, 4, W)) for x in (-16, 0, 16))))
    a.add(rect(0, 352, 400, 130, a.lin('#FFFDF8', '#EFE5D2')), border(a, 340, h=24))
    a.add(at(66, 412, sugad(a), s=1.12), at(334, 412, sugad(a, flip=-1), s=1.12), at(200, 396, parat(a, 176)), at(200, 388, heap(a, 13.5)))
a = Art(400, 820, 4); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480, 9); cover(a); a.save(OUT + 'cover.svg')
a = Art(260, 36); a.add(line('M8 18H252', B, 1), *(circ(130 + s * (34 + i * 13), 18, 4.4, '#fff', stroke=B, sw=1.2) for s in (-1, 1) for i in range(6)), *(at(130 + s * 108, 18, path('M0 -6L6 0L0 6L-6 0Z', OR)) for s in (-1, 1)), at(130, 18, ladoo(a, 14))); a.save(OUT + 'divider.svg')
