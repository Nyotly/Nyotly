"""Dance recital (dance-recital-001): the guest pulls a ribbon; it winds up around a Kathak dancer while the stage turns from aubergine to coral."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
T = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dance-recital-001/'); OUT = T + 'assets/'
AU, AU2, CO, GO = '#3B1238', '#6A2A5E', '#F2644B', '#F7B955'
def spline(k, n=10):
    q = [k[0]] + list(k) + [k[-1]]; out = []
    for i in range(1, len(q) - 2):
        for j in range(n): t = j / n; out.append(tuple(.5 * (2*q[i][m] + (q[i+1][m]-q[i-1][m])*t + (2*q[i-1][m]-5*q[i][m]+4*q[i+1][m]-q[i+2][m])*t*t + (3*q[i][m]-q[i-1][m]-3*q[i+1][m]+q[i+2][m])*t**3) for m in range(len(k[0]))))
    return out + [tuple(k[-1])]
def limb(pts, f, **k):   # a tapering limb through (x, y, width) points
    c = spline(pts); L = []; Q = []
    for i, (x, y, w) in enumerate(c):
        a, b = c[max(0, i-1)], c[min(len(c)-1, i+1)]; d = math.atan2(b[1]-a[1], b[0]-a[0]); s, o = math.sin(d) * w / 2, math.cos(d) * w / 2; L.append((x+s, y-o)); Q.append((x-s, y+o))
    return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in L + Q[::-1]) + 'Z', f, **k) + circ(c[0][0], c[0][1], c[0][2] / 2, f) + circ(c[-1][0], c[-1][1], c[-1][2] / 2, f)
def hand(f): return limb([(0, 0, 7), (6, -1, 8), (13, -3, 4.5), (19, -7, 1.8)], f) + limb([(4, 1, 4), (10, 4, 3), (15, 4, 1.6)], f) + limb([(3, -2, 3.6), (7, -8, 2.6), (9, -12, 1.6)], f)
def bells(a, x0, x1, y, rows=2, r=2.6): return ''.join(circ(x0 + (x1 - x0) * i / 5, y + j * r * 1.7, r, a.rad('#FFE9A8', '#C98B22', cx=.35, cy=.3, r=.8)) for j in range(rows) for i in range(6))
def head(a, f, tilt=0):   # profile-neutral head with a low bun and a flower string; neck joint at (0,0)
    return at(0, 0, limb([(0, 6, 13), (0, -8, 11)], f) + path('M-15 -30C-15 -46 15 -46 15 -30C15 -18 8 -7 0 -7C-8 -7 -15 -18 -15 -30Z', f) + circ(-15, -26, 9.5, f) + ''.join(circ(-15 + 10.5 * math.cos(t * .62 + 1.4), -26 + 10.5 * math.sin(t * .62 + 1.4), 2.7, '#FFF1E6') for t in range(6)), r=tilt)
def kathak(a):   # stands on (0,0), about 300 high, the lifted hand at (38,-342)
    sk = a.lin((AU2, 0), (AU, 1)); o = ''
    for x, dx in ((-9, -16), (10, 14)): o += limb([(x, -62, 17), (x + dx * .4, -30, 12), (x + dx * .5, -10, 9)], AU) + path(f'M{x+dx*.5-6} -11Q{x+dx*.5} -13 {x+dx*.5+5} -11L{x+dx*.5+(16 if dx>0 else 4)} -2Q{x+dx*.5+(17 if dx>0 else 5)} 1 {x+dx*.5+(12 if dx>0 else 3)} 1H{x+dx*.5-(3 if dx>0 else 13)}Q{x+dx*.5-(6 if dx>0 else 17)} 1 {x+dx*.5-6} -11Z', AU) + bells(a, x + dx * .47 - 6, x + dx * .47 + 7, -22, 3, 2.3)
    # the skirt opens like a bell: gores with a waving hem
    n = 11; hem = []
    for i in range(n * 8 + 1): u = i / (n * 8); x = -128 + 256 * u; hem.append((x, -44 - 26 * (abs(x) / 128) ** 2.2 + 4 * math.cos(u * n * 2 * math.pi)))
    side = lambda s: f'C{s*20} -140 {s*62} -112 {s*128} {hem[0][1]:.1f}'
    body = 'M-15 -168' + side(-1) + 'L' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in hem) + 'C62 -112 20 -140 15 -168Z'
    o += path(body, sk); cl = a.clip(path(body)); gores = ''
    for i in range(n):
        u0, u1 = hem[i*8], hem[i*8+4]; gores += path(f'M{-14+28*i/n:.1f} -170Q{u0[0]*.42:.1f} -122 {u0[0]:.1f} {u0[1]+4:.1f}L{u1[0]:.1f} {u1[1]+6:.1f}Q{u1[0]*.42:.1f} -122 {-14+28*(i+.5)/n:.1f} -170Z', '#A8477A', o=.42)
    band = lambda up, w, c, op=1: line('M' + 'L'.join(f'{x*(1-up*.0055):.1f} {y-up:.1f}' for x, y in hem), c, w, o=op)
    o += f'<g clip-path="{cl}">{gores}{band(4, 9, CO)}{band(12, 1.8, GO)}{band(17, 1.2, GO, .8)}</g>' + band(0, 1.6, GO)
    # body, blouse, arms, head
    o += path('M-17 -166C-19 -190 -27 -206 -25 -222C-15 -230 15 -230 25 -222C27 -206 19 -190 17 -166Z', AU2) + path('M-17.5 -172H17.5V-163H-17.5Z', GO, o=.95) + path('M-15 -227Q0 -208 15 -227Q0 -232 -15 -227Z', AU) + line('M-15 -227Q0 -208 15 -227', GO, 1.6)
    o += limb([(20, -218, 17), (45, -238, 13), (58, -270, 10.5), (52, -304, 8.5), (40, -330, 6.5)], AU) + at(40, -330, hand(AU), r=-62)
    o += limb([(-20, -218, 17), (-50, -210, 13), (-80, -214, 10.5), (-112, -232, 7)], AU) + at(-112, -232, hand(AU), r=22, sx=-1)
    o += limb([(23, -221, 18), (37, -231, 15)], AU2) + limb([(-23, -218, 18), (-40, -212, 14.5)], AU2) + line('M38 -241L45 -227M-40 -220L-43 -205', GO, 2) + line('M55 -296L48 -299M57 -291L49 -294M-103 -231L-99 -224M-98 -229L-94 -222', GO, 1.8)
    return o + at(0, -228, head(a, AU, -5)) + line('M-13 -262Q0 -274 13 -262', GO, 1.4) + circ(0, -271, 2.6, GO)
def leaper(a):   # a contemporary leap; hips at (0,0), about 230 wide
    o = limb([(-4, 2, 26), (-48, 6, 20), (-88, -6, 13), (-120, -26, 9), (-140, -40, 4)], AU) + limb([(6, 4, 26), (50, 8, 20), (90, -4, 13), (122, -16, 9), (143, -20, 4)], AU)
    dress = 'M-14 -46C-22 -24 -60 -12 -92 12C-66 12 -52 22 -34 30C-20 24 -6 36 8 34C22 26 40 34 58 30C44 6 24 -18 18 -46Z'
    o += path(dress, a.lin(CO, '#D9405A')) + ''.join(line(d, '#FFC2A8', 1.6, o=.7) for d in ('M-6 -40C-12 -14 -34 8 -34 28', 'M2 -40C2 -12 8 8 8 32', 'M9 -40C16 -16 36 6 44 28'))
    o += path('M-14 -44C-14 -62 -14 -78 -8 -92C2 -98 18 -98 26 -92C26 -74 20 -60 18 -44Z', a.lin('#F47A5C', CO)) + limb([(20, -88, 15), (48, -108, 11), (78, -124, 8.5), (104, -146, 5.5)], AU) + at(104, -146, hand(AU), r=-32) + limb([(-6, -88, 15), (-34, -96, 11), (-64, -92, 8.5), (-94, -102, 5.5)], AU) + at(-94, -102, hand(AU), r=16, sx=-1)
    return o + path('M-8 -92C-10 -102 2 -104 5 -106H16C20 -104 30 -102 27 -90C16 -84 2 -84 -8 -92Z', AU) + line('M-6 -90Q10 -80 25 -89', '#FFC2A8', 1.6) + at(11, -98, head(a, AU, 8))
def helix(cx, cy, end, N=92, turns=2.62, A=(172, 66), B=(30, 12), rise=258):   # centre line of the ribbon round the dancer: (x, y, front?, light)
    out = []
    for i in range(N + 1):
        t = i / N; th = math.pi - t * turns * 2 * math.pi; q = t ** 1.05; ra, rb = A[0] + (A[1] - A[0]) * q, B[0] + (B[1] - B[0]) * q; x, y = cx + ra * math.cos(th), cy - rise * q + rb * math.sin(th)
        m = max(0, (t - .86) / .14); m = m * m * (3 - 2 * m); out.append((x * (1 - m) + end[0] * m, y * (1 - m) + end[1] * m, math.sin(th) > -.02 if t < .93 else True, math.cos(th)))
    return out
def mix(a, b, t): h = lambda c, i: int(c[i:i+2], 16); return '#%02X%02X%02X' % tuple(round(h(a, i) + (h(b, i) - h(a, i)) * max(0, min(1, t))) for i in (1, 3, 5))
def band(c, w0=30, w1=10, first=0):   # the ribbon as short pieces; returns (behind, before) the dancer
    B, F = '', ''; n = len(c) - 1; w = lambda i: (w0 + (w1 - w0) * i / n) * (1 + .1 * math.sin(i * .5))
    for i in range(n):
        (x, y, f, l), (u, v, f2, l2) = c[i], c[i+1]; k = 6
        lean = lambda j: 5 * math.sin(j * .33)
        d = f'M{x:.1f} {y:.1f}L{u:.1f} {v:.1f}L{u+lean(i+1):.1f} {v-w(i+1):.1f}L{x+lean(i):.1f} {y-w(i):.1f}Z'; col = mix('#FF9A7E', '#D93A4A', .5 + .62 * l) if f else mix('#B93A66', '#8E2A5C', .5 + .5 * l)
        s = path(d, col, stroke=col, sw=.8, cls='dr-b', st=f'--i:{i+first}') + (line(f'M{x+lean(i):.1f} {y-w(i)+2:.1f}L{u+lean(i+1):.1f} {v-w(i+1)+2:.1f}', '#FFE0C8' if f else '#E48AA0', 1.2, cls='dr-b', st=f'--i:{i+first}'))
        if f: F += s
        else: B += s
    return B, F
def ghungroo(a, n=11, rows=4, s=1):   # a dancer's ankle bells, standing on the floor like a cuff; base centre at (0,0)
    m = a.rad(('#FFF3BF', 0), ('#E9B244', .45), ('#8A5312', 1), cx=.35, cy=.28, r=.85); b = a.sym(circ(0, 0, 7.6, m) + line('M-4.6 2.4H4.6', '#5B320B', 1.5) + circ(-4.6, 2.4, 1, '#5B320B') + circ(4.6, 2.4, 1, '#5B320B') + ell(-2.4, -3.2, 1.8, 1.2, '#fff', o=.75)); H = rows * 13 + 4
    o = ell(4, 5, 60, 13, '#1D0619', o=.45) + ell(0, -H, 46, 11, '#5E1024') + path(f'M-46 {-H}V-2A46 11 0 0 0 46 -2V{-H}A46 11 0 0 1 -46 {-H}Z', a.lin('#7E1530', '#D43A48', '#8E1B35', a=0)) + path(f'M-46 {-H}A46 11 0 0 0 46 {-H}', 'none', stroke='#FFB199', sw=2)
    for j in range(rows):
        for i in range(n):
            t = math.pi * (i + .5 * (j % 2)) / (n - .5); x = -math.cos(t); o += f'<g transform="translate({47*x:.1f} {-H+10+j*13+11*math.sin(t):.1f}) scale({.45+.55*math.sin(t):.2f} 1)">{b}</g>'
    return at(0, 0, o + line('M40 -52C62 -56 70 -30 60 -14C54 -4 70 2 84 -4', '#C9304A', 3.4) + circ(85, -4, 4, '#F7B955'), s=s)
def drape(a, side, c=('#E4574D', '#A82B50', '#6E1F4E'), h=640, w=92):   # a soft side curtain, gathered
    o = ''
    for i in range(5):
        x = i * w / 5; o += path(f'M{x-4:.0f} -10H{x+w/5+3:.0f}C{x+w/5+8:.0f} {h*.35:.0f} {x*.55+w/8+6:.0f} {h*.6:.0f} {x*.62+w/8+4:.0f} {h}H{x*.62-4:.0f}C{x*.55-4:.0f} {h*.6:.0f} {x-2:.0f} {h*.35:.0f} {x-4:.0f} -10Z', a.lin(c[2], c[0], c[1], a=0))
    return at(0 if side < 0 else 400, 0, o, sx=1 if side < 0 else -1)
CX, FY = 196, 652; END = (CX + 43, FY - 338)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#2F0E33', '#55204F', '#7A2F5E')), at(CX, 420, glow(a, 230, '#E26A7A', .5)))
    lit = rect(0, 0, 400, 820, a.lin(('#FFE9DA', 0), ('#FFC9AE', .4), ('#FF9A7C', .8))) + circ(CX, 420, 176, '#FFF3E6', o=.75) + circ(CX, 420, 210, 'none', stroke='#FFF3E6', sw=2, o=.7) + ''.join(at(*pt(224, i * 12 - 180), circ(0, 0, 2.6, '#fff', o=.85)) if 0 else circ(CX + 224 * math.cos(math.radians(i * 12)), 420 + 224 * math.sin(math.radians(i * 12)), 2.8, '#fff', o=.85) for i in range(30))
    a.add(g('dr-lit', lit), g('dr-dl', drape(a, -1)), g('dr-dr', drape(a, 1)))
    a.add(path('M0 632Q200 604 400 632V820H0Z', a.lin('#5A1E50', '#2B0B2A')), *(line(f'M{200+i*14} 616L{200+i*58} 820', '#8A3A72', 1.2, o=.4) for i in range(-9, 10)), ell(CX, 658, 176, 26, '#FFB596', o=.34), ell(CX, 658, 120, 16, '#FFE3CE', o=.42))
    c = helix(CX, 640, END); tail = [(x, y, True, .2 * math.sin(i)) for i, (x, y) in enumerate(spline([(-24, 700), (2, 664), (24, 640)], 4))]
    B, F = band(c); tb = band(tail + [c[0]], 26, 30, -20)[1]
    a.add(B, ell(CX, FY + 4, 74, 8, '#1D0619', o=.4), g('dr-d', at(CX, FY, kathak(a))), g('dr-tail', tb), F)
    I = 5; x, y = c[I][:2]; a.add(g('dr-h', at(x, y - 14, circ(0, 0, 34, '#fff', fo=0) + glow(a, 34, '#FFE2A8', .8) + limb([(6, -15, 4), (6, 15, 4)], GO) + ''.join(limb([(7, -12 + j * 6, 2.6), (20 + (j % 2) * 3, -14 + j * 7, 1.6)], '#FFD27A') + circ(24 + (j % 2) * 3, -14 + j * 7.4, 4.4, a.rad('#FFF3BF', '#C98B22', cx=.35, cy=.3, r=.8)) for j in range(5)))))
    a.add(at(70, 716, ghungroo(a, s=.92)), at(322, 712, ghungroo(a, s=.84)))
    x0, y0 = x, y; N = len(c) - 1 - I; c = c[I:]; ks = ''.join(f'{100*i/N:.1f}%{{transform:translate({c[i][0]-x0:.0f}px,{c[i][1]-y0:.0f}px)}}' for i in range(0, N + 1, 2)); th = T + 'theme.css'
    if os.path.exists(th): s = open(th, encoding='utf-8').read(); open(th, 'w', encoding='utf-8').write(re.sub(r'/\*path\*/.*?/\*end\*/', lambda m: '/*path*/@keyframes drPath{' + ks + '}.sc.s-go .dr-h{transform:translate(%.0fpx,%.0fpx)}/*end*/' % (c[-1][0]-x0, c[-1][1]-y0), s, flags=re.S))
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin('#FFD9C4', '#FFE9DE', '#FFF3EE')), circ(206, 236, 170, '#FFB79C', o=.6), circ(206, 236, 140, '#FFCDB6', o=.8), *(circ(206 + 190 * math.cos(math.radians(i * 12)), 236 + 190 * math.sin(math.radians(i * 12)), 2.8, '#E8684F', o=.7) for i in range(30)))
    k = spline([(-20, 330), (60, 372), (170, 388), (300, 350), (352, 262), (300, 196), (222, 250), (150, 320), (70, 286), (54, 196), (110, 108), (220, 84), (314, 100)], 12); n = len(k); F = B = ''
    for i in range(n - 1):
        (x, y), (u, v) = k[i], k[i+1]; w = lambda j: 26 * math.sin(math.pi * min(1, (j + 14) / (n + 14))) ** .5 + 3; an = lambda j: math.radians(-90 + 42 * math.sin(j * .11 + 1)); tw = lambda j: math.cos(j * .085)
        p = [(x, y), (u, v), (u + w(i+1) * math.cos(an(i+1)) * tw(i+1), v + w(i+1) * math.sin(an(i+1)) * tw(i+1)), (x + w(i) * math.cos(an(i)) * tw(i), y + w(i) * math.sin(an(i)) * tw(i))]
        col = mix('#FF8E72', '#D93A4A', 1 - abs(tw(i))) if tw(i) > 0 else mix('#7A2A5E', '#B93A66', 1 - abs(tw(i))); s = path('M' + 'L'.join(f'{q[0]:.1f} {q[1]:.1f}' for q in p) + 'Z', col, stroke=col, sw=.8)
        if 36 < i < 84: B += s
        else: F += s
    a.add(ell(206, 440, 150, 14, '#C2415A', o=.16), B, at(196, 268, leaper(a), s=1.08), F, at(172, 462, ghungroo(a, s=.62)), at(238, 468, ghungroo(a, s=.62)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 44); a.add(line('M14 22C40 4 62 40 92 22M148 22C178 4 200 40 226 22', '#E2553F', 3), *(at(120 + x, 24 - abs(x) * .22, circ(0, 0, 8, a.rad(('#FFF3BF', 0), ('#E9B244', .45), ('#8A5312', 1), cx=.35, cy=.28, r=.85)) + line('M-4.6 2.2H4.6', '#5B320B', 1.5)) for x in (-17, 17, 0))); a.save(OUT + 'divider.svg')
