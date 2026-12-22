"""College farewell (college-farewell-001): the hostel terrace. The guest draws the sun down; the city lights up, then the string of bulbs."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/college-farewell-001/assets/')
NIGHT = (('#15143C', 0), ('#2C2463', .34), ('#7A3F7E', .6), ('#E8786A', .78), ('#FFB27A', .92))
def tank(a, w=96, h=92):   # the black water tank every terrace has; stands on 0,0
    f = a.lin('#14141C', '#4A4A5C', '#23232E', '#0E0E14', a=0); o = rect(-w/2, -h*.8, w, h*.8, f, 7) + ''.join(rect(-w/2-2, -h*(.14+.17*i), w+4, h*.055, f, 2) for i in range(4))
    return o + path(f'M{-w*.48} {-h*.79}Q{-w*.3} {-h*.98} {-w*.16} {-h}H{w*.16}Q{w*.3} {-h*.98} {w*.48} {-h*.79}Z', f) + rect(-w*.17, -h*1.07, w*.34, h*.09, '#2A2A36', 3) + line(f'M{w*.5} {-h*.1}h9v{h*.3}', '#B9BFC9', 4)
def dish(a): return line('M0 0V-26M-10 0H10', '#5A5266', 4) + path('M-24 -44A28 28 0 0 0 20 -14Q8 -40 -24 -44Z', a.lin('#F3EDE6', '#B9AEB8', a=50)) + line('M0 -31L16 -48', '#5A5266', 2.4) + circ(17, -49, 4, '#5A5266')
def aerial(h=70): return line(f'M0 0V{-h}M-20 {-h+6}H20M-16 {-h+16}H16M-12 {-h+26}H12', '#4A3B5A', 2.4)
def aguitar(a, l=190):   # acoustic, stands on 0,0
    b = a.rad('#F2B25E', '#C4702C', '#8A431A', cx=.4, cy=.35, r=.75); u = l/190
    body = 'M0 0C-34 0 -44 -22 -40 -42C-37 -58 -26 -62 -27 -74C-28 -94 -16 -102 0 -102C16 -102 28 -94 27 -74C26 -62 37 -58 40 -42C44 -22 34 0 0 0Z'
    return at(0, 0, path(body, '#4A2210', t='translate(5 1)') + path(body, b, stroke='#5B2A12', sw=2) + circ(0, -62, 13, '#2A130A') + circ(0, -62, 15.5, 'none', stroke='#F6D9A2', sw=1.6) + path('M12 -56C24 -52 26 -40 20 -34C12 -40 10 -48 12 -56Z', '#5B2A12') + rect(-13, -29, 26, 6, '#3A1A0C', 2) + rect(-5, -168, 10, 96, '#3F2113') + ''.join(line(f'M-5 {-84-i*9}h10', '#D8C4A0', .9) for i in range(9)) + path('M-7 -167L-9 -192Q0 -197 9 -192L7 -167Z', '#7A3B1B') + ''.join(circ(s*11, -173-i*7, 2, '#E9E3DA') for s in (-1, 1) for i in range(3)) + line('M-2.6 -26V-170M0 -26V-170M2.6 -26V-170', '#F7EEDC', .6), s=u)
def chai(a, h=30):   # a cutting-chai glass, stands on 0,0
    w = h*.36; g_ = path(f'M{-w} {-h}L{-w*.72} 0H{w*.72}L{w} {-h}Z', '#fff', o=.34) + path(f'M{-w*.95} {-h*.8}L{-w*.68} {-h*.06}H{w*.68}L{w*.95} {-h*.8}Z', a.lin('#D08A4C', '#A85C26')) + ell(0, -h*.8, w*.95, h*.07, '#E9B27C')
    return g_ + ''.join(line(f'M{x*w} {-h*.72}L{x*w*.75} {-h*.1}', '#fff', 1, o=.45) for x in (-.62, -.2, .24, .66)) + ell(0, -h, w, h*.07, 'none', stroke='#fff', sw=1.2, so=.8) + rect(-w*.72, -h*.05, w*1.44, h*.05, '#fff', o=.6)
def kettle(a, w=70): m = a.lin('#7F8794', '#EEF2F6', '#AEB6C2', '#6B7380', a=0); return line(f'M{-w*.34} {-w*.62}Q0 {-w*1.18} {w*.34} {-w*.62}', '#5B4A42', 4) + path(f'M{w*.36} {-w*.3}Q{w*.62} {-w*.34} {w*.7} {-w*.62}L{w*.8} {-w*.58}Q{w*.74} {-w*.14} {w*.38} {-w*.1}Z', m) + path(f'M{-w*.36} {-w*.6}Q{-w*.54} {-w*.3} {-w*.42} 0H{w*.42}Q{w*.54} {-w*.3} {w*.36} {-w*.6}Z', m) + ell(0, -w*.6, w*.36, w*.07, '#D7DDE4') + ell(0, -w*.63, w*.26, w*.05, '#9AA3AF') + circ(0, -w*.7, w*.05, '#3A3036') + line(f'M{-w*.42} {-w*.14}H{w*.42}', '#8A93A0', 1.4)
def steam(x=0, h=34): return line(f'M{x} 0q-7 {-h*.25} 0 {-h*.5}t0 {-h*.5}', '#fff', 2.4, o=.55)
def shirt(c, d, n=''): return path('M-15 0L-30 8L-25 24L-17 20V50H17V20L25 24L30 8L15 0Q0 9 -15 0Z', c) + path('M-15 0Q0 9 15 0', stroke=d, sw=3) + (f'<text x="0" y="36" font-family="Rubik,Arial,sans-serif" font-weight="700" font-size="19" text-anchor="middle" fill="{d}">{n}</text>' if n else '')
def books(): return rect(-28, -11, 56, 11, '#2B7A78', 2) + rect(-24, -21, 52, 10, '#F2B544', 2) + rect(-29, -32, 50, 11, '#D94F5C', 2) + rect(-29, -28, 50, 2, '#fff', o=.6) + rect(-24, -18, 52, 2, '#fff', o=.6)
def slippers(c): return ''.join(at(x, 0, ell(0, 0, 7, 15, c) + line('M-5 -2L0 -8L5 -2', '#fff', 2.4), r=r) for x, r in ((-9, -6), (9, 9)))
def city(a, w, y, hmax, c, lit='#FFD98A', n=0):
    r = a.rng; o = l = ''; x = -6
    while x < w:
        bw, bh = r.uniform(26, 56), r.uniform(hmax*.3, hmax); o += rect(x, y-bh, bw+.6, bh+4, c) + (at(x+bw/2, y-bh, rect(-7, -10, 14, 10, c, 2)) if r.random() > .5 else line(f'M{R(x+bw*.5)} {R(y-bh)}v-14m-6 3h12', c, 1.6))
        l += ''.join(rect(x+6+i*9, y-bh+9+j*13, 4.6, 6.6, lit, o=round(r.uniform(.5, 1), 2)) for i in range(int((bw-8)/9)) for j in range(int((bh-8)/13)) if r.random() > .5); x += bw
    return o, l
def string(a, pts, sag, n):   # wire, dead bulbs, lit bulbs
    q = [(x1+(x2-x1)*i/n, y1+(y2-y1)*i/n+sag*4*(i/n)*(1-i/n)) for (x1, y1), (x2, y2) in zip(pts, pts[1:]) for i in range(1, n)]
    wire = ''.join(line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', '#2B2036', 2) for (x1, y1), (x2, y2) in zip(pts, pts[1:]))
    off = a.sym(rect(-2.6, 0, 5.2, 6, '#2B2036', 1) + path('M-2.6 6C-9 12 -7 21 0 21C7 21 9 12 2.6 6Z', '#F4E3DA', o=.8)); on = a.sym(circ(0, 14, 30, a.rad(('#FFE29A', 0, .85), ('#FFB65C', .4, .28), ('#FFB65C', 1, 0))) + path('M-2.6 6C-9 12 -7 21 0 21C7 21 9 12 2.6 6Z', '#FFF3C2'))
    return wire + ''.join(at(x, y, off) for x, y in q), [at(x, y, on) for x, y in q]
def wall(a, w, y, h=84):   # brick parapet with a coping you can sit on
    b = a.tile(44, 24, rect(0, 0, 44, 24, '#B9604C') + rect(1, 1, 42, 10, '#C96F57', 1) + rect(-21, 13, 42, 10, '#C46850', 1) + rect(23, 13, 42, 10, '#D07C62', 1))
    return rect(0, y, w, h, b) + rect(0, y+h-16, w, 16, a.lin(('#3A1A3A', 0, 0), ('#3A1A3A', 1, .45))) + rect(-4, y-11, w+8, 14, a.lin('#F3C9A6', '#C98E74'), 2) + rect(0, y+3, w, 7, '#3A1A3A', o=.28)
def mumty(a, w=134, h=176):   # stair room with a blue door, standing on 0,0 (left edge)
    return rect(0, -h, w, h, a.lin('#E9A27C', '#D98868', a=0)) + rect(-6, -h-9, w+14, 12, '#F6CDA8', 2) + rect(w-10, -h+3, 10, h-3, '#7A3A4A', o=.3) + rect(44, -112, 58, 112, '#24507A', 2) + rect(49, -107, 48, 102, '#2F6A9C', 1) + line('M73 -107V-5M49 -58H97', '#24507A', 2.4) + circ(91, -54, 3, '#F2C14E') + ''.join(rect(50+i*17, -146, 13, 18, '#4A2A4A', 1) for i in range(3))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(('#FFB48A', 0), ('#FFC79A', .3), ('#FFE0AE', .7))), g('fw-dusk', rect(0, 0, 400, 820, a.lin(('#5B3B86', 0), ('#B24E85', .32), ('#F2736B', .54), ('#FFB061', .74)))), g('fw-night', rect(0, 0, 400, 820, a.lin(*NIGHT)), stars(a, 60, 400, 330)))
    for x, y, s in ((90, 250, 1.1), (310, 300, .8)): a.add(at(x, y, g('fw-cl', ell(0, 0, 60*s, 6*s, '#fff', o=.4), ell(26*s, 9*s, 44*s, 4.5*s, '#fff', o=.35))))
    a.add(g('fw-sun', g('fw-bob', at(222, 350, circ(0, 0, 170, a.rad(('#FFF3C0', 0, .8), ('#FFD27A', .4, .3), ('#FFD27A', 1, 0))) + circ(0, 0, 56, a.lin('#FFF6D0', '#FFB648'))))))
    a.add(g('fw-cl', *(at(x, y, line('M-8 -3Q-4 -7 0 0Q4 -7 8 -3', '#5B3358', 2)) for x, y in ((300, 262), (322, 274), (284, 282)))))
    c1, l1 = city(a, 400, 574, 100, '#C9808C'); c2, l2 = city(a, 400, 582, 62, '#8E5480'); a.add(c1, rect(0, 470, 400, 110, a.lin(('#FFD0A0', 0, 0), ('#FFD0A0', 1, .4))), c2, g('fw-win', l1, l2))
    a.add(wall(a, 400, 578, 78), rect(0, 654, 400, 170, a.lin('#D9A08C', '#A86A72')), *(line(f'M{200+(x-200)*.62:.0f} 654L{x} 820', '#8E5566', 1.4, o=.5) for x in range(-200, 700, 90)), line('M0 688H400M0 742H400', '#8E5566', 1.4, o=.5))
    a.add(rect(0, 654, 158, 24, '#3A1A3A', o=.2), at(-6, 662, mumty(a)), at(54, 478, tank(a)), at(112, 477, aerial(64)))
    a.add(rect(372, 398, 7, 262, a.lin('#6B4A5E', '#3E2A44', a=0), 2), at(334, 570, dish(a)))
    a.add(line('M128 516Q250 532 374 508', '#4A3350', 1.4), at(176, 522, shirt('#F4F1EA', '#3E7CB1', '7')), at(238, 524, path('M-20 0H20V50H-20Z', '#2B9E95') + ''.join(rect(-20, 8+i*12, 40, 4, '#F7E3C0') for i in range(4))))
    w, on = string(a, [(-14, 440), (128, 470), (376, 404), (430, 380)], 20, 7); a.add(w)
    # what is left on the terrace: a mat, tea, a guitar, books
    a.add(path('M150 700H392L420 764H122Z', '#C2405A') + ''.join(path(f'M{150+i*40.3:.0f} 700h13l{(i-2.6)*3.2+2:.0f} 64h-16Z', '#F7C35A' if i % 2 else '#2B7A78') for i in range(6)) + line('M150 700H392M122 764H420', '#F9E4BC', 2.4))
    a.add(at(318, 700, shadow(46, 6), ), at(322, 704, aguitar(a, 196), r=11), at(208, 712, shadow(62, 7)), at(205, 712, rect(-54, -34, 108, 34, a.lin('#C98B52', '#8E5630'), 2) + ''.join(rect(-54, -34+i*12, 108, 9, '#DDA469', 1) for i in range(3)) + rect(-50, -34, 7, 34, '#A86C3C') + rect(43, -34, 7, 34, '#A86C3C')))
    a.add(at(184, 678, kettle(a, 50)), *(at(x, 678, chai(a, 27)) for x in (228, 247)), at(262, 716, chai(a, 28)), at(136, 716, chai(a, 28)), at(372, 722, books(), s=.8), at(80, 700, slippers('#3E7CB1')), at(32, 712, slippers('#D94F5C'), r=0))
    a.add(g('fw-dark', rect(0, 380, 400, 440, a.lin(('#1C1748', 0, 0), ('#1C1748', .3, .52), ('#1C1748', .72, .6), ('#151238', 1, .96)))))
    a.add(g('fw-warm', ell(220, 690, 230, 120, a.rad(('#FFC46E', 0, .55), ('#FF9F5A', .5, .22), ('#FF9F5A', 1, 0)))), g('fw-steam', at(228, 646, steam()), at(247, 648, steam()), at(262, 684, steam())), *(g('fw-b', x, st=f'--i:{i}') for i, x in enumerate(on)))
def night(a, w, h, wide=False):   # later the same evening
    a.add(rect(0, 0, w, h, a.lin(('#15143C', 0), ('#241E58', .45), ('#4A2C6C', .66), ('#A3527C', .78), ('#E8786A', .86))), stars(a, 110 if wide else 70, w, h*.6)); r0, F = (690, 806) if wide else (662, 742)
    a.add(at(w*.93 if wide else 326, 130 if wide else 146, circ(0, 0, 62, a.rad(('#FFF0CC', 0, .3), ('#FFF0CC', 1, 0))) + path('M6 -18A19 19 0 1 0 18 8A15 15 0 0 1 6 -18Z', '#FFF0CC')))
    c1, l1 = city(a, w, r0+4, 104 if wide else 60, '#4B2D62'); c2, l2 = city(a, w, r0+6, 62 if wide else 34, '#2C2052'); a.add(c1, l1, c2, l2, rect(0, r0+60, w, h, '#A86A72'), wall(a, w, r0, F-r0-8), rect(0, r0-14, w, h-r0+16, a.lin(('#1C1748', 0, .3), ('#1C1748', .45, .5), ('#1A1740', .96, 1))))
    if wide:
        a.add(at(70, F, at(0, 0, mumty(a) + at(60, -185, tank(a, 100, 92)), s=1.5)), rect(62, F-278, 214, 278, '#1C1748', o=.42), rect(702, 300, 9, r0-306, '#2B2036')); w1, on = string(a, [(-20, 340), (280, F-280), (706, 306), (930, -40)], 44, 10); X, s = 440, 1.38
    else: w1, on = string(a, [(-20, 26), (210, 40), (430, 14)], 34, 7); X, s = 66, 1.08
    a.add(w1, *on); a.add(ell(X+90*s, r0-10, 250*s, 100*s, a.rad(('#FFC46E', 0, .6), ('#FF9F5A', .5, .2), ('#FF9F5A', 1, 0))))
    # on the parapet itself, close to us
    a.add(at(X-70*s, r0-10, books(), s=s) if wide else '', at(X, r0-10, kettle(a, 60), s=s), *(at(X+(62+i*27)*s, r0-10, chai(a, 34), s=s) for i in range(4)), *(at(X+(62+i*27)*s, r0-10-40*s, steam(0, 30), s=s) for i in range(4)))
    a.add(at(328 if not wide else 806, F+8, shadow(60, 7), s=s), at(330 if not wide else 806, F+8, aguitar(a, 146 if not wide else 205), s=s, r=9))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 820, 5); night(a, 400, 820); a.save(OUT + 'cover.svg'); a = Art(1440, 900, 5); night(a, 1440, 900, True); a.save(OUT + 'wide.svg')
a = Art(240, 44); w, on = string(a, [(0, 4), (240, 4)], 8, 8); a.add(w.replace('#2B2036', '#8E7FC0'), *on); a.save(OUT + 'divider.svg')
