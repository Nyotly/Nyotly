"""International Women's Day (international-womens-day-001): six cut-paper profiles slide apart and a mimosa blooms between them."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/international-womens-day-001/assets/')
HEAD = 'M18 -150C27 -146 32 -136 32 -127C32 -123 30 -120 30.5 -117C32 -111 39 -104 42 -98.5C43.5 -95.5 40.5 -93.6 36 -93C35 -91.5 35.2 -89.6 36.4 -88C39.6 -86.4 39.4 -83.4 35.4 -82.6C38.8 -81 38.2 -77 34.6 -76C33 -74 33.4 -72 34 -69.5C35 -62.5 30 -57.5 23 -57.5C16 -57 11 -55 10 -47C9.4 -36 12 -27 18 -19L-40 -14C-26 -24 -22 -36 -22 -52C-26 -66 -41 -80 -42 -106C-43 -138 -20 -160 2 -158C9 -157 14 -154 18 -150Z'
BODY = 'M9 -30C14 -20 22 -14 32 -9C48 -1 54 14 55 40V460H-92V40C-91 6 -66 -8 -42 -15C-32 -18 -26 -22 -23 -31Q-6 -16 9 -30Z'
CAP = 'M19 -149C8 -166 -48 -164 -46 -108C-45 -86 -32 -70 -20 -72C-9 -78 -13 -94 -5 -108C2 -120 21 -127 19 -149Z'
def balls(a, n, rx, ry, r, c, seed): q = random.Random(seed); return ''.join(circ(q.uniform(-rx, rx), q.uniform(-ry, ry), q.uniform(r * .7, r * 1.2), c) for _ in range(n))
def hair(a, kind, h, h2, acc):   # (behind the head, in front of it)
    ln = lambda d, o=.55: line(d, h2, 1.6, o=o)
    if kind == 'bun': return circ(-47, -136, 21, h) + ln('M-60 -146Q-44 -156 -34 -138M-62 -132Q-46 -118 -34 -128'), path(CAP, h) + ln('M12 -147Q-20 -148 -34 -122M14 -140Q-10 -138 -24 -110') + ring(5, 0, petal(8, 4, acc), 0).join(('<g transform="translate(-30 -146)">', '</g>'))
    if kind == 'curl':
        p = [(14, -151, 13), (-2, -162, 16), (-20, -162, 18), (-38, -150, 19), (-50, -132, 19), (-53, -112, 18), (-46, -93, 16), (-32, -80, 12), (4, -142, 13), (-16, -140, 20), (-30, -122, 22), (-28, -100, 16), (-10, -122, 12)]
        return ''.join(circ(x, y, r, h) for x, y, r in p[3:8]), ''.join(circ(x, y, r, h) for x, y, r in p) + ''.join(line(f'M{x-r*.4:.0f} {y}a{r*.42:.1f} {r*.42:.1f} 0 1 1 {r*.5:.1f} {r*.3:.1f}', h2, 1.6, o=.6) for x, y, r in p)
    if kind == 'scarf': return '', path('M22 -147C10 -172 -54 -170 -53 -108C-53 -76 -48 -44 -66 -10C-48 14 10 24 44 4C34 -14 26 -34 24 -55C10 -60 5 -80 6 -104C6 -122 14 -134 22 -147Z', h) + ln('M10 -152Q-34 -154 -38 -104Q-38 -62 -20 -40M2 -112Q-6 -80 10 -56Q-6 -34 -44 -14M24 -44Q8 -14 -30 6')
    if kind == 'braid':
        b = ''.join(path(f'M{x-11} {y}Q{x} {y-9} {x+11} {y}Q{x+8} {y+17} {x} {y+19}Q{x-8} {y+17} {x-11} {y}Z', h, stroke=h2, sw=1.2) for x, y in ((-36, -78), (-39, -62), (-41, -46), (-42, -30), (-42, -14), (-41, 2), (-39, 18)))
        return '', path(CAP, h) + ln('M13 -148Q-24 -148 -36 -112M14 -141Q-14 -138 -26 -104') + b + rect(-47, 34, 16, 6, acc, 2) + path('M-46 40Q-39 66 -32 40Z', h)
    if kind == 'bob': return '', path('M20 -148C8 -168 -52 -166 -50 -108C-50 -84 -50 -66 -46 -54C-32 -46 -16 -50 -8 -60C-2 -76 -8 -98 -2 -112C4 -124 21 -128 20 -148Z', h) + ln('M12 -148Q-30 -148 -36 -100Q-38 -74 -32 -56M8 -138Q-16 -132 -20 -100Q-22 -78 -18 -56')
    return '', path('M19 -149C8 -165 -47 -163 -45 -110C-44 -94 -36 -82 -26 -80C-14 -84 -14 -98 -6 -108C2 -120 21 -128 19 -149Z', h) + ln('M12 -147Q-22 -148 -36 -116')
def woman(a, kind, skin, h, h2, cloth, acc, trim='dots', specs=False):
    b, f = hair(a, kind, h, h2, acc)
    sil = path(HEAD, '#24103F') + path(BODY, '#24103F') + b.replace(h, '#24103F') + f.replace(h, '#24103F')
    o = at(-4, 6, a.sym(sil)).replace('<g ', '<g opacity=".22" ', 1) + b + path(BODY, cloth) + path(HEAD, skin) + path(HEAD, 'none', stroke='#fff', sw=1, o=.35)
    o += line('M27 -112.5q-5 3.4 -10.5 .6', h, 2.2) + line('M26 -111l2.6 2M22.4 -110l1.6 2.4', h, 1.2) + line('M28 -123.5q-6 -4.4 -13 -1', h, 2.2) + line('M36.4 -82.8q-4 1.4 -7.5 -.4', h, 1.4)
    if kind != 'scarf': o += path('M-7 -110Q2 -114 3 -104Q3 -95 -4 -93Q-8 -99 -7 -110Z', skin, stroke=h, sw=1.2)
    o += f
    if kind not in ('scarf',): o += circ(-3, -87, 4.6, acc) + (path('M-3 -83L-8 -70H2Z', acc) if kind in ('bun', 'braid') else '')
    if specs: o += circ(23, -112, 8.6, 'none', stroke=acc, sw=2.2) + line('M14.6 -113L-4 -108', acc, 2.2)
    if trim == 'dots': o += ''.join(circ(-80 + i * 22 + (j % 2) * 11, 30 + j * 20, 2.6, acc, o=.9) for i in range(7) for j in range(9) if -88 < -80 + i * 22 + (j % 2) * 11 < 50)
    if trim == 'lines': o += ''.join(line(f'M{-90} {24+i*18}Q-20 {10+i*18} 53 {30+i*18}', acc, 2, o=.75) for i in range(11))
    if trim == 'lapel': o += path('M10 -28L30 -9L22 44L4 90L-22 30L-26 -26Q-8 -10 10 -28Z', acc) + path('M-26 -26L-46 -12L-40 26L4 90L-22 30Z', h, o=.55)
    if trim == 'leaf': o += ''.join(at(-72 + i * 30, 46 + j * 42, leaf(18, 5, acc, acc) + at(0, 0, leaf(14, 4, acc, acc), r=62) + at(0, 0, leaf(14, 4, acc, acc), r=-62)) for i in range(5) for j in range(5))
    return o
def frond(a, l=70): return a.sym(line(f'M0 0Q{l*.05} {-l*.5} 0 {-l}', '#6F9A86', 1.6) + ''.join(at(l * .03, -l * (.12 + i * .075), line(f'M0 0Q{s*l*.12:.1f} {-l*.03:.1f} {s*l*(.27 - i*.016):.1f} {-l*.12:.1f}', '#8DB5A0', 2.3)) for i in range(12) for s in (-1, 1)))
def fluff(a, r): return a.sym(circ(0, 0, r, '#F2B705') + ''.join(circ(*pt(r * .9, i * 30), r * .2, '#FFD84A') for i in range(12)) + circ(-r * .18, -r * .2, r * .66, '#FFD93F') + circ(-r * .3, -r * .34, r * .28, '#FFF0A0'))
def spray(a, l=150, seed=1, n=9):   # one mimosa spray growing up from (0,0)
    q = random.Random(seed); o = at(0, -l * .1, frond(a), r=-46) + at(0, -l * .2, frond(a), r=50) + at(0, -l * .42, frond(a), r=-38, s=.8) + line(f'M0 0Q{l*.08:.0f} {-l*.5:.0f} 0 {-l}', '#5E8773', 2.6)
    for i in range(n):
        s, y = (-1 if i % 2 else 1), -l * (.24 + .76 * i / n); k = l * (.34 - .02 * i); o += line(f'M0 {y:.0f}q{s*k*.5:.0f} {-k*.2:.0f} {s*k:.0f} {-k*.7:.0f}', '#5E8773', 1.4)
        for j in range(5): t = .25 + j * .19; o += at(s * k * t + q.uniform(-4, 4), y - k * .7 * t * t + q.uniform(-5, 5), fluff(a, (5, 6.4, 7.6)[(i + j) % 3]))
    return o + ''.join(at(q.uniform(-5, 5), -l + j * 9 - 6, fluff(a, 4.6 + j * .6)) for j in range(4))
P = dict(  # skin, hair, hair line, cloth, accent
    a=('bun', '#B58AE0', '#35155C', '#8C5BC4', '#F5BE1B', '#5A2A8F', 'leaf'), b=('curl', '#8A5CC9', '#2B1050', '#7D4FC0', '#E9DDFB', '#F5BE1B', 'lines'),
    c=('scarf', '#D9C2F3', '#7B3FB5', '#5A2A8F', '#B58AE0', '#5A2A8F', 'none'), d=('bob', '#C7A6EA', '#F1E9FC', '#A98BD0', '#4B2380', '#F5BE1B', 'lapel', True),
    e=('braid', '#DCC8F5', '#9A78CB', '#7B57B0', '#C9AEEA', '#F5BE1B', 'dots'), f=('short', '#C9AEEA', '#8D68C2', '#7450AC', '#E6D8F8', '#F5BE1B', 'lines'))
def w(a, k): p = P[k]; return woman(a, *p[:6], trim=p[6], specs=len(p) > 7)
def scene():
    a = Art(400, 820, 2); q = a.rng
    a.add(rect(0, 0, 400, 820, a.lin('#F6F0FF', '#E6D9FA', '#CDB5EF')))
    for i, (r, c) in enumerate(((250, '#FFFFFF'), (196, '#FFF6CF'), (142, '#FFE98F'))): a.add(at(200, 420, circ(3, 6, r, '#6A3FA0', o=.1) + circ(0, 0, r, c, o=.75)))
    a.add(g('bloom', path('M192 830Q188 640 200 470L206 470Q204 640 212 830Z', '#5E8773'), *(at(x, y, spray(a, l, i + 3), r=r) for i, (x, y, l, r) in enumerate(((198, 690, 170, -44), (206, 680, 170, 42), (199, 610, 180, -26), (204, 600, 180, 27), (200, 540, 200, -8), (203, 560, 178, 10))))))
    for cls, k, x, y, s, m in (('lf', 'e', 140, 416, 1.22, 1), ('rf', 'f', 262, 416, 1.22, -1), ('lm', 'c', 118, 540, 1.5, 1), ('rm', 'd', 286, 540, 1.5, -1), ('ln', 'a', 116, 716, 1.86, 1), ('rn', 'b', 288, 716, 1.86, -1)):
        a.add(g('wl ' + cls, at(x, y, w(a, k), s=s, sx=m)))
    a.save(OUT + 'scene.svg')
def cover(W, H, name):
    a = Art(W, H, 8); wide = W > 800
    a.add(rect(0, 0, W, H, '#F7F2FF'))
    if wide:
        a.add(at(0, 0, circ(0, 900, 620, '#EBDFFB') + circ(1440, 900, 620, '#EBDFFB') + circ(0, 900, 470, '#FFF1B8') + circ(1440, 900, 470, '#FFF1B8')))
        for i, (x, y, l, r) in enumerate(((-10, 60, 260, 118), (120, -20, 250, 160), (300, -30, 190, 172), (1450, 60, 260, -118), (1320, -20, 250, -160), (1140, -30, 190, -172), (20, 640, 240, 14), (1420, 640, 240, -14))): a.add(at(x, y, spray(a, l, i + 1), r=r))
        for k, x, y, s, m in (('e', 306, 640, 1.7, 1), ('f', 1134, 640, 1.7, -1), ('c', 78, 700, 2.1, 1), ('d', 1362, 700, 2.1, -1), ('a', 222, 860, 2.2, 1), ('b', 1218, 860, 2.2, -1)): a.add(at(x, y, w(a, k), s=s, sx=m))
    else:
        a.add(at(200, 840, circ(0, 0, 270, '#EBDFFB') + circ(0, 0, 205, '#FFF1B8')))
        for i, (x, y, l, r) in enumerate(((-26, 52, 104, 128), (44, -34, 104, 154), (138, -46, 84, 174), (426, 52, 104, -128), (356, -34, 104, -154), (262, -46, 84, -174), (-14, 700, 104, 4), (414, 700, 104, -4))): a.add(at(x, y, spray(a, l, i + 1), r=r))
        for k, x, y, s, m in (('e', 158, 762, .74, 1), ('f', 244, 762, .74, -1), ('c', 84, 790, .84, 1), ('d', 318, 790, .84, -1), ('a', 30, 836, .98, 1), ('b', 372, 836, .98, -1)): a.add(at(x, y, w(a, k), s=s, sx=m))
    t = a.svg; a.svg = lambda: t().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.save(OUT + name)
scene(); cover(400, 820, 'cover.svg'); cover(1440, 900, 'wide.svg')
a = Art(240, 40); a.add(line('M14 22Q70 30 120 21T226 20', '#5E8773', 1.8), *(at(x, 23, line(f'M0 0Q{s*3} {s*-8} {s*10} {s*-12}', '#8DB5A0', 2)) for x in range(30, 220, 12) for s in (-1, 1)), *(at(x, y, fluff(a, r)) for x, y, r in ((96, 14, 6), (108, 27, 7), (120, 13, 8), (133, 26, 7), (145, 14, 6), (72, 17, 5), (168, 16, 5), (84, 29, 5), (157, 29, 5)))); a.save(OUT + 'divider.svg')
