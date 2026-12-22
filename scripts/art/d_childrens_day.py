"""Children's Day (childrens-day-001): a crayon playground. The guest throws a paper plane; it loops through the sky and more planes follow."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
T = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/childrens-day-001/'); OUT = T + 'assets/'
CR = ['#E8432E', '#F5A300', '#FFD21F', '#38A849', '#1E88D8', '#7A4BC4', '#EC5A9B', '#17A2A2']; INK = '#23355E'
def scr(a, d, c, c2, box, gap=7, ang=-28, sw=3.2, o=.55, edge=None):   # a shape coloured in by crayon: flat colour, then a zigzag inside the lines
    x, y, w, h = box; r = a.rng; L = math.hypot(w, h) / 2 + 6; n = int(2 * L / gap); p = []
    for i in range(n + 1): s = 1 if i % 2 else -1; p.append(f'{s*(L+r.uniform(-3,3)):.0f} {-L+i*gap+r.uniform(-1.3,1.3):.0f}')
    z = at(x + w / 2, y + h / 2, line('M' + 'L'.join(p), c2, sw), r=ang)
    return path(d, c) + f'<g clip-path="{a.clip(path(d))}" opacity="{o}">{z}</g>' + (line(d, edge, 2.4, o=.85) if edge else '')
def box(x, y, w, h): return f'M{x+1} {y+1}L{x+w-1} {y}L{x+w} {y+h}L{x} {y+h-1}Z'
def crayon(a, h, i, w=30):   # stands on (0,0)
    c = CR[i % 8]; dk = 'rgba(20,25,60,.26)'
    return a.sym(rect(-w/2, -h, w, h, c, 3) + rect(-w/2, -h, w, h, a.lin(('#fff', 0, .34), ('#fff', .35, 0), ('#101A40', .6, 0), ('#101A40', 1, .3), a=0), 3) + rect(-w/2, -h + 12, w, 5, dk) + rect(-w/2, -h + 21, w, 2.4, dk)
        + path(f'M{-w*.36} {-h}L{-w*.13} {-h-w*.86}Q0 {-h-w*1.02} {w*.13} {-h-w*.86}L{w*.36} {-h}Z', c) + path(f'M{w*.04} {-h}V{-h-w*.95}Q{w*.1} {-h-w*.95} {w*.13} {-h-w*.86}L{w*.36} {-h}Z', '#101A40', o=.2)
        + path(f'M{-w*.34} {-h+52}q{w*.34} -13 {w*.68} 0v24q{-w*.34} 13 {-w*.68} 0Z', '#fff', o=.42))
def plane(c=('#FFFFFF', '#DCE8F6', '#9DB7D8'), e=INK):   # flies to the right, nose at (50,0)
    k = dict(stroke=e, sw=1.8, join='round')
    return path('M50 0L-46 -30L-24 -2Z', c[0], **k) + path('M50 0L-24 -2L-31 25Z', c[2], **k) + path('M50 0L-31 25L-12 7Z', c[1], **k) + path('M50 0L-12 7L-46 27L-24 -2Z', c[0], **k) + line('M44 0L-22 -1', c[2], 1.2)
def redrose(a, r=15): return rose(a, r, ('#F0524A', '#D21F2B', '#8E0E1E'))
def rosebush(a, n=3):
    o = ''.join(at(x, y, leaf(24, 8, '#3FA653', '#1F7434'), r=d) for x, y, d in ((-20, 0, -60), (20, 0, 60), (-12, -10, -30), (14, -12, 34), (0, -4, 0), (-28, 8, -84), (28, 8, 84), (-6, 6, -100), (8, 8, 100)))
    return o + ''.join(at(x, y, redrose(a, q)) for x, y, q in ((-13, -14, 11), (14, -18, 12), (0, 1, 13))[:n])
def swing(a):   # stands on (0,0), 150 wide
    leg = lambda d, c: line(d, INK, 8.5) + line(d, c, 5.5)
    seat = lambda x, dx: line(f'M{x} -128L{x+dx-9} -40M{x+20} -128L{x+dx+11} -40', INK, 1.8) + path(f'M{x+dx-14} -42h30v7h-30Z', '#E8432E', stroke=INK, sw=1.4)
    return ell(0, 2, 88, 7, '#1C5F2C', o=.3) + leg('M-62 -128L-80 0M-62 -128L-44 0', '#1E88D8') + leg('M62 -128L80 0M62 -128L44 0', '#1E88D8') + g('sw1', seat(-38, 0)) + g('sw2', seat(16, 0)) + leg('M-68 -130H68', '#FFD21F')
def slide(a):   # stands on (0,0)
    return ell(0, 3, 82, 7, '#1C5F2C', o=.3) + ''.join(line(d, INK, 7) + line(d, '#7A4BC4', 4.4) for d in ('M36 -108L30 0', 'M60 -108L68 0', *(f'M{36-.4*i} {-88+i*22}H{61+i*1.6}' for i in range(4)))) \
        + scr(a, 'M34 -112C0 -106 -8 -30 -50 -18L-78 -14V-2L-46 -5C6 -14 10 -84 36 -92Z', '#F9573F', '#FFB199', (-78, -112, 114, 110), 8, 40, edge=INK) + scr(a, 'M28 -112L49 -146L72 -112Z', '#FFD21F', '#FFF1A0', (28, -146, 44, 34), 6, edge=INK) + line('M36 -112V-96M61 -112V-96', INK, 3)
def round_about(a):
    return ell(0, 6, 56, 8, '#1C5F2C', o=.3) + ''.join(line(f'M0 -52Q{x*.6} -50 {x} -6', c, 4.6) for x, c in ((-44, '#1E88D8'), (44, '#1E88D8'), (-20, '#EC5A9B'), (20, '#EC5A9B'))) + ell(0, 0, 54, 11, '#F5A300', stroke=INK, sw=2) + ell(0, -3, 46, 7.5, '#FFD21F') + line('M0 -58V-4', INK, 5) + circ(0, -58, 5.5, '#E8432E', stroke=INK, sw=1.6)
def school(a, w=150):
    o = scr(a, box(-75, -62, 150, 62), '#FFF1D6', '#FFD99A', (-75, -62, 150, 62), 8, edge=INK) + scr(a, 'M-84 -60L-66 -84H66L84 -60Z', '#E8432E', '#FF8B75', (-84, -84, 168, 24), 7, edge=INK) + scr(a, 'M-26 -60V-92L0 -114L26 -92V-60Z', '#FFF1D6', '#FFD99A', (-26, -114, 52, 54), 8, edge=INK)
    return o + circ(0, -84, 9, '#fff', stroke=INK, sw=2) + line('M0 -84V-90M0 -84H4', INK, 1.6) + path('M-11 0V-26Q0 -38 11 -26V0Z', '#1E88D8', stroke=INK, sw=2) + ''.join(path(box(x, -42, 17, 18), '#8FD3F7', stroke=INK, sw=1.6) for x in (-62, -37, 20, 45))
def tre(a, s=1, c=('#4DB356', '#8FD678')): return at(0, 0, path('M-5 0L-3 -40H4L6 0Z', '#8A5A33', stroke=INK, sw=1.6) + scr(a, 'M-30 -40C-46 -58 -30 -78 -20 -78C-16 -98 16 -100 20 -80C38 -78 42 -52 28 -42C16 -30 -16 -30 -30 -40Z', c[0], c[1], (-42, -98, 82, 64), 7, edge=INK), s=s)
def cloudc(a, s=1): return at(0, 0, scr(a, 'M-44 10C-60 6 -52 -16 -34 -12C-30 -34 4 -36 10 -18C24 -30 46 -18 38 -4C54 0 48 14 34 12Z', '#FFFFFF', '#CFE8F8', (-58, -34, 110, 46), 8, o=.7), s=s)
def sunc(a, r=30): return ring(12, r + 8, path('M-4 0L0 -17L4 0Z', '#F5A300')) + scr(a, f'M{-r} 0A{r} {r} 0 1 1 {r} 0A{r} {r} 0 1 1 {-r} 0Z', '#FFD21F', '#FFB400', (-r, -r, 2*r, 2*r), 6, 30, edge='#F08A00')
def sky(a, W, H, cols): r = a.rng; return rect(0, 0, W, H, a.lin(*cols)) + ''.join(line(f'M{x:.0f} {y:.0f}l{q:.0f} {-q*.42:.0f}', '#fff', 5, o=.17) for x, y, q in ((r.uniform(-60, W), r.uniform(0, H), r.uniform(40, 120)) for _ in range(int(W * H / 5200))))
def ground(a, W, y, amp, c, c2, H, k=2, seed=0):
    d = f'M-4 {y}' + ''.join(f'Q{W*(i+.5)/k:.0f} {y-amp*(1 if (i+seed)%2 else -.4):.0f} {W*(i+1)/k+(4 if i==k-1 else 0):.0f} {y}' for i in range(k)) + f'V{H}H-4Z'
    return scr(a, d, c, c2, (0, y - amp, W, H - y + amp), 9, -20, 3.6, .5)
def tuft(c='#1F8A3D'): return line('M-6 0l-3 -9M0 0V-12M6 0l4 -8', c, 2.2)
def fence(a, W, y, hs, step=33.4, w=30): return ''.join(at(step * i + step * .5 - 1, y, crayon(a, h, (i * 3 + 4) % 8, w)) for i, h in enumerate(hs[j % len(hs)] for j in range(int(W / step) + 1)))
# ── the flight: a smooth curve through these points, written into theme.css as keyframes ──
S = (92, 618); P1 = (202, 574)
KN = [P1, (292, 520), (350, 430), (322, 340), (236, 306), (146, 330), (92, 398), (128, 458), (196, 440), (212, 366), (160, 312), (112, 318), (104, 374), (160, 420), (246, 392), (306, 318)]
def curve(k, n=8):
    q = [k[0]] + k + [k[-1]]; out = []
    for i in range(1, len(q) - 2):
        for j in range(n): t = j / n; out.append(tuple(.5 * (2*q[i][m] + (q[i+1][m]-q[i-1][m])*t + (2*q[i-1][m]-5*q[i][m]+4*q[i+1][m]-q[i+2][m])*t*t + (3*q[i][m]-q[i-1][m]-3*q[i+1][m]+q[i+2][m])*t**3) for m in (0, 1)))
    return out + [k[-1]]
def flight():
    c = curve(KN); L = [0]
    for i in range(1, len(c)): L.append(L[-1] + math.dist(c[i], c[i-1]))
    def pos(f):
        s = f * L[-1]; i = next((i for i in range(1, len(L)) if L[i] >= s), len(L) - 1); u = (s - L[i-1]) / max(.01, L[i] - L[i-1]); return [c[i-1][m] + (c[i][m] - c[i-1][m]) * u for m in (0, 1)], math.degrees(math.atan2(c[i][1] - c[i-1][1], c[i][0] - c[i-1][0]))
    N = 40; ks = []; last = -22
    for i in range(N + 1):
        (x, y), h = pos(i / N)
        if i == 0: h = -22
        while h - last > 180: h -= 360
        while h - last < -180: h += 360
        last = h; ks.append((x - S[0], y - S[1], h, 1 - .3 * min(1, i / N * 1.6)))
    return ks, [pos((i + .5) / 46) for i in range(46)]
def css():
    ks, _ = flight(); f = lambda k: f'translate({k[0]:.0f}px,{k[1]:.0f}px) rotate({k[2]:.0f}deg) scale({k[3]:.2f})'; n = len(ks) - 1
    t = open(T + 'theme.css', encoding='utf-8').read(); b = '/*flight*/@keyframes cdFly{' + ''.join(f'{100*i/n:g}%{{transform:{f(k)}}}' for i, k in enumerate(ks)) + '}.sc.s-go .sc-pic svg .plane{transform:' + f(ks[-1]) + ';animation:cdFly 2.7s cubic-bezier(.35,.3,.45,1) both}/*end*/'
    open(T + 'theme.css', 'w', encoding='utf-8').write(re.sub(r'/\*flight\*/.*?/\*end\*/', lambda m: b, t, flags=re.S))
def scene(a):
    a.add(sky(a, 400, 560, ('#7CC8F2', '#BDE6FB', '#E9F8FF')), g('sun', at(60, 262, sunc(a, 27))), g('cl c1', at(322, 252, cloudc(a, 1))), g('cl c2', at(214, 476, cloudc(a, .62))))
    a.add(g('trail', *(f'<g class="tr" style="--i:{i}">' + at(x, y, line('M-4.5 0H4.5', '#fff' if i % 2 else '#1E6FB8', 3.4), r=h) + '</g>' for i, ((x, y), h) in enumerate(flight()[1]))))
    a.add(ground(a, 400, 506, 26, '#A9DC7E', '#D6F0A8', 640), at(210, 512, school(a), s=.82), at(118, 512, tre(a), s=.62), at(312, 514, tre(a, 1, ('#2F9C5A', '#7CCB7F')), s=.72), at(356, 520, tre(a), s=.5))
    a.add(ground(a, 400, 556, 14, '#6CC257', '#A6DE7E', 740, 2, 1), at(88, 574, swing(a), s=.94), at(318, 588, slide(a), s=.98), at(196, 600, round_about(a), s=.72))
    a.add(ground(a, 400, 640, 12, '#49AE4B', '#80CC6A', 822, 3))
    a.add(*(at(x, y, tuft()) for x, y in ((30, 626), (230, 632), (286, 640), (372, 624), (170, 656))), at(292, 640, circ(0, -11, 12, '#fff', stroke=INK, sw=2) + path('M-5 -14L0 -18L5 -14L3 -8H-3Z', INK) + line('M0 -18V-23M5 -14L11 -15M-5 -14L-11 -15M3 -8L7 -2M-3 -8L-7 -2', INK, 1.6)))
    minis = [((60, 660), CR[6], '#B53271'), ((150, 664), CR[1], '#B87400'), ((262, 660), CR[4], '#125B96'), ((352, 662), CR[3], '#217333')]
    a.add(*(g(f'mini m{i}', at(*p, plane((c, '#fff', d)), s=.42, r=-32)) for i, (p, c, d) in enumerate(minis)))
    a.add(fence(a, 400, 830, (118, 132, 110, 126, 140, 114)), at(30, 716, rosebush(a), s=1.05), at(372, 712, rosebush(a), s=1.05))
    a.add(g('psh', at(92, 660, ell(0, 0, 40, 6, '#14502A', o=.35))), g('plane', at(*S, plane(), r=-22 * 0)))
def cover(a, W=400, H=820, wide=False):   # the end of the flight, seen from the grass: planes resting among roses and crayons
    top, mid = '#D9F1FE', '#D9F1FE'; r = a.rng; a.add(rect(0, 0, W, H, top))
    if not wide:
        a.add(at(352, 60, sunc(a, 26)), at(60, 66, cloudc(a, .8)), g('fly', at(214, 58, plane((CR[1], '#fff', '#B87400')), s=.5, r=-14)), line('M40 116C80 150 120 60 92 64S120 122 186 70', '#1E6FB8', 2.4, dash='1 8'))
        a.add(ground(a, 400, 632, 18, '#A9DC7E', '#D6F0A8', 760), at(70, 640, tre(a), s=.62), at(330, 640, tre(a, 1, ('#2F9C5A', '#7CCB7F')), s=.72), at(200, 636, round_about(a), s=.8))
        a.add(ground(a, 400, 680, 14, '#5BB850', '#96D676', 822, 2, 1), at(200, 700, plane(), s=.95, r=-9), fence(a, 400, 838, (86, 100, 80, 94, 108, 84)), at(44, 742, rosebush(a), s=1.35), at(358, 742, rosebush(a), s=1.35), at(272, 764, rosebush(a, 2), s=.9))
    else:
        a.add(at(1330, 110, sunc(a, 44)), at(250, 170, cloudc(a, 1.7)), at(560, 420, cloudc(a, 1.1)), line('M60 420C180 470 330 300 250 260S170 380 330 370', '#1E6FB8', 4, dash='1 14'), at(372, 356, plane(), s=1.2, r=-18), at(600, 190, plane((CR[6], '#fff', '#B53271')), s=.75, r=-24))
        a.add(ground(a, 1440, 660, 30, '#A9DC7E', '#D6F0A8', 860, 3), at(400, 664, school(a), s=1.25), at(520, 664, tre(a, 1, ('#2F9C5A', '#7CCB7F')), s=.9), at(1400, 690, tre(a), s=.9), at(800, 670, tre(a), s=.8), ground(a, 1440, 730, 20, '#6CC257', '#A6DE7E', 902, 4, 1))
        a.add(at(220, 760, swing(a), s=1.5), at(600, 768, slide(a), s=1.5), at(1080, 772, round_about(a), s=1.15), fence(a, 1440, 930, (112, 130, 104, 122, 138, 108), 43, 39), *(at(x, 812, rosebush(a), s=1.7) for x in (60, 480, 940, 1380)))
if __name__ == '__main__':
    for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', lambda a: cover(a, 1440, 900, True), 1440, 900)): a = Art(w, h); f(a); a.save(OUT + n + '.svg')
    a = Art(240, 40); a.add(line('M12 24q10 -16 20 0t20 0t20 0t20 0t20 0t20 0t20 0', CR[4], 4), at(152, 24, crayon(a, 62, 0, 18), r=90)); a.save(OUT + 'divider.svg')
    if os.path.exists(T + 'theme.css'): css()
