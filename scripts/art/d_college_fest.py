"""College fest (college-fest-001): a pasted wall at night. Rip the zipped-lips teaser down; the two-colour riso line-up is underneath."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/college-fest-001/assets/')
PK, BL, YE, WH, OV = '#FF3D8B', '#2A1FC4', '#FFE600', '#FFFFFF', '#6A0F8E'   # riso pink, blue, yellow, paper, pink over blue
def dots(a, x, y, w, h, c, s=9, r0=.4, r1=4.6, up=False):   # a halftone fade, drawn band by band
    n = int(h/s); o = ''
    for i in range(n): k = (n-1-i if up else i)/max(1, n-1); r = r0+(r1-r0)*k; o += rect(x, y+i*s, w, s, a.tile(s*2, s*2, circ(s*.5, s*.5, r, c)+circ(s*1.5, s*1.5, r, c)))
    return o
def R2(d, f, ink=BL, w=3, dx=4, dy=3, more=''):   # colour first, line second, a little out of register
    return path(d, f, t=f'translate({dx} {dy})') + more + path(d, stroke=ink, sw=w, join='round', cap='round')
def rays(cx, cy, r, n, c, a0=0): return ''.join(path('M%.1f %.1fL%.1f %.1fL%.1f %.1fZ' % (cx, cy, cx+pt(r, a0+i*360/n)[0], cy+pt(r, a0+i*360/n)[1], cx+pt(r, a0+(i+.5)*360/n)[0], cy+pt(r, a0+(i+.5)*360/n)[1]), c) for i in range(n))
def guitar():   # electric, neck up, body centre at 0,0
    b = 'M-20 -44C-34 -62 -62 -52 -56 -28C-52 -12 -42 -8 -46 8C-52 30 -44 62 -4 62C40 62 54 34 46 10C42 -4 40 -10 46 -24C54 -44 38 -58 24 -46C16 -40 14 -30 0 -30C-12 -30 -14 -38 -20 -44Z'
    o = R2(b, PK, w=3.4) + path('M-26 -30C-36 -20 -30 0 -20 6C-4 14 6 4 26 14C34 6 30 -10 34 -22C24 -12 12 -8 0 -10C-12 -12 -18 -20 -26 -30Z', WH) + line('M-26 -30C-36 -20 -30 0 -20 6C-4 14 6 4 26 14', BL, 2)
    o += R2('M-7 -26V-172H7V-26Z', YE, w=3, dx=3) + ''.join(line(f'M-7 {-40-i*13}H7', BL, 1.6) for i in range(10)) + R2('M-8 -172L-14 -214Q0 -224 12 -210L8 -172Z', WH, w=3) + ''.join(circ(-17, -184-i*8, 3, BL) for i in range(4))
    return o + rect(-13, -14, 26, 7, BL, 2) + rect(-13, 6, 26, 7, BL, 2) + rect(-16, 32, 32, 9, BL, 2) + line('M-4 34V-206M0 34V-208M4 34V-206', BL, 1) + circ(30, 36, 5, BL) + circ(20, 47, 5, BL)
def rmic(): return R2('M-9 0L-13 118Q0 126 13 118L9 0Z', BL, w=3) + line('M-3 14L-5 100', WH, 3) + R2('M-28 -26A28 28 0 1 1 28 -26C28 -10 18 0 12 4H-12C-18 0 -28 -10 -28 -26Z', WH, w=3.4) + ''.join(line(f'M{x} {-26-math.sqrt(26**2-x*x):.1f}V{-26+math.sqrt(26**2-x*x)*.9:.1f}', BL, 1.3) for x in (-18, -9, 0, 9, 18)) + ''.join(line(f'M{-math.sqrt(27**2-y*y):.1f} {y-26}H{math.sqrt(27**2-y*y):.1f}', BL, 1.3) for y in (-18, -9, 0, 9, 18)) + R2('M-16 2H16V12H-16Z', PK, w=3, dx=3, dy=2)
def mask(): return R2('M-40 -36Q0 -52 40 -36C46 14 26 46 0 54C-26 46 -46 14 -40 -36Z', WH, w=3.4) + path('M0 -47Q22 -46 40 -36C46 14 26 46 0 54Z', PK, o=.95) + line('M-40 -36Q0 -52 40 -36C46 14 26 46 0 54C-26 46 -46 14 -40 -36Z', BL, 3.4) + path('M-28 -12Q-18 -24 -7 -12Q-18 -7 -28 -12ZM7 -12Q18 -24 28 -12Q18 -7 7 -12ZM-23 10Q0 24 23 10Q18 38 0 40Q-18 38 -23 10Z', BL) + line('M-31 -26Q-19 -35 -8 -27M8 -27Q19 -35 31 -26', BL, 3)
def cam(): return R2('M-46 -24H-20L-13 -37H13L20 -24H46V34H-46Z', YE, w=3.4) + rect(-46, -6, 92, 12, BL) + circ(0, 6, 25, WH) + circ(0, 6, 25, 'none', stroke=BL, sw=3.4) + circ(3, 8, 15, PK) + circ(0, 6, 15, 'none', stroke=BL, sw=2.6) + line('M-8 0A10 10 0 0 1 0 -4', WH, 3) + rect(30, -19, 10, 7, BL)
def pad(): return R2('M-28 -22H28C48 -22 56 12 52 28C48 40 34 34 24 16H-24C-34 34 -48 40 -52 28C-56 12 -48 -22 -28 -22Z', WH, w=3.4) + path('M-34 -10h8v7h7v8h-7v7h-8v-7h-7v-8h7z', BL) + ''.join(circ(28+x, -1+y, 4.6, PK if x else BL) for x, y in ((0, -9), (0, 9), (-9, 0), (9, 0)))
def speaker(a, w, h):   # stands on 0,0
    f = lambda y, r: circ(4, y+3, r, PK) + circ(0, y, r, 'none', stroke=WH, sw=3) + circ(0, y, r*.62, YE) + circ(0, y, r*.62, 'none', stroke=BL, sw=2.6) + circ(0, y, r*.26, BL)
    return rect(-w/2+5, -h+4, w, h, OV, 4) + rect(-w/2, -h, w, h, BL, 4) + rect(-w/2+5, -h+5, w-10, h-10, 'none', 2, stroke=WH, sw=1.4, dash='1 5') + f(-w*.44, w*.37) + f(-w*.98, w*.2)
def bolt(s=1): return at(0, 0, R2('M8 -34L-20 6H-3L-9 34L20 -8H3Z', YE, w=3), s=s)
def lineup(a, cover=False):   # everything around 0,0, about 340 wide and 400 tall
    o = circ(5, 4, 122, WH) + circ(0, 0, 122, YE) + f'<g clip-path="{a.clip(circ(0, 0, 122, "#000"))}">{dots(a, -124, -30, 248, 160, BL, 10, .5, 4.4)}</g>'
    o += at(-18, 34, guitar(), r=-32, s=1.12) + at(62, 8, rmic(), r=30, s=1.12)
    return o + at(4, -112, mask(), r=5, s=1.02) + at(-118, 26, cam(), r=-10) + at(124, 62, pad(), r=12, s=.95) + at(-126, -88, bolt(), r=-14) + at(146, -66, bolt(.8), r=18)
def tear(y, amp, n, rng, x0=-4, x1=404): return [(x0+(x1-x0)*i/n, y+rng.uniform(-amp, amp)+(amp*.9 if i % 2 else 0)) for i in range(n+1)]
def pl(p): return ''.join(f'L{x:.1f} {y:.1f}' for x, y in p)
def lips(a):   # a mouth zipped shut, 0,0 centre
    up = 'M-134 2C-104 -34 -70 -84 -38 -84C-18 -84 -10 -70 0 -70C10 -70 18 -84 38 -84C70 -84 104 -34 134 2C90 -10 -90 -10 -134 2Z'; lo = 'M-134 2C-90 14 90 14 134 2C104 62 50 92 0 92C-50 92 -104 62 -134 2Z'
    o = path(up, '#fff', t='translate(-6 -5)') + path(lo, '#fff', t='translate(-6 -5)') + path(up, BL) + path(lo, BL)
    o += f'<g clip-path="{a.clip(path(lo, "#000"))}">{dots(a, -140, 16, 280, 90, PK, 9, 4.2, .3)}</g><g clip-path="{a.clip(path(up, "#000"))}">{dots(a, -140, -88, 280, 80, PK, 9, .3, 3.6)}</g>'
    o += path('M-92 44C-60 74 -26 78 0 78C-30 70 -62 60 -92 44Z', '#fff', o=.95) + path('M-66 -44C-54 -62 -44 -70 -34 -71C-42 -60 -50 -52 -66 -44Z', '#fff')
    o += path('M-136 2Q0 -16 136 2Q0 22 -136 2Z', YE) + ''.join(rect(x-3.6, (-13 if k % 2 else -1), 7.2, 15, BL if k % 2 else OV, 1.5) for k, x in enumerate(range(-112, 116, 8)))
    return o + at(112, 2, rect(-10, -15, 24, 30, WH, 5) + rect(-10, -15, 24, 30, 'none', 5, stroke=BL, sw=3) + path('M0 10H9L15 54Q4 62 -6 54Z', WH, stroke=BL, sw=3, join='round') + rect(-1, 36, 11, 10, BL, 2))
def scene(a):
    r = random.Random(11); brick = a.tile(56, 36, rect(0, 0, 56, 36, '#171046') + rect(1.5, 1.5, 53, 15, '#231A66', 1) + rect(-26.5, 19.5, 53, 15, '#1F165C', 1) + rect(29.5, 19.5, 53, 15, '#271C70', 1))
    a.add(rect(0, 0, 400, 820, brick), rect(0, 0, 400, 820, a.rad(('#6A5BFF', 0, .5), ('#0C0730', 1, .55), cx=.5, cy=.32, r=.75)))
    for x, y, w, h, c, q in ((-34, 96, 90, 190, '#17A9A0', -6), (346, 60, 90, 170, '#FF6A2B', 5), (-30, 420, 80, 210, '#FF6A2B', 4), (352, 480, 86, 200, '#17A9A0', -5), (60, 690, 130, 96, '#8A7BFF', 3), (210, 706, 150, 80, '#FF9CC4', -4)):
        a.add(at(x+w/2, y+h/2, rect(-w/2, -h/2, w, h, c) + ''.join(rect(-w/2+10, -h/2+14+i*15, w*(.4+.4*((i*7) % 3)/2), 6, '#120A3E', o=.45) for i in range(int(h/15)-1)), r=q))
    # the line-up poster
    a.add(rect(30, 44, 352, 656, '#060220', o=.55), rect(22, 34, 356, 660, YE)); cp = a.clip(rect(22, 34, 356, 660, '#000'))
    a.add(f'<g clip-path="{cp}">' + path('M22 300L378 236V694H22Z', PK) + f'<g clip-path="{a.clip(path("M22 300L378 236V694H22Z", "#000"))}">' + rays(200, 446, 420, 22, WH) + '</g>' + g('cf-in', at(200, 420, lineup(a))) + dots(a, 22, 590, 356, 104, BL, 9, .5, 6.2) + g('cf-in i2', at(78, 696, speaker(a, 94, 128)), at(322, 696, speaker(a, 94, 128)), at(200, 700, speaker(a, 124, 108))) + '</g>')
    a.add(rect(22, 34, 356, 660, 'none', stroke=WH, sw=7), rect(196, 688, 4, 4, BL))
    # the teaser pasted over it, torn in two along one ragged line
    t = tear(196, 6, 34, r, 18, 382); f = [(x, y+r.uniform(5, 9)) for x, y in t]; back = list(reversed(t))
    top = f'M18 30H382{pl(back)}Z'; low = f'M18 {t[0][1]:.1f}{pl(t)}L382 700H18Z'; lowf = f'M18 {f[0][1]:.1f}{pl(f)}L382 700H18Z'
    paper = lambda: rect(10, 24, 380, 684, PK) + dots(a, 10, 26, 380, 170, WH, 10, 4.4, .3) + dots(a, 10, 520, 380, 188, BL, 10, .3, 5.2) + line('M18 366H382M200 30V700', '#fff', 1.6, o=.28) + rect(200, 24, 190, 684, '#fff', o=.05)
    a.add(g('cf-scrap', path('M16 28H84L70 40L62 38L48 58L38 56L30 78L16 86Z', PK, stroke=WH, sw=2.5), path('M384 28H330L338 42L350 40L358 62L370 60L384 80Z', PK, stroke=WH, sw=2.5), path('M16 702V640L34 652L40 670L62 676L74 702Z', PK, stroke=WH, sw=2.5)))
    a.add(g('cf-top', path(top, '#120A3E', o=.35, t='translate(5 7)'), path(top, WH), f'<g clip-path="{a.clip(path(top, "#000"))}">{paper()}</g>', *(at(x, y, rect(-24, -8, 48, 16, '#FFF7C2', o=.85), r=q) for x, y, q in ((34, 40, -42), (366, 40, 42)))))
    a.add(g('cf-low', path(low, '#120A3E', o=.4, t='translate(6 9)'), path(low, WH), f'<g clip-path="{a.clip(path(lowf, "#000"))}">{paper()}{at(200, 440, lips(a), s=1.12)}</g>', g('cf-curl', path('M382 188L330 204Q352 214 352 250Q366 232 382 240Z', WH, stroke='#D9CFEA', sw=1))))
def cover(a):
    a.add(rect(0, 0, 400, 480, YE), path('M0 0H400V330L0 398Z', PK), f'<g clip-path="{a.clip(path("M0 0H400V330L0 398Z", "#000"))}">{rays(200, 210, 460, 24, WH, 4)}</g>')
    a.add(dots(a, 0, 300, 400, 170, BL, 10, 5.4, .2), at(200, 206, lineup(a), s=1.04), at(50, 466, speaker(a, 92, 134), r=-4), at(350, 466, speaker(a, 92, 134), r=4), at(200, 470, speaker(a, 128, 104)))
    r = a.rng; a.add(*(at(x, y, path(f'M0 0L{r.randint(14, 26)} {r.randint(-6, 6)}L{r.randint(16, 26)} {r.randint(14, 24)}L4 {r.randint(12, 20)}Z', c), r=q) for x, y, c, q in ((20, 30, YE, 20), (352, 34, BL, -30), (18, 176, BL, 50), (372, 196, YE, 10), (120, 24, BL, -12), (300, 20, YE, 40))))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(260, 40); a.add(line('M4 20' + ''.join(f'l9 {-9 if i % 2 else 9}' for i in range(9)), BL, 4), line('M175 20' + ''.join(f'l9 {-9 if i % 2 else 9}' for i in range(9)), BL, 4), at(130, 20, bolt(.56), r=8), at(110, 20, circ(3, 2, 5, PK)+circ(0, 0, 5, 'none', stroke=BL, sw=2)), at(150, 20, circ(3, 2, 5, PK)+circ(0, 0, 5, 'none', stroke=BL, sw=2))); a.save(OUT + 'divider.svg')
