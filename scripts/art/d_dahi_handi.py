"""Dahi Handi (dahi-handi-001): each touch sends up one more thar (level) of the Govinda pyramid; the top climber breaks the curd pot over the street."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dahi-handi-001/assets/')
YEL, ORG, MAG, COB, TEAL, INK = '#FFCF33', '#FFB20F', '#E0186C', '#2438B8', '#00998A', '#1A1552'
SKIN = (('#B9764A', '#955A36'), ('#8E5636', '#6F3F25'), ('#CB8B5E', '#A76B44'), ('#7A4629', '#5E331C'))
def man(i, c, c2, top=False):   # seen from the back; feet at (0,0), shoulders at -78; stands on two shoulders below
    s, d = SKIN[i % 4]; o = ''
    for k in (-1, 1): o += path(f'M{k*3} -40L{k*21} -40Q{k*24} -20 {k*22} -4L{k*28} 0Q{k*27} 4 {k*12} 3Q{k*9} -16 {k*3} -34Z', s if k < 0 else d)
    if top: o += path('M-15-73Q-33-66-38-44Q-35-38-29-41Q-24-54-12-60Z', s) + path('M12-76Q22-94 24-128Q31-133 36-127Q36-96 23-64Z', d) + ell(30, -131, 6.5, 8, d)
    else: o += ''.join(path(f'M{k*12} -78Q{k*30} -84 {k*50} -77Q{k*56} -72 {k*50} -67Q{k*30} -70 {k*15} -62Z', s if k < 0 else d) for k in (-1, 1))
    o += path('M-23-52Q-25-32-22-24H-2L0-34L2-24H22Q25-32 23-52Z', '#FFFFFF') + path('M8-50Q24-46 23-32Q22-26 22-24H8Z', '#D6DCF2')
    o += path('M-9-84Q-24-82-27-70L-24-46Q0-40 24-46L27-70Q24-82 9-84Z', c) + path('M6-84Q24-82 27-70L24-46Q16-42 8-42.500Q14-62 6-84Z', '#0B0838', o=.22) + path('M-26-64H26L25-55H-25Z', c2) + rect(-7, -94, 14, 14, d, 5)
    if top: return o + circ(0, -99, 13.5, '#FFFFFF') + path('M-13.500-98A13.500 13.500 0 0 1 13.500-98Z', c2) + path('M3-112A13.500 13.500 0 0 1 9-89Q8-100 3-112Z', '#0B0838', o=.2) + line('M-16-80L-10-46M16-80L10-46', INK, 3)     # helmet and harness
    return o + circ(0, -98, 12.5, s) + path('M-13-97A13 13 0 0 1 13-97Q0-91-13-97Z', c2) + path('M-3-94L-12-82L-6-84L-4-78L0-93Z', c2) + path('M4-110A12.500 12.500 0 0 1 9-89Q9-100 4-110Z', '#0B0838', o=.2)
ROWS = ((4, MAG, '#FFFFFF'), (3, COB, YEL), (2, TEAL, '#FFFFFF'), (1, MAG, YEL))
def row(n, c, c2, y, cx=200, w=62): return ''.join(at(cx + (i - (n - 1) / 2) * w, y, man(i + n, c, c2, n == 1)) for i in range(n))
def pot(a, w=62): return a.sym(matki(a, w, ('#E2662C', '#8E2E10')) + ''.join(at(x * w, -w * .3, a.sym(ring(4, 0, petal(w * .1, w * .04, '#fff')))) for x in (-.24, 0, .24)) + ell(0, -w * .77, w * .24, w * .05, '#FFFDF4'))
def splash(a, r, c='#FFFFFF', seed=2):
    rr = random.Random(seed); n = 13; tips = [(rr.choice((.72, .95, 1.2, 1.35)) * rr.uniform(.9, 1.08), (i + .5 + rr.uniform(-.2, .2)) * 360 / n) for i in range(n)]
    inn = [pt(r * rr.uniform(.5, .62), i * 360 / n) for i in range(n)]; d = 'M%.1f %.1f' % inn[0]; drops = ''
    for i, (l, ang) in enumerate(tips): a1, a2, e = pt(r * l, ang - 5), pt(r * l, ang + 5), inn[(i + 1) % n]; d += 'C%.1f %.1f %.1f %.1f %.1f %.1f' % (*a1, *a2, *e); drops += circ(*pt(r * (l * .8 + .16), ang), r * rr.uniform(.05, .1), c) + circ(*pt(r * (l * .8 + .38), ang + rr.uniform(-7, 7)), r * rr.uniform(.025, .05), c)
    return path(d + 'Z', c) + drops
def shard(a, w, k): return a.sym(path([f'M{-w*.3} {-w*.12}L{w*.02} {-w*.22}L{w*.26} {-w*.02}L{w*.05} {w*.2}L{-w*.2} {w*.14}Z', f'M{-w*.2} {-w*.16}L{w*.2} {-w*.1}L{w*.12} {w*.16}Z', f'M{-w*.24} 0L0 {-w*.18}L{w*.22} {w*.06}L{-w*.06} {w*.16}Z'][k % 3], '#C9541F' if k % 2 else '#9A3513') + line(f'M{-w*.1} {-w*.02}L{w*.1} {w*.03}', '#FFF1D0', 2))
def rays(a, cx, cy, r, c, n=18): return at(cx, cy, ''.join(path('M0 0L%.1f %.1fL%.1f %.1fZ' % (*pt(r, i * 360 / n), *pt(r, (i + .5) * 360 / n)), c) for i in range(n)))
def chawl(a, x, w, y0, y1, c, dk, lt, floors=5, seed=1, flip=False):   # Girgaon street house: balconies, shutters, people watching
    r = random.Random(seed); fh = (y1 - y0) / floors; o = rect(x, y0, w, y1 - y0, c) + rect(x, y0 - 10, w + (0 if flip else 6), 12, dk) + rect(x + (0 if not flip else -6), y0 - 10, w + 6, 12, dk)
    for f in range(floors):
        y = y0 + f * fh
        for i in range(2): xx = x + w * (.1 + i * .46); ww = w * .34; o += path(f'M{xx} {y+fh*.74}V{y+fh*.3}Q{xx+ww/2} {y+fh*.06} {xx+ww} {y+fh*.3}V{y+fh*.74}Z', lt if r.random() > .45 else dk) + line(f'M{xx+ww/2} {y+fh*.2}V{y+fh*.74}', dk, 2)
        for i in range(2):
            if r.random() > .25: xx = x + w * r.uniform(.2, .8); o += circ(xx, y + fh * .5, 7, SKIN[r.randint(0, 3)][0]) + path(f'M{xx-12} {y+fh*.76}Q{xx-10} {y+fh*.56} {xx} {y+fh*.57}Q{xx+10} {y+fh*.56} {xx+12} {y+fh*.76}Z', r.choice((YEL, '#FF6FA5', '#fff', TEAL))) + path(f'M{xx-7} {y+fh*.5}A7 7 0 0 1 {xx+7} {y+fh*.5}Z', INK)
        o += rect(x - (6 if flip else 0), y + fh * .72, w + 6, fh * .05, dk) + ''.join(rect(x + i * 9 + 2, y + fh * .76, 3, fh * .17, dk) for i in range(int(w / 9) + (0 if flip else 1))) + rect(x - (6 if flip else 0), y + fh * .92, w + 6, fh * .05, dk)
    return o
def crowd(a, y, c, k=1, seed=3, arms=True):
    r = random.Random(seed); o = ''; x = -10
    while x < 415:
        yy = y + r.uniform(-7, 9)
        if arms and r.random() > .45: s = r.choice((-1, 1)); o += line(f'M{x+s*13} {yy+22}Q{x+s*19} {yy-4} {x+s*r.uniform(9,18)} {yy-32}', c, 8) + circ(x + s * 14, yy - 36, 6, c)
        o += circ(x, yy, 12, c) + path(f'M{x-20} {yy+70}V{yy+28}Q{x-18} {yy+14} {x} {yy+13}Q{x+18} {yy+14} {x+20} {yy+28}V{yy+70}Z', c); x += r.uniform(27, 36)
    return o + rect(0, y + 40, 400, 200, c)
def rope(a, y, sag):   # the handi line: paper frills, marigold, bananas and balloons
    cs = (MAG, '#fff', TEAL, COB, '#FF6FA5'); Y = lambda x: y + sag * 4 * (x / 400) * (1 - x / 400); o = line(f'M-5 {y}Q200 {y+sag*2} 405 {y}', '#6B3414', 3.4)
    for i in range(20): x = 10 + i * 20; o += (at(x, Y(x), path('M-9 0H9L7 24L4 18L0 25L-4 18L-7 24Z', cs[i % 5])) if abs(x - 200) > 34 else '')
    return o + ''.join(at(x, Y(x), marigold(a, 7)) for x in range(0, 401, 20) if abs(x - 200) > 24)
def scene(a):
    a.add(rect(0, 0, 400, 820, YEL), rays(a, 200, 296, 640, ORG), at(200, 296, circ(0, 0, 118, '#FFE27A')))
    dots = a.tile(12, 12, circ(3, 3, 1.7, '#F08C00', o=.55) + circ(9, 9, 1.7, '#F08C00', o=.55)); a.add(rect(0, 430, 400, 390, dots, o=.7))
    a.add(chawl(a, -34, 98, 238, 740, '#6A2BB8', '#47178A', '#FFE27A', 5, 2), chawl(a, 336, 98, 252, 740, '#E85A1C', '#A83410', '#FFE9A0', 5, 9, True))
    a.add(rope(a, 214, 14))
    a.add(g('dh-spl', at(200, 292, splash(a, 88))))
    a.add(line('M200 240V262', '#6B3414', 3.4), g('dh-pot', at(200, 312, pot(a, 66)), at(200, 262, marigold(a, 8)), at(188, 262, a.sym(leaf(-20, 6))), at(212, 262, a.sym(leaf(-20, 6))), line('M200 246L182 264M200 246L218 264', '#6B3414', 2.4)))
    a.add(g('dh-neck', line('M200 246L182 264M200 246L218 264', '#6B3414', 2.4), at(200, 264, ell(0, 0, 21, 5, '#C9541F') + ell(0, 0, 17, 3, '#FFFDF4') + path('M-21 0L-24 9L-14 6L-7 13L1 7L8 12L15 6L23 10L21 0Z', '#9A3513'))))
    a.add(*(g(f'dh-sh h{i}', at(200 + (i - 2.5) * 9, 290 + (i % 3) * 7, shard(a, 40, i))) for i in range(6)))
    a.add(crowd(a, 640, '#5A1E9E', 1, 8))
    a.add(rect(0, 690, 400, 130, '#3B1378'))
    for i in (3, 2, 1, 0): n, c, c2 = ROWS[i]; a.add(g(f'dh-r r{i}', row(n, c, c2, 700 - 78 * i)))
    a.add(crowd(a, 742, INK, 1, 5))
    a.add(*(g(f'dh-t t{i}', circ(200, 580 - 78 * i, 34, '#fff', fo=0), tap=True) for i in range(3)))
def cover(a):
    a.add(rect(0, 0, 400, 480, YEL), rays(a, 200, 226, 520, ORG), at(200, 226, circ(0, 0, 190, '#FFE27A')), rope(a, 34, 16))
    a.add(at(200, 228, splash(a, 172, '#FFFFFF', 6)), at(200, 236, splash(a, 112, '#E3EAFF', 9), r=20), line('M200 64L150 130M200 64L250 130', '#6B3414', 5))
    m = a.rad('#EE7434', '#8E2E10', cx=.35, cy=.3, r=.9)
    a.add(at(200, 134, path('M-58 0Q-48 16-66 26C-84 36-98 56-100 82L-74 70L-52 96L-26 66L0 88L22 60L50 92L70 66L100 80C98 56 84 36 66 26Q48 16 58 0Z', m) + ell(0, 0, 58, 11, '#C9541F') + ell(0, 0, 48, 7, '#4a1a08') + line('M-90 52Q0 30 90 52', '#FFF1D0', 3, dash='1 9') + ''.join(at(x, 36, a.sym(ring(4, 0, petal(8, 3.4, '#fff')))) for x in (-44, 0, 44))))
    a.add(at(156, 282, path('M-92-26L-60-6L-36-30L-8 0L20-24L28 4C20 44-10 60-34 58C-70 52-92 20-92-26Z', m), r=-24), at(262, 292, path('M80-34L48-8L26-32L4 0L-22-20L-22 10C-10 46 14 56 36 52C66 44 82 10 80-34Z', m), r=22), *(at(x, y, shard(a, 62, i), r=d) for i, (x, y, d) in enumerate(((56, 158, 20), (346, 168, -40), (40, 268, 70), (366, 282, 15), (212, 330, 100)))))
    a.add(*(at(x, y, marigold(a, 11), r=x) for x, y in ((92, 104), (318, 116), (110, 336), (320, 346))), crowd(a, 398, '#C4145C', 1, 12))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 54); a.add(line('M4 12Q120 26 236 12', '#6B3414', 3), *(at(x, 13 + 7 * (1 - ((x - 120) / 116) ** 2), path('M-8 0H8L6 20L3 15L0 21L-3 15L-6 20Z', c)) for x, c in ((20, MAG), (42, '#fff'), (64, TEAL), (86, COB), (154, COB), (176, TEAL), (198, '#fff'), (220, MAG))), at(120, 52, pot(a, 40))); a.save(OUT + 'divider.svg')
