"""Bachelorette party (bachelorette-party-001): a pink satin lounge; the guest pulls a heart cord, the mirror ball lights the room and puts on heart sunglasses."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/bachelorette-party-001/assets/')
S = ['#4A0A30', '#7C1450', '#B32472', '#DE4A93', '#F58ABB', '#FFC3DC', '#FFE6F1', '#FFFFFF']; C = ['#3E3550', '#6C6B8C', '#9CA6C4', '#C8D2E6', '#E9F0FA', '#FFFFFF']
_at = at
def at(x, y, *art, **k): return _at(x, y, ''.join(art), **k)
def heart(r): return f'M0 {r*.95:.1f}C{-r*1.7:.1f} {-r*.1:.1f} {-r*.95:.1f} {-r*1.15:.1f} 0 {-r*.38:.1f}C{r*.95:.1f} {-r*1.15:.1f} {r*1.7:.1f} {-r*.1:.1f} 0 {r*.95:.1f}Z'
def ball(a, r, bands=15, tw=3, seed=4):   # a mirror ball: real rows of tiles on a sphere, lit from the upper left; tw groups of tiles that twinkle
    rg = random.Random(seed); o = circ(0, 0, r, '#33051F'); T = [''] * tw; tilt = .32
    for i in range(bands):
        a0, a1 = [math.pi * (-.5 + (i + k) / bands) for k in (.05, .95)]; m = (a0 + a1) / 2; n = max(4, round(bands * 1.95 * math.cos(m)))
        for j in range(n):
            b0, b1 = [2 * math.pi * (j + k + (i % 2) * .5) / n for k in (.045, .955)]
            def P(la, lo): x, y, z = math.cos(la) * math.sin(lo), math.sin(la), math.cos(la) * math.cos(lo); return x, y * math.cos(tilt) - z * math.sin(tilt), y * math.sin(tilt) + z * math.cos(tilt)
            q = [P(a0, b0), P(a0, b1), P(a1, b1), P(a1, b0)]; x, y, z = P(m, (b0 + b1) / 2)
            if z < .04 or min(p[2] for p in q) < -.02: continue
            l = max(0, -.52 * x - .6 * y + .6 * z); v = min(1, max(0, l * .72 + rg.uniform(-.2, .34))); pal = C if rg.random() < .42 else S
            d = 'M' + 'L'.join(f'{p[0]*r:.1f} {p[1]*r:.1f}' for p in q) + 'Z'; o += path(d, pal[min(len(pal) - 1, int(v * len(pal)))])
            if l > .3 and rg.random() < .2: T[rg.randrange(tw)] += path(d, '#fff')
    o += circ(0, 0, r, a.rad(('#fff', 0, .5), ('#fff', .35, 0), ('#3A0522', .78, .06), ('#3A0522', 1, .7), cx=.34, cy=.28, r=.8))
    return o + ''.join(g(f'tw tw{i}', t) for i, t in enumerate(T))
def star(r, c='#fff'): return path(f'M0 {-r}Q{r*.08} {-r*.08} {r} 0Q{r*.08} {r*.08} 0 {r}Q{-r*.08} {r*.08} {-r} 0Q{-r*.08} {-r*.08} 0 {-r}Z', c)
def shades(a, w):   # heart sunglasses, centred on the bridge
    r = w * .235; rim = a.lin('#FFFFFF', '#FF9CC7', '#E0237A'); lens = a.lin(('#5B0A36', 0), ('#B0145F', .6), ('#FF7DB4', 1))
    def eye(s): return at(s * w * .27, 0, path(heart(r * 1.16), '#5B0A36', o=.35, t='translate(2 5)') + path(heart(r * 1.16), rim) + path(heart(r * .9), lens) + path(f'M{-r*.72} {-r*.2}Q{-r*.66} {-r*.62} {-r*.3} {-r*.58}', stroke='#fff', sw=r * .13, cap='round', so=.9) + path(f'M{r*.1} {r*.5}L{r*.62} {-r*.34}', stroke='#fff', sw=r * .12, cap='round', so=.28), r=s * -5)
    return line(f'M{-w*.07} {-r*.32}Q0 {-r*.66} {w*.07} {-r*.32}', '#5B0A36', w * .04, o=.35) + line(f'M{-w*.07} {-r*.4}Q0 {-r*.74} {w*.07} {-r*.4}', '#FFB3D4', w * .034) + eye(-1) + eye(1)
def chain(l, step=6.4): return ''.join(circ(0, y * step, 2.3, '#DDE5F2' if y % 2 else '#A9B2CC') for y in range(int(l / step) + 1))
def satin(a, w, h, dark=0):   # a hanging satin curtain from (0,0)
    c = ('#5A0B38', '#C21F72', '#FF8DBE', '#A5155D', '#6B0C42'); o = ''; f = a.lin(*c, a=0); n = 5; fw = w / n
    for i in range(n): x = i * fw; o += path(f'M{x-.5:.1f} 0H{x+fw+.5:.1f}Q{x+fw*1.12:.1f} {h*.5:.1f} {x+fw+.5:.1f} {h}Q{x+fw/2:.1f} {h+10} {x-.5:.1f} {h}Q{x+fw*.12:.1f} {h*.5:.1f} {x-.5:.1f} 0Z', f)
    return o
def coupe(a, h, wine='#FF7AAE'):   # a pink mocktail with a cherry
    b = h * .34; gl = a.lin(('#fff', 0, .75), ('#fff', .4, .22), ('#fff', 1, .6), a=0)
    return ell(0, 0, h * .24, h * .05, '#fff', o=.75) + ell(0, -h * .012, h * .17, h * .03, '#FFB9D6', o=.8) + path(f'M{-h*.02} 0Q{-h*.012} {-h*.3} {-h*.03} {-h*.52}H{h*.03}Q{h*.012} {-h*.3} {h*.02} 0Z', gl) + path(f'M{-b} {-h*.9}Q{-b*.86} {-h*.5} 0 {-h*.5}Q{b*.86} {-h*.5} {b} {-h*.9}Z', gl) + path(f'M{-b*.93} {-h*.82}Q{-b*.75} {-h*.53} 0 {-h*.53}Q{b*.75} {-h*.53} {b*.93} {-h*.82}Z', a.lin(wine, '#E0317F')) + ell(0, -h * .82, b * .93, h * .06, '#FFD0E3') + ell(0, -h * .9, b, h * .068, 'none', stroke='#fff', sw=1.3, so=.9) + line(f'M{-b*.6} {-h*.74}Q{-b*.5} {-h*.62} {-b*.25} {-h*.57}', '#fff', 2, o=.8) + at(b * .3, -h * .85, cherry(h * .085))
def cherry(r): return line(f'M0 {-r*.7}Q{r*.4} {-r*2.4} {r*1.9} {-r*3}', '#4F7A3A', r * .22) + circ(0, 0, r, '#C20F3E') + ell(-r * .35, -r * .35, r * .22, r * .32, '#fff', o=.75, t=f'rotate(35 {-r*.35:.1f} {-r*.35:.1f})')
def peony(a, r, c=('#FFE3EF', '#FF9CC6', '#E04B92', '#B01C66')):   # layered ruffled bloom
    def ruf(n, R_, l, w, f, a0): return ring(n, R_, path(f'M0 {l*.3}C{-w} {l*.1} {-w*1.1} {-l*.75} {-w*.35} {-l*.9}Q{-w*.12} {-l*1.04} 0 {-l*.86}Q{w*.12} {-l*1.04} {w*.35} {-l*.9}C{w*1.1} {-l*.75} {w} {l*.1} 0 {l*.3}Z', f, stroke=c[3], sw=.5, so=.35), a0)
    return a.sym(ruf(8, r * .36, r * .62, r * .42, a.lin(c[0], c[1], c[2]), 0) + ruf(7, r * .22, r * .5, r * .34, a.lin('#fff', c[1], c[2]), 22) + ruf(5, r * .1, r * .38, r * .26, a.lin(c[0], c[2], c[3]), 8) + circ(0, 0, r * .12, c[3]) + ruf(3, r * .02, r * .2, r * .15, c[1], 40))
def heartcake(a, w):   # a vintage heart cake seen from the front and a little above; stands on (0,0)
    o = ell(0, 0, w * .62, w * .13, a.lin('#fff', '#AEB8D2', '#F4F7FC', '#8C95B4', a=0)) + ell(0, -w * .02, w * .58, w * .11, '#F4F7FC'); top = -w * .3
    H = f'M0 {w*.17}C{-w*.36} {w*.06} {-w*.62} {-w*.06} {-w*.5} {-w*.17}C{-w*.4} {-w*.26} {-w*.12} {-w*.24} 0 {-w*.13}C{w*.12} {-w*.24} {w*.4} {-w*.26} {w*.5} {-w*.17}C{w*.62} {-w*.06} {w*.36} {w*.06} 0 {w*.17}Z'
    o += path(f'M{-w*.535} {top-w*.09}V{-w*.12}Q{-w*.4} {w*.02} 0 {w*.1}Q{w*.4} {w*.02} {w*.535} {-w*.12}V{top-w*.09}Z', a.lin('#E0408C', '#FF9DC8', '#FFC9E0', '#D8357F', a=0)) + at(0, top, path(H, '#FFD9E9'))
    pts = [(-.52, -.1), (-.41, .0), (-.28, .055), (-.14, .11), (0, .165), (.14, .11), (.28, .055), (.41, .0), (.52, -.1)]
    sh = a.sym(path(f'M{-w*.07} 0C{-w*.08} {-w*.07} {-w*.02} {-w*.09} 0 {-w*.1}C{w*.02} {-w*.09} {w*.08} {-w*.07} {w*.07} 0Q0 {w*.05} {-w*.07} 0Z', a.lin('#fff', '#FFB6D3')) + line(f'M{-w*.03} {w*.005}L0 {-w*.08}L{w*.03} {w*.005}', '#F48AB8', .7))
    o += ''.join(path(f'M{x0*w} {top+y0*w+3}Q{(x0+x1)/2*w} {top+(y0+y1)/2*w+w*.14} {x1*w} {top+y1*w+3}', stroke='#fff', sw=w * .035, cap='round') for (x0, y0), (x1, y1) in zip(pts, pts[1:]))
    o += ''.join(at(x * w, top + y * w + 2, sh) for x, y in [(-.4, -.2), (-.2, -.21), (0, -.12), (.2, -.21), (.4, -.2), (-.53, -.14), (.53, -.14)] + pts) + ''.join(at(x * w, top + y * w - w * .1, cherry(w * .035)) for x, y in ((-.41, -.0), (-.14, .11), (.14, .11), (.41, 0)))
    return o
def floor(a, y, h, w=400, vp=200):   # glossy checks running away from us
    o = rect(0, y, w, h, '#FFB3D2'); ys = [y + h * (k / 6) ** 1.7 for k in range(7)]; sp = w * .2
    def X(i, yy): return vp + (i * sp) * (.42 + .9 * (yy - y) / h)
    for r in range(6):
        for i in range(-8, 8):
            if (i + r) % 2 == 0: x = [X(i, ys[r]), X(i + 1, ys[r]), X(i + 1, ys[r + 1]), X(i, ys[r + 1])]; o += path(f'M{x[0]:.0f} {ys[r]:.1f}H{x[1]:.0f}L{x[2]:.0f} {ys[r+1]:.1f}H{x[3]:.0f}Z', '#D62A7C') if max(x) > 0 and min(x) < w else ''
    return o + rect(0, y, w, h, a.lin(('#5A0B38', 0, .55), ('#5A0B38', .3, 0), ('#5A0B38', 1, .25)))
def spots(a, cx, cy, rad, n=70, seed=3):   # mirror light thrown round the room, leaning away from the ball
    rg = random.Random(seed); o = ''
    for i in range(n): d = 130 + rad * math.sqrt((i + .5) / n); t = i * 137.5; x, y = pt(d, t); s = 4 + d / 48; o += at(cx + x, cy + y, rect(-s, -s * .6, s * 2, s * 1.2, '#FFF3F9' if i % 3 else '#FFC4DE', 2, o=round(rg.uniform(.35, .85), 2)), r=t)
    return o
def leafs(n, r): return ring(n, r * .7, leaf(r * .75, r * .2, '#4E8C62', '#1F5A41'), 10)

if __name__ == '__main__':
    # ── the opening ──
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#2B0419', '#4A0A2E', '#6B0F42')))
    pan = lambda c, d: ''.join(path(f'M{x} 0H{x+40}V660H{x}Z', a.lin(d, c, d, a=0)) for x in range(0, 400, 40))
    a.add(pan('#5C0E3A', '#3C0725'), g('lit', pan('#D01C6E', '#A81059'), circ(200, 300, 330, a.rad(('#FF8FC2', 0, .95), ('#FF5FA6', .5, .45), ('#FF5FA6', 1, 0)))))
    a.add(g('lit beams', ''.join(path(f'M200 300L{200+pt(620,t)[0]:.0f} {300+pt(620,t)[1]:.0f}L{200+pt(620,t+9)[0]:.0f} {300+pt(620,t+9)[1]:.0f}Z', a.rad(('#fff', 0, .4), ('#fff', 1, 0), cx=.5, cy=.5, r=.7), o=.5) for t in range(20, 380, 40)), svg_origin=True), g('lit spin', spots(a, 200, 300, 460, 84), svg_origin=True))
    a.add(floor(a, 655, 165))
    for m in (0, 1):
        c = satin(a, 74, 700) + path('M-4 392Q40 420 78 392V410Q40 438 -4 410Z', a.lin('#fff', '#9CA6C4')) + at(40, 414, path(heart(11), a.lin('#fff', '#AEB8D2')))
        a.add(at(400, 0, c, sx=-1) if m else c)
    sw = lambda x: path(f'M{x} -4H{x+136}Q{x+126} 58 {x+68} 62Q{x+10} 58 {x} -4Z', a.lin('#8A1150', '#F06CA9', '#C21F72')) + ''.join(line(f'M{x+10+k*5} 0Q{x+68} {20+k*17} {x+126-k*5} 0', '#7A0C46' if k % 2 else '#FFA6CD', 1.6, o=.55) for k in range(4))
    a.add(sw(-4), sw(268), sw(132))
    # the ball, its chain and the cord
    a.add(g('drop', at(200, 40, chain(166)), at(200, 300, circ(0, 0, 150, a.rad(('#FFD0E5', 0, .55), ('#FF8FC2', 1, 0)))), g('cord', at(200, 396, chain(74)), at(200, 494, path(heart(25), '#3A0522', o=.4, t='translate(3 5)'), path(heart(25), a.lin('#FFFFFF', '#C8D2E6', '#7F88AC')), path(heart(18), a.lin('#FF9CC8', '#D01C6E')), ell(-8, -8, 3, 5, '#fff', o=.85, t='rotate(35 -8 -8)'))),
        at(200, 206, rect(-13, -6, 26, 14, a.lin('#6C6B8C', '#fff', '#6C6B8C', a=0), 3)), at(200, 300, ball(a, 95)), at(200, 300, g('lit', ''.join(at(x, y, star(s)) for x, y, s in ((-58, -52, 26), (46, -76, 15), (72, 30, 13))))), at(200, 300, g('specs', shades(a, 176)))))
    a.add(at(80, 722, heartcake(a, 122)))
    for x, y, r in ((14, 742, 34), (52, 776, 31), (10, 802, 30)): a.add(at(x, y, a.sym(leafs(7, 30)), s=r / 30), at(x, y, peony(a, 30), s=r / 30))
    a.add(at(300, 722, shadow(22, 4)), at(300, 720, coupe(a, 92)), at(352, 744, coupe(a, 104)))
    for x, y, r in ((392, 768, 33), (352, 790, 30), (300, 806, 24), (96, 812, 24)): a.add(at(x, y, a.sym(leafs(7, 30)), s=r / 30), at(x, y, peony(a, 30), s=r / 30))
    a.save(OUT + 'scene.svg')
    # ── cover (tall): the ball rests among peonies, the page is lit pink ──
    BG = '#FF8CBE'
    def bed(a, cx, cy, r, fl, w, h):
        a.add(circ(cx, cy, r * 2.3, a.rad(('#FFE6F1', 0, .95), ('#FFC3DC', .5, .5), ('#FF8CBE', 1, 0))), at(cx, cy, ball(a, r, 19)), at(cx, cy + r * .02, shades(a, r * 1.85)), ''.join(at(cx + x * r, cy + y * r, star(s * r)) for x, y, s in ((-.62, -.62, .26), (.66, -.7, .17), (.9, -.1, .1), (-1.12, -.3, .1))))
        for x, y, q in fl: a.add(at(x, y, a.sym(leafs(7, 30)), s=q / 30), at(x, y, peony(a, 30) if int(x) % 3 else peony(a, 30, ('#FFFFFF', '#FFE3EF', '#FFB3D3', '#E04B92')), s=q / 30))
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, BG), g('x', spots(a, 200, 726, 620, 60, 9), o=.5))
    bed(a, 200, 716, 112, [(20, 742, 40), (84, 800, 42), (378, 734, 44), (322, 796, 42), (146, 816, 30), (204, 822, 34), (262, 818, 30), (30, 806, 36), (384, 806, 36), (6, 690, 26), (396, 680, 26)], 400, 820)
    a.save(OUT + 'cover.svg')
    a = Art(1440, 900); a.add(rect(0, 0, 1440, 900, BG), g('x', spots(a, 380, 470, 1100, 90, 9), o=.45), rect(0, 0, 1440, 900, a.lin((BG, .42, 0), (BG, .6, .9), a=0)))
    a.add(at(380, 0, chain(300, 9)), at(380, 190, rect(-26, 16, 52, 26, a.lin('#6C6B8C', '#fff', '#6C6B8C', a=0), 5)))
    bed(a, 380, 455, 225, [(30, 790, 70), (150, 850, 78), (290, 878, 66), (420, 868, 74), (560, 862, 64), (660, 890, 44), (-4, 880, 66), (10, 690, 44)], 1440, 900)
    a.add(at(622, 850, coupe(a, 200)), at(706, 884, coupe(a, 170)), at(640, 880, peony(a, 30), s=1.8), at(742, 896, peony(a, 30), s=1.3)); a.save(OUT + 'wide.svg')
    a = Art(200, 44); a.add(line('M8 22H64M136 22H192', '#7A0640', 1.4), ''.join(circ(x, 22, 2.4, '#7A0640') for x in (64, 136, 8, 192)), at(100, 21, shades(a, 62))); a.save(OUT + 'divider.svg')
