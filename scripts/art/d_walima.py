"""Walima (walima-001): an evening haveli courtyard. The guest pulls the dastarkhwan open; dishes are laid, the seal of the deg is lifted. No figures."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/walima-001/assets/')
AU, AU2, AU3, PI, PI2, BR, BR2 = '#3A1740', '#220C29', '#5D2A61', '#D5E2B4', '#8FAE6C', '#E3B55E', '#8A5A1C'
brass = lambda a: a.lin(BR2, '#F8DC94', '#C98F35', '#7C4E17', a=0)
silver = lambda a: a.lin('#8F93A0', '#FFFFFF', '#C9CCD6', '#858997', a=0)
def lantern(a, h=110, c='#C3E08A', cls='lamp'):   # hanging glass-and-brass lantern, hook at (0,0), eight-sided look
    m = brass(a); w = h*.26; o = circ(0, h*.03, h*.03, 'none', stroke=BR, sw=1.8) + path(f'M0 {h*.06}C{-w*.2} {h*.18} {-w*.5} {h*.18} {-w*.95} {h*.29}H{w*.95}C{w*.5} {h*.18} {w*.2} {h*.18} 0 {h*.06}Z', m) + rect(-w, h*.28, 2*w, h*.035, m, 1.5)
    gl = path(f'M{-w*.9} {h*.315}L{-w*1.08} {h*.52}L{-w*.72} {h*.78}H{w*.72}L{w*1.08} {h*.52}L{w*.9} {h*.315}Z', a.rad('#FFF8D8', '#FFD37A', c, cy=.6, r=.75))
    o += path(f'M{-w*.9} {h*.315}L{-w*1.08} {h*.52}L{-w*.72} {h*.78}H{w*.72}L{w*1.08} {h*.52}L{w*.9} {h*.315}Z', '#6B4B4F') + g(cls, at(0, h*.54, glow(a, h*.95, '#FFC96B', .6)), gl)
    o += line(f'M{-w*.4} {h*.315}L{-w*.5} {h*.52}L{-w*.3} {h*.78}M{w*.4} {h*.315}L{w*.5} {h*.52}L{w*.3} {h*.78}M{-w*1.08} {h*.52}H{w*1.08}', BR2, 1.4) + ''.join(at(x*w, h*.43, path(star8d(h*.035), 'none', stroke=BR2, sw=.9)) for x in (-.72, 0, .72))
    return o + rect(-w*.8, h*.775, w*1.6, h*.035, m, 1.5) + path(f'M{-w*.55} {h*.81}Q0 {h*.93} {w*.55} {h*.81}Z', m) + line(f'M0 {h*.88}V{h*1.02}', '#A24D7E', 3)
def star8d(r): return 'M' + 'L'.join('%.1f %.1f' % pt(r if i % 2 == 0 else r*.7, i*22.5) for i in range(16)) + 'Z'
def deg(a, w=130, lid=True):   # a round biryani deg, sealed with dough, on (0,0)
    m = a.lin('#7A3F1E', '#F0B488', '#C9774A', '#6B3216', a=0); o = shadow(w*.48, w*.06, .4) + path(f'M{-w*.36} {-w*.56}C{-w*.62} {-w*.42} {-w*.5} {-w*.02} {-w*.22} 0H{w*.22}C{w*.5} {-w*.02} {w*.62} {-w*.42} {w*.36} {-w*.56}Z', m)
    o += ''.join(line(f'M{-w*x} {-w*y}Q0 {-w*(y-.09)} {w*x} {-w*y}', '#FFE0C2', .9, o=.55) for x, y in ((.49, .36), (.5, .3))) + ''.join(at((i-4)*w*.108, -w*(.215+.0052*(i-4)**2), circ(0, 0, w*.016, '#FFE0C2', o=.7)) for i in range(9))
    o += ''.join(circ(s*w*.51, -w*.36, w*.06, 'none', stroke='#8A4A26', sw=w*.022) for s in (-1, 1)) + ell(0, -w*.56, w*.37, w*.075, '#4b2112')
    r = random.Random(6); o += ell(0, -w*.555, w*.33, w*.058, '#F3E3B8') + ''.join(line(f'M{x:.1f} {y:.1f}l{r.uniform(-4, 4):.1f} {r.uniform(-1.6, 1.6):.1f}', c, 1.5) for x, y, c in ((r.uniform(-w*.25, w*.25), -w*.555+r.uniform(-w*.034, w*.034), r.choice(('#FFFFFF', '#E9942E', '#FFF6DC', '#F6C254', '#8A4A20'))) for _ in range(54))) + ''.join(at(x*w, -w*.56, a.sym(leaf(8, 2.6)), r=q) for x, q in ((-.14, 70), (.05, -60), (.17, 40)))
    return o + (g('lid', path(f'M{-w*.385} {-w*.55}Q0 {-w*.47} {w*.385} {-w*.55}L{w*.375} {-w*.6}Q0 {-w*.52} {-w*.375} {-w*.6}Z', '#EAD3A2') + path(f'M{-w*.37} {-w*.585}C{-w*.3} {-w*.74} {w*.3} {-w*.74} {w*.37} {-w*.585}Q0 {-w*.5} {-w*.37} {-w*.585}Z', m) + rect(-w*.03, -w*.77, w*.06, w*.08, m, 2) + circ(0, -w*.785, w*.042, m)) if lid else '')
def steam(x, h, i): return g('steam', path(f'M{x} 0c-{h*.16} {-h*.3} {h*.18} {-h*.45} 0 {-h*.7}c-{h*.12} {-h*.2} {h*.05} {-h*.28} 0 {-h*.36}', 'none', stroke='#fff', sw=5, so=.3, cap='round'), st=f'--i:{i}')
def dish(a, w, kind):   # low bowl or platter seen at the table's angle, centre (0,0)
    r = random.Random(sum(map(ord, kind))); m = silver(a) if kind not in ('dates', 'kheer') else brass(a); h = w*.36; o = ell(0, h*.34, w*.52, h*.46, '#1a0a1e', o=.28) + ell(0, h*.1, w*.5, h*.5, m) + ell(0, 0, w*.5, h*.48, '#fff', o=.55) + ell(0, 0, w*.44, h*.4, dict(kabab='#6B3A1E', korma='#C4682A', sheermal='#E9A548', dates='#4A2414', kheer='#FFF9EC', salad='#4E8A4A')[kind])
    R_ = lambda k=.36: (r.uniform(-w*k, w*k), r.uniform(-h*k*.8, h*k*.7))
    if kind == 'kabab': o += ''.join(at(x*w, y*h, ell(0, 1.5, w*.105, h*.13, '#3f1d0e') + ell(0, 0, w*.105, h*.12, a.rad('#B0683A', '#74401F'))) for x, y in ((-.26, -.05), (0, -.2), (.26, -.05), (-.13, .16), (.13, .16))) + ''.join(at(x*w, y*h, circ(0, 0, w*.025, 'none', stroke='#F1C6D8', sw=1.2)) for x, y in ((0, 0), (.33, .16), (-.34, .14)))
    if kind == 'korma': o += ell(0, 0, w*.36, h*.3, '#D98238') + ''.join(ell(x, y, 5, 3.2, '#8A4319') for x, y in (R_(.25) for _ in range(6))) + line(f'M{-w*.2} {-h*.1}Q0 {-h*.24} {w*.2} {-h*.02}', '#FFE7C2', 2, o=.8) + ''.join(at(x, y, a.sym(leaf(6, 2)), r=r.uniform(0, 360)) for x, y in (R_(.2) for _ in range(4)))
    if kind == 'sheermal': o += ''.join(at(0, -k*4+4, ell(0, 1.5, w*.4, h*.34, '#A9601C') + ell(0, 0, w*.4, h*.34, a.rad('#FBD389', '#E59A36'))) for k in range(3)) + ''.join(circ(x, y-4, .9, '#A9601C') for x, y in (R_(.3) for _ in range(16)))
    if kind == 'dates': o += ''.join(at(x, y-1, ell(0, 0, 6.4, 3.5, a.rad('#9A5A32', '#3E1B0E', cx=.35, cy=.3)), r=r.uniform(-50, 50)) for x, y in sorted((R_(.32) for _ in range(26)), key=lambda q: q[1]))
    if kind == 'kheer': o += ''.join(ell(x, y, 2, 1, c) for x, y, c in ((*R_(.27), r.choice(('#7FA653', '#D8436E', '#E9A548'))) for _ in range(18)))
    if kind == 'salad': o += ''.join(at(x, y, circ(0, 0, 4.6, c) + circ(0, 0, 3, c2)) for x, y, c, c2 in ((*R_(.3), *r.choice((('#D34A3E', '#F08A7C'), ('#5E9A4C', '#DDEBC0'), ('#F1E3EC', '#D9A6C2')))) for _ in range(14)))
    return o
def plate(a, w): h = w*.36; return ell(0, h*.12, w*.5, h*.5, '#1a0a1e', o=.25) + ell(0, 0, w*.5, h*.48, '#FFFDF6') + ell(0, 0, w*.47, h*.45, 'none', stroke='#8B5A92', sw=1.4) + ell(0, 0, w*.33, h*.31, '#F1EFE6') + ell(0, 0, w*.33, h*.31, 'none', stroke=PI2, sw=.8)
def goblet(a, h=30): m = silver(a); return ell(0, 0, h*.26, h*.07, '#1a0a1e', o=.3) + path(f'M{-h*.3} {-h}Q{-h*.22} {-h*.3} {-h*.2} 0H{h*.2}Q{h*.22} {-h*.3} {h*.3} {-h}Z', m) + ell(0, -h, h*.3, h*.09, '#F4A9B8')
def cloth(a, x, y0, y1, w0, w1):   # the dastarkhwan in perspective with a block-printed border, centre x
    X = lambda t, u: x + u*(w0+(w1-w0)*t)/2; Y = lambda t: y0+(y1-y0)*t; quad = lambda t0, t1, u0, u1, c, **k: path(f'M{X(t0,u0):.1f} {Y(t0):.1f}L{X(t0,u1):.1f} {Y(t0):.1f}L{X(t1,u1):.1f} {Y(t1):.1f}L{X(t1,u0):.1f} {Y(t1):.1f}Z', c, **k)
    o = quad(0, 1, -1, 1, a.lin('#BFD195', '#E3EDC8', '#D5E2B4')) + quad(0, 1, -1, -.82, '#7A3B80') + quad(0, 1, .82, 1, '#7A3B80') + quad(0, 1, -.79, -.77, '#7A3B80') + quad(0, 1, .77, .79, '#7A3B80')
    n = 17
    for i in range(n):
        t = ((i+.5)/n)**1.35; s = (w0+(w1-w0)*t)/2*.09
        for u in (-.91, .91): o += at(X(t, u), Y(t), f'<g transform="scale(1 .5)">' + a.sym(at(0, 0, ring(8, 0, petal(10, 3.6, '#F4DDA8')) + circ(0, 0, 3, '#C9536E'))) + '</g>', s=s/11)
        for u in (-.5, 0, .5) if i % 2 else (-.25, .25): o += at(X(t, u), Y(t), f'<g transform="scale(1 .5)">' + a.sym(ring(4, 0, petal(8, 3, '#A9C07C')) + circ(0, 0, 2, '#8B5A92')) + '</g>', s=s/11)
    return o
def arcade(a, W, y, n, aw, ah, lit=True):   # cusped arches in a dark wall; y is the floor line
    st = W/n; o = ''
    for i in range(n):
        x = st*(i+.5); o += at(x, y, path(cusped(aw+14, ah+10, 9), '#6E3B70')) + at(x, y, path(cusped(aw, ah, 9), a.lin('#2A0F32', '#7E3F62', '#D98A54'))) + at(x, y, path(cusped(aw+14, ah+10, 9), 'none', stroke=BR, sw=1, so=.7))
        o += at(x, y, a.sym(f'<g clip-path="{a.clip(path(cusped(aw, ah, 9)))}">' + rect(-aw/2, -ah*.34, aw, ah*.34, a.tile(12, 12, line('M6 0L12 6L6 12L0 6Z', BR, 1.1) + circ(6, 6, 1.7, BR)), o=.85) + rect(-aw/2, -ah*.35, aw, 3, BR) + '</g>'))
    for i in range(n+1): o += rect(st*i-5, y-ah*.9, 10, ah*.9, a.lin('#4A1F50', '#8A4F88', '#42194A', a=0)) + rect(st*i-8, y-ah*.62, 16, 7, BR, 2) + rect(st*i-9, y-10, 18, 10, '#6E3B70')
    return o
def cushion(a, w, c): return ell(0, -w*.04, w*.5, w*.07, '#12051a', o=.4) + path(f'M{-w*.5} {-w*.06}Q{-w*.54} {-w*.3} {-w*.44} {-w*.34}Q0 {-w*.42} {w*.44} {-w*.34}Q{w*.54} {-w*.3} {w*.5} {-w*.06}Q0 {w*.04} {-w*.5} {-w*.06}Z', a.lin(c[0], c[1])) + line(f'M{-w*.44} {-w*.32}Q0 {-w*.22} {w*.44} {-w*.32}', BR, 1.2) + ''.join(at(x*w, -w*.15, path(star8d(w*.045), BR, o=.9)) for x in (-.28, 0, .28))
LAY = [('kabab', -62, 486, 78), ('korma', 40, 482, 72), ('dates', -8, 522, 64), ('sheermal', 78, 546, 94), ('salad', -84, 562, 80), ('kheer', 0, 584, 80)]
def scene(a):
    W, H = 400, 820
    a.add(rect(0, 0, W, 420, a.lin(AU2, AU, '#4E2355')), rect(0, 232, W, 14, a.tile(14, 14, path('M0 14L7 3L14 14Z', BR, o=.8))), line('M0 230H400M0 247H400', BR, 1.2), at(0, 0, arcade(a, 400, 404, 3, 108, 142)))
    a.add(rect(0, 402, W, 420, a.lin('#5A2A5C', '#3C1843', '#250D2C')), ''.join(line(f'M{200+k*24} 404L{200+k*92} 820', '#7A4780', .9, o=.5) for k in range(-9, 10)) + ''.join(line(f'M0 {404+i*i*7+i*6}H400', '#7A4780', .9, o=.5) for i in range(1, 8)))
    a.add(g('pool', at(200, 560, f'<g transform="scale(1 .6)">{glow(a, 230, "#FFC96B", .5)}</g>')))
    for s in (-1, 1): a.add(at(200+s*146, 452, cushion(a, 66, ('#A8527F', '#6B2653'))), at(200+s*166, 560, cushion(a, 84, ('#6E8C4E', '#3E5A30'))))
    y0, y1, w0, w1 = 420, 700, 190, 330
    a.add(f'<g transform="translate(200 {y0+4})"><g class="wipe" data-o="svg"><g clip-path="{a.clip(rect(-200, -300, 400, 300, "#fff"))}"><g class="unwipe" data-o="svg">{cloth(a, 0, -4, y1-y0-4, w0, w1)}</g></g></g></g>')
    T = lambda y: f'--t:{min(.88, (y+14-y0)/(y1-y0)):.2f}'
    for k, x, y, w in LAY: a.add(g('lay', at(200+x, y, dish(a, w, k)), st=T(y)))
    for x, y, w, i in ((-98, 622, 80, 0), (98, 622, 80, 0), (-62, 672, 94, 0), (62, 672, 94, 0)): a.add(g('lay', at(200+x, y, plate(a, w)), at(200+x+(-w*.6 if x < 0 else w*.6)*(-1 if y < 650 else 1), y-4, goblet(a, w*.42)), st=T(y)))
    a.add(at(200, y0+4, g('roll', at(0, 0, ell(0, 13, 106, 6, '#12051a', o=.4) + rect(-97, -8, 194, 20, a.lin('#F1F6DF', PI, '#8FA968'), 9) + rect(-97, -8, 16, 20, '#7A3B80', 7) + rect(81, -8, 16, 20, '#7A3B80', 7) + ''.join(rect(s*78-1, -8, 2.4, 20, '#7A3B80') for s in (-1, 1)) + ''.join(at(i*26, 2, a.sym(ring(4, 0, petal(6, 2.4, '#8FAE6C')) + circ(0, 0, 1.6, '#8B5A92'))) for i in range(-2, 3))))))
    r = random.Random(2); a.add(''.join(at(x, y, ell(0, 0, 5, 2.6, c), r=r.uniform(-40, 40)) for x, y, c in ((r.uniform(14, 386), r.uniform(716, 812), r.choice(('#D3607A', '#F4A9B8', '#A8527F'))) for _ in range(34))))
    a.add(at(200, 452, g('degG', *(at(0, -66, steam(x, 70, i)) for i, x in enumerate((-22, 4, 26))), at(0, 0, deg(a, 104)))))
    for x, y, h, j in ((40, 206, 118, 0), (360, 206, 118, 1)): a.add(f'<g transform="translate({x} {y})"><g class="hang" style="--j:{j}" data-o="svg">{line(f"M0 {-y}V0", BR, 1.2)}{lantern(a, h)}</g></g>')
def cover(a):
    W, H = 400, 480; a.add(rect(0, 0, W, H, a.lin(AU2, AU, '#4A2051')), at(0, 0, arcade(a, 400, 262, 3, 108, 190)), at(200, 230, glow(a, 260, '#FFC96B', .5)))
    a.add(rect(0, 260, W, 220, a.lin('#5A2A5C', '#2B1230')), cloth(a, 200, 270, 520, 330, 620))
    a.add(at(200, 312, at(0, -84, steam(-26, 84, 0) + steam(4, 84, 1) + steam(30, 84, 2)) + deg(a, 164, False)))
    for k, x, y, w in (('sheermal', 66, 306, 96), ('kabab', 336, 306, 96), ('dates', 112, 352, 78), ('kheer', 290, 354, 82), ('korma', 200, 366, 92)): a.add(at(x, y, dish(a, w, k)))
    for x in (60, 340): a.add(at(x, 408, plate(a, 104)), at(x+(66 if x < 200 else -66), 412, goblet(a, 40)))
    a.add(rect(0, 424, W, 56, a.lin(('#2B1230', 0, 0), ('#2B1230', .85), ('#2B1230', 1))))
    for x, y, h in ((44, 60, 120), (356, 60, 120), (124, 24, 84), (276, 24, 84)): a.add(line(f'M{x} 0V{y}', BR, 1.2), at(x, y, lantern(a, h)))
a = Art(400, 820); scene(a); a.save(OUT+'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT+'cover.svg')
a = Art(240, 40); a.add(line('M14 20H92M148 20H226', BR, 1.2), *(at(x, 20, path(star8d(4), BR)) for x in (14, 92, 148, 226)), at(120, 20, path(star8d(18), PI)), at(120, 20, path(star8d(12.5), '#7A3B80')), at(120, 20, ring(8, 0, petal(8, 2.6, '#F4DDA8')))); a.save(OUT+'divider.svg')
