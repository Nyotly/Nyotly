"""Fruit and vegetable day (fruit-vegetable-day-001): a striped market stall. The guest taps six sleepy fruits and vegetables; each wakes, jumps out of its crate and lands in the basket."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/fruit-vegetable-day-001/assets/')
PK, PK2, GR, GR2, INK, WD = '#FF5C7A', '#E53A5F', '#3DAA57', '#1F7A3C', '#233A22', '#D99A56'
def face(s=1, wake=True, ck='#FF7D8E', c=INK):   # wake: both states (asleep until touched); otherwise a plain smile
    ey = ''.join(circ(x, 0, 4.6, c) + circ(x - 1.5, -1.7, 1.6, '#fff') for x in (-12, 12)) + path('M-6.5 6Q0 16 6.5 6Q0 8.4 -6.5 6Z', c, stroke=c, sw=1.6, join='round') + path('M-3 9.4Q0 12.4 3 9.4Q0 8.4 -3 9.4Z', '#FF8FA3')
    ch = ''.join(ell(x, 7.4, 4.8, 3.2, ck, o=.75) for x in (-20, 20)); sl = ''.join(line(f'M{x-5} 0Q{x} 5 {x+5} 0', c, 2.4) for x in (-12, 12)) + line('M-3.4 9Q0 11.6 3.4 9', c, 2.2)
    return at(0, 0, ch + (g('fv-c', sl) + g('fv-o', ey) if wake else ey), s=s)
def leafy(l, w, r): return at(0, 0, leaf(l, w, '#56BF63', GR2), r=r)
# each stands on (0,0), about 92 high
def tomato(a, f=''): return path('M0 -70C22 -82 46 -66 46 -38C46 -10 24 0 0 0C-24 0 -46 -10 -46 -38C-46 -66 -22 -82 0 -70Z', a.rad(('#FF8B6B', 0), ('#F0432F', .55), ('#C4261F', 1), cx=.36, cy=.3, r=.8)) + ell(-22, -58, 11, 5.6, '#fff', o=.45, t='rotate(-28 -22 -58)') + at(0, -70, ''.join(leafy(23, 5, d) for d in (-100, -52, 0, 52, 100)) + line('M0 0Q2 -10 8 -14', GR2, 4.4)) + at(0, -36, f)
def carrot(a, f=''): return at(0, -88, ''.join(leafy(l, 6, d) for l, d in ((26, -52), (26, 52), (34, -26), (34, 26), (38, 0)))) + path('M-28 -80C-16 -92 16 -92 28 -80C36 -66 18 -12 6 -2Q0 3 -6 -2C-18 -12 -36 -66 -28 -80Z', a.lin('#FFB05A', '#FF8420', '#E8650F', a=0)) + ''.join(line(d, '#D4570A', 2, o=.65) for d in ('M-27 -48Q-20 -45 -14 -47', 'M24 -40Q17 -37 12 -39', 'M-17 -24Q-11 -21 -6 -23', 'M12 -18Q7 -15 3 -17')) + at(0, -66, f)
def brinjal(a, f=''): return path('M-14 -84C-8 -92 12 -92 17 -83C20 -66 42 -52 42 -27C42 -8 24 0 2 0C-22 0 -42 -10 -41 -31C-40 -54 -20 -62 -14 -84Z', a.rad(('#A46BE0', 0), ('#6B2FA8', .5), ('#431873', 1), cx=.36, cy=.4, r=.75)) + path('M-28 -46Q-24 -58 -14 -66', 'none', stroke='#fff', sw=5, cap='round', o=.4) + path('M-20 -72C-22 -88 -8 -96 2 -96C14 -96 26 -86 22 -70Q14 -80 8 -70Q2 -80 -5 -70Q-12 -80 -20 -72Z', GR) + line('M2 -94Q2 -104 12 -108', GR2, 6) + at(0, -30, f)
def melon(a, f=''): return path('M-54 -66Q0 -92 54 -66L10 -4Q0 6 -10 -4Z', '#FF5C7A') + path('M-54 -66Q0 -92 54 -66L49 -58Q0 -82 -49 -58Z', '#F4FBE8') + path('M-59 -72Q0 -102 59 -72Q58 -65 54 -64Q0 -90 -54 -64Q-58 -65 -59 -72Z', a.lin('#2C9A4C', '#1C7038', a=0)) + ''.join(line(f'M{x} {y}l{d} 8', '#8ED27A', 3) for x, y, d in ((-40, -80, 2), (-20, -86, 1), (0, -88, 0), (20, -86, -1), (40, -80, -2))) + ''.join(at(x, y, path('M0 -4Q3.4 1 0 4Q-3.4 1 0 -4Z', INK), r=d) for x, y, d in ((-32, -60, 20), (32, -60, -20), (0, -68, 0), (0, -14, 0), (-14, -24, 14), (14, -24, -14))) + at(0, -46, f)
def pineapple(a, f=''):
    d = 'M0 -78C24 -78 36 -58 36 -36C36 -12 22 0 0 0C-22 0 -36 -12 -36 -36C-36 -58 -24 -78 0 -78Z'; return at(0, -72, ''.join(leafy(l, 6.4, r) for l, r in ((28, -62), (28, 62), (36, -38), (36, 38), (42, -16), (42, 16), (46, 0)))) + path(d, a.lin('#FFE05A', '#FFC021', '#EE9A12', a=0)) + f'<g clip-path="{a.clip(path(d))}">' + ''.join(line(f'M{x} -80l-76 84M{x-76} -80l76 84', '#D97F0B', 1.8, o=.6) for x in range(-30, 120, 17)) + '</g>' + (ell(0, -34, 26, 17, '#FFD23E') + at(0, -38, f) if f else '')
def cauli(a, f=''): return ''.join(at(0, 0, leafy(64, 17, r)) for r in (-66, 66)) + ''.join(circ(x, y, r, '#EFE9CF') for x, y, r in ((-28, -40, 18), (28, -40, 18), (0, -34, 26))) + ''.join(circ(x, y, r, a.rad('#FFFFFF', '#F1EBD2', cx=.4, cy=.3, r=.8)) for x, y, r in ((-30, -52, 14), (30, -52, 14), (-15, -65, 15), (15, -65, 15), (0, -72, 14), (-22, -40, 13), (22, -40, 13), (0, -50, 24))) + path('M0 2C-26 2 -48 -12 -52 -36C-36 -36 -14 -24 0 2ZM0 2C26 2 48 -12 52 -36C36 -36 14 -24 0 2Z', GR) + line('M-2 -2C-14 -18 -30 -28 -44 -31M2 -2C14 -18 30 -28 44 -31', '#A8E0A0', 2) + at(0, -46, f)
def peas(a, f=''): return path('M-52 -16C-34 -44 34 -44 52 -16C34 4 -34 4 -52 -16Z', GR) + path('M-46 -17C-28 -34 28 -34 46 -17C28 -4 -28 -4 -46 -17Z', '#2A8743') + ''.join(circ(x, -18, 11, a.rad('#C9F08E', '#7CCB4C', cx=.35, cy=.3, r=.8)) for x in (-25, 0, 25)) + line('M-52 -16Q-60 -18 -62 -26', GR2, 4) + (at(0, -19, f, s=.42) if f else '')
def chilli(): return path('M-4 0C-12 24 -6 48 12 60C2 40 12 20 8 0Z', '#E8372C') + path('M-7 2Q2 -8 11 2Q2 6 -7 2Z', GR) + line('M2 -3Q2 -10 7 -13', GR2, 3)
def crate(a, w, h, front=True):   # the front boards of a fruit crate, its top edge at y = 0
    b = a.lin('#EDB777', WD); o = ''.join(rect(-w / 2, i * (h / 2) + 2, w, h / 2 - 3, b, 3) + line(f'M{-w/2+10} {i*(h/2)+h*.24:.0f}q{w*.3} 3 {w-20} 0', '#B9773A', 1, o=.5) for i in range(2))
    return o + ''.join(rect(x, -3, 11, h + 5, '#C98645', 2) + ''.join(circ(x + 5.5, y, 1.5, '#7A4A1E') for y in (7, h - 7)) for x in (-w / 2, w / 2 - 11))
def straw(a, w): r = a.rng; return ''.join(line(f'M{x+r.uniform(-4,4):.0f} 6q{r.uniform(-9,9):.0f} {-r.uniform(9,18):.0f} {r.uniform(-14,14):.0f} {-r.uniform(10,17):.0f}', r.choice(('#F3D37C', '#E5BB55', '#FBE6A6')), 2.2) for x in range(int(-w / 2) + 12, int(w / 2) - 8, 6))
def awning(a, W, h, n, sc=26):   # striped market roof, from the top edge
    s = W / n; o = rect(0, h - 4, W, 16, GR2, o=.12)
    for i in range(n): c = PK if i % 2 == 0 else '#FFFFFF'; o += path(f'M{i*s:.1f} 0H{(i+1)*s:.1f}V{h}A{s/2:.1f} {sc*.8:.1f} 0 0 1 {i*s:.1f} {h}Z', c) + path(f'M{i*s:.1f} {h-16}H{(i+1)*s:.1f}V{h}A{s/2:.1f} {sc*.8:.1f} 0 0 1 {i*s:.1f} {h}Z', INK, o=.07)
    return o
def basket(a, w, h, part, k=.86):   # woven basket; rim centre at (0,0); part: 'back' or 'front'
    ry = w * .085
    if part == 'back': return path(f'M{-w*.44} 0C{-w*.44} {-w*k} {w*.44} {-w*k} {w*.44} 0', 'none', stroke='#B4702F', sw=11) + path(f'M{-w*.44} 0C{-w*.44} {-w*k} {w*.44} {-w*k} {w*.44} 0', 'none', stroke='#E8B06A', sw=6, dash='9 6') + ell(0, 0, w / 2, ry, '#7A4519') + ell(0, 0, w / 2, ry, 'none', stroke='#C58440', sw=8)
    d = f'M{-w/2} 0A{w/2} {ry} 0 0 0 {w/2} 0L{w*.4} {h*.9}Q0 {h*1.12} {-w*.4} {h*.9}Z'; o = ell(0, h * .96, w * .46, 12, GR2, o=.25) + path(d, '#C98645') + f'<g clip-path="{a.clip(path(d))}">'; m = 15
    for j in range(8):
        for i in range(m + 1): x = -w / 2 + (i + .5 * (j % 2)) * w / m; t = x / (w / 2); y = j * h / 7.2 + ry * math.sqrt(max(0, 1 - t * t)); o += rect(x - w / m * .47, y, w / m * .94, h / 7.2 - 2, a.lin('#F0BC7A', '#D9954E'), 5)
    return o + '</g>' + path(f'M{-w/2-3} -2A{w/2+3} {ry+3} 0 0 0 {w/2+3} -2', 'none', stroke='#B4702F', sw=13, cap='round') + path(f'M{-w/2-3} -3A{w/2+3} {ry+3} 0 0 0 {w/2+3} -3', 'none', stroke='#F3C68A', sw=8, dash='13 5')
def vine(a, pts, n=9, s=1):   # a climbing pea plant along a wavy line
    o = line('M' + 'L'.join(f'{x:.0f} {y:.0f}' for x, y in pts), GR2, 3.4)
    for i in range(1, len(pts) - 1, max(1, len(pts) // n)): x, y = pts[i]; o += at(x, y, leaf(26 * s, 11 * s, '#6CCB72', GR2), r=62 if i % 2 else -62)
    return o
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#D3F3DB', '#ECFBEA')), rect(0, 0, 400, 640, a.tile(50, 50, rect(0, 0, 1.4, 50, '#B9E6C4'))))
    a.add(g('fv-sun', at(200, 520, ring(16, 0, path('M0 0L-26 -520H26Z', '#FFF3B0', o=.75)))))
    a.add(rect(8, 40, 14, 620, a.lin('#FFFFFF', '#CFE6D2', a=0)), rect(378, 40, 14, 620, a.lin('#FFFFFF', '#CFE6D2', a=0)))
    SP = [(x, y) for y in (336, 470) for x in (76, 200, 324)]
    it = [(76, 344, carrot, .84, 136, 584, -13), (200, 344, pineapple, .86, 200, 566, 0), (324, 344, brinjal, .86, 272, 564, 11), (76, 480, tomato, .92, 130, 628, -7), (200, 482, melon, .9, 200, 632, 0), (324, 480, cauli, .88, 268, 628, 5)]
    a.add(g('fv-sh', *(rect(18, y + 40, 364, 13, a.lin('#F0BC7A', '#C98645'), 3) + rect(18, y + 53, 364, 5, GR2, o=.14) for y in (336, 470)), *(at(x, y - 6, straw(a, 104)) for x, y in SP)))
    a.add(rect(0, 690, 400, 130, a.lin('#FF7D95', PK2)), *(rect(i * 50, 690, 25, 130, '#fff', o=.9) for i in range(8)), rect(0, 676, 400, 16, a.lin('#F6CB90', '#C98645')), rect(0, 692, 400, 9, INK, o=.12))
    al = [at(200, 604, basket(a, 236, 92, 'back', .56))]
    for i, (x, y, f, s, tx, ty, r) in enumerate(it): al.append(g('fv-i', at(x, y, circ(0, -40, 50, '#fff', fo=0) + f(a, face(1 if f is not pineapple else .86)), s=s), tap=True, st=f'--x:{tx-x}px;--y:{ty-y}px;--t:{r}deg;--i:{i}'))
    a.add(g('fv-all', *al, g('fv-b', at(200, 604, basket(a, 236, 92, 'front')))), g('fv-cr', *(at(x, y - 3, crate(a, 114, 43)) for x, y in SP), st='pointer-events:none'))
    a.add(at(44, 676, peas(a), s=.8, r=-4), at(352, 676, chilli(), s=.8, r=78), at(338, 672, chilli(), s=.7, r=100), awning(a, 400, 44, 10))
def pile(a, s=1):   # the full basket, everyone awake
    F = lambda k=1: face(k, False)
    return at(0, 0, basket(a, 250, 96, 'back') + at(-70, -22, carrot(a, F()), s=.95, r=-15) + at(0, -36, pineapple(a, F(.86)), s=1) + at(72, -22, brinjal(a, F()), s=.95, r=13) + at(-74, 24, tomato(a, F()), r=-6) + at(0, 28, melon(a, F()), s=1.02) + at(70, 24, cauli(a, F()), s=.96, r=4) + basket(a, 250, 96, 'front'), s=s)
def wavy(x, y0, y1, amp=9, st=26, ph=0): return [(x + amp * math.sin((y - y0) / 46 + ph), y) for y in range(y0, y1, st)]
def cover(a):
    a.add(rect(0, 0, 400, 820, '#EAF9E7'), vine(a, wavy(20, 40, 690), 12), vine(a, wavy(380, 40, 690, ph=1.6), 12))
    for x, y, art, s, r in ((22, 172, tomato(a), .34, 0), (376, 230, peas(a), .5, 70), (24, 330, chilli(), .7, 10), (378, 390, tomato(a), .32, 0), (22, 486, peas(a), .5, -76), (378, 520, chilli(), .7, 0), (24, 600, tomato(a), .3, 0)): a.add(at(x, y, art, s=s, r=r))
    a.add(rect(0, 768, 400, 52, PK2), *(rect(i * 50, 768, 25, 52, '#fff') for i in range(8)), rect(0, 756, 400, 14, a.lin('#F6CB90', '#C98645')), at(200, 688, pile(a), s=.78), at(52, 757, peas(a, face(1, False)), s=.62), at(352, 757, tomato(a, face(1, False)), s=.5), awning(a, 400, 44, 10))
def wide(a):
    a.add(rect(0, 0, 1440, 900, '#EAF9E7'), vine(a, wavy(30, 60, 800, 14, 32), 14, 1.6), vine(a, wavy(1410, 60, 800, 14, 32, 1.6), 14, 1.6))
    F = lambda: face(1, False)
    a.add(rect(0, 806, 1440, 94, PK2), *(rect(i * 120, 806, 60, 94, '#fff') for i in range(12)), rect(0, 786, 1440, 22, a.lin('#F6CB90', '#C98645')), at(246, 640, pile(a), s=1.42))
    a.add(at(1086, 786, melon(a, F()), s=1.8), at(1258, 690, pineapple(a, face(.86, False)), s=1.7), at(1330, 702, carrot(a, F()), s=1.6, r=10), at(1186, 700, brinjal(a, F()), s=1.5, r=-10), at(1262, 700, crate(a, 270, 84)), at(1262, 700, straw(a, 250)), at(478, 788, tomato(a, F()), s=1.1), at(990, 788, peas(a, F()), s=1.2), awning(a, 1440, 62, 24, 34))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
for n, w, h, f in (('cover', 400, 820, cover), ('wide', 1440, 900, wide)):
    a = Art(w, h); f(a); a.save(OUT + n + '.svg'); p = OUT + n + '.svg'; s = open(p, encoding='utf-8').read(); open(p, 'w', encoding='utf-8').write(s.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
a = Art(240, 48); a.add(line('M10 40Q60 30 92 40M148 40Q180 30 230 40', GR, 3), *(at(x, y, leaf(16, 7, '#6CCB72', GR2), r=r) for x, y, r in ((34, 36, -50), (58, 35, 40), (182, 35, -40), (206, 36, 50))), at(120, 45, melon(a, face(1, False)), s=.44)); a.save(OUT + 'divider.svg')
