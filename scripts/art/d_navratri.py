"""Navratri (navratri-001): ghatasthapana at home. A clay ghat stands on soil sown with barley; one touch and the shoots rise while nine
flowers, one for each day in the 2027 colour order, open around it."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/navratri-001/assets/')
NINE = [('#F5B81F', '#C98A06', '#FFE08A'), ('#2E8B47', '#1C5F30', '#7CC48C'), ('#8A8F98', '#5F646D', '#C3C7CD'), ('#F07A1D', '#B9520A', '#FFB87A'), ('#FFFFFF', '#CDBFA6', '#FFFFFF'), ('#CF2030', '#8E0F1C', '#F47A82'), ('#2447B5', '#152C78', '#7C98EC'), ('#E8599A', '#A92E68', '#FFB3D3'), ('#7A3E9D', '#4F2269', '#BE8FD8')]
NUM = '१२३४५६७८९'
def day(a, i, r=27, num=True):   # the flower of one day
    c, d, l = NINE[i]; o = ring(12, 0, petal(r, r * .3, c, stroke=d, sw=.7)) + ring(12, 0, petal(r * .74, r * .2, l, stroke=d, sw=.4), 15) + circ(0, 0, r * .46, '#FFFBF0', stroke=d, sw=1.4)
    return o + (f'<text y="{r*.2:.1f}" text-anchor="middle" font-family="Mukta,Noto Serif Devanagari,Noto Sans Devanagari,serif" font-weight="600" font-size="{r*.66:.1f}" fill="#5A1416">{NUM[i]}</text>' if num else ring(6, r * .2, circ(0, 0, r * .07, d)) + circ(0, 0, r * .09, d))
def jau(a, seed, h=62, n=9, w=40):   # a tuft of pale barley shoots
    r = random.Random(seed); o = ''
    for i in range(n):
        x = -w / 2 + w * (i + .5) / n; l = h * r.uniform(.7, 1.08); b = r.uniform(-9, 9) + x * .16; c = r.choice(('#A9C94A', '#86B53B', '#C6D96A', '#6FA235')); o += path(f'M{x-1.7:.1f} 0Q{x-1+b*.2:.1f} {-l*.6:.1f} {x+b:.1f} {-l:.1f}Q{x+2+b*.35:.1f} {-l*.55:.1f} {x+1.7:.1f} 0Z', c)
    return o
def ghat(a, h=200):   # painted clay pot with mango leaves and a coconut tied in red cloth, stands on (0,0)
    k = h / 200; c = a.lin('#8E3B1C', '#E38A52', '#C2602F', '#7A2E14', a=0); red = a.lin('#8E0F1C', '#E2343F', '#A81424', a=0)
    o = path('M-34 0H34C78 -18 82 -86 34 -104V-116H-34V-104C-82 -86 -78 -18 -34 0Z', c) + path('M-40 -124Q0 -134 40 -124L36 -112Q0 -104 -36 -112Z', c) + ell(0, -124, 40, 7, '#5E220E')
    o += line('M-68 -62Q0 -40 68 -62', '#FFF6E2', 2) + line('M-64 -36Q0 -12 64 -36', '#FFF6E2', 2) + ''.join(at(x, -43 + (1 - (x / 66) ** 2) * 21 - 8, path('M0 -7L6 5H-6Z', '#FFF6E2') if i % 2 else circ(0, 0, 3.4, '#F5B81F')) for i, x in enumerate(range(-54, 55, 12)))
    o += ''.join(line(f'M{x} {-20 + abs(x) * -.12}v8', '#FFF6E2', 2, dash='.1 4') for x in range(-48, 49, 12)) + at(0, -78, swastik(9, '#FFF6E2'))
    o += ''.join(line(f'M-34 {y}Q0 {y+7} 34 {y}', '#D4212F' if i % 2 == 0 else '#F5B81F', 3) for i, y in enumerate((-113, -109, -105)))
    o += ''.join(at(x, -122, at(0, 0, leaf(64, 12) + line('M0 0V-58', '#B7DB8A', 1)), r=d) for x, d in ((-26, -66), (26, 66), (-18, -38), (18, 38), (-6, -14), (6, 14)))
    o += path('M-32 -124C-46 -146 -40 -178 -20 -192Q-9 -199 -5 -208L5 -208Q9 -199 20 -192C40 -178 46 -146 32 -124Q0 -112 -32 -124Z', red) + path('M-4 -205C-22 -226 -30 -222 -26 -212Q-20 -202 -5 -200ZM4 -205C22 -226 30 -222 26 -212Q20 -202 5 -200Z', red) + rect(-8, -207, 16, 7, '#F5C842', 3)
    o += ''.join(line(f'M{x*.2} -199Q{x} -170 {x*.9} -122', '#7A0C18', 1.1, o=.5) for x in (-34, -18, 18, 34)) + line('M-37 -140Q0 -124 37 -140', '#F5C842', 4) + line('M-37 -140Q0 -124 37 -140', '#FFF0B8', 1.2, dash='1 4') + ''.join(at(x, y, ring(6, 0, petal(4, 1.6, '#F5C842'))) for x, y in ((-20, -160), (0, -152), (20, -160), (-10, -176), (11, -177)))
    return at(0, 0, o, s=k)
def bed(a, w=240):   # wide clay tray of soil, top edge at y=0
    f = a.lin('#8E3B1C', '#D97F48', '#A84C24', '#6E2810', a=0); return shadow(w * .5, 12, .3).replace('cy="0"', 'cy="52"') + path(f'M{-w/2} 0L{-w*.4} 48Q0 60 {w*.4} 48L{w/2} 0Z', f) + ell(0, 0, w / 2, 15, '#B9582C') + ell(0, 0, w * .47, 11.5, '#3E2415') + ''.join(circ(a.rng.uniform(-.42, .42) * w, a.rng.uniform(-6, 6), a.rng.uniform(1, 2.2), a.rng.choice(('#6B4226', '#2A170C', '#D9B25E'))) for _ in range(46)) + line(f'M{-w*.455} 16Q0 32 {w*.455} 16', '#FFF6E2', 2) + ''.join(at(x, 35 - (x / w * 4) ** 2 * 2.3, circ(0, 0, 2.6, '#FFF6E2')) for x in range(int(-w * .36), int(w * .37), 14))
def chunri(a, w=400, d=44, n=4):   # red veil hung in swags, with gota edge
    f = a.lin('#A81424', '#D92B38', '#B31A29'); sw = w / n; o = ''
    for i in range(n):
        x = i * sw; o += path(f'M{x} -4V{d*.55}Q{x+sw/2} {d*1.75} {x+sw} {d*.55}V-4Z', f) + line(f'M{x} {d*.55}Q{x+sw/2} {d*1.75} {x+sw} {d*.55}', '#F5C842', 5) + line(f'M{x} {d*.55}Q{x+sw/2} {d*1.75} {x+sw} {d*.55}', '#FFF3C4', 1.4, dash='1 5')
        o += ''.join(line(f'M{x} {d*q}Q{x+sw/2} {d*(q*2.2+.1)} {x+sw} {d*q}', '#7A0C18', 1, o=.35) for q in (.12, .3)) + ''.join(at(x + sw * t, y, ring(6, 0, petal(5, 2, '#F5C842'))) for t, y in ((.25, d * .5), (.5, d * .82), (.75, d * .5), (.5, d * .3)))
    return o + ''.join(at(i * sw, d * .5, path('M-7 0Q-11 24 -5 40H5Q11 24 7 0Z', f) + rect(-6, 38, 12, 5, '#F5C842', 2) + ''.join(line(f'M{x} 43v8', '#F5C842', 1.6) for x in (-4, 0, 4)) + circ(0, 2, 6, '#F5C842')) for i in range(n + 1))
def jyot(a, w=92):   # the lamp that burns for nine days
    b = a.lin('#7A4C0E', '#F6D36B', '#B8791F', '#6E430A', a=0); return shadow(w * .42) + path(f'M{-w*.34} 0Q{-w*.3} -10 {-w*.07} -12V-30H{w*.07}V-12Q{w*.3} -10 {w*.34} 0Z', b) + path(f'M{-w*.5} -52C{-w*.44} -22 {w*.44} -22 {w*.5} -52Z', b) + ell(0, -52, w * .5, 8, '#6E430A') + ell(0, -52, w * .43, 5.6, '#F2D27A') + g('flame', at(0, -56, glow(a, 74, '#FFC24A', .8) + flame(50)))
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, a.lin('#FBF3E4', ('#F7E8CF', .6), '#EFD8B4')), rect(0, 0, 400, 660, a.tile(50, 50, circ(25, 25, 1.4, '#D9A66A', o=.35))))
    a.add(path('M0 560H400V700H0Z', a.lin('#B5452A', '#8E2F1C')), ''.join(path(f'M{x} 560l12.5 -16l12.5 16Z', '#B5452A') + circ(x + 12.5, 540, 2, '#B5452A') for x in range(0, 400, 25)), line('M0 572H400', '#FFF1DA', 2), ''.join(circ(x, 582, 1.8, '#FFF1DA') for x in range(8, 400, 16)))
    a.add(rect(0, 676, 400, 144, a.lin('#7A2616', '#4A130B')), rect(0, 674, 400, 4, '#D9754A'))
    a.add(at(200, 516, g('halo', glow(a, 230, '#FFD36B', .75))), path('M42 516A158 158 0 0 1 358 516', stroke='#D9A66A', sw=1.6, dash='2 6', o=.9))
    for i in range(9): x, y = pt(158, 180 + i * 22.5); a.add(at(200 + x, 516 + y, circ(0, 0, 5, '#fff', stroke='#C08A4A', sw=1.4)), g(f'din d{i}', at(200 + x, 516 + y, day(a, i, 28))))
    a.add(at(200, 640, bed(a, 252)))
    for i, x in enumerate((-96, -72, -44, 44, 72, 96)): a.add(g(f'jau j{i}', at(200 + x, 640 - 4 + abs(x) * .02, jau(a, i, 92 - abs(x) * .2, 13, 36))))
    a.add(at(200, 648, ghat(a, 208)))
    for i, x in enumerate((-70, -24, 24, 70)): a.add(g(f'jau k{i}', at(200 + x, 650 - abs(x) * .07, jau(a, 20 + i, 34, 14, 48))))
    a.add(at(46, 742, shadow(44) + ell(0, -3, 42, 10, a.lin('#F6D36B', '#A8701A')) + ell(0, -5, 37, 7.6, '#C98B22') + at(-16, -12, hibiscus(a, 14)) + at(12, -14, hibiscus(a, 15)) + at(0, -24, hibiscus(a, 14))), at(350, 746, jyot(a, 84)))
    a.add(at(116, 750, conch(a, 56)), at(284, 742, ell(0, 4, 26, 6, '#1a0d08', o=.3) + ''.join(ell(0, 0 - i * 5, 22, 8, 'none', stroke=c, sw=3.4) for i, c in enumerate(('#CF2030', '#F5C842', '#2E8B47', '#CF2030')))))
    a.add(chunri(a)); a.save(OUT + 'scene.svg')
def cover():   # a frame: nine colours of flowers down the sides, the ghat with grown barley below
    a = Art(400, 820); BG = '#FFF8EA'; a.add(rect(0, 0, 400, 820, BG))
    ys = [104 + i * 66 for i in range(9)]
    for side, x in ((0, 20), (1, 380)):
        a.add(line(f'M{x} 60V{ys[-1]+60}', '#8E2F1C', 1.4)); 
        for i, y in enumerate(ys): a.add(at(x, y - 33, leaf(15, 5), r=60), at(x, y - 33, leaf(15, 5), r=-60), at(x, y, a.sym(day(a, i, 23, False))))
    a.add(rect(0, 716, 400, 104, a.lin('#B5452A', '#7A2616')), ''.join(path(f'M{x} 717l12.5 -14l12.5 14Z', '#B5452A') for x in range(0, 400, 25)), line('M0 726H400', '#FFF1DA', 2))
    a.add(at(200, 660, glow(a, 120, '#FFD36B', .8)), at(200, 762, bed(a, 200)), *(at(200 + x, 759, jau(a, 40 + i, 70 - abs(x) * .16, 9, 30)) for i, x in enumerate((-78, -54, -32, 32, 54, 78))), at(200, 766, ghat(a, 150)), *(at(200 + x, 769, jau(a, 60 + i, 24, 10, 40)) for i, x in enumerate((-56, -19, 19, 56))))
    a.add(at(48, 800, jyot(a, 58)), at(352, 800, jyot(a, 58)), chunri(a, 400, 36, 4)); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(260, 34); a.add(*(at(18 + i * 28, 17, a.sym(day(a, i, 12, False))) for i in range(9))); a.save(OUT + 'divider.svg')
