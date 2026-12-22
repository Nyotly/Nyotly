"""Dandiya Night (dandiya-001): two ribbon-wrapped dandiya sticks strike over a lit party plot full of dancers."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dandiya-001/assets/')
PINK, LIME, CYAN, SUN, NIGHT = '#FF3D9A', '#C6F432', '#2FD9E8', '#FFC22E', '#170A38'
SKIN = '#C98457'
def mirror(r, c=SUN): return ring(10, r * 1.02, circ(0, 0, r * .24, c)) + circ(0, 0, r, '#E9F6FF') + path(f'M{-r*.7} {r*.2}A{r*.75} {r*.75} 0 0 1 {r*.2} {-r*.7}L{r*.55} {-r*.35}L{-r*.35} {r*.6}Z', '#A9C8EE')
def tassel(c1, c2, l=46): return line(f'M0 0Q3 {l*.2} 0 {l*.4}', c2, 2) + circ(0, l * .4, 4.6, SUN) + path(f'M-4 {l*.44}L-9 {l}Q0 {l*1.06} 9 {l}L4 {l*.44}Z', c1) + line(f'M-3 {l*.5}L-5 {l*.98}M0 {l*.5}V{l}M3 {l*.5}L5 {l*.98}', c2, 1.2) + circ(0, l * 1.1, 3.6, '#F6D36B')
def stick(a, l, cs, lean, w=21):   # dandiya: lacquered wood wrapped in ribbon and gota, tassels at the held end; tassels hang straight although the stick leans
    cp = a.clip(rect(-w / 2, -l / 2, w, l, '#000', w * .3)); n = int(l / 22) + 2; o = ''
    for i in range(n): y = -l / 2 - 14 + i * 22; o += path(f'M{-w} {y+15}L{w} {y-9}V{y+4}L{-w} {y+28}Z', cs[i % len(cs)]) + line(f'M{-w} {y+15}L{w} {y-9}', '#FFF3C4', 1.6, dash='2 2.4')
    o = f'<g clip-path="{cp}">{rect(-w/2, -l/2, w, l, cs[0])}{o}{rect(-w/2, -l/2, w, l, a.lin(("#1a0538", 0, .55), ("#fff", .32, .42), ("#fff", .5, 0), ("#1a0538", 1, .6), a=0))}</g>'
    gd = a.lin('#9A5A10', '#FFE79A', '#D9942B', '#7A4A0C', a=0)
    for y in (-l * .5, -l * .36, l * .2, l * .44): o += rect(-w * .58, y, w * 1.16, l * .035, gd, 3)
    o += rect(-w * .55, l * .235, w * 1.1, l * .2, a.lin('#5A0F3A', '#C4256E', '#5A0F3A', a=0)) + ''.join(at(0, l * (.265 + .05 * i), a.sym(mirror(4.6))) for i in range(4))
    return at(0, l * .485, tassel(cs[1], cs[2], 54), r=-lean - 10) + at(0, l * .485, tassel(cs[0], cs[1], 44), r=-lean + 14) + o
def dancer(a, skirt, hem, top, f=1, man=False):   # 100 high, stands on (0,0); a raised pair of small sticks
    st = lambda x, y, r: at(x, y, line('M0 7L0 -25', SUN, 2.8) + line('M0 -4L0 -8M0 -14L0 -18', PINK, 2.8), r=r); o = ''
    if man:
        o += line('M-4 -42L-7 -22L-10 -2', '#F4ECFF', 6.4) + line('M4 -42L15 -27L10 -11', '#F4ECFF', 6.4) + line('M-10 0h-5M10 -9l6 2', '#8A3A12', 3.4)
        o += path('M-8 -74Q0 -78 8 -74L6 -58C10 -50 17 -44 21 -40Q10 -33 0 -36Q-10 -33 -21 -40C-17 -44 -10 -50 -6 -58Z', top) + line('M-20 -40.5Q-10 -34 0 -37Q10 -34 20 -40.5', hem, 2.6) + line('M-6.4 -57Q0 -54 6.4 -57', skirt, 3.4) + line('M0 -75V-60', hem, 1.6)
    else:
        o += line('M-6 1h-5M7 1h5', SKIN, 3.4) + path('M-6 -58C-11 -40 -27 -20 -38 -8C-26 3 -14 -4 0 1C14 -4 26 3 38 -8C27 -20 11 -40 6 -58Z', skirt)
        o += path('M-38 -8C-26 3 -14 -4 0 1C14 -4 26 3 38 -8L33 -14C22 -5 12 -11 0 -6.500C-12 -11 -22 -5 -33 -14Z', hem) + line('M-28 -19C-18 -13 -10 -17 0 -13C10 -17 18 -13 28 -19', '#fff', 1.6, dash='.1 4.2') + ''.join(line(f'M{x*.2} -52L{x} -17', '#fff', .8, o=.4) for x in (-20, -9, 9, 20))
        o += path('M-7 -74Q0 -78 7 -74L6 -63H-6Z', top) + rect(-5.4, -63, 10.8, 6, SKIN) + line('M7 -73C16 -56 13 -44 24 -34M-6 -58Q2 -62 7 -73', hem, 3.4)
    c = SKIN
    o += line('M8 -72L19 -79L17 -94', c, 4.4) + line('M-8 -72L-20 -70L-24 -84', c, 4.4) + st(17, -95, -38) + st(-24, -86, 26)
    o += rect(-2.2, -80, 4.4, 7, c) + circ(0, -86, 6.6, c)
    o += (path('M-8 -87C-9 -97 8 -99 8.500 -88Q0 -92 -8 -87Z', top) + path('M6 -92L12 -99L9 -89Z', hem) + line('M-7 -89Q0 -94 8 -90', hem, 1.6)) if man else (path('M-6.800 -86C-8 -95 7 -96 6.800 -86Q2 -91 -6.800 -86Z', '#2A0F2E') + circ(-6, -92, 4, '#2A0F2E') + ''.join(circ(-6 + x, -95.5 + abs(x) * .4, 1.2, '#fff') for x in (-3, 0, 3)))
    return at(0, 0, o, sx=f)
TEAM = [(PINK, LIME, CYAN, 1, 0), (CYAN, SUN, LIME, -1, 1), (SUN, PINK, '#8A3DF0', 1, 0), (LIME, PINK, '#FF7A2E', -1, 0), ('#8A3DF0', LIME, PINK, 1, 1), (CYAN, PINK, SUN, 1, 0), (PINK, SUN, LIME, -1, 0)]
def crowd(a, xs, y, s, k0=0, cls='dn'):
    return ''.join(at(x, y + (abs(x - 200) / 200) ** 2 * -8, ell(0, 1, 34, 6, '#0A0320', o=.5) + g(f'{cls} d{i%2}', a.sym(dancer(a, *(TEAM[(i + k0) % 7][:3]), f=TEAM[(i + k0) % 7][3], man=bool(TEAM[(i + k0) % 7][4])))), s=s) for i, x in enumerate(xs))
def neon(x1, y1, x2, y2, sag, n, cs):   # a sagging wire with coloured bulbs
    o = line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', '#6A4AA8', 1.2); on = ''
    for i in range(1, n): t = i / n; x, y, c = x1 + (x2 - x1) * t, y1 + (y2 - y1) * t + sag * 4 * t * (1 - t) + 4, cs[i % len(cs)]; o += circ(x, y, 3.2, '#4A2C82'); on += circ(x, y, 9, c, o=.28) + circ(x, y, 3.6, c)
    return o, on
def chaklo(a, w=150):   # square mirror-work hanging that Gujarati homes put on the wall, used as the backdrop of the stage
    b = w / 2; o = rect(-b, -b, w, w, '#5B1A86', 6) + rect(-b + 6, -b + 6, w - 12, w - 12, 'none', 4, stroke=LIME, sw=2, dash='6 4')
    o += path(f'M0 {-b*.82}L{b*.82} 0L0 {b*.82}L{-b*.82} 0Z', '#C4256E') + path(f'M0 {-b*.62}L{b*.62} 0L0 {b*.62}L{-b*.62} 0Z', '#2B1160') + ring(8, 0, petal(b * .5, b * .15, SUN)) + ring(8, 0, petal(b * .3, b * .09, PINK), 22.5)
    o += circ(0, 0, 1, SUN) + at(0, 0, a.sym(mirror(8, LIME))) + ''.join(at(x * b * .72, y * b * .72, ring(6, 0, petal(15, 5, CYAN)) + a.sym(mirror(5.5))) for x in (-1, 1) for y in (-1, 1)) + ''.join(at(*pt(b * .7, d), a.sym(mirror(5.5))) for d in (0, 90, 180, 270))
    return o + ''.join(at(-b + w * (i + .5) / 9, b, path('M-8 0H8L0 15Z', (LIME, PINK, CYAN, SUN)[i % 4]) + circ(0, 17, 2.6, SUN)) for i in range(9))
def ground(a, y): return rect(0, y, 400, 830 - y, a.lin('#4A1B8C', '#2A0F5E', '#170A38'))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#0E0526', '#2A0F5E', ('#6A1E8E', .56), '#B02A86')), stars(a, 46, 400, 210, '#E9D9FF'))
    # the plot: poles, wires of bulbs, stage with a mirror-work hanging
    on = ''
    for x1, y1, x2, y2, sg, n in ((-10, 236, 200, 262, 22, 11), (200, 262, 410, 236, 22, 11), (-10, 300, 110, 330, 14, 8), (290, 330, 410, 300, 14, 8)):
        o, l = neon(x1, y1, x2, y2, sg, n, (PINK, LIME, CYAN, SUN)); a.add(o); on += l
    a.add(g('beam', path('M40 610L120 200H230Z', a.lin((LIME, 0, 0), (LIME, 1, .34))), path('M360 610L170 200H280Z', a.lin((PINK, 0, 0), (PINK, 1, .38)))))
    a.add(ground(a, 596), rect(92, 560, 216, 40, '#33106B', 4), rect(92, 560, 216, 5, LIME), *(rect(98 + i * 21, 572, 15, 22, '#4A1B8C', 3) for i in range(10)), at(200, 474, chaklo(a, 150)))
    for x in (66, 334): a.add(rect(x - 20, 500, 40, 98, '#12062F', 4), circ(x, 526, 12, '#33106B', stroke='#6A4AA8', sw=2), circ(x, 566, 16, '#33106B', stroke='#6A4AA8', sw=2), circ(x, 566, 5, PINK))
    a.add(g('bulbs', on)); a.add(crowd(a, (30, 78, 128, 274, 322, 372), 626, .62, 1, 'dn far'))
    a.add(at(200, 690, f'<g transform="scale(1 .3)">' + ''.join(g(f'beat b{i}', circ(0, 0, 74 + i * 52, 'none', stroke=c, sw=7 - i)) for i, c in enumerate((SUN, PINK, LIME, CYAN))) + '</g>'))
    a.add(crowd(a, (54, 148, 252, 346), 718, 1.08, 0, 'dn'))
    a.add(at(200, 372, g('flashglow', glow(a, 210, '#FFD9F0', .85))))
    a.add(*(at(200, 372, g(f'ring r{i}', circ(0, 0, r, 'none', stroke=c, sw=w))) for i, (r, c, w) in enumerate(((78, LIME, 5), (122, PINK, 4), (172, CYAN, 3)))))
    a.add(at(200, 372, g('rays', ''.join(at(0, 0, path(f'M-3.500 -34L0 {-l}L3.500 -34Z', c), r=i * 22.5 + 11) for i, (l, c) in enumerate(((118, SUN), (84, '#fff'), (132, LIME), (88, PINK)) * 4)))))
    # the sticks cross on (200, 372); their centres sit a little lower so that the upper parts strike
    a.add(at(176, 408, g('stk L', circ(0, 0, 60, '#fff', fo=0) + at(0, 0, stick(a, 262, (PINK, LIME, SUN), 34), r=34))), at(224, 408, g('stk R', circ(0, 0, 60, '#fff', fo=0) + at(0, 0, stick(a, 262, (CYAN, PINK, LIME), -34), r=-34))))
    a.add(at(200, 372, g('spark', star5(17, '#fff') + ring(8, 27, circ(0, 0, 2.6, SUN)))))
def cover(a):   # full screen: words on the quiet night sky, the raas in full swing below
    a.add(rect(0, 0, 400, 820, a.lin((NIGHT, 0), (NIGHT, .6), ('#3A1470', .74), '#8E1F82')), stars(a, 30, 400, 470, '#CDB8FF'))
    for x1, y1, x2, y2, sg, n in ((-10, 6, 410, 6, 26, 17),):
        o, l = neon(x1, y1, x2, y2, sg, n, (PINK, LIME, CYAN, SUN)); a.add(o, l)
    a.add(at(200, 690, glow(a, 250, '#FF5DB0', .55)), at(200, 590, ''.join(circ(0, 0, 66 + i * 34, 'none', stroke=c, sw=3, so=.75 - i * .15) for i, c in enumerate((SUN, PINK, LIME, CYAN)))))
    a.add(at(188, 596, stick(a, 176, (PINK, LIME, SUN), 36, 16), r=36), at(212, 596, stick(a, 176, (CYAN, PINK, LIME), -36, 16), r=-36), at(200, 576, star5(12, '#fff')))
    a.add(rect(0, 726, 400, 100, a.lin('#4A1B8C', NIGHT)), crowd(a, (24, 72, 122, 278, 328, 376), 744, .74, 1), crowd(a, (50, 150, 250, 350), 806, 1.14, 0))
def mini(c1, c2): return line('M0 26q3 6 0 12', c2, 1.6) + circ(0, 40, 2.6, SUN) + rect(-4, -26, 8, 52, c1, 3) + ''.join(path(f'M-4 {-14+i*13}L4 {-20+i*13}V{-14+i*13}L-4 {-8+i*13}Z', c2) for i in range(3)) + rect(-4.6, -26, 9.2, 4, SUN, 1.5) + rect(-4.6, 21, 9.2, 5, SUN, 1.5)
a = Art(400, 820, 4); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820, 9); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 76); a.add(*(circ(120 + s * (46 + i * 17), 38, 5.5 - i * .8, (LIME, PINK, CYAN, SUN)[i]) for s in (-1, 1) for i in range(4)), at(116, 34, mini(PINK, LIME), r=42), at(124, 34, mini(CYAN, PINK), r=-42)); a.save(OUT + 'divider.svg')
