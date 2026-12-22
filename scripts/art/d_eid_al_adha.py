"""Eid al-Adha (eid-al-adha-001): a carved jaali screen in a pointed arch folds open on a sunrise courtyard. Trees and pattern only, no animals."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/eid-al-adha-001/assets/')
WOOD = ('#5A2E14', '#A5653A', '#DDA067')
def zellij(a, s=44, g0='#1F7A78', cs=('#F4E3C6', '#B8492B', '#E3A548')):   # star-and-cross tilework
    c = s / 2; T = f'translate({c} {c})'
    return a.tile(s, s, rect(0, 0, s, s, g0) + star8(c * .97, cs[0], t=T) + star8(c * .74, cs[1], t=T) + star8(c * .5, cs[0], t=T) + star8(c * .3, cs[2], t=T) + ''.join(at(x, y, star8(s * .13, cs[2]) + star8(s * .07, cs[0])) for x in (0, s) for y in (0, s)))
def lattice(a, s=30):   # pierced star-and-cross wood: the holes stay open, the light comes through
    c = s / 2; T = f'translate({c} {c})'; k = lambda col, w, dy=0: star8(c, 'none', stroke=col, sw=w, t=f'translate({c} {c+dy})') + star8(c * .42, 'none', stroke=col, sw=w * .8, t=f'translate({c} {c+dy})') + ''.join(line(f'M{c+math.cos(t)*c*.42:.1f} {c+dy+math.sin(t)*c*.42:.1f}L{c+math.cos(t)*c*.78:.1f} {c+dy+math.sin(t)*c*.78:.1f}', col, w * .8) for t in (i * math.pi / 4 + math.pi / 8 for i in range(8)))
    return a.tile(s, s, k('#4A2410', 4.4, .7) + k('#9A5B31', 3) + k('#D9A06C', .9, -.6))
def datepalm(a, h=200, c=('#5D8F5A', '#2F6B58')):   # stands on (0,0)
    tr = a.tile(9, 8, rect(0, 0, 9, 8, '#8A5A34') + path('M0 8L4.5 1L9 8Z', '#6B4023') + line('M0 8L4.5 1L9 8', '#B98455', .8)); y = -h * .66
    def frond(l, col): return path(f'M0 0Q{l*.45} {-l*.42} {l} {-l*.02}Q{l*.5} {-l*.3} 0 0Z', col) + ''.join(line(f'M{l*t:.1f} {-l*(.84*t*(1-t)*1+.02*t*t):.1f}l{l*.05:.1f} {l*(.1+.17*math.sin(math.pi*t)):.1f}', col, 2.1) for t in (i / 13 for i in range(1, 13)))
    o = path(f'M{-h*.045} 0Q{-h*.02} {-h*.3} {-h*.03} {y}H{h*.03}Q{h*.02} {-h*.3} {h*.045} 0Z', tr)
    F = [a.sym(frond(h * .4, k)) for k in c]
    for i, (r, m) in enumerate(((32, 1), (32, -1), (8, 1), (8, -1), (-46, 1), (-46, -1), (-20, 1), (-20, -1), (-74, 1), (-74, -1))): o += f'<g transform="translate(0 {y:.0f}) scale({m} 1) rotate({r})">{F[(i // 2) % 2]}</g>'
    return o + ''.join(line(f'M0 {y:.0f}q{x*.6:.0f} 2 {x} 14', '#D98B32', 1.6) + ''.join(ell(x + dx, y + 16 + dy, 2, 2.9, '#B8562A' if (dx + dy) % 2 else '#E09A3C') for dx, dy in ((-3, 0), (3, 1), (0, 4), (-4, 7), (4, 8), (0, 11), (-1, 16))) for x in (-13, 12))
def olive(a, h=120, pot=('#0F5554', '#49A7A1')):   # a small olive tree in a glazed pot, stands on (0,0)
    r = random.Random(5); p = a.lin(pot[0], pot[1], pot[0], a=0); w = h * .34
    o = shadow(w * .8, w * .16, .3, '#3a160a') + path(f'M{-w*.36} 0H{w*.36}C{w*.5} {-h*.1} {w*.56} {-h*.18} {w*.5} {-h*.28}H{-w*.5}C{-w*.56} {-h*.18} {-w*.5} {-h*.1} {-w*.36} 0Z', p) + rect(-w * .57, -h * .32, w * 1.14, h * .05, p, 3) + ''.join(at(x * w, -h * .14, star8(5, '#F4E3C6') + star8(2.4, '#B8492B')) for x in (-.28, 0, .28))
    o += line(f'M0 {-h*.31}C{-h*.06} {-h*.42} {h*.05} {-h*.48} 0 {-h*.6}M0 {-h*.5}Q{h*.09} {-h*.56} {h*.1} {-h*.68}M{-h*.01} {-h*.46}Q{-h*.1} {-h*.54} {-h*.12} {-h*.66}', '#7A5A3C', h * .035)
    L = [a.sym(petal(h * .1, h * .024, k)) for k in ('#8FAE8A', '#4F7F5C', '#BCD0AC')]
    for i in range(118):
        t = r.uniform(0, 6.28); q = math.sqrt(r.random()); x, y = math.cos(t) * q * h * .25, -h * .78 + math.sin(t) * q * h * .2; o += at(x, y, L[i % 3], r=math.degrees(math.atan2(y + h * .72, x)) + 90 + r.uniform(-50, 50))
    return o + ''.join(ell(math.cos(i * 2.4) * h * (.05 + .015 * i), -h * .76 + math.sin(i * 2.4) * h * (.04 + .012 * i), 2.1, 2.9, '#4A3B5C' if i % 3 else '#7C8F3A') for i in range(12))
def beyond(a, y, w=240, cover=False, ph=196):   # the sunrise side: mosque, palms and a water channel; ground line at y
    o = '' if cover else rect(0, 150, 400, y - 150, a.lin(('#7FBDB6', 0), ('#CFE0CB', .4), ('#FBE3B8', .68), ('#F7B27A', 1)))
    o += g('sun', at(200, y - 96, glow(a, 120, '#FFE3A3', .9) + circ(0, 0, 34, a.rad('#FFFDF0', '#FFD98A')))) + path(f'M0 {y-20}Q70 {y-44} 150 {y-22}T400 {y-30}V{y+8}H0Z', '#DFA06C')
    return o + at(200, y + 2, mosque(a, w, '#C46B43' if not cover else '#CF7C53', '#FFF0CB')) + at(96, y + 6, datepalm(a, ph)) + at(308, y + 6, datepalm(a, ph * .86))
def tiles(a, y, H, op=.3):
    t = a.tile(40, 40, rect(0, 0, 40, 40, '#D99B6A') + path('M20 0L40 20L20 40L0 20Z', '#EBC296') + star8(7, '#B8562F', t='translate(20 20)') + star8(4, '#1F7A78'))
    return f'<g transform="translate(200 {y}) scale(1.5 .55)">{rect(-200, 0, 400, (H - y) / .55, t)}</g>' + rect(0, y, 400, H - y, a.lin(('#5A1F10', 0, op + .25), ('#5A1F10', .3, op * .3), ('#5A1F10', 1, op + .2)))
def wall(a, A, y, x0=34, top=228):   # tiled frame with the arch A cut out of it
    fr = f'M{x0} {top}H{400-x0}V{y}H{x0}Z'
    hole = lambda f, **k: f'<path fill-rule="evenodd" d="{fr}{A}" fill="{f}"/>'
    return hole(zellij(a)) + hole(a.lin(('#3A1208', 0, .32), ('#3A1208', .2, 0), a=90)) + path(fr, 'none', stroke='#F4E3C6', sw=5) + path(fr, 'none', stroke='#7A2C17', sw=1.4) + path(A, 'none', stroke='#7A2C17', sw=13) + path(A, 'none', stroke='#F4E3C6', sw=8) + path(A, 'none', stroke='#1F7A78', sw=2)
def shift(d, x, y):   # move an absolute path made of M V H C Z
    o = ''; 
    for c, n in re.findall(r'([MVHCZ])([^MVHCZ]*)', d):
        v = [float(q) for q in re.findall(r'-?[\d.]+', n)]; o += c + ' '.join('%.1f' % (q + (y if c == 'V' or (c != 'H' and i % 2) else x)) for i, q in enumerate(v))
    return o
def leaf_door(a, side, y, w, h):   # one half of the screen, drawn in picture coordinates
    r = w / 2; s = side; X = lambda q: 200 + s * q
    d = f'M{X(0)} {y}V{y-h}C{X(r*.42):.1f} {y-h*.88:.1f} {X(r)} {y-h*.8:.1f} {X(r)} {y-h*.56:.1f}V{y}Z'; m = a.lin(WOOD[0], WOOD[1], WOOD[2], WOOD[1], WOOD[0], a=0)
    o = path(d, lattice(a)) + path(d, a.lin(('#3a1808', 0, .3), ('#3a1808', .5, 0)))
    o += rect(min(X(0), X(r)), y - 112, r, 112, m) + rect(min(X(14), X(r - 14)), y - 98, r - 28, 84, a.lin('#6B3819', '#8A4E28'), 2, stroke='#D9A06C', sw=1.2)
    o += at(X(r / 2), y - 56, star8(36, 'none', stroke='#D9A06C', sw=2) + star8(26, '#A5653A') + ring(8, 0, petal(22, 5, '#DDA067')) + star8(7, '#5A2E14')) + ''.join(at(X(x), z, star8(7, '#C68A55')) for x in (24, r - 24) for z in (y - 88, y - 24))
    o += rect(min(X(0), X(r)), y - 122, r, 11, m) + rect(min(X(0), X(r)), y - 262, r, 8, m)
    return o + path(d, 'none', stroke=m, sw=15) + path(d, 'none', stroke='#E8B988', sw=1.2, so=.8) + circ(X(13), y - 170, 8, 'none', stroke='#F2C76B', sw=2.6) + circ(X(13), y - 179, 4, '#C98B22')
def scene():
    a = Art(400, 820); y = 652; w, h = 268, 404; A = shift(pointed(w, h), 200, y)
    a.add(rect(0, 0, 400, 820, a.lin('#A9482C', '#BC5B39', '#A2452A')), rect(0, 0, 400, 300, a.rad(('#D98358', 0, .55), ('#D98358', 1, 0), cy=.45, r=.6)))
    a.add(rect(0, 26, 400, 14, zellij(a, 14)), line('M0 24H400M0 42H400', '#F4E3C6', 1.6, o=.8))
    cp = a.clip(path(A, '#000'))
    a.add(f'<g clip-path="{cp}">' + beyond(a, 622) + rect(60, 622, 280, 40, a.lin('#E8B27C', '#D59564')) + path('M188 622H212L232 656H168Z', a.lin('#FCE9C6', '#6FB5B0')) + g('leaf ll', leaf_door(a, -1, y, w, h)) + g('leaf lr', leaf_door(a, 1, y, w, h)) + '</g>')
    a.add(wall(a, A, y), rect(0, y - 2, 400, 172, '#D99B6A'), tiles(a, y + 12, 820), rect(0, y - 3, 400, 16, a.lin('#F4E3C6', '#C98C5C')), rect(0, y + 11, 400, 3, '#7A2C17'))
    a.add(g('spill', path(f'M78 {y+14}H322L392 820H8Z', a.lin(('#FFF2CF', 0, .85), ('#FFE1A6', .6, .35), ('#FFE1A6', 1, 0)))))
    for x, s in ((52, 1), (348, 1.0)): a.add(at(x, 722, olive(a, 164)))
    a.add(g('dawn', rect(0, 0, 400, 820, a.rad(('#FFE9B8', 0, .34), ('#FFD08A', .55, .1), ('#FFD08A', 1, 0), cy=.6, r=.75)))); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 820); a.svg = lambda q=a.svg: q().replace('viewBox=', 'preserveAspectRatio="none" viewBox=', 1); y = 790; w, h = 326, 724; A = f'M{200-w/2} {y}V250C{200-w/2} 130 130 96 200 58C270 96 {200+w/2} 130 {200+w/2} 250V{y}Z'
    a.add(rect(0, 0, 400, 820, '#B8562F'), f'<g clip-path="{a.clip(path(A, "#000"))}">' + rect(0, 0, 400, 820, a.lin(('#DDEBDD', 0), ('#FBF1E1', .3), ('#FBF1E1', .72), ('#FBD9A6', .86))) + beyond(a, 752, 150, True, 128) + rect(0, 752, 400, 60, a.lin('#E8B27C', '#D59564')) + path('M186 752H214L236 792H164Z', a.lin('#FCE9C6', '#6FB5B0')) + '</g>', wall(a, A, y, 12, 12), rect(0, y - 2, 400, 40, a.lin('#F4E3C6', '#C98C5C')), at(30, 806, olive(a, 118)), at(370, 806, olive(a, 118))); a.save(OUT + 'cover.svg')
def wide():   # laptop: the same arch in a long courtyard wall, with a closed jaali window on each side
    a = Art(1440, 900); y = 812
    a.add(rect(0, 0, 1440, 900, a.lin('#A9482C', '#BC5B39', '#A2452A')), rect(0, 20, 1440, 24, zellij(a, 24)), line('M0 17H1440M0 47H1440', '#F4E3C6', 2, o=.85))
    A = f'M530 {y}V290C530 160 640 128 720 86C800 128 910 160 910 290V{y}Z'
    a.add(f'<g clip-path="{a.clip(path(A, "#000"))}">' + rect(520, 80, 400, 760, a.lin(('#DDEBDD', 0), ('#FBF1E1', .3), ('#FBF1E1', .72), ('#FBD9A6', .88))) + at(520, 38, beyond(a, 740, 160, True, 132)) + rect(520, 778, 400, 40, a.lin('#E8B27C', '#D59564')) + path('M706 778H734L752 812H688Z', a.lin('#FCE9C6', '#6FB5B0')) + '</g>')
    fr = f'M478 66H962V{y}H478Z'
    a.add(f'<path fill-rule="evenodd" d="{fr}{A}" fill="{zellij(a)}"/>', f'<path fill-rule="evenodd" d="{fr}{A}" fill="{a.lin(("#3A1208", 0, .32), ("#3A1208", .2, 0))}"/>', path(fr, 'none', stroke='#F4E3C6', sw=5), path(A, 'none', stroke='#7A2C17', sw=14), path(A, 'none', stroke='#F4E3C6', sw=9), path(A, 'none', stroke='#1F7A78', sw=2.4))
    B = shift(pointed(230, 400), 0, 0); win = path(B, a.lin('#CFE0CB', '#FBE3B8', '#F9BE84')) + at(-200, 0, leaf_door(a, -1, 0, 230, 400) + leaf_door(a, 1, 0, 230, 400)) + path(B, 'none', stroke='#7A2C17', sw=12) + path(B, 'none', stroke='#F4E3C6', sw=7)
    for x in (238, 1202): a.add(rect(x - 148, 180, 296, 470, zellij(a)), rect(x - 148, 180, 296, 470, 'none', stroke='#F4E3C6', sw=5), at(x, 632, win), rect(x - 160, 632, 320, 20, a.lin('#F4E3C6', '#C98C5C'), 2))
    a.add(rect(0, y, 1440, 90, a.lin('#E2AC78', '#B9704A')), rect(0, y - 3, 1440, 14, a.lin('#F4E3C6', '#C98C5C')))
    for x, h in ((66, 190), (424, 210), (1016, 210), (1374, 190)): a.add(at(x, 858, olive(a, h)))
    a.save(OUT + 'wide.svg')
def divider():
    a = Art(240, 40); a.add(line('M8 20H84M156 20H232', '#B8562F', 1.6), *(at(x, 20, star8(r, c)) for x, r, c in ((96, 7, '#1F7A78'), (144, 7, '#1F7A78'), (120, 16, '#1F7A78'), (120, 11, '#F4E3C6'), (120, 7, '#B8492B')))); a.save(OUT + 'divider.svg')
scene(); cover(); wide(); divider()
