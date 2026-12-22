"""First birthday (first-birthday-001): a big foil 1 rises from behind the hill while wooden safari toys roll past."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/first-birthday-001/assets/')
INK = '#5B3A1E'
def wheel(a, r, c, cls='fb-wh'):
    return g(cls, circ(0, 0, r, a.rad('#F7D9A6', '#D9A35E', cx=.4, cy=.3, r=.8), stroke='#A86C2E', sw=1.2), circ(0, 0, r*.72, c), ''.join(line(f'M0 0L{R(pt(r*.66,i*60)[0])} {R(pt(r*.66,i*60)[1])}', '#FFF3DC', 1.6) for i in range(6)), circ(0, 0, r*.24, '#A86C2E'))
def cart(a, w, c):   # plank and wheels, standing on (0,0)
    return ell(0, 1, w*.56, 5, '#2E5A35', o=.32) + rect(-w/2, -20, w, 9, a.lin('#F3CB8C', '#C98D47'), 4.5) + ''.join(at(x*w*.33, -10, wheel(a, 11.5, c)) for x in (-1, 1)) + circ(-w/2-3, -15.5, 3.4, '#A86C2E') + circ(w/2+3, -15.5, 3.4, '#A86C2E')
def elephant(a):   # faces right
    b = a.lin('#A9D3E8', '#6FA9C9', a=70); d = '#4F8BAE'
    o = line('M-41 -62q-13 5 -11 22', d, 3.4) + path('M-55 -42l-1 9l5 -1z', d)
    o += ''.join(rect(x, -46, 18, 27, c, 6) for x, c in ((-20, d), (12, d))) + ''.join(rect(x, -46, 19, 27, b, 6) for x in (-37, -4))
    o += path('M-44 -56C-46 -88 -22 -98 0 -96C26 -95 34 -82 32 -58C30 -38 14 -36 -6 -36C-28 -36 -43 -38 -44 -56Z', b)
    o += path('M-28 -94Q-10 -99 10 -95.5Q14 -76 10 -56Q-9 -50 -28 -56Q-32 -76 -28 -94Z', '#F6A93B') + path('M-29 -62Q-9 -55 11 -62L10 -55Q-9 -48 -28 -55Z', '#E4683F') + ''.join(circ(x, -78+abs(x+9)*.05, 4.2, '#FFF3DC') for x in (-21, -9, 3))
    o += path('M46 -76C66 -74 60 -46 72 -48C80 -49 80 -58 76 -64', stroke=a.lin('#A9D3E8', '#7DB4D2'), sw=11, cap='round', join='round') + circ(40, -80, 23, b)
    o += path('M32 -98C12 -108 4 -86 10 -70C14 -58 28 -60 32 -70C37 -80 40 -92 32 -98Z', a.rad('#F9C9C4', '#7DB4D2', cx=.55, cy=.5, r=.75), stroke=d, sw=1.4)
    o += path('M46 -62Q56 -58 58 -66Q53 -65 50 -68Z', '#FFFDF6') + circ(49, -84, 3.2, '#2C3E55') + circ(50, -85.2, 1, '#fff') + circ(50, -74, 3.6, '#F59C93', o=.6)
    return cart(a, 92, '#E4683F') + o
def giraffe(a):
    b = a.lin('#FFD98A', '#F2B03E', a=70); d = '#C9822A'; s = '#C67A2C'
    o = line('M-32 -66q-9 8 -6 20', d, 2.6) + circ(-38, -44, 3.4, '#8A5420')
    o += ''.join(rect(x, -58, 9, 39, c, 4) for x, c in ((-16, d), (15, d))) + ''.join(rect(x, -58, 10, 39, b, 4) for x in (-29, 3))
    o += path('M-34 -62C-36 -80 -20 -84 0 -83L16 -132C18 -140 34 -138 33 -128L29 -66C26 -50 12 -50 -4 -50C-22 -50 -33 -50 -34 -62Z', b)
    o += ''.join(at(x, y, path('M-6 -3L0 -6L6 -2L4 5L-4 5Z', s), s=k, r=r) for x, y, k, r in ((-22, -70, 1, 0), (-8, -62, .9, 30), (4, -73, 1.05, 60), (17, -62, .9, 10), (16, -88, .9, 20), (24, -100, .8, 70), (21, -114, .75, 0), (28, -122, .6, 30), (25, -78, .8, 90)))
    o += ''.join(line(f'M{x} -146l{-2} -11', d, 2.6) + circ(x-2, -158, 3.2, '#8A5420') for x in (22, 30))
    o += path('M16 -140q-15 -4 -15 4q8 7 17 2z', d) + path('M14 -136C14 -152 34 -152 40 -144L54 -138C62 -134 58 -122 48 -123L28 -122C18 -122 14 -128 14 -136Z', b) + ell(50, -130.5, 8.6, 6.6, '#FFEFCB') + circ(53, -132, 1.2, s) + line('M44 -126q5 2 9 0', s, 1.3)
    o += circ(35, -139, 3, '#4A2F16') + circ(36, -140, 1, '#fff') + path('M14 -92Q22 -86 30 -89L29.5 -81Q21 -78 12 -85Z', '#2E9C94') + circ(21, -80, 4.4, '#FFF3DC', stroke='#2E9C94', sw=1.6)
    return cart(a, 78, '#2E9C94') + o
def lion(a):
    b = a.lin('#FBC873', '#EE9B3C', a=70); d = '#C4702A'
    o = line('M-38 -50q-18 -4 -15 -24', d, 3.4) + at(-53, -76, path('M0 6C-9 0 -6 -10 2 -13C7 -6 6 2 0 6Z', '#B5532A'))
    o += ''.join(rect(x, -44, 15, 25, c, 6) for x, c in ((-20, d), (10, d))) + ''.join(rect(x, -44, 16, 25, b, 6) for x in (-36, -4)) + path('M-42 -50C-43 -70 -26 -74 -4 -73C18 -72 24 -60 22 -48C20 -34 6 -34 -10 -34C-28 -34 -41 -36 -42 -50Z', b)
    o += at(24, -68, ring(13, 21, circ(0, 0, 8.2, '#C8602E')) + circ(0, 0, 25, '#D9743A') + ring(13, 17, circ(0, 0, 5.6, '#E88B46'), 14))
    o += at(24, -68, ''.join(circ(x*14, -14, 5.6, '#FBC873') + circ(x*14, -14, 2.8, '#F59C93') for x in (-1, 1)) + circ(0, 0, 18, a.lin('#FFDD9C', '#F8BC63')) + ell(0, 7, 9.5, 7.4, '#FFF3DC') + path('M-4 1.6Q0 -.6 4 1.6Q3 6 0 6.4Q-3 6 -4 1.6Z', '#7A3414') + line('M0 6.4v2.6M0 9q-3 3.4 -6 1M0 9q3 3.4 6 1', '#7A3414', 1.3) + ''.join(circ(x*7, -4, 2.4, '#4A2F16') + circ(x*7+.8, -4.8, .8, '#fff') + circ(x*12, 4, 2.8, '#F59C93', o=.65) for x in (-1, 1)))
    o += at(24, -95, path('M-9 0Q0 3 9 0L0 -22Z', '#2F86B8') + ell(0, -.3, 9, 2.4, '#1F6A96') + line('M-5 -8L4 -11M-2.6 -14.6L2 -16', '#FFF3DC', 2) + circ(0, -23, 3.6, '#FFD15C'))
    return cart(a, 84, '#2F86B8') + o
def one(a, cs=('#FFE79C', '#F9B934', '#E08A14')):   # foil number balloon: bottom centre at (0,0), 236 tall
    d = 'M-46 -168L4 -214H26V-46H50V-14H-52V-46H-18V-152L-34 -140Z'; f = a.lin(cs[0], cs[1], cs[2], a=60)
    o = path(d, cs[2], stroke='#C46E0B', sw=33, join='round') + path(d, f, stroke=f, sw=28, join='round')
    o += line('M-46 -174L4 -221H20', '#FFF6D2', 7, o=.85) + line('M33 -204V-60', '#D67E10', 5, o=.45) + line('M-55 -50V-14', '#FFF6D2', 5, o=.7) + line('M-18 -126V-62', '#FFF6D2', 6, o=.55) + line('M-46 -5H48', '#C46E0B', 4, o=.4)
    o += ''.join(line(d_, '#D67E10', 1.5, o=.6) for d_ in ('M-58 -172l7 4M-52 -182l6 6M58 -44l-8 3M60 -22l-8 -1M-62 -30l8 -1M10 -228l2 8M26 -227l-1 8M38 -150l-7 1M39 -110l-8 0M-29 -96l7 1',))
    return path('M-6 6L0 -4L6 6Q0 9 -6 6Z', '#E08A14') + o + at(-14, -188, star5(7, '#fff', .8), r=14)
def acacia(s, c='#5B9A63'): return at(0, 0, line('M0 0Q3 -22 -3 -36M1 -20Q12 -30 17 -39M0 -26Q-12 -32 -18 -40', '#8A6038', 3) + ell(0, -47, 34, 10, c) + ell(-13, -53, 19, 8, '#76B374') + ell(15, -54, 16, 7, '#6AAA6B'), s=s)
def grass(a, x, y, s=1): return at(x, y, ''.join(line(f'M0 0Q{k*.5} -8 {k} -14', '#4E9A58', 2) for k in (-7, -2, 3, 8)), s=s)
def sky(a, h): return rect(0, 0, 400, h, a.lin(('#58B4DE', 0), ('#A5DAEE', .42), ('#FFE9B8', .68), ('#FFD686', 1)))
def cord(p):   # the parade string through the three carts
    return ''.join(line(f'M{x1} {y}Q{(x1+x2)/2} {y+7} {x2} {y}', '#C2453A', 2.2) for x1, x2, y in p)
def scene():
    a = Art(400, 820); r = a.rng
    a.add(sky(a, 600), at(200, 400, glow(a, 210, '#FFF0B8', .95)), g('fb-rays', at(200, 400, ring(18, 96, path('M-7 0L0 -190L7 0Z', a.lin(('#FFF6D2', 0, 0), ('#FFF6D2', 1, .6)))))))
    a.add(g('fb-c1', at(66, 246, cloud(120))), g('fb-c2', at(338, 232, cloud(86, o=.8))), g('fb-c1', at(300, 432, cloud(76, o=.7))))
    a.add(path('M0 520Q60 470 130 500Q210 456 290 498Q350 474 400 506V640H0Z', '#A9D6A6'), at(52, 516, acacia(.8, '#7CB886')), at(352, 520, acacia(.95, '#7CB886')), at(112, 512, acacia(.45, '#8CC494')))
    a.add(g('fb-one', at(200, 470, line('M0 4C-14 60 16 120 2 340', '#FFFDF6', 2.2) + at(0, 0, one(a), s=.9))))
    a.add(line('M22 575V462M378 575V462', '#C98D47', 6), circ(22, 459, 6, '#E4683F'), circ(378, 459, 6, '#E4683F'), g('fb-bunt', at(22, 466, bunting(a, 356, 0, 17, 13, ('#E4683F', '#FFFDF6', '#2F86B8', '#F9B934', '#2E9C94')))))
    a.add(path('M0 566Q100 536 210 552Q320 566 400 540V820H0Z', a.lin('#8CCB7E', '#5FAE67')), path('M0 648Q120 632 220 640Q320 648 400 634V704Q300 712 200 706Q100 700 0 712Z', a.lin('#F9DFA6', '#EDC47A')), path('M0 712Q100 700 200 706Q300 712 400 704V820H0Z', a.lin('#67B36A', '#3F8F52')))
    a.add(*(grass(a, r.uniform(8, 392), r.uniform(575, 628), .8) for _ in range(16)), *(grass(a, r.uniform(8, 392), r.uniform(730, 810), 1.3) for _ in range(16)), *(at(r.uniform(10, 390), r.uniform(722, 812), jasmine(a, 6, '#FFFDF6')) for _ in range(14)))
    a.add(g('fb-parade', cord(((-30, 24, 674), (122, 156, 676), (240, 275, 676), (365, 440, 676))), g('fb-toy fb-t0', at(73, 690, elephant(a))), g('fb-toy fb-t1', at(198, 692, giraffe(a))), g('fb-toy fb-t2', at(320, 691, lion(a)))))
    a.add(g('fb-cord', line('M352 -260V282', '#FFFDF6', 3), line('M352 -260V282', '#E4683F', 3, dash='7 9'), circ(352, 300, 17, 'none', stroke='#A86C2E', sw=9), circ(352, 300, 17, 'none', stroke=a.lin('#FFDFA6', '#E0A654'), sw=6.4), circ(352, 282, 5, '#E4683F')))
    a.save(OUT + 'scene.svg')
def cake1(a):
    return ell(0, 2, 58, 7, '#2E5A35', o=.3) + ell(0, -3, 56, 8, '#FFFDF6', stroke='#BFD9E3', sw=1.4) + rect(-40, -44, 80, 40, a.lin('#FFF6E2', '#F6D9A2', a=0), 7) + path('M-40 -38Q-40 -48 -30 -48H30Q40 -48 40 -38V-30q-5 8 -10 0q-5 -5 -10 2q-5 10 -10 0q-5 -7 -10 0q-5 9 -10 0q-5 -7 -10 1q-5 7 -10 0q-5 -5 -10 -3Z', '#58B4DE') + ''.join(circ(x, -13, 3.6, c) for x, c in zip(range(-30, 31, 12), ('#E4683F', '#F9B934', '#2E9C94') * 2)) + at(0, -47, candle(a, 28, ('#E4683F', '#FFFDF6')))
def cover():
    a = Art(400, 480); r = a.rng
    a.add(rect(0, 0, 400, 480, a.lin(('#58B4DE', 0), ('#A5DAEE', .5), ('#FFE9B8', .8), ('#FFE9B8', 1))), at(200, 190, glow(a, 230, '#FFF0B8', .95)), at(200, 190, ring(18, 90, path('M-8 0L0 -230L8 0Z', a.lin(('#FFF6D2', 0, 0), ('#FFF6D2', 1, .55))))))
    a.add(at(52, 118, cloud(110)), at(352, 160, cloud(100, o=.85)), bunting(a, 400, 34, 14, 13, ('#E4683F', '#FFFDF6', '#2F86B8', '#F9B934', '#2E9C94')))
    a.add(path('M0 372Q90 322 190 350Q300 316 400 352V480H0Z', '#A9D6A6'), at(30, 362, acacia(.8, '#7CB886')), at(372, 356, acacia(.9, '#7CB886')))
    a.add(confetti(a, 26, 400, 250, ('#E4683F', '#FFFDF6', '#2F86B8', '#F9B934')))
    a.add(at(200, 326, line('M0 4C-10 30 -16 50 -53 74', '#FFFDF6', 2.2) + one(a)))
    a.add(path('M0 398Q110 372 220 386Q330 396 400 378V480H0Z', a.lin('#8CCB7E', '#6DB970')), *(grass(a, r.uniform(8, 392), r.uniform(400, 424), .8) for _ in range(12)))
    a.add(cord(((-10, 45, 418),)), at(98, 434, elephant(a), s=1.06), at(300, 436, giraffe(a), s=1.05), at(207, 446, cake1(a), s=.92), *(at(x, y, jasmine(a, 6, '#FFFDF6')) for x, y in ((22, 440), (160, 452), (262, 456), (374, 444), (60, 456), (340, 460))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 56); a.add(line('M6 46H234', '#C98D47', 2), cord(((94, 104, 41), (138, 150, 41))), at(68, 48, elephant(a), s=.42), at(120, 48, giraffe(a), s=.3), at(172, 48, lion(a), s=.42)); a.save(OUT + 'divider.svg')
