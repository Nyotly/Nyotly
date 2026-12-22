"""Art and craft exhibition (art-craft-exhibition-001): four paint tubes each squeeze one side of a picture frame; a paper cut-out painting pops up inside."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/art-craft-exhibition-001/assets/')
PAINT = {'red': ('#F0413C', '#FF8A78', '#B81E28'), 'blue': ('#2B5BE8', '#7FA6FF', '#163BA6'), 'yellow': ('#FFC61A', '#FFEA8A', '#E09100'), 'green': ('#17A673', '#74DDB2', '#0B7450')}
INK = '#1B1B2A'
def stripe(a, l, c, h=32):   # thick paint squeezed along +x, centred on y = 0
    r = a.rng; m, li, dk = PAINT[c]; n = max(4, int(l / 26)); q = l / n
    top = ''.join(f'q{q/2:.1f} {r.uniform(-4, 1):.1f} {q:.1f} 0' for _ in range(n)); bot = ''.join(f'q{-q/2:.1f} {r.uniform(-1, 4):.1f} {-q:.1f} 0' for _ in range(n))
    b = f'M0 {-h/2}{top}q{h*.5} {h*.1} {h*.44} {h*.5}t{-h*.44} {h*.5}{bot}q{-h*.4} {-h*.2} {-h*.36} {-h*.5}t{h*.36} {-h*.5}Z'
    o = at(1.5, 4, path(b, dk, o=.35)) + path(b, m)
    for y, k, w, op in ((-h * .3, li, 3.4, .95), (-h * .1, dk, 2, .35), (h * .08, li, 2.2, .6), (h * .3, dk, 3, .5)): o += line(f'M4 {y:.1f}' + ''.join(f'q{q/2:.1f} {r.uniform(-3, 3):.1f} {q:.1f} 0' for _ in range(n)), k, w, o=op)
    return o
def tube(a, c, h=112):   # artist's paint tube, open nozzle at (0,0), body hanging down
    m, li, dk = PAINT[c]; s = a.lin('#C9CED9', '#FFFFFF', '#EEF1F6', '#B4BBC9', a=0)
    o = rect(-7, 0, 14, 13, a.lin('#D5DAE3', '#fff', '#AEB6C5', a=0), 2) + line('M-7 4H7M-7 8H7', '#98A1B3', 1) + ell(0, 0, 6, 2.4, m)
    return o + g('ac-body', path(f'M-7 12L-25 27V{h-12}L-29 {h}H29L25 {h-12}V27L7 12Z', s) + path(f'M-25 40H25V{h-24}H-25Z', a.lin(dk, m, li, m, a=0)) + circ(0, 40 + (h - 64) / 2, 11, '#fff', o=.95) + path(f'M-6 {40+(h-64)/2+5}Q-7 {40+(h-64)/2-4} 0 {40+(h-64)/2-8}Q7 {40+(h-64)/2-4} 6 {40+(h-64)/2+5}Q0 {40+(h-64)/2+9} -6 {40+(h-64)/2+5}Z', m) + rect(-30, h - 6, 60, 8, '#AEB6C5', 1.5) + line(f'M-27 {h-2}H27', '#fff', 1, o=.8) + line(f'M-18 32V{h-14}', '#fff', 3, o=.55))
def frond(c, h=60, n=4):   # scissor-cut leaf with round fingers, grows up from (0,0)
    o = path(f'M-3 0Q-4 {-h*.5} 0 {-h}Q4 {-h*.5} 3 0Z', c)
    for i in range(n):
        y = -h * (.16 + .74 * i / n); l = h * (.42 - .05 * i)
        for s in (-1, 1): o += at(0, y, ell(0, -l * .5, h * .075, l * .54, c), r=s * (58 - i * 6))
    return o + ell(0, -h * .98, h * .08, h * .13, c)
def bloom(c, k, r=20, n=6): return ring(n, 0, ell(0, -r * .6, r * .34, r * .5, c)) + circ(0, 0, r * .3, k)
def bird(c='#F0413C', w='#FFC61A'): return path('M-28 4C-24 -14 -4 -18 8 -10C12 -20 26 -20 28 -10L37 -6L28 -3C26 14 4 20 -10 14L-34 22Z', c) + path('M-12 0C-8 -8 6 -8 12 0C6 10 -8 10 -12 0Z', w) + circ(21, -11, 2.2, INK)
def cutout(a):   # the exhibited picture, 220 × 234, centred
    P = lambda i, *art: g('ac-pop', *art, st=f'--i:{i}')
    o = rect(-110, -117, 220, 234, '#FFF3DF') + P(0, rect(-110, -117, 128, 150, '#9FE0E8')) + P(1, rect(18, -117, 92, 150, '#FFB4C6')) + P(2, rect(-110, 33, 220, 84, '#F98B3B')) + P(3, rect(-110, 33, 96, 84, '#FFC61A'))
    o += P(3, at(-72, -78, circ(0, 0, 22, '#FFC61A') + ring(12, 27, rect(-2.4, -8, 4.8, 9, '#FFC61A', 2))))
    for i, (x, y, r, c, h) in enumerate(((-4, -4, -44, '#17A673', 78), (4, -4, 40, '#0B7450', 84), (0, -6, -8, '#17A673', 92), (6, -2, 70, '#2B5BE8', 60), (-6, -2, -76, '#2B5BE8', 56))): o += P(4 + i * .5, at(x, y, frond(c, h), r=r))
    for i, (x, y, r, c, k) in enumerate(((-34, -38, 25, '#F0413C', '#FFC61A'), (36, -44, 27, '#fff', '#F0413C'), (4, -72, 24, '#E8308A', '#fff'))): o += P(6 + i * .6, at(x, y, bloom(c, k, r)))
    o += P(5, path('M-26 -6H26C24 8 44 24 40 52C37 78 20 86 0 86S-37 78 -40 52C-44 24 -24 8 -26 -6Z', '#2B3FA8') + rect(-29, -11, 58, 9, '#2B3FA8', 4) + line('M-37 34q7 -9 14 0t14 0t14 0t14 0t14 0M-39 52q7 -9 15 0t15 0t15 0t15 0t15 0', '#fff', 3.4) + ''.join(circ(x, 70, 3, '#FFC61A') for x in (-20, -7, 7, 20)))
    o += P(7, at(72, 78, circ(0, 0, 17, '#F0413C') + circ(-26, 5, 13, '#17A673') + path('M0 -17q2 -8 9 -9q0 8 -9 9Z', '#0B7450'))) + P(8, at(-76, 78, bird('#E8308A', '#fff'), s=.92))
    return o
def splat(c, r=16, seed=1):   # a dropped blob: soft lobes, a shine and a few loose drops
    q = random.Random(seed); o = circ(0, 0, r * .7, c)
    for i in range(7): x, y = pt(r * .6, i * 51 + q.uniform(-14, 14)); o += circ(x, y, r * q.uniform(.26, .46), c)
    for i in range(4): x, y = pt(r * q.uniform(1.3, 1.75), i * 90 + q.uniform(-30, 30)); o += circ(x, y, r * q.uniform(.09, .2), c)
    return o + ell(-r * .26, -r * .3, r * .2, r * .11, '#fff', o=.6, t=f'rotate(-35 {-r*.26:.1f} {-r*.3:.1f})')
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#FFFFFF', ('#F7F8FC', .5), '#E9ECF4')))
    # ceiling rail with picture lamps, light on the wall
    a.add(rect(0, 0, 400, 7, '#3A3D52'))
    for x, r in ((92, -14), (308, 14)): a.add(at(x, 6, rect(-2, 0, 4, 12, '#3A3D52') + at(0, 14, path('M-9 0H9L13 24H-13Z', INK) + ell(0, 24, 13, 3.4, '#FFE9A0'), r=r)))
    a.add(g('ac-lit', path('M84 42L18 560H300L112 40Z', a.lin(('#FFE38A', 0, .5), ('#FFE38A', 1, 0))), path('M316 42L382 560H100L288 40Z', a.lin(('#FFE38A', 0, .5), ('#FFE38A', 1, 0)))))
    for i, (x, y, c, r, s) in enumerate(((32, 262, '#E8308A', 15, 3), (366, 300, '#FFC61A', 14, 5), (30, 452, '#2B5BE8', 11, 8), (370, 470, '#17A673', 16, 4), (352, 218, '#2B5BE8', 9, 2), (44, 372, '#FFC61A', 8, 9))): a.add(at(x, y, g('ac-spl', splat(c, r, s), st=f'--i:{i}')))
    # picture: shadow, paper, cut-out
    a.add(rect(84, 252, 236, 262, '#8A90A8', 4, o=.22), rect(80, 240, 240, 256, '#FFFFFF'), rect(80, 240, 240, 256, 'none', stroke='#B9BFD0', sw=1.6, dash='6 6'))
    a.add(line('M80 240L320 496M320 240L80 496', '#E6E9F2', 1.4), g('ac-pic', at(200, 368, cutout(a), s=1.03)))
    # table
    a.add(rect(0, 560, 400, 260, a.lin('#A9E3EA', '#C6F0F2', '#A3DDE6')), rect(0, 556, 400, 7, '#fff'), rect(0, 563, 400, 9, '#2E8C9C', o=.22))
    for x, y, c, r, s in ((106, 742, '#F0413C', 12, 3), (304, 794, '#2B5BE8', 17, 6), (28, 782, '#E8308A', 17, 7), (368, 748, '#FFC61A', 13, 1)): a.add(at(x, y, f'<g transform="scale(1 .5)">{splat(c, r, s)}</g>'))
    # the four sides
    for i, (c, x, y, r, l) in enumerate((('red', 66, 236, 0, 262), ('blue', 326, 498, -90, 262), ('yellow', 336, 500, 180, 266), ('green', 74, 508, -90, 266))):
        cp = a.clip(rect(-20, -30, l + 40, 60, '#fff')); a.add(at(x, y, f'<g clip-path="{cp}">' + g(f'ac-s ac-s{i}', stripe(a, l, c)) + '</g>', r=r))
    for i, (x, c) in enumerate(((60, 'red'), (153, 'blue'), (247, 'yellow'), (340, 'green'))):
        a.add(ell(x, 706, 34, 6, '#17606E', o=.3), g(f'ac-t ac-t{i}', at(x, 588, circ(0, 56, 40, '#fff', fo=0) + tube(a, c, 118)), tap=True))
def corner(a, k):   # craft-table cut-outs growing out of a corner
    if k == 0: return at(0, 0, frond('#17A673', 92), r=28) + at(0, 0, frond('#2B5BE8', 74), r=66) + at(30, -34, bloom('#E8308A', '#FFC61A', 27)) + at(66, -14, bloom('#FFC61A', '#F0413C', 19))
    return at(0, 0, frond('#0B7450', 88), r=-30) + at(0, 0, frond('#F98B3B', 72), r=-68) + at(-34, -30, bloom('#F0413C', '#FFC61A', 26)) + at(-16, -78, bloom('#2B5BE8', '#fff', 16))
def cover(a, W=400, H=820, t=26, s=1):
    a.add(rect(0, 0, W, H, '#FFFFFF'))
    e = t * .55; a.add(at(-6, e, stripe(a, W + 10, 'red', t)), at(W - e, H + 6, stripe(a, H + 10, 'blue', t), r=-90), at(W + 6, H - e, stripe(a, W + 10, 'yellow', t), r=180), at(e, H + 6, stripe(a, H + 10, 'green', t), r=-90))
    b = t * 1.0
    a.add(at(b, H - b, corner(a, 0), s=s), at(W - b, H - b, corner(a, 1), s=s), at(W - b, b, corner(a, 0), s=s * .8, r=180), at(b, b, corner(a, 1), s=s * .8, r=180))
    a.add(at(W * (.5 if W < 900 else .3) + 12 * s, H - b - 24 * s, bird('#E8308A', '#FFC61A'), s=s * .95))
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
    for n, w, h, t, s in (('cover', 400, 820, 24, .92), ('wide', 1440, 900, 40, 2.3)):
        a = Art(w, h); cover(a, w, h, t, s); a.save(OUT + n + '.svg'); f = open(OUT + n + '.svg').read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(OUT + n + '.svg', 'w').write(f)
    a = Art(240, 40); a.add(*(at(x, y, stripe(a, 44, c, 13), r=r) for x, y, c, r in ((20, 22, 'red', -3), (72, 20, 'yellow', 2), (124, 22, 'green', -2), (176, 20, 'blue', 3)))); a.save(OUT + 'divider.svg')
