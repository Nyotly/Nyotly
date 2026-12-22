"""Networking Event (networking-event-001): name badges pinned to a white wall; a coral thread links person to person."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/networking-event-001/assets/')
INK, CORAL, DEEP, BLUSH, PINK, FOG, GREY = '#171A21', '#FF5F4C', '#D93B28', '#FFE8E3', '#FFB9AE', '#EEF0F3', '#9AA1AD'
def person(a, k, bg):   # a calm, faceless portrait in a circle of radius 24
    cl = a.clip(circ(0, 0, 24, '#000')); S = ('#B9774F', '#8F5634', '#D59B70', '#A5673F', '#7A4628', '#C88A60')[k]; HAIR = '#20222A'
    top = (INK, CORAL, '#FFFFFF', INK, DEEP, '#FFFFFF')[k]
    o = circ(0, 0, 24, bg); b = path('M-21 30Q-20 13 -6 10H6Q20 13 21 30Z', top); neck = path('M-4.6 4H4.6V11Q0 15.5 -4.6 11Z', S); head = ell(0, -3, 8.6, 10.4, S)
    if k == 0: o += circ(0, -17, 5.2, HAIR) + ell(0, -5.5, 11, 11.6, HAIR) + b + neck + head + path('M-9.4 -3Q-8 -13 1 -13.2Q8.6 -13 9.4 -3Q5.6 -9.6 -1.5 -9.8Q-7.4 -8.8 -9.4 -3Z', HAIR)
    if k == 1: o += b + neck + head + path('M-9 -3.4Q-10.8 -15.6 .8 -15.4Q10.8 -15 9 -3.4L7.4 -8Q1 -7 -5.4 -9.4Q-7.8 -8 -9 -3.4Z', HAIR) + path('M-6 12L0 18L6 12L3.4 10H-3.4Z', '#fff')
    if k == 2: o += path('M-13 14Q-14 -16 0 -16Q14 -16 13 14Q8 17 6 8H-6Q-8 17 -13 14Z', HAIR) + b + neck + head + path('M-9.2 -1Q-10 -12.6 0 -13Q10 -12.6 9.2 -1Q7 -9 1 -11Q-6 -8.6 -9.2 -1Z', HAIR)
    if k == 3: o += b + neck + head + path('M-8.8 -2Q-9.4 10.6 0 11.4Q9.4 10.6 8.8 -2Q6.6 3.8 0 3.6Q-6.6 3.8 -8.8 -2Z', HAIR) + path('M-10.6 -4.6Q-14 -17 -1 -18.6Q13.4 -18 10.6 -4.6Q5.6 -9.6 0 -10.2Q-6 -9.6 -10.6 -4.6Z', CORAL) + line('M-10.8 -7.4Q-2 -15 8.6 -15.6M-9.6 -12.4Q-3 -17 4 -17.8', DEEP, 1)
    if k == 4: o += b + neck + head + path('M-9 -4Q-9.6 -13.8 0 -14Q9.6 -13.8 9 -4Q8 -10 4.6 -11Q0 -12 -4.6 -11Q-8 -10 -9 -4Z', '#C9CCD3') + line('M-7.4 -3.6A3.2 3 0 1 0 -1 -3.6A3.2 3 0 1 0 -7.4 -3.6M1 -3.6A3.2 3 0 1 0 7.4 -3.6A3.2 3 0 1 0 1 -3.6M-1 -3.8H1', INK, 1)
    if k == 5: o += b + path('M-12 -2Q-13 -16.6 0 -16.6Q13 -16.6 12 -2Q13 12 17 17Q0 24 -17 17Q-13 12 -12 -2Z', INK) + ell(0, -2.6, 7.6, 9.4, S)
    return f'<g clip-path="{cl}">{o}</g>'
def card(a, w, h, band):   # a badge hanging from (0,0)
    return rect(-w/2 + 3, 13, w, h, INK, 9, o=.13) + rect(-w/2, 8, w, h, '#fff', 9, stroke='#D5D9E0', sw=1) + path(f'M{-w/2} 17A9 9 0 0 1 {-w/2+9} 8H{w/2-9}A9 9 0 0 1 {w/2} 17V30H{-w/2}Z', band) + rect(-9, 13.5, 18, 5, '#fff', 2.5) + rect(-3.5, 0, 7, 18, a.lin('#F7F8FA', '#9AA1AD', '#E7EAEE', a=0), 2.5)
def badge(a, k):
    band = (CORAL, INK, PINK, INK, CORAL, PINK)[k]; bg = (BLUSH, '#E4E7EC', '#D9DDE4', BLUSH, '#E4E7EC', PINK)[k]
    w = (34, 40, 30, 38, 32, 36)[k]
    return card(a, 82, 102, band) + at(0, 59, person(a, k, bg)) + rect(-w/2, 90, w, 5, INK, 2.5) + rect(-w*.32, 99, w*.64, 3.4, GREY, 1.7)
def hello(a, s=1):   # the badge that is still blank: the guest's own
    return f'<g transform="scale({s})">' + rect(-47, 13, 100, 116, INK, 11, o=.16) + rect(-50, 8, 100, 116, CORAL, 11) + rect(-10, 14, 20, 5.4, '#fff', 2.7) + rect(-3.8, 0, 7.6, 18, a.lin('#F7F8FA', '#9AA1AD', '#E7EAEE', a=0), 2.5) + f'<text x="0" y="48" text-anchor="middle" font-family="Verdana,Arial,sans-serif" font-weight="700" font-size="22" fill="{INK}">Hello</text>' + rect(-42, 60, 84, 50, '#fff', 4) + line('M-30 96H30', '#C8CDD6', 1.6) + '</g>'
def wall(a, w, h): return rect(0, 0, w, h, a.lin('#FFFFFF', '#FBFBFC', '#F3F4F6')) + rect(0, 0, w, h, a.tile(20, 20, circ(10, 10, 1.5, '#DDE1E7') + path('M8.6 10.6A1.5 1.5 0 0 0 11.4 10.6', 'none', stroke='#fff', sw=.7)))
PIN = [(74, 296), (200, 268), (326, 296), (326, 470), (200, 556), (74, 470)]; C = (200, 404)
def thread(p, q, w=3, o=1, sag=0): return path(f'M{p[0]} {p[1]+2}L{q[0]} {q[1]+2}', 'none', stroke=INK, sw=w, o=.1) + line(f'M{p[0]} {p[1]}L{q[0]} {q[1]}', CORAL, w, o=o)
def pin(on=True, r=8): return circ(1.6, 2.4, r, INK, o=.22) + circ(0, 0, r, CORAL if on else '#fff', stroke=DEEP if on else INK, sw=1.2 if on else 2.2) + (circ(-r*.3, -r*.34, r * .3, '#FFD3CB') if on else '')
def cup(a): return ell(2, 1, 27, 4, INK, o=.3) + path('M-17 -40H17L12 0H-12Z', '#fff') + path('M4 -40H17L12 0H2Z', '#E4E7EC') + path('M-15.4 -29H15.4L13 -11H-13Z', CORAL) + path('M4 -29H15.4L13 -11H3Z', DEEP) + rect(-19, -45, 38, 6, INK, 3)
def scene(a):
    a.add(wall(a, 400, 820))
    chords = [(PIN[0], PIN[2]), (PIN[0], PIN[3]), (PIN[5], PIN[2]), (PIN[1], PIN[3]), (PIN[1], PIN[5]), (PIN[5], PIN[3])]
    a.add(g('nw-web', *(line(f'M{p[0]} {p[1]}L{q[0]} {q[1]}', PINK, 1.6) for p, q in chords)))
    for i, p in enumerate(PIN):
        a.add(g(f'nw-th nw-th{i}', thread(p, PIN[(i + 1) % 6]), st=f'transform-origin:{p[0]}px {p[1]}px', svg_origin=True))
        a.add(g(f'nw-sp', thread(C, p, 3), st=f'--i:{i};transform-origin:{C[0]}px {C[1]}px', svg_origin=True))
    for i, (x, y) in enumerate(PIN):
        a.add(g(f'nw-b nw-b{i}', at(x, y, g('nw-card', badge(a, i), st=f'--t:{(5, -4, 6, -6, 4, -5)[i]}deg') + rect(-46, -20, 92, 134, '#fff', fo=0) + g('nw-ring', circ(0, 0, 13, 'none', stroke=CORAL, sw=2)) + g('nw-off', pin(False)) + g('nw-on', pin())), tap=True))
    a.add(at(*C, g('nw-you', hello(a, .92)) + g('nw-youpin', pin())))
    a.add(rect(0, 712, 400, 108, INK), rect(0, 706, 400, 10, '#343944'), at(48, 707, cup(a)), at(90, 708, cup(a), s=.86))
    a.add(at(334, 707, ell(2, 1, 50, 4, INK, o=.3) + ''.join(at((i % 2) * 5 - 3, -5 - i * 6, rect(-38, -3, 76, 6, '#fff' if i % 2 else BLUSH, 2, stroke='#C8CDD6', sw=.7)) for i in range(4)) + path('M-26 -30Q-34 -44 -14 -42Q10 -46 22 -38Q32 -30 18 -28Q-2 -34 -26 -30Z', 'none', stroke=CORAL, sw=5, join='round') + rect(20, -36, 12, 7, GREY, 2)))
def cover(a):
    a.add(wall(a, 400, 480), rect(0, 300, 400, 180, a.lin(('#FFFFFF', 0, 0), ('#FFFFFF', .85), ('#FFFFFF', 1)))); c = (200, 118)
    far = [(42, 64, 0, 1.12), (362, 44, 2, 1.12), (30, 290, 5, 1.2), (372, 268, 3, 1.2)]
    for (x, y, _, _), (u, v, _, _) in ((far[0], far[1]), (far[0], far[2]), (far[1], far[3])): a.add(line(f'M{x} {y}L{u} {v}', PINK, 2))
    for x, y, k, s in far: a.add(thread(c, (x, y), 3.4))
    for x, y, k, s in far: a.add(at(x, y, f'<g transform="rotate({(4, -5, -4, 5)[k % 4]})">{badge(a, k)}</g>' + pin(), s=s))
    a.add(at(c[0], c[1], f'<g transform="rotate(-3)">{hello(a, 1.75)}</g>' + pin(True, 11)))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(220, 32); a.add(line('M16 22L64 10L110 20L156 8L204 18', CORAL, 2.4), *(at(x, y, circ(0, 0, r, f, stroke=INK if f == '#fff' else 'none', sw=2)) for x, y, r, f in ((16, 22, 6, CORAL), (64, 10, 5, '#fff'), (110, 20, 8, INK), (156, 8, 5, '#fff'), (204, 18, 6, CORAL)))); a.save(OUT + 'divider.svg')
