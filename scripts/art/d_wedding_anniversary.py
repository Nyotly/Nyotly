"""Wedding anniversary (wedding-anniversary-001): two trees that have grown into one, in wood inlay; the guest holds, the rings of the slab grow and the leaves fill in."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/wedding-anniversary-001/assets/')
_at = at
def at(x, y, *art, **k): return _at(x, y, ''.join(art), **k)
BG = '#F0DDBB'
def spline(P, n=9):   # smooth points through P (each x, y, width)
    Q = [P[0]] + P + [P[-1]]; o = []
    for i in range(1, len(Q) - 2):
        for k in range(n): t = k / n; o.append(tuple(.5 * (2 * b + (c - a_) * t + (2 * a_ - 5 * b + 4 * c - d) * t * t + (3 * b - a_ - 3 * c + d) * t ** 3) for a_, b, c, d in zip(*Q[i - 1:i + 3])))
    return o + [P[-1]]
def limb(P, f, grain='#4A2413', n=9, veins=3):   # a tapering piece of wood with grain that follows it
    s = spline(P, n); L, Rr, V = [], [], [[] for _ in range(veins)]
    for i, (x, y, w) in enumerate(s):
        x0, y0, _ = s[max(0, i - 1)]; x1, y1, _ = s[min(len(s) - 1, i + 1)]; d = math.hypot(x1 - x0, y1 - y0) or 1; nx, ny = -(y1 - y0) / d, (x1 - x0) / d
        L.append((x + nx * w, y + ny * w)); Rr.append((x - nx * w, y - ny * w))
        for k in range(veins): u = (-.55 + 1.1 * k / max(1, veins - 1)) * w * (1 + .12 * math.sin(i * .5 + k)); V[k].append((x + nx * u, y + ny * u))
    j = lambda q: 'L'.join(f'{x:.1f} {y:.1f}' for x, y in q)
    return path('M' + j(L) + 'L' + j(Rr[::-1]) + 'Z', f) + (path(''.join('M' + j(v[::2]) for v in V), stroke=grain, sw=.8, so=.45) if veins else '')
def wob(r, seed, amp=.02, n=32):   # a ring of a tree is never a circle
    p = [seed * 1.7, seed * .9 + 1, 2.2]; q = []
    for i in range(n): t = 2 * math.pi * i / n; k = 1 + amp * (math.sin(2 * t + p[2]) + .6 * math.sin(3 * t + 1 + r * .004) + .35 * math.sin(7 * t + r * .02)); q.append((r * k * math.cos(t), r * k * math.sin(t) * 1.02))
    m = [((q[i - 1][0] + c[0]) / 2, (q[i - 1][1] + c[1]) / 2) for i, c in enumerate(q)]; return f'M{m[0][0]:.0f} {m[0][1]:.0f}' + ''.join(f'Q{q[i][0]:.0f} {q[i][1]:.0f} {m[(i+1)%n][0]:.0f} {m[(i+1)%n][1]:.0f}' for i in range(n)) + 'Z'
def slab(a, R_, n=13, groups=True):   # the sawn face of a trunk, ring by ring from the heart of the wood
    o = ''; c = ['#F3DFB9', '#EBD0A0', '#F0D9AE', '#E6C793']
    for i in range(n - 1, -1, -1):
        r = R_ * ((i + 1) / n) ** .92; s = ''
        if i == n - 1: s += path(wob(r + 9, i), '#3B2012') + path(wob(r + 4, i), '#7A4A26')
        s += path(wob(r, i), c[i % 4], stroke='#A06A35', sw=1.5 + (i % 3) * .5) + path(wob(r - R_ / n * .38, i), stroke='#C49A62', sw=.8, so=.7) + path(wob(r - R_ / n * .16, i), stroke='#B98850', sw=1.1, so=.6)
        o += g('rg', s, st=f'--i:{i}') if groups else s
    return o
def veneer(a, w, h):   # book-matched walnut: the same grain mirrored on the centre line
    o = rect(0, 0, w, h, a.lin('#80532F', '#6A4226', '#54321C')); m = w / 2; d = ''
    for k in range(11): x = m - 8 - k * (m / 9.5); d += f'M{x:.0f} 0C{x-14-k:.0f} {h*.25:.0f} {x+22-k*3:.0f} {h*.45:.0f} {x-6:.0f} {h*.62:.0f}S{x+12:.0f} {h*.85:.0f} {x-4:.0f} {h}'
    for k in range(5): u = 20 + k * 17; d += f'M{m} {h*.12+k*26-60:.0f}C{m-u} {h*.12+k*26-40:.0f} {m-u*.9:.0f} {h*.3+k*16:.0f} {m-u*1.1:.0f} {h*.44:.0f}'
    s = path(d, stroke='#4A2B17', sw=1.4, so=.6); return o + s + f'<g transform="translate({w} 0) scale(-1 1)">{s}</g>'
def vleaf(a, k): c = [('#6E7F3A', '#4B5B27'), ('#8A9A4C', '#66763A'), ('#C98A2E', '#A3661B'), ('#B5532A', '#8C3A1C'), ('#55692F', '#38481E'), ('#D9A648', '#B67F2A')][k]; return a.sym(path('M0 0C-6 -5 -6.5 -13 0 -20Z', c[0]) + path('M0 0C6 -5 6.5 -13 0 -20Z', c[1]) + line('M0 3V-17', '#2B170E', .7, o=.7))
def crown(a, cx, cy, sx, top, f, rg, tips):   # branches of one tree; tips collects places for leaves
    o = ''
    def br(x, y, ang, l, w, d):
        nonlocal o
        b = rg.uniform(-14, 14); mx, my = x + pt(l * .5, ang + b)[0], y + pt(l * .5, ang + b)[1]; ex, ey = x + pt(l, ang)[0], y + pt(l, ang)[1]
        o += limb([(x, y, w), (mx, my, w * .78), (ex, ey, w * .55)], f, n=4, veins=2 if d < 2 else 0)
        for t in ((.45, .75, 1) if d > 1 else (.85,)): tips.append((x + (ex - x) * t, y + (ey - y) * t, ang))
        if d < 4:
            for da in ((-30, 24) if d else (-40, -6, 32)): br(ex, ey, ang + da + rg.uniform(-9, 9), l * rg.uniform(.66, .84), w * .56, d + 1)
    for (ang, l, w, y) in top: br(cx + sx * 11, cy + y, ang, l, w, 0)
    return o
CH, OL = ('#9A5A30', '#6E3A1C'), ('#7A4A2C', '#4A2817')
def pair(a, x=200, y=430, seed=5):   # the two trunks, joined from y+90 to y; returns (wood, leaves)
    f1, f2 = a.lin('#B06A38', '#7E431F', '#9A5A30', a=20), a.lin('#6B3E25', '#3F2214', '#5A331D', a=20); rg = random.Random(seed); T = []
    c1 = crown(a, x, y, -1, [(-158, 62, 11, -14), (-112, 66, 12, -26)], f1, rg, T); c2 = crown(a, x, y, 1, [(-22, 62, 11, -14), (-66, 66, 12, -26)], f2, rg, T)
    way = [(-66, 262, 23), (-42, 218, 18), (2, 168, 16), (19, 124, 16), (1, 80, 17), (-16, 36, 18), (-14, 0, 17), (-14, -36, 12)]   # each trunk winds once round the other
    t1, t2 = [limb([(x + k * px, y + py, w) for px, py, w in way], f, c, n=8, veins=5) for k, f, c in ((1, f1, '#4A2413'), (-1, f2, '#8A5A38'))]
    t2 += f'<g clip-path="{a.clip(rect(x-60, y-60, 120, 180, '#000'))}">{t1}</g>'
    roots = ''.join(limb([(x + s * 62, y + 246, 12), (x + s * k, y + 262, 6), (x + s * m, y + 274, 1.5)], f, n=5, veins=2) for s, f in ((-1, f1), (1, f2)) for k, m in ((112, 158), (36, 14)))
    seam = line(f'M{x+3} {y+58}Q{x-3} {y+30} {x+1} {y-22}', '#2B170E', 1.6, o=.8)
    hy = y + 22; cut = f'M{x} {hy+22}C{x-36} {hy-2} {x-21} {hy-26} {x} {hy-9}C{x+21} {hy-26} {x+36} {hy-2} {x} {hy+22}Z'
    heart = path(cut, '#2B170E', t='translate(-1.4 -1.6)') + path(cut, '#F3DFB9', stroke='#C49A62', sw=1) + path(f'M{x-14} {hy-7}Q{x-15} {hy+2} {x-6} {hy+9}', stroke='#C49A62', sw=1)
    return roots + c1 + c2 + t1 + t2 + seam, heart, T
def leaves(a, T, x, y, rg, n=None, groups=10):
    L = []
    for (tx, ty, ang) in T:
        for _ in range(rg.choice((1, 2, 2))):
            px, py = tx + rg.uniform(-11, 11), ty + rg.uniform(-11, 11)
            if abs(px - x) < 34 and py > y - 22: continue
            L.append((math.hypot(px - x, py - y), px, py, ang + 90 + rg.uniform(-70, 70), rg.uniform(.8, 1.3), rg.choices(range(6), (5, 5, 3, 2, 4, 2))[0]))
    L.sort(); k = max(1, len(L) // groups + 1); return ''.join(g('lv', *(at(px, py, vleaf(a, c), r=int(r), s=round(s, 2)) for _, px, py, r, s, c in L[i * k:(i + 1) * k]), st=f'--i:{i}') for i in range(groups))
def fern(l, c='#7F9148'):
    o = line(f'M0 0Q{l*.06} {-l*.6} {l*.3} {-l}', c, 1.6)
    for i in range(1, 10): t = i / 10; px, py = l * (.12 * t * (1 - t) + .3 * t * t), -l * (1.2 * t * (1 - t) + t * t); q = l * .34 * (1 - t) + 3; o += path(f'M{px:.1f} {py:.1f}q{-q*.7:.1f} {-q*.5:.1f} {-q:.1f} {q*.05:.1f}q{q*.5:.1f} {q*.18:.1f} {q:.1f} 0ZM{px:.1f} {py:.1f}q{q*.6:.1f} {-q*.6:.1f} {q:.1f} {-q*.2:.1f}q{-q*.4:.1f} {q*.35:.1f} {-q:.1f} {q*.2:.1f}Z', c)
    return o
def bird(a, c=('#F3DFB9', '#C98A2E', '#8C3A1C')):   # a small inlaid bird facing right, feet at (0,0)
    return path('M-9 -5L-30 1L-28 5L-8 0Z', c[2]) + path('M-14 -3C-14 -14 -2 -16 4 -21C9 -25 17 -22 16 -15C15 -6 6 1 -4 1Q-11 1 -14 -3Z', c[0]) + path('M-13 -4C-8 -13 2 -12 7 -8C2 -2 -7 0 -13 -4Z', c[1]) + path('M15.5 -19L22 -16.5L16 -15Z', '#8C3A1C') + circ(11.5, -18, 1.2, '#2B170E') + line('M-1 1V5M3 0V5', '#2B170E', 1)
def moss(a, y, w=400, h=820): return path(f'M0 {y+18}Q{w*.25} {y-20} {w*.5} {y-4}T{w} {y+8}V{h}H0Z', a.lin('#7F8C45', '#55632C')) + path(f'M0 {y+44}Q{w*.3} {y+6} {w*.62} {y+34}T{w} {y+30}V{h}H0Z', a.lin('#5C6B31', '#3A4720')) + path(f'M0 {y+86}Q{w*.36} {y+52} {w*.7} {y+76}T{w} {y+66}V{h}H0Z', a.lin('#414F24', '#26301A')) + ''.join(line(f'M0 {y+18+k*9}Q{w*.25} {y-20+k*9} {w*.5} {y-4+k*9}T{w} {y+8+k*9}', '#9AA65C', .8, o=.4) for k in (1, 2))
def litter(a, pts, rg): return ''.join(at(x, y, vleaf(a, rg.choice((2, 3, 5))), r=rg.randint(0, 360), s=s) for x, y, s in pts)
def mush(s=1): return path('M-3 0Q-2 -8 -2 -11H2Q2 -8 3 0Z', '#F3DFB9') + path('M-10 -10Q-8 -20 0 -20T10 -10Q0 -7 -10 -10Z', '#B5532A') + circ(-3, -14, 1.4, '#F3DFB9') + circ(4, -13, 1.1, '#F3DFB9')

if __name__ == '__main__':
    a = Art(400, 820); a.add(veneer(a, 400, 820)); a.add(at(200, 436, slab(a, 392)))
    w, h, T = pair(a, 200, 440); rg = random.Random(11)
    a.add(g('back', moss(a, 690)), at(70, 716, fern(62)), at(344, 712, fern(56), sx=-1), at(24, 84, w, g('lit', h), leaves(a, T, 200, 440, rg), g('birds', at(176, 415, bird(a)), at(226, 415, bird(a, ('#EBD0A0', '#8A9A4C', '#55632C')), sx=-1)), s=.88))
    a.add(at(24, 806, fern(92, '#93A455')), at(50, 822, fern(70, '#7F9148')), at(384, 808, fern(86, '#93A455'), sx=-1), at(352, 824, fern(64, '#7F9148'), sx=-1), at(96, 770, mush()), at(114, 777, mush(), s=.75), at(306, 768, mush(), s=.9))
    a.add(litter(a, [(150, 742, .9), (250, 736, .8), (212, 706, .7), (290, 800, 1.1), (130, 806, 1.1), (204, 806, 1), (330, 744, .8)], rg)); a.save(OUT + 'scene.svg')
    # cover: closer, under the full crown, with a swing for two
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, BG), at(200, 305, slab(a, 350, 11, False)))
    w, h, T = pair(a, 200, 440, 5); rg = random.Random(11)
    rope = ''.join(line(f'M{x} 372V476', '#C49A62', 2.4) + line(f'M{x} 372V476', '#7A4A26', 2.4, dash='2 3') for x in (296, 350))
    seat = shadow(34, 4, .3) + ''
    sw = rope + path('M286 474H360V482H286Z', '#8C5229') + path('M286 482H360V486H286Z', '#4A2413') + rect(290, 458, 32, 17, '#B5532A', 5) + rect(325, 458, 32, 17, '#6E7F3A', 5) + line('M290 466H322M325 466H357', '#F3DFB9', 1, dash='2 2')
    a.add(at(-16, -170, w, h, sw, leaves(a, T, 200, 440, rg, groups=1), at(176, 415, bird(a)), at(226, 415, bird(a, ('#EBD0A0', '#8A9A4C', '#55632C')), sx=-1), s=1.08))
    a.add(rect(0, 385, 400, 95, a.lin((BG, 0, 0), BG))); a.save(OUT + 'cover.svg')
    # divider: a strip of inlaid stringing with two leaves
    a = Art(240, 34); a.add(''.join(rect(x, 14, 8, 6, '#4A2817' if i % 2 else '#C98A2E') for i, x in enumerate(list(range(4, 92, 8)) + list(range(148, 236, 8)))), line('M4 12.5H92M4 21.5H92M148 12.5H236M148 21.5H236', '#4A2817', 1), at(118, 28, vleaf(a, 0), r=-28, s=1.2), at(122, 28, vleaf(a, 2), r=28, s=1.2)); a.save(OUT + 'divider.svg')
