"""Christmas service (christmas-service-001): a dark stone church on Christmas Eve; the guest lights the Advent wreath and the star window answers."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/christmas-service-001/assets/')
LEAD = '#15102B'
def shard(p, f, o=1): return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in p) + 'Z', f, stroke=LEAD, sw=1.5, join='round', o=None if o == 1 else o)
def ringseg(r0, r1, a0, a1, f): (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pt(r0, a0), pt(r1, a0), pt(r1, a1), pt(r0, a1); return path(f'M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}A{r1} {r1} 0 0 1 {x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}A{r0} {r0} 0 0 0 {x0:.1f} {y0:.1f}Z', f, stroke=LEAD, sw=1.5)
def star_glass(a, R=80):   # a round stained-glass window: the star of Bethlehem, long ray down
    G = lambda *c: a.lin(*c); blues = [G('#1E3FA8', '#3B6FE0'), G('#2B2E9C', '#5348C9'), G('#4B2A96', '#8A55D6'), G('#1C5CB8', '#58A6EE')]; warm = [G('#FFF6C9', '#FFD25E'), G('#FFE08A', '#F2A83A')]
    o = circ(0, 0, R, LEAD) + ''.join(ringseg(R * .82, R * .985, i * 15, i * 15 + 15, ('#B5305E', '#3B6FE0', '#E8A33C', '#5D3FB8')[i % 4]) for i in range(24))
    for i in range(16): o += ringseg(R * .5, R * .82, i * 22.5, i * 22.5 + 22.5, blues[i * 7 % 4])
    for i in range(16): o += ringseg(R * .2, R * .5, i * 22.5, i * 22.5 + 22.5, blues[(i * 5 + 1) % 4])
    for i in range(8):
        ang = i * 45; L = R * (.98 if ang == 90 else .8 if ang % 90 == 0 else .52); w = R * .15 if ang % 90 == 0 else R * .1; t = pt(L, ang); l, r = pt(w, ang - 45), pt(w, ang + 45); l = l if ang % 90 == 0 else pt(w, ang - 40); r = r if ang % 90 == 0 else pt(w, ang + 40)
        o += shard([(0, 0), l, t], warm[0]) + shard([(0, 0), r, t], warm[1])
    return o + circ(0, 0, R * .075, '#FFFDF0', stroke=LEAD, sw=1.4) + circ(0, 0, R, 'none', stroke='#8E86AE', sw=5) + circ(0, 0, R + 4, 'none', stroke='#3A3160', sw=3)
def lancet(a, w, h, seed=1):   # a tall stained-glass window of quarries, standing on (0,0)
    r = random.Random(seed); P = path(pointed(w, h), '#000'); o = rect(-w / 2, -h, w, h, '#241A55'); cs = ['#3B57C4', '#5D3FB8', '#7C4FD0', '#2F7FCB', '#B5305E', '#E8A33C', '#4A36A0', '#2B4FB0']; s = w / 4
    for j in range(int(h / s) + 1):
        for i in range(-3, 4): x, y = i * s + (s / 2 if j % 2 else 0), -j * s; c = cs[(i * i + j * 3 + r.randint(0, 1)) % 4 if (i or j % 4) else 5 - (j % 8 == 0)]; o += shard([(x, y - s), (x + s / 2, y), (x, y + s), (x - s / 2, y)], c)
    return f'<g clip-path="{a.clip(P)}">{o}</g>' + path(pointed(w, h), 'none', stroke='#8E86AE', sw=4) + path(pointed(w + 8, h + 7), 'none', stroke='#2A2150', sw=3)
def fir(a):   # one fir twig pointing up
    return a.sym(line('M0 0V-26', '#2B4A2F', 1.6) + ''.join(line(f'M0 {-3-i*3.1}l{s*(9.5-i*.75):.1f} -7', ('#3F7A4B', '#1E4F33', '#5E9A5C')[(i + (s > 0)) % 3], 1.9) for i in range(8) for s in (-1, 1)) + line('M0 -26V-33', '#3F7A4B', 1.8))
def berries(): return circ(-3, 0, 3.1, '#B3264A') + circ(3, 1.4, 3.1, '#D23B5F') + circ(0, -4, 3.1, '#C22F54') + circ(-1, -5, .9, '#fff', o=.8)
def pillar(a, h, w, c): return shadow(w * .7, w * .16, .35) + rect(-w / 2, -h, w, h, a.lin(*c, a=0), 2) + ell(0, -h, w / 2, w * .13, c[1]) + path(f'M{-w*.5} {-h+1}q2 {h*.12} 4 {h*.13}t3 -{h*.06}V{-h}Z', c[1], o=.8) + line(f'M0 {-h}v-5', '#2a2018', 1.5)
PUR, ROSE, WHITE = ('#3A1C6E', '#8A5CCB', '#5A33A0', '#2C1457'), ('#A93A68', '#F7B0C6', '#DB6E95', '#8E2C54'), ('#CFC6B8', '#FFFFFF', '#F2EBDD', '#B8AE9E')
def lit(a, h, big=1): return at(0, -h - 3, glow(a, 62 * big, '#FFD98A', .8) + flame(24 * big))
def wreath(a, rx=136, ry=33, lights=True, tap=True):   # the Advent wreath seen from a little above, centre (0,0)
    r = random.Random(4); T = fir(a); B = a.sym(berries()); back = front = ''
    for i in range(140):
        t = i * 2 * math.pi / 140 + r.uniform(-.03, .03); q = r.uniform(.84, 1.1); x, y = math.cos(t) * rx * q, math.sin(t) * ry * q; tw = at(x, y, T, r=math.degrees(math.atan2(math.sin(t) * ry * 2.2, math.cos(t) * rx)) + 90 + r.uniform(-62, 62), s=r.uniform(.85, 1.15) * (.82 + .2 * math.sin(t)))
        if math.sin(t) < 0: back += tw
        else: front += tw
    extra = lambda ts: ''.join(at(math.cos(t) * rx, math.sin(t) * ry, B) for t in ts)
    cd = [(-112, -14, 86, PUR, 'c0'), (112, -14, 86, PUR, 'c3'), (0, 4, 124, WHITE, 'c4'), (-60, 24, 92, PUR, 'c1'), (60, 24, 92, ROSE, 'c2')]
    def one(x, y, h, c, k): w = 27 if k == 'c4' else 23; body = pillar(a, h, w, c); return at(x, y, body + (lit(a, h, 1.25 if k == 'c4' else 1) if not tap else '')) if not tap else g('cdl ' + k, at(x, y, rect(-25, -h - 38, 50, h + 44, '#fff', fo=0) + body + g('fl', lit(a, h, 1.25 if k == 'c4' else 1))), tap=True)
    ribbon = path('M-26 0C-52 -14 -58 12 -26 6C-40 22 -34 34 -22 40L-6 8ZM26 0C52 -14 58 12 26 6C40 22 34 34 22 40L6 8Z', a.lin('#8A5CCB', '#4A2787')) + ell(0, 4, 9, 7, '#6B3FB0')
    parts = {k: one(x, y, h, c, k) for x, y, h, c, k in cd}
    return ell(0, 20, rx * 1.2, ry * 1.25, '#05030f', o=.5) + back + extra((3.6, 4.2, 5.2, 5.8)) + (parts['c0'] + parts['c3'] + parts['c4'] + parts['c1'] + parts['c2'] if not tap else parts['c0'] + parts['c1'] + parts['c2'] + parts['c3'] + parts['c4']) + front + extra((.35, .95, 1.25, 1.9, 2.25, 2.8)) + at(0, ry + 6, ribbon)
def nave(a):   # vault, piers and side windows; dark, lit only by what the guest lights
    st = a.lin('#241B4A', '#3B3070', '#191236', a=0); o = rect(0, 0, 400, 820, a.lin('#0C0820', '#171034', '#221947', '#120C2A'))
    o += path('M200 -30C90 40 48 150 42 330V640H-10V-30ZM200 -30C310 40 352 150 358 330V640H410V-30Z', a.lin('#1C1440', '#2B2258', '#171034'))
    for k, c in ((0, '#4A3F80'), (14, '#33295F')): o += line(f'M{48+k} 640V330C{52+k} 160 {96+k} 56 200 {-14+k*2}C{304-k} 56 {348-k} 160 {352-k} 330V640', c, 7 - k * .25)
    o += line('M200 -14C176 60 124 110 62 160M200 -14C224 60 276 110 338 160', '#33295F', 5) + circ(200, 4, 10, '#4A3F80')
    for x in (20, 380): o += rect(x - 17, 250, 34, 420, st) + rect(x - 22, 244, 44, 12, '#4A3F80', 2) + ''.join(line(f'M{x+d} 258V660', '#120C2A', 1.4, o=.7) for d in (-7, 0, 7))
    return o
def scene():
    a = Art(400, 820); y = 640
    a.add(nave(a), g('back', at(200, 334, glow(a, 170, '#8FA6FF', .55))))
    a.add(rect(66, 470, 268, 84, a.lin('#2E2459', '#1B1338')), rect(66, 466, 268, 6, '#5A4E92'), *(at(x, 556, path(pointed(34, 70), '#120C2A') + line(f'M-17 0V-39C-17 -56 -7 -62 0 -70C7 -62 17 -56 17 -39V0', '#5A4E92', 1.4)) for x in (90, 134, 178, 222, 266, 310)))
    a.add(at(105, 452, lancet(a, 40, 128, 2)), at(295, 452, lancet(a, 40, 128, 5)), at(200, 330, star_glass(a, 82)), g('dim', circ(200, 330, 88, '#0C0820'), at(105, 452, path(pointed(48, 136), '#0C0820')), at(295, 452, path(pointed(48, 136), '#0C0820')), o='.66'))
    a.add(rect(92, 548, 216, 10, '#F1ECFA'), rect(100, 558, 200, 40, a.lin('#EDE6FA', '#A79AD0')), rect(180, 552, 40, 46, a.lin('#6B3FB0', '#3E1F78')), line('M200 560V588M190 570H210', '#F2C76B', 2.6), rect(60, 598, 280, 10, '#4A3F80'), rect(36, 608, 328, 12, '#3A2F6C'), rect(8, 620, 384, 14, '#2D2358'))
    a.add(rect(0, 634, 400, 190, a.lin('#251C4C', '#0E0922')), *(line(f'M{200+x*.42} 634L{200+x*1.5} 820', '#3A2F6C', 1, o=.55) for x in range(-440, 441, 80)), *(line(f'M0 {z}H400', '#3A2F6C', 1, o=.5) for z in (648, 668, 696, 734, 782)))
    r = random.Random(8); cs = ('#5B8CFF', '#9A6BFF', '#FF6B9E', '#FFD25E', '#58C1FF'); spill = ''
    for i in range(46):
        t, q = r.uniform(0, 6.28), math.sqrt(r.random()); x, z = 200 + math.cos(t) * q * 185, 712 + math.sin(t) * q * 72; w = 13 + q * 9; spill += path(f'M{x:.0f} {z-w*.42:.0f}L{x+w:.0f} {z:.0f}L{x:.0f} {z+w*.42:.0f}L{x-w:.0f} {z:.0f}Z', cs[i % 5], o=round(r.uniform(.28, .62), 2))
    a.add(g('spill', spill, at(200, 712, f'<g transform="scale(1 .4)">{glow(a, 210, "#B9A6FF", .4)}</g>')))
    a.add(g('beam', path('M124 344L10 690H390L276 344Z', a.lin(('#A9B8FF', 0, 0), ('#B9BEFF', .22, .26), ('#D9B6FF', .7, .1), ('#D9B6FF', 1, 0)))))
    a.add(at(200, y + 30, rect(-10, 0, 20, 130, a.lin('#6B430C', '#E8C36A', '#6B430C', a=0)) + ell(0, 132, 66, 12, '#3a2408') + ell(0, 128, 62, 11, a.lin('#6B430C', '#E8C36A', '#8A5A12', a=0)) + ell(0, 10, 150, 32, a.lin('#6B430C', '#E8C36A', '#8A5A12', a=0)) + ell(0, 6, 142, 27, '#3a2408')))
    a.add(g('warm', at(200, 560, glow(a, 250, '#FFC46B', .42))), at(200, y + 20, wreath(a)))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480, 4); bg = '#F1EEF8'; stone = a.lin('#D9D2EA', '#F7F5FC', '#C9C0E0', a=0)
    a.add(rect(0, 0, 400, 480, bg), at(200, 196, glow(a, 230, '#C9BCF2', .8)))
    w, h = 236, 400; r = random.Random(3); P = path(pointed(w, h), '#000'); cs = ['#1E3FA8', '#3B3BB0', '#5D3FB8', '#2B62C6', '#4A2A96', '#2F7FCB']; o = rect(-w / 2, -h, w, h, '#1B1550')
    for j in range(16):
        for i in range(-5, 6): x, y = i * 26 + (13 if j % 2 else 0), -j * 27; o += shard([(x, y - 27), (x + 13, y), (x, y + 27), (x - 13, y)], cs[(i * i * 2 + j * 3 + r.randint(0, 2)) % 6])
    o += ''.join(shard([(-118 + i * 236 / 9, -58 - 16 * math.sin(i * 1.7)), (-118 + (i + 1) * 236 / 9, -58 - 16 * math.sin((i + 1) * 1.7)), (-118 + (i + 1) * 236 / 9, 0), (-118 + i * 236 / 9, 0)], ('#1F6B4A', '#2F8F5E', '#17553F')[i % 3]) for i in range(9))
    for i, (x, bh, c) in enumerate(((-86, 40, '#E8A33C'), (-52, 58, '#F2C76B'), (-20, 34, '#D98B45'), (14, 48, '#F2C76B'), (46, 38, '#E8A33C'), (76, 60, '#D98B45'))): o += shard([(x, -44), (x, -44 - bh), (x + 14, -58 - bh), (x + 28, -44 - bh), (x + 28, -44)], c) + shard([(x + 10, -44), (x + 10, -60), (x + 18, -60), (x + 18, -44)], '#FFF6C9')
    a.add(at(200, 442, path(pointed(w + 58, h + 34), stone) + path(pointed(w + 58, h + 34), 'none', stroke='#A99CCB', sw=1.6) + path(pointed(w + 24, h + 14), '#B5AAD3') + f'<g clip-path="{a.clip(P)}">{o}' + path('M-9 -300L-46 -70H46L9 -300Z', a.lin(('#FFF6C9', 0, .75), ('#FFF6C9', 1, .1))) + '</g>' + at(0, -262, star_glass(a, 78)) + path(pointed(w, h), 'none', stroke=LEAD, sw=5) + rect(-168, 0, 336, 16, stone, 2) + rect(-168, 0, 336, 3, '#fff')))
    T = fir(a); B = a.sym(berries())
    a.add(''.join(at(200 + math.cos(i * 2.39) * 6 + (i - 30) * 5.4, 446 - (i * 7 % 5) * 2, T, r=(-78 if i < 30 else 78) + (i * 53 % 70 - 35), s=1.05) for i in range(61)))
    for x, k, h2 in ((104, PUR, 58), (152, PUR, 64), (200, WHITE, 82), (248, ROSE, 64), (296, PUR, 58)): a.add(at(x, 446, pillar(a, h2, 19, k) + lit(a, h2, .8)))
    a.add(''.join(at(60 + (i * 47) % 280, 448 + (i * 5) % 9, T, r=(i * 67) % 150 - 75, s=.8) for i in range(22)), *(at(x, 450, B) for x in (70, 128, 176, 224, 272, 332)), rect(0, 466, 400, 14, a.lin((bg, 0, 0), (bg, 1)))); a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 44); a.add(line('M10 24H92M148 24H230', '#6B4AA8', 1.3)); T = fir(a)
    a.add(*(at(120 + s * 16, 26, T, r=s * q, s=.8) for s in (-1, 1) for q in (70, 100)), at(120, 24, ''.join(shard([(0, 0), pt(4.4, i * 45 - 40), pt((22 if i == 2 else 20) if i % 2 == 0 else 11, i * 45)], '#F2B84B') + shard([(0, 0), pt(4.4, i * 45 + 40), pt((22 if i == 2 else 20) if i % 2 == 0 else 11, i * 45)], '#D9902A') for i in range(8))).replace('stroke="#15102B"', '')); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
