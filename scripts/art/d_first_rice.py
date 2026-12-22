"""Kerala choroonu (first-rice-001): the nilavilakku is lit, the wall of little temple lamps follows, and rice arcs from the uruli on to the banana leaf."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/first-rice-001/assets/')
BR = ('#6E4309', '#F9DA7C', '#C48A24', '#7A4C0E')
def nilavilakku(a, h, cls='flame'):   # the Kerala lamp: broad foot, ringed stem, flat bowl, pointed crown
    b = a.lin(*BR, a=0); o = shadow(h * .22, h * .035) + path(f'M{-h*.2} 0Q{-h*.19} {-h*.05} {-h*.09} {-h*.07}Q{-h*.035} {-h*.09} {-h*.03} {-h*.13}H{h*.03}Q{h*.035} {-h*.09} {h*.09} {-h*.07}Q{h*.19} {-h*.05} {h*.2} 0Q0 {h*.03} {-h*.2} 0Z', b)
    o += rect(-h * .02, -h * .7, h * .04, h * .58, b) + ''.join(ell(0, -h * y, h * r, h * .016, b) for y, r in ((.15, .05), (.2, .035), (.3, .045), (.34, .032), (.44, .042), (.48, .03), (.58, .04), (.62, .03)))
    o += path(f'M{-h*.17} {-h*.74}Q{-h*.1} {-h*.67} 0 {-h*.67}Q{h*.1} {-h*.67} {h*.17} {-h*.74}Z', b) + ell(0, -h * .74, h * .17, h * .03, '#5A3606') + ell(0, -h * .738, h * .14, h * .02, '#C48A24')
    o += path(f'M{-h*.02} {-h*.74}V{-h*.82}Q{-h*.05} {-h*.86} {-h*.018} {-h*.9}Q0 {-h*.95} 0 {-h}Q0 {-h*.95} {h*.018} {-h*.9}Q{h*.05} {-h*.86} {h*.02} {-h*.82}V{-h*.74}Z', b)
    return o + (g(cls, at(0, -h * .77, glow(a, h * .34, '#FFD98A', .8)), *(at(h * x, -h * .735 + abs(x) * -4, flame(h * k)) for x, k in ((-.16, .1), (.16, .1), (-.085, .085), (.085, .085)))) if cls else '')
def uruli(a, w, rice=True):   # wide shallow bell-metal vessel with two lugs
    b = a.lin(*BR, a=0); o = shadow(w * .4, w * .06) + ''.join(ell(s * w * .52, -w * .23, w * .055, w * .035, 'none', stroke='#A8701A', sw=w * .028) for s in (-1, 1))
    o += path(f'M{-w*.5} {-w*.26}Q{-w*.46} 0 {-w*.2} {w*.015}H{w*.2}Q{w*.46} 0 {w*.5} {-w*.26}Z', b) + line(f'M{-w*.455} {-w*.13}Q0 {w*.0} {w*.455} {-w*.13}', '#6E4309', 1.4, o=.6) + ell(0, -w * .26, w * .5, w * .115, '#F3CB62', stroke='#8A5A12', sw=1) + ell(0, -w * .255, w * .445, w * .09, '#5A3606')
    return o + (path(f'M{-w*.42} {-w*.25}Q{-w*.24} {-w*.42} 0 {-w*.42}Q{w*.24} {-w*.42} {w*.42} {-w*.25}Q0 {-w*.13} {-w*.42} {-w*.25}Z', a.lin('#FFFFFF', '#F3EEDD', '#D6CDB2')) + grains(a, 34, w * .33, w * .07, 0, -w * .31) if rice else '')
def grain(l=7, c='#FFFFFF'): return ell(0, 0, l * .5, l * .19, c, stroke='#CFC6A8', sw=.4)
def grains(a, n, rx, ry, x0, y0):
    r = a.rng; k = a.sym(grain(6)); o = ''
    for _ in range(n): t, d = r.uniform(0, 6.28), math.sqrt(r.random()); o += at(x0 + math.cos(t) * d * rx, y0 + math.sin(t) * d * ry, k, r=r.randint(0, 180))
    return o
def ricehill(a, w, n=60): return ell(0, 2, w * .56, w * .12, '#0B2E1A', o=.35) + path(f'M{-w*.5} 0Q{-w*.3} {-w*.3} 0 {-w*.34}Q{w*.3} {-w*.3} {w*.5} 0Q0 {w*.16} {-w*.5} 0Z', a.lin('#FFFFFF', '#F6F1E0', '#DDD4BA')) + grains(a, n, w * .38, w * .1, 0, -w * .1)
def ila(a, w, h):   # a cut banana leaf laid flat, tip to the left, midrib across
    d = f'M{-w*.5} 0C{-w*.44} {-h*.36} {-w*.3} {-h*.52} {-w*.06} {-h*.52}H{w*.46}Q{w*.5} {-h*.5} {w*.5} 0Q{w*.5} {h*.5} {w*.46} {h*.52}H{-w*.06}C{-w*.3} {h*.52} {-w*.44} {h*.36} {-w*.5} 0Z'
    v = ''.join(line(f'M{x*w:.1f} 0Q{(x+.03)*w:.1f} {s*h*.3:.1f} {(x+.075)*w:.1f} {s*h*(.5 if x > -.2 else .5-(-.2-x)*1.25):.1f}', '#2F7F3E' if i % 2 else '#8CC868', 1, o=.5) for i, x in enumerate([-.42 + .035 * k for k in range(24)]) for s in (-1, 1))
    return path(d, '#0B2E1A', o=.4, t='translate(3 7)') + path(d, a.lin('#5DB356', '#3B9247', '#26733A')) + v + line(f'M{-w*.49} 0H{w*.49}', '#CBE7A0', 3.4) + line(f'M{-w*.47} 1.4H{w*.49}', '#6FA84B', 1)
def plantain(l=44): return ''.join(at(i * 7, i * 3, path(f'M{-l*.5} -4Q0 {l*.34} {l*.5} -5Q{l*.52} -10 {l*.44} -9Q0 {l*.1} {-l*.44} -8Z', c, stroke='#A8780E', sw=.8) + line(f'M{l*.45} -8l5 -4', '#6B4A1E', 2.6)) for i, c in enumerate(('#E9B51E', '#F8CF3E')))
def chinna(a, w, fill):   # small brass cup
    return shadow(w * .42) + path(f'M{-w*.5} {-w*.4}Q{-w*.42} 0 {-w*.16} 0H{w*.16}Q{w*.42} 0 {w*.5} {-w*.4}Z', a.lin(*BR, a=0)) + ell(0, -w * .4, w * .5, w * .14, '#F3CB62') + ell(0, -w * .39, w * .42, w * .1, fill)
def thechi(a, r=11): p = a.sym(ring(4, 0, petal(4.6, 1.9, '#E2402E'), 45) + circ(0, 0, .9, '#FFE08A')); return a.sym(''.join(at(*pt(r * q, i * 137.5), p) for i, q in enumerate((0, .4, .45, .5, .5, .8, .85, .8, .88, .8, .86, .84))))
def tulsi(l=26): return line(f'M0 0V{-l}', '#4F7A34', 1.4) + ''.join(at(0, -l * y, leaf(l * .42, l * .13, '#5FA04A', '#2F6B36'), r=s * 60) for y in (.25, .55, .85) for s in (-1, 1)) + at(0, -l, leaf(l * .36, l * .1, '#5FA04A', '#2F6B36'))
def wall(a, y0, rows, cols, dx, dy, x0):   # vilakkumadam: the wooden lattice of tiny lamps round a Kerala shrine
    cup = a.sym(path('M-7 0Q-5 6 0 6Q5 6 7 0L10 -2Q3 1 -7 0Z', '#C48A24') + ell(0, 0, 7, 1.8, '#6E4309')); fl = a.sym(circ(5, -5, 15, a.rad(('#FFC65C', 0, .75), ('#FF9A2E', .5, .22), ('#FF9A2E', 1, 0))) + at(6, -1, flame(11)))
    o = ''.join(rect(0, y0 + j * dy + 8, 400, 5, '#5A3218') + rect(0, y0 + j * dy + 8, 400, 1.2, '#A8683A') for j in range(rows)) + ''.join(rect(x0 + i * dx - dx / 2 - 2, y0 - dy + 18, 4, rows * dy, '#48260F') for i in range(cols + 1))
    return o + ''.join(at(x0 + i * dx, y0 + j * dy + 2, cup) for j in range(rows) for i in range(cols)) + ''.join(g(f'vm v{j}', ''.join(at(x0 + i * dx, y0 + j * dy + 2, fl) for i in range(cols))) for j in range(rows))
def scene():
    a = Art(seed=11); a.add(rect(0, 0, 400, 820, a.lin('#0E3A25', '#14492E', '#0C3220')), g('dawn', at(200, 190, glow(a, 260, '#F7D98B', .55))))
    # tiled eave with carved brackets at the top
    a.add(rect(0, 0, 400, 30, '#4A2312'), ''.join(path(f'M{x} 0H{x+20}V26Q{x+10} 42 {x} 26Z', a.lin('#8F4526', '#6A2F18')) + line(f'M{x+3} 4V25', '#B8653C', 1.4) for x in range(0, 400, 20)))
    a.add(wall(a, 252, 5, 9, 44, 44, 24), rect(0, 220, 400, 7, '#5A3218'), rect(0, 220, 400, 1.6, '#B8794A'))
    # stone ledge and polished floor
    a.add(rect(0, 452, 400, 24, a.lin('#D8CDB2', '#A99C7E')), rect(0, 452, 400, 3, '#F3EBD3'), rect(0, 476, 400, 344, a.lin('#5B2A1A', '#43190F', '#2C0E08')), g('sheen', ell(118, 560, 150, 60, a.rad(('#FFC65C', 0, .5), ('#FFC65C', 1, 0)))))
    # mat
    a.add(path('M34 556H366L392 748H8Z', '#E9DFC0'), ''.join(line(f'M{34-26*t/192:.1f} {556+t}H{366+26*t/192:.1f}', '#C9B98C', .8, o=.8) for t in range(6, 192, 6)), path('M34 556H366L368 568H32Z', '#C9992C'), path('M12 736H388L392 748H8Z', '#C9992C'), path('M33 572H367', stroke='#1D6B3C', sw=2), path('M12 731H388', stroke='#1D6B3C', sw=2))
    a.add(at(200, 654, ila(a, 330, 136)))
    # on the leaf: payasam, ghee, plantain, tulsi
    a.add(at(112, 634, chinna(a, 40, '#C98B52')), at(298, 638, chinna(a, 32, '#F9D65A')), at(278, 688, plantain(56)), at(106, 692, thechi(a)), at(128, 700, thechi(a, 9)), at(84, 690, tulsi(22), r=-70))
    a.add(g('hill', at(204, 668, ricehill(a, 92))))
    a.add(at(316, 566, uruli(a, 122)), g('light', at(84, 586, nilavilakku(a, 226, None))), g('flames', at(84, 586, glow(a, 1, '#FFD98A', 0)), nilflames(a, 84, 586, 226)))
    a.add(''.join(f'<g class="gr" style="--gx:{gx}px;--gy:{gy}px;--gd:{i*.05:.2f}s"><g class="gy">' + at(316 + dx, 530, grain(9)) + '</g></g>' for i, (gx, gy, dx) in enumerate((-116 - 13 * (k % 5) + 6 * (k % 3), 108 + 9 * (k % 4), (k * 7) % 30 - 15) for k in range(26))))
    a.save(OUT + 'scene.svg')
def nilflames(a, x, y, h): return at(x, y - h * .77, glow(a, h * .46, '#FFD98A', .85)) + ''.join(at(x + h * q, y - h * .735 - abs(q) * 4, g('flame', flame(h * k))) for q, k in ((-.16, .11), (.16, .11), (-.085, .095), (.085, .095)))
def cover():   # daylight, the leaf from above: rice, payasam, ghee, a gold ring, and a small kasavu mundu
    a = Art(400, 480, 9); a.add(rect(0, 0, 400, 480, a.lin(('#1C5B38', 0), ('#134428', 1))))
    weave = a.tile(6, 6, line('M0 3H6M3 0V6', '#DCD3B4', .5, o=.6)); z = a.lin('#B98420', '#F8DC84', '#C9992C', '#F3D27A', a=0)
    a.add(at(200, 240, rect(-232, -166, 464, 332, '#0B2E1A', o=.35, t='translate(4 9)') + rect(-232, -166, 464, 332, '#FBF7E8') + rect(-232, -166, 464, 332, weave) + rect(-232, -152, 464, 17, z) + rect(-232, 135, 464, 17, z) + rect(-232, -128, 464, 3, '#1D6B3C') + rect(-232, 125, 464, 3, '#1D6B3C') + rect(-232, -122, 464, 1.4, '#C9992C') + rect(-232, 120, 464, 1.4, '#C9992C'), r=-9))
    top = lambda r, f, hi: circ(0, 4, r, '#0B2E1A', o=.35) + circ(0, 0, r, a.lin(*BR, a=35)) + circ(0, 0, r * .84, a.rad(hi, f, cx=.4, cy=.35, r=.8))
    a.add(at(200, 244, ila(a, 356, 196), r=-9))
    a.add(at(212, 252, circ(3, 7, 57, '#0B2E1A', o=.3) + circ(0, 0, 56, a.rad('#FFFFFF', '#F6F1E0', '#DDD4BA', r=.6)) + grains(a, 130, 54, 54, 0, 0)))
    a.add(at(212, 246, tulsi(24), r=24), at(196, 262, circ(0, 1.5, 9, 'none', stroke='#7A4C0E', sw=4, o=.5) + circ(0, 0, 9, 'none', stroke='#F0B93A', sw=4) + line('M-7 -6A9 9 0 0 1 2 -9', '#FFF3C4', 1.6)))
    a.add(at(100, 222, top(29, '#B87840', '#DDA670')), at(100, 222, ''.join(at(x, y, ell(0, 0, 4, 2.6, '#FBE9C4', stroke='#A8703A', sw=.5), r=r) for x, y, r in ((-9, -5, 20), (6, -9, 80), (8, 7, 140), (-5, 9, 50)))), at(124, 294, top(20, '#F2BE34', '#FFE98A')), at(312, 176, plantain(68), r=-20), at(316, 268, top(23, '#FFFFFF', '#FFFFFF') + grains(a, 26, 17, 17, 0, 0)))
    for x, y, r in ((58, 372, 15), (92, 394, 12), (340, 92, 14), (308, 74, 11)): a.add(at(x, y, thechi(a, r)))
    a.add(at(36, 398, tulsi(30), r=-40), at(366, 74, tulsi(30), r=60), at(120, 408, a.sym(jasmine(a, 9))), at(276, 66, a.sym(jasmine(a, 9))), at(330, 420, nilflat(a)))
    a.save(OUT + 'cover.svg')
def nilflat(a): return circ(3, 6, 34, '#0B2E1A', o=.4) + circ(0, 0, 34, a.lin(*BR, a=35)) + circ(0, 0, 25, '#5A3606') + circ(0, 0, 21, '#D9A33A') + circ(0, 0, 9, a.lin(*BR, a=35)) + ring(5, 25, at(0, 4, flame(20)), -90) + glow(a, 70, '#FFD98A', .5)
scene(); cover()
a = Art(260, 44); a.add(line('M10 22H88M172 22H250', '#B98420', 1.4), line('M10 26H88M172 26H250', '#1D6B3C', 1.4), at(130, 32, ricehill(a, 40, 22)), at(104, 32, tulsi(22), r=-24), at(156, 32, tulsi(22), r=24)); a.save(OUT + 'divider.svg')
