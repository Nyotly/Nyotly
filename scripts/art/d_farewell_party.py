"""Farewell party (farewell-party-001): a packed suitcase by the airport window. Each luggage tag turns over to a wish; then a paper plane
folded from an airmail letter loops through the morning sky. Also prints the plane's keyframes for theme.css."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/farewell-party-001/assets/')
NAVY, BLUE, RED, WHITE, SUN = '#14264F', '#24509E', '#D5332B', '#FBFAF6', '#FFC94D'
def stripes(a, w, h, bg=WHITE, k=1):   # slanted airmail band from 0,0
    p = 44*k; s = h*.6; return f'<g clip-path="{a.clip(rect(0, 0, w, h, "#000"))}">' + rect(0, 0, w, h, bg) + ''.join(path(f'M{x} {h}L{x+s} 0h{12*k}L{x+12*k} {h}Z', c) for i in range(int(w/p)+2) for x, c in ((i*p-20*k, RED), (i*p+2*k, BLUE))) + '</g>'
def paperplane(a, s=1):   # nose to the right, centred
    edge = ''.join(path(f'M{-26+i*9} {-15.5+i*2.9}l5.4 1.7l-1 3l-5.4 -1.9Z', RED if i % 2 else BLUE) for i in range(5))
    return at(0, 0, path('M-30 -18L36 0L-14 6Z', a.lin('#FFFFFF', '#DCE6F5', a=70)) + edge + path('M-14 6L36 0L-22 22Z', a.lin('#B7C8E6', '#DFE8F6', a=0)) + path('M-14 6L36 0L-9 15Z', '#8FA8D2') + line('M-30 -18L36 0L-22 22', '#5F7DB3', .9, o=.6), s=s)
def bez(p0, p1, p2, p3, t): u = 1-t; return tuple(u**3*a+3*u*u*t*b+3*u*t*t*c+t**3*d for a, b, c, d in zip(p0, p1, p2, p3))
SEG = [((-24, 420), (80, 414), (196, 398), (238, 338)), ((238, 338), (268, 290), (222, 244), (184, 272)), ((184, 272), (150, 300), (186, 356), (250, 338)), ((250, 338), (296, 324), (318, 300), (338, 262))]
def track():   # evenly spaced points with their angle
    raw = [bez(*s, i/60) for s in SEG for i in range(60)] + [SEG[-1][3]]; L = [0]
    for p, q in zip(raw, raw[1:]): L.append(L[-1] + math.dist(p, q))
    def f(d):
        i = max(0, min(len(raw)-2, next((k for k, l in enumerate(L) if l >= d), len(L)-1)-1)); u = (d-L[i])/(L[i+1]-L[i] or 1); p, q = raw[i], raw[i+1]
        return p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u, math.degrees(math.atan2(q[1]-p[1], q[0]-p[0]))
    return f, L[-1]
TAG = 'M-24 -56H24L38 -40V52Q38 60 30 60H-30Q-38 60 -38 52V-40Z'
def bowl(c): return path('M-19 0H19Q18 15 6 17H-6Q-18 15 -19 0Z', c) + line('M-9 -5q-4 -5 0 -9t0 -8M1 -5q-4 -5 0 -9t0 -8M11 -5q-4 -5 0 -9t0 -8', c, 2.6) + line('M-23 0H23', c, 3)
def phone(c, h): return rect(-12, -21, 24, 40, c, 5) + rect(-9, -16, 18, 28, '#fff', 1) + path('M0 5C-10 -2 -7 -9 -3 -9Q0 -9 0 -6Q0 -9 3 -9C7 -9 10 -2 0 5Z', h) + circ(0, 15.5, 1.6, '#fff')
def house(c, d): return path('M-20 -2L0 -20L20 -2H14V16H-14V-2Z', c) + path('M-4.5 16V5Q0 -.5 4.5 5V16Z', d) + rect(9, -19, 5, 9, c)
def tag(a, k):   # hangs from 0,-46; front (blank label) and back (wish)
    hole = circ(0, -45, 6.4, '#B98350') + circ(0, -45, 3.4, '#6B2A20')
    sq = lambda y, w: line(f'M{-w} {y}q4 -5 8 0t8 0' + 't8 0'*int((w*2-16)/8), NAVY, 1.8, o=.75)
    front = path(TAG, a.lin('#FFF9EA', '#F1E3C4', a=60)) + (sq(-20, 24) + line('M-26 -10H26M-26 6H26', NAVY, .8, o=.35) + sq(1, 18) if k != 1 else at(0, -8, paperplane(a, .62), r=-20)) + ''.join(rect(-25+x, 17, w, 15, NAVY) for x, w in ((0, 3), (5, 1.4), (9, 4), (15, 1.6), (19, 2.6), (24, 1.2), (28, 4), (34, 1.6), (38, 3), (43, 1.4), (47, 3))) + at(-38, 40, f'<g clip-path="{a.clip(path("M0 0H76V12Q76 20 68 20H8Q0 20 0 12Z"))}">{stripes(a, 76, 20, WHITE, .62)}</g>') + hole
    bg, ink, ic, tx = ((BLUE, '#fff', bowl('#fff'), 'Eat well'), (SUN, NAVY, phone(NAVY, RED), 'Call home'), (WHITE, RED, house(RED, WHITE), 'Come back'))[k]
    back = path(TAG, bg) + path('M-21 -50H21L32.5 -37V50Q32.5 54.5 28 54.5H-28Q-32.5 54.5 -32.5 50V-37Z', 'none', stroke=ink, sw=1.2, so=.6) + at(0, -4, ic) + f'<text x="0" y="41" text-anchor="middle" font-family="Caprasimo,Georgia,serif" font-size="11.2" fill="{ink}">{tx}</text>' + hole
    return front, back
def suitcase(a):   # stands on 0,0; 250 wide, 222 high
    f = a.lin('#E8483C', '#D5332B', '#A32019', a=60); cr = '#F0D9AE'
    o = shadow(140, 13, .35, '#0C1A38') + ''.join(rect(x-11, -13, 22, 13, '#1C2230', 5) for x in (-92, 92))
    o += path('M-34 -222V-238Q-34 -250 -22 -250H22Q34 -250 34 -238V-222H24V-236Q24 -240 20 -240H-20Q-24 -240 -24 -236V-222Z', a.lin('#8A5A34', '#5B3A1C'))
    o += rect(-125, -226, 250, 216, f, 24) + ''.join(rect(-125, y, 250, 1.6, '#7E1611', o=.35) for y in (-184, -52)) + rect(-116, -217, 232, 198, 'none', 18, stroke='#FF8F7E', sw=1.4, so=.7, dash='5 4') + path('M-125 -202Q-125 -226 -101 -226H101Q125 -226 125 -202V-196Q0 -214 -125 -196Z', '#fff', o=.14)
    for sx in (-1, 1):
        for sy in (0, 1): o += at(sx*125, -226+sy*216, path(f'M0 {44*(1-2*sy)}V{24*(1-2*sy)}Q0 0 {-24*sx} 0H{-44*sx}Q{-36*sx} {36*(1-2*sy)} 0 {44*(1-2*sy)}Z', a.lin(cr, '#C9A26B')) + ''.join(circ(-x*sx, y*(1-2*sy), 1.5, '#7A5528') for x, y in ((7, 32), (16, 16), (32, 7))))
        o += rect(sx*62-9, -226, 18, 216, a.lin(NAVY, '#2C4583', NAVY, a=0)) + rect(sx*62-13, -76, 26, 22, 'none', 4, stroke='#E9C46A', sw=4) + rect(sx*62-2, -76, 4, 14, '#E9C46A', 2)
    return o
def airliner(a, s=1):   # parked, nose to the left, stands on 0,0
    w = '#F7F9FD'; return at(0, 0, path('M96 -34L118 -72H134L128 -34Z', RED) + path('M112 -46L121 -62H131L129 -46Z', '#fff', o=.85) + path('M-96 -22Q-92 -38 -66 -40H110Q138 -38 146 -30Q120 -18 84 -14H-74Q-96 -14 -96 -22Z', a.lin(w, '#C6D2E6')) + path('M-95 -24Q-90 -14 -74 -14H84Q112 -17 132 -25Z', BLUE, o=.9) + ''.join(circ(x, -30, 2, '#5A78AE') for x in range(-58, 104, 9)) + path('M-90 -30L-78 -36H-70V-30Z', NAVY) + path('M-14 -18H34L76 -4H56Z', '#9FB1CE') + rect(8, -10, 30, 11, '#DDE5F2', 5) + ''.join(line(f'M{x} -14V-4', '#7F90AE', 2) + circ(x, -3, 4, NAVY) for x in (-64, 50, 60)), s=s)
def tower(): return path('M-7 0L-5 -74H5L7 0Z', '#8EA2C4') + path('M-17 -74L-13 -92H13L17 -74Z', '#5F7AAB') + path('M-13 -91H13L10 -84H-10Z', '#DCEBFA') + rect(-15, -96, 30, 5, '#7F95BC', 1) + line('M0 -96V-114', '#5F7AAB', 1.6) + circ(0, -115, 2.2, RED)
def scene(a):
    a.add(rect(0, 0, 400, 600, a.lin(('#9FC3EC', 0), ('#CBDFF4', .42), ('#FBE3CF', .74), ('#FFD0A6', .86))))
    a.add(at(312, 486, glow(a, 120, '#FFE3A8', .9) + circ(0, 0, 25, '#FFF3CF')))
    for x, y, w, o in ((60, 268, 110, .85), (344, 372, 96, .75), (130, 180, 70, .5), (330, 150, 86, .55), (40, 440, 90, .7)): a.add(at(x, y, g('fpcl', cloud(w, '#FFFFFF', o))))
    a.add(path('M0 506C60 470 96 488 140 496S220 466 280 484S360 480 400 466V560H0Z', '#A9BBD9'), path('M0 516C70 498 120 512 190 508S330 500 400 510V560H0Z', '#7F98C3'))
    a.add(at(56, 524, tower(), s=.92), rect(0, 522, 400, 60, a.lin('#93A7C6', '#6F86AC')), line('M0 548H400', '#fff', 2.4, dash='22 16', o=.7), at(306, 540, airliner(a, .62)), at(64, 553, rect(-22, -11, 26, 9, '#F0B429', 2) + rect(6, -9, 16, 7, '#DCE5F2', 1) + ''.join(circ(x, -1, 2.6, NAVY) for x in (-16, -2, 10, 18))))
    f, L = track(); n = int(L/13)
    dash = a.sym(rect(-4, -1.5, 8, 3, BLUE, 1.5)); ds = ''
    for i in range(1, n-2): x, y, r = f(i*L/n); ds += f'<g class="fpd" style="--i:{i}">{at(x, y, dash, r=r)}</g>'
    a.add(ds, g('fpp', at(0, 0, paperplane(a, .95)), svg_origin=True))
    fr = a.lin('#2F4A7E', '#1C305C'); a.add(''.join(rect(x, 0, 7, 566, fr) + rect(x+7, 0, 2, 566, '#fff', o=.4) for x in (26, 367)), path('M60 566L210 0H262L112 566Z', '#fff', o=.1), path('M130 566L280 0H296L146 566Z', '#fff', o=.1))
    a.add(at(0, 562, stripes(a, 400, 15)), rect(0, 577, 400, 5, '#0F1D3E', o=.35), rect(0, 577, 400, 243, a.lin('#D7E1F0', '#B4C5E0', '#93A9CE')), ''.join(line(f'M{200+x} 577L{200+x*2.5} 820', '#fff', 1.4, o=.4) for x in range(-220, 221, 55)), line('M0 612H400M0 664H400M0 742H400', '#fff', 1.3, o=.4), path('M96 712H304L330 800H70Z', a.lin(('#B8261F', 0, .17), ('#B8261F', 1, 0))))
    a.add(at(344, 676, rect(-1, -128, 3, 126, '#53648A') + rect(-34, -132, 68, 7, '#53648A', 3) + ell(0, 0, 24, 5, '#53648A')) if 0 else '')
    # hand baggage: a cloth tote with a scarf, and a neck pillow kept on the case
    a.add(at(340, 700, shadow(40, 7, .28, '#0C1A38') + path('M-22 -66Q-24 -104 0 -104T22 -66', 'none', stroke='#C9A26B', sw=5) + path('M-34 -68H34L38 -4Q38 0 34 0H-34Q-38 0 -38 -4Z', a.lin('#F6E7C8', '#DCC394')) + path('M-20 -68Q-28 -30 -14 -20L-4 -34Q-10 -52 -4 -68Z', BLUE) + ''.join(line(f'M{-20+i*4} {-30+i*3}l-2 14', BLUE, 2) for i in range(4)) + at(10, -30, ring(6, 0, petal(11, 4, RED)) + circ(0, 0, 3, SUN))))
    a.add(at(48, 708, shadow(34, 6, .28, '#0C1A38') + at(0, 0, path('M-15 -6Q-26 -10 -24 0H20Q24 -8 12 -11L2 -20L-14 -22Z', WHITE) + path('M-25 -3H21V1H-25Z', RED) + line('M-2 -17L-7 -12M4 -14L-1 -9', BLUE, 2)) + at(24, 10, path('M-15 -6Q-26 -10 -24 0H20Q24 -8 12 -11L2 -20L-14 -22Z', WHITE) + path('M-25 -3H21V1H-25Z', RED) + line('M-2 -17L-7 -12M4 -14L-1 -9', BLUE, 2))))
    pole = ''.join(rect(x, -262, 7, 60, a.lin('#8B97AD', '#E8EDF5', '#8B97AD', a=0)) for x in (-46, 39)) + rect(-50, -270, 100, 13, '#1C2230', 6)
    a.add(g('fpcase', at(200, 700, g('fppole', pole) + suitcase(a)), g('fptags', *(line(f'M{x0} {y0}Q{(x0+x)/2+4} {(y0+y)/2-6} {x} {y}', '#5B3A1C', 2.2) for x0, y0, x, y in ((138, 480, 119, 547), (200, 452, 198, 559), (262, 480, 281, 547))),
        *(at(x, y, g(f'fpt fpt{k}', at(0, 0, circ(0, 0, 48, '#fff', fo=0) + path(TAG, '#3B0A08', o=.32, t='translate(4 6)') + g('fpf', tag(a, k)[0]) + g('fpb', tag(a, k)[1]), r=r), tap=True)) for k, (x, y, r) in enumerate(((112, 592, 9), (200, 604, -2), (288, 592, -9)))))))
def cover(a):   # the window seat: home gets small below the wing
    wall = '#E7EEF8'; a.add(rect(0, 0, 400, 480, wall), ''.join(rect(x, 0, 2, 480, '#C5D3E8') for x in (22, 376)))
    win = 'M92 150Q92 44 200 44T308 150V286Q308 392 200 392T92 286Z'; out = 'M66 146Q66 18 200 18T334 146V292Q334 420 200 420T66 292Z'
    a.add(path(out, '#9DB2D3', o=.5, t='translate(5 9)'), path(out, a.lin('#FFFFFF', '#CFDBEC', a=60)), path('M80 148Q80 31 200 31T320 148V289Q320 406 200 406T80 289Z', a.lin('#B9C9E1', '#F4F8FD', a=60)))
    v = rect(60, 30, 280, 380, a.lin(('#5E95D8', 0), ('#A9CBF0', .34), ('#FFE1C2', .5))) + at(258, 176, glow(a, 90, '#FFE7B0', .9) + circ(0, 0, 17, '#FFF6DA'))
    v += path('M60 214Q110 192 160 206T260 200T345 208V420H60Z', '#A9BCD6') + rect(60, 214, 280, 220, a.lin('#8DB08A', '#5E9A5C'))
    for d, c in (('M60 226L128 222L112 250L60 256Z', '#A9C77A'), ('M128 222L190 220L186 246L112 250Z', '#7FAF6B'), ('M60 258L110 252L84 296L60 300Z', '#5C9A5E'), ('M112 252L150 250L128 296L86 296Z', '#C6D486'), ('M60 304L82 298L60 350Z', '#8CBB6E'), ('M86 300L126 298L98 356L60 358V352Z', '#6FA864'), ('M236 224L300 222L330 246L250 250Z', '#C6D486'), ('M252 254L336 250V282L268 286Z', '#7FAF6B'), ('M268 290L340 286V330L288 336Z', '#A9C77A')): v += path(d, c)
    v += path('M196 214Q240 240 206 266T190 330T230 420H168Q140 366 154 320T176 262T186 214Z', a.lin('#E3F1FB', '#6FAADB')) + path('M176 300Q188 288 186 316T178 344Q168 326 176 300Z', '#EAD9A9')
    r = a.rng
    for i in range(16):
        x, y = (112 + r.uniform(-26, 24), 316 + (i % 5)*9) if i < 9 else (262 + r.uniform(-14, 26), 300 + (i % 4)*8); s = .6 + (y-290)/110
        v += at(x, y, rect(-6, -7, 12, 7, '#FFF7E6') + path('M-8 -7L0 -13L8 -7Z', RED if i % 3 else BLUE), s=s)
    for x, y in ((84, 330), (94, 344), (136, 330), (146, 316), (78, 312), (250, 318), (296, 312), (302, 322)): v += circ(x, y, 5, '#2F7A4D') + circ(x-1.5, y-2, 3, '#4E9A5E')
    v += path('M344 262L176 330Q168 334 176 338L344 380Z', a.lin('#F4F7FB', '#A9BAD4', a=60)) + path('M344 300L186 334L344 352Z', '#fff', o=.45) + line('M210 330L344 330M240 318L344 286', '#8397B8', 1.2, o=.7) + path('M176 330L156 292Q152 284 162 285L176 288L196 324Z', a.lin(RED, '#A32019')) + path('M161 296L178 292L183 301L166 306Z', '#fff')
    v += at(130, 118, cloud(96, '#fff', .85)) + at(292, 96, cloud(70, '#fff', .7)) + at(102, 262, cloud(66, '#fff', .8)) + path('M120 420L262 20H296L154 420Z', '#fff', o=.12)
    a.add(f'<g clip-path="{a.clip(path(win))}">{v}</g>', path(win, 'none', stroke='#7F97BF', sw=2, so=.6))
    a.add(path('M97 112Q112 44 200 44T303 112Z', a.lin('#F3F6FB', '#D8E2F0')), rect(182, 100, 36, 6, '#B4C5DF', 3))
    a.add(at(0, 460, stripes(a, 400, 20)), path('M0 440H400V460H0Z', a.lin('#FFFFFF', '#CBD8EA')))
    a.add(at(94, 414, ell(4, 24, 42, 5, NAVY, o=.18) + paperplane(a, 1.25), r=-12))
    fr, bk = tag(a, 2); a.add(line('M322 330Q340 336 336 352', '#5B3A1C', 2.2), at(334, 396, path(TAG, NAVY, o=.2, t='translate(4 6)') + path(TAG, WHITE) + path('M-21 -50H21L32.5 -37V50Q32.5 54.5 28 54.5H-28Q-32.5 54.5 -32.5 50V-37Z', 'none', stroke=RED, sw=1.2, so=.6) + at(0, 8, house(RED, WHITE), s=1.25) + circ(0, -45, 6.4, '#B98350') + circ(0, -45, 3.4, '#6B2A20'), r=-7))
if __name__ == '__main__':
    a = Art(); scene(a); a.save(OUT + 'scene.svg')
    a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(240, 40); a.add(line('M8 30Q60 34 88 18', BLUE, 2.4, dash='7 6'), at(122, 17, paperplane(a, .8), r=-10), line('M160 12Q196 8 232 18', RED, 2.4, dash='7 6')); a.save(OUT + 'divider.svg')
    f, L = track(); N = 26; pts = [f(L*i/N) for i in range(N+1)]; out = []; prev = None
    for i, (x, y, r) in enumerate(pts):
        while prev is not None and r - prev > 180: r -= 360
        while prev is not None and r - prev < -180: r += 360
        prev = r; out.append((i, x, y, r))
    T = lambda x, y, r: f'translate({x:.0f}px,{y:.0f}px) rotate({r:.0f}deg)'
    open(sys.argv[1], 'w').write('.sc .fpp{transform-origin:0 0;transform:' + T(*out[-1][1:]) + ';opacity:0}\n@keyframes fpFly{' + ''.join(f'{i*100/N:.1f}%{{transform:{T(x, y, r)}}}' for i, x, y, r in out) + '}\n') if len(sys.argv) > 1 else None
