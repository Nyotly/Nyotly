"""Church wedding (church-wedding-001): a stone Gothic nave. The guest walks up the aisle, arch after arch, to a rose window that fills with light."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/church-wedding-001/assets/')
RU, CO, AM, EM, VI = '#B3203F', '#2A55B0', '#EFA92B', '#2B8A6C', '#7A4AA0'
ST, ST2, ST3, ST4 = '#EDE8E1', '#CFC7BE', '#A89F98', '#6F6770'
VX, VY = 200, 470
def goth(w, h, k=1.0):   # pointed arch standing on (0,0); k: radius against width
    r = w/2; R_ = w*k; rise = math.sqrt(R_**2-(R_-r)**2); return f'M{-r:.1f} 0V{-h+rise:.1f}A{R_:.1f} {R_:.1f} 0 0 1 0 {-h:.1f}A{R_:.1f} {R_:.1f} 0 0 1 {r:.1f} {-h+rise:.1f}V0Z'
def shift(d, x, y):
    o = ''
    for c, v in re.findall(r'([MVAZ])([^MVAZ]*)', d):
        n = [float(t) for t in v.split()]
        o += c + (f'{n[0]+x:.1f} {n[1]+y:.1f}' if c == 'M' else f'{n[0]+y:.1f}' if c == 'V' else f'{n[0]} {n[1]} 0 0 1 {n[5]+x:.1f} {n[6]+y:.1f}' if c == 'A' else '')
    return o
def shaft(a, x, y0, y1, w): return rect(x-w/2, y0, w, y1-y0, a.lin('#B5ABA3', '#FBF8F3', '#DAD2C9', '#9E948E', a=0)) + rect(x-w*.85, y0-w*.7, w*1.7, w*.7, '#F3EEE7', 2) + rect(x-w*.7, y0, w*1.4, w*.25, '#B5ABA3') + rect(x-w*.9, y1-w*1.1, w*1.8, w*1.1, '#DAD2C9', 2) + rect(x-w*.75, y1-w*1.5, w*1.5, w*.45, '#F3EEE7', 2)
def lily(a, r): return a.sym(circ(0, 0, r*.9, '#6B8F70', o=.25) + ''.join(at(0, 0, path(f'M0 0C{-r*.36} {-r*.4} {-r*.3} {-r*.8} 0 {-r}C{r*.3} {-r*.8} {r*.36} {-r*.4} 0 0Z', a.lin('#FFFFFF', '#F1EFE2'), stroke='#CFCDB8', sw=.5), r=i*60) for i in range(6)) + ''.join(at(*pt(r*.32, i*60+30), circ(0, 0, r*.07, '#C98A22')) for i in range(6)) + circ(0, 0, r*.14, '#DDE6C0'))
def spray(a, n, w, h, r, seed):
    q = random.Random(seed); P = [(q.uniform(-w/2, w/2), q.uniform(-h/2, h/2)) for _ in range(n)]; o = ''.join(at(x*1.1, y*1.1, a.sym(leaf(r*2.2, r*.5, '#7FA286', '#42674E')), r=q.uniform(0, 360)) for x, y in P*2)
    return o + ''.join(at(x, y, lily(a, r) if i % 2 else a.sym(rose(a, r*.7, ('#FFFFFF', '#F6EFE8', '#D5C3BC'))), r=q.uniform(0, 60)) for i, (x, y) in enumerate(sorted(P, key=lambda t: t[1])))
def candle_(h, w=7): return rect(-w/2, -h, w, h, '#FFFDF4', 1) + rect(w*.15, -h, w*.35, h, '#E6DCC6') + at(0, -h, g('fl', flame(17)))
def rosewin(a, r):   # tracery rose, centre (0,0)
    o = circ(0, 0, r*1.13, '#F7F3EC') + circ(0, 0, r*1.13, 'none', stroke=ST3, sw=1.4) + circ(0, 0, r*1.05, '#8A8088') + circ(0, 0, r, '#3B3142')
    GL = lambda c, l: a.rad((l, 0), (c, 1), cy=.4, r=.7); cs = [(RU, '#F2607A'), (CO, '#6E9BF0'), (AM, '#FFE08A'), (CO, '#6E9BF0')]
    for i in range(12):
        c = cs[i % 4 if i % 4 != 2 else 2]; o += at(0, 0, at(0, -r*.24, path(f'M0 0C{-r*.05} {-r*.1} {-r*.135} {-r*.24} {-r*.125} {-r*.34}A{r*.125} {r*.125} 0 0 1 {r*.125} {-r*.34}C{r*.135} {-r*.24} {r*.05} {-r*.1} 0 0Z', GL(*c), stroke='#F1ECE4', sw=r*.03)) + at(0, -r*.24, line(f'M0 {-r*.1}V{-r*.46}M{-r*.1} {-r*.3}H{r*.1}', '#3B3142', .7, o=.6) + circ(0, -r*.34, r*.045, '#FFF3C4', o=.85)), r=i*30)
        c2 = [(EM, '#7FD8B8'), (RU, '#F2607A'), (VI, '#C79BEA')][i % 3]; o += at(0, 0, at(0, -r*.835, circ(0, 0, r*.115, GL(*c2), stroke='#F1ECE4', sw=r*.026) + ring(4, r*.045, circ(0, 0, r*.03, '#FFF3C4', o=.7)))  + at(0, -r*.94, path(f'M{-r*.03} 0L0 {-r*.04}L{r*.03} 0Z', AM)), r=i*30+15)
    o += circ(0, 0, r*.25, '#F1ECE4') + circ(0, 0, r*.215, GL(CO, '#8FB4FA')) + ring(6, 0, petal(r*.2, r*.075, GL(RU, '#F2607A'), stroke='#F1ECE4', sw=1)) + circ(0, 0, r*.06, AM, stroke='#F1ECE4', sw=1)
    return o + circ(0, 0, r, 'none', stroke='#F1ECE4', sw=r*.035)
def lancet(a, w, h, seed=1):   # stained-glass lancet, sill at (0,0)
    q = random.Random(seed); d = goth(w, h); cp = a.clip(path(d, '#fff')); u = w/4; cs = [RU, CO, AM, EM, '#6E9BF0', '#F2607A', VI]; o = path(goth(w+12, h+10), '#F7F3EC') + path(goth(w+12, h+10), 'none', stroke=ST3, sw=1)
    inner = rect(-w/2, -h, w, h, '#DCE7F4'); n = int(h/u)+1
    for j in range(n):
        for i in range(4): x, y = -w/2+i*u, -j*u-u; c = q.choice(cs); inner += path(f'M{x+u/2:.1f} {y:.1f}L{x+u:.1f} {y+u/2:.1f}L{x+u/2:.1f} {y+u:.1f}L{x:.1f} {y+u/2:.1f}Z', c, o=.88, stroke='#3B3142', sw=.9) + (circ(x, y+u, u*.16, AM) if (i+j) % 2 else '')
    for y in (.28, .56): inner += at(0, -h*y, circ(0, 0, w*.3, '#3B3142') + circ(0, 0, w*.27, a.rad('#FFF3C4', AM)) + ring(6, 0, petal(w*.25, w*.09, RU if y < .4 else CO)) + circ(0, 0, w*.06, '#FFF3C4'))
    return o + f'<g clip-path="{cp}">{inner}</g>' + path(d, 'none', stroke='#3B3142', sw=2) + line(f'M0 0V{-h}', '#F1ECE4', 2)
def back(a):   # the chancel as seen at the end of the walk
    w = a.lin('#DCD4CC', '#F4F0EA', '#E3DCD3'); o = rect(-260, -260, 920, 975, w)
    o += ''.join(line(f'M200 -40Q{200+s*k} 40 {200+s*k*1.5} 720', '#CFC6BD', 2.2, o=.5) for s in (-1, 1) for k in (130, 175))
    o += path(shift(goth(330, 800, .9), 200, 715), a.lin('#F7F3EE', '#FBF8F4', '#EAE3DA')) + path(shift(goth(330, 800, .9), 200, 715), 'none', stroke='#BDB3AA', sw=2) + path(shift(goth(312, 782, .9), 200, 715), 'none', stroke='#D8CFC6', sw=3)
    o += at(200, 356, g('winglow', glow(a, 190, '#FFF1C8', .95)) + rosewin(a, 86) + g('dim', circ(0, 0, 88, '#2B2238', o=.55)))
    for i in range(7): x = 200+(i-3)*38; o += at(x, 586, path(goth(32, 92), '#D6CDC4') + path(goth(26, 85), a.lin('#B9AEB4', '#E6DDD6')) + path(goth(32, 92), 'none', stroke='#fff', sw=1.6)) + at(x, 510, circ(0, 0, 3, AM))
    o += rect(60, 584, 280, 6, '#fff') + rect(60, 590, 280, 60, '#E3DBD2')
    o += at(200, 584, rect(-3, -76, 6, 72, a.lin('#8A5A12', '#F6D36B', a=0)) + rect(-19, -60, 38, 6, '#D9A840') + rect(-13, -6, 26, 6, '#B8791F'))
    for s in (-1, 1): o += at(200+s*44, 584, candle_(40)) + at(200+s*62, 584, candle_(30)) + at(200+s*100, 578, spray(a, 11, 54, 44, 10, 5+s))
    o += rect(118, 584, 164, 60, '#FFFFFF') + rect(118, 584, 164, 18, '#F4EEF0') + ''.join(at(118+(i+.5)*164/11, 602, path('M-7.500 0A7.500 7 0 0 0 7.500 0Z'.replace('.500', '.5'), '#F4EEF0', stroke='#D9CDD3', sw=.6)) for i in range(11)) + rect(184, 604, 32, 36, RU, 1) + at(200, 634, rect(-1.6, -24, 3.2, 20, '#F6D36B') + rect(-7, -18, 14, 3.2, '#F6D36B'))
    for i, (x, y) in enumerate(((84, 644), (66, 662), (46, 684))): o += rect(x, y, 400-2*x, 24, a.lin('#FBF8F4', '#D5CCC3')) + rect(x, y, 400-2*x, 3, '#fff')
    return o + path(f'M170 644H230L246 715H154Z', a.lin('#A81D3C', '#C22A4B'))
def arch(a, tone):   # one bay of the nave at distance 1; opening 330 wide, floor at 820
    lo, hi = tone; o = f'<path fill-rule="evenodd" d="M-700 -700H1100V1000H-700Z{shift(goth(330, 640), 200, 820)}" fill="{a.lin(hi, lo, a=90)}"/>'
    for k, (e, c, s) in enumerate(((12, '#FFFFFF', 3), (26, ST3, 1.4), (38, '#FFFFFF', 5), (52, ST3, 1.2))): o += at(200, 820, path(goth(330+e, 640+e*.5)[:-3], 'none', stroke=c, sw=s, so=.75))
    o += path(shift(goth(330, 640), 200, 820)[:-1], 'none', stroke='#8E857F', sw=2.4)
    for s in (-1, 1): o += shaft(a, 200+s*171, 466, 820, 17) + shaft(a, 200+s*193, 466, 820, 13) + ''.join(line(f'M{200+s*204} {y}H{200+s*420}', '#B9AFA7', 1, o=.5) for y in range(-60, 820, 74))
    return o + at(200, 172, circ(0, 0, 15, '#F7F3EC', stroke=ST3, sw=1) + ring(4, 6.4, circ(0, 0, 4.4, '#D8CFC6')) + circ(0, 0, 3, AM))
def pews(a):   # pew ends with flowers, distance 1
    o = ''
    for s in (-1, 1):
        w = a.lin('#6B4128', '#9A6540', '#5A3420', a=0); o += rect(200+(96 if s > 0 else -400), 748, 304, 76, a.lin('#7E5236', '#4E2D1B')) + rect(200+(96 if s > 0 else -400), 742, 304, 9, '#A87650', 2)
        o += at(200+s*102, 824, path('M-13 0V-84Q-13 -104 0 -112Q13 -104 13 -84V0Z', w) + path(goth(15, 58), 'none', stroke='#C4946B', sw=1.4)) + at(200+s*102, 736, spray(a, 8, 38, 34, 10, 40)) + path(f'M{200+s*98} 750Q{200+s*92} 780 {200+s*97} 806M{200+s*106} 750Q{200+s*112} 776 {200+s*105} 800', 'none', stroke='#fff', sw=4, so=.95)
    return o
def scene(a):
    W, H = 400, 820
    a.add(rect(0, 0, W, H, '#D5CCC4'), f'<g class="z bk" data-o="svg">{back(a)}</g>')
    # floor: everything runs to the vanishing point, so it can stay still while the bays pass
    a.add(f'<g class="z fl0" data-o="svg"><path d="M-700 715H1100V2200H-700Z" fill="{a.lin("#D9D0C8", "#EFE9E2", "#CFC5BC")}"/><path d="M154 715H246L{200+46*6} {VY+245*6}H{200-46*6}Z" fill="{a.lin("#C22A4B", "#8E1733")}"/>' + ''.join(line(f'M{200+s*(46-1.500)*1:.1f} 715L{200+s*44.500*6:.0f} {VY+245*6}', '#F0C36A', 1.4) for s in (-1, 1)) + ''.join(line(f'M{200+k*52} 715L{200+k*52*6} {VY+245*6}', '#B9AEA5', .9, o=.6) for k in (-6, -5, -4, -3, -2, 2, 3, 4, 5, 6)) + '</g>')
    a.add(g('pools', *(at(200+x, y, f'<g transform="scale(1 .3)">{glow(a, r, c, .8)}</g>') for x, y, r, c in ((-74, 742, 60, '#F2607A'), (70, 752, 64, '#5E8CF0'), (-20, 772, 58, '#FFD35E'), (118, 782, 46, '#5CC9A2'), (-128, 786, 48, '#9A6AD0')))))
    P = a.sym(pews(a))
    for cls, art in (('p4', P), ('a3', arch(a, ('#CFC6BE', '#EDE7E0'))), ('p3', P), ('a2', arch(a, ('#BFB5AE', '#E2DAD2'))), ('p2', P), ('a1', arch(a, ('#A99F9A', '#D3CAC3'))), ('p1', P)): a.add(f'<g class="z {cls}" data-o="svg">{art}</g>')
    bm = ''.join(path(f'M{200+x} 356L{200+x*3.4-34} 800H{200+x*3.4+34}Z', a.lin((c, 0, .42), (c, 1, 0))) for x, c in ((-46, '#F2607A'), (-16, '#FFD98A'), (16, '#7FA8F5'), (46, '#8FE0C0')))
    a.add(g('beams', bm))
def wallstone(a, W, H):
    o = rect(0, 0, W, H, a.lin('#D8D0C7', '#E9E3DB', '#CFC6BD')); r = random.Random(3); y = 0; j = 0
    while y < H: o += line(f'M0 {y}H{W}', '#B9AFA6', .8, o=.45) + ''.join(line(f'M{x} {y}v46', '#B9AFA6', .8, o=.4) for x in range(-30 if j % 2 else 20, W, 100)); y += 46; j += 1
    return o
def cover(a, W=400, H=820):
    big = W > 500; cx = W/2; w = 620 if big else 330; h = 830 if big else 740; by = H-(26 if big else 44); a.add(wallstone(a, W, H))
    if big:
        for s in (-1, 1): a.add(at(cx+s*430, 700, lancet(a, 130, 500, 4)), at(cx+s*618, 700, lancet(a, 130, 500, 9)), at(cx+s*524, 118, rosewin(a, 56), s=1), shaft(a, cx+s*342, 420, H, 26), shaft(a, cx+s*524, 300, H, 20), shaft(a, cx+s*706, 300, H, 20))
        a.add(rect(0, 742, W, 160, a.lin('#EFE9E2', '#BDB3AA')), rect(0, 742, W, 5, '#fff'))
    else:
        for s in (-1, 1): a.add(at(cx+s*148, 66, rosewin(a, 40)))
    a.add(at(cx, by, path(goth(w, h), '#F6F3EF')))
    for e, c, s in ((0, '#8E857F', 2), (8, '#FFFFFF', 7), (17, ST3, 1.2), (26, '#FFFFFF', 4)): a.add(at(cx, by, path(goth(w+e, h+e*.6), 'none', stroke=c, sw=s)))
    if not big: 
        for s in (-1, 1): a.add(shaft(a, cx+s*180, 360, H, 20))
    a.add(rect(0, by, W, H-by, a.lin('#FBF8F4', '#CFC6BD')), rect(0, by, W, 4, '#fff'))
    k = 1.5 if big else 1
    for s in (-1, 1): a.add(''.join(at(cx+s*(w*.5-d*k), by, candle_(hh*k, 9*k)) for d, hh in ((22, 96), (44, 70), (64, 48))), at(cx+s*(w*.5-30*k), by-6, spray(a, 20 if big else 15, 150*k, 52*k, 15*k, 70+s)))
    a.add(at(cx, by-2, spray(a, 12, w*.6, 24*k, 12*k, 90)))
a = Art(400, 820); scene(a); a.save(OUT+'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT+'cover.svg'); p = OUT+'cover.svg'; s = open(p).read(); open(p, 'w').write(s.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(1440, 900); cover(a, 1440, 900); a.save(OUT+'wide.svg')
a = Art(240, 40); a.add(line('M12 20H92M148 20H228', ST3, 1.2), *(at(x, 20, ring(4, 4, circ(0, 0, 3, c), 45)) for x, c in ((52, RU), (188, CO))), at(120, 20, rosewin(a, 16))); a.save(OUT+'divider.svg')
