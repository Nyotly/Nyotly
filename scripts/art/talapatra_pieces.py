"""Palm-leaf drawings for Pothi (pothi-path-puja-001): one picture over eight sewn strips, two painted boards, and small scratched things (lamp, lotus, bell, swan, stylus, spectacles, book stand).
Lampblack line, vermilion, leaf green and ochre, as on Odia talapatra. All original. Run: python3 -I scripts/art/talapatra_pieces.py"""
import os, math
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tulsi_aangan_pieces.py')).read(); exec(src[:src.index('# the vrindavan, without')].replace('__file__', repr(os.path.abspath(__file__))))
Q = T + 'pothi-path-puja-001/assets/'
K, V, G, O, L = '#2A1A10', '#B8401E', '#4E6A22', '#E39A2E', '#F6E7BE'
k = lambda d, f='none', w=1.6, x='': p(d, f, K, w, x)
c = lambda x, y, r, f='none', w=1.6: f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" fill="{f}" stroke="{K}" stroke-width="{w}"/>'
at = lambda x, y, b, r=0, s=1: f'<g transform="translate({x:g} {y:g}) rotate({r:g}) scale({s:g})">{b}</g>'
petal = lambda l, w, f, vein=True: k(f'M0 0Q{w} {-l*.35:g} {w*.8:g} {-l*.62:g}Q{w*.4:g} {-l*.9:g} 0 {-l}Q{-w*.4:g} {-l*.9:g} {-w*.8:g} {-l*.62:g}Q{-w} {-l*.35:g} 0 0Z', f) + (k(f'M0 {-l*.16:g}V{-l*.8:g}M0 {-l*.34:g}l{w*.42:g} {-l*.2:g}M0 {-l*.34:g}l{-w*.42:g} {-l*.2:g}', w=.9) if vein else '')
ring = lambda n, r, l, w, f, o=0: ''.join(at(0, 0, at(0, -r, petal(l, w, f if isinstance(f, str) else f[i % len(f)])), o + i * 360 / n) for i in range(n))
leaf = lambda s=1, f=G: k(f'M0 0Q{9*s} {-4*s} {17*s} 0Q{9*s} {5*s} 0 0Z', f, 1.2)
def swan(f=L): return k('M-20 4Q-26-6-34-6Q-26 10-14 14Q4 20 14 6Q20-4 12-12Q6-18 12-24Q18-28 22-22L30-20L21-16Q22-10 26-4Q28 12 10 18Q-10 24-20 4Z', f) + k('M-14 6Q-4-6 10 4Q0 14-14 6ZM-8 7Q0 1 6 5', O, 1.2) + c(17, -22, 1.4, K, 0) + k('M-8 18l-3 9M2 20l0 8', w=1.8)
def fish(f=V): return k('M-22 0Q-6-14 14-4L26-12Q22 0 26 12L14 4Q-6 14-22 0Z', f) + ''.join(k(f'M{x} -5Q{x+5} 0 {x} 5', w=1) for x in (-8, -1, 6)) + c(-15, -1.5, 1.6, L, 1)
# the picture, 336 x 462: a lotus wheel, four round windows, sun, fish, swans and creepers
W, H = 336, 462
b = f'<rect width="{W}" height="{H}" fill="#EBCF8C"/>' + ''.join(p(f'M{x} 0V{H}', s='#B98A4A', w=.8, x='opacity=".4"') for x in range(9, W, 15))
b += k(f'M6 6H{W-6}V{H-6}H6Z', w=2.4) + k(f'M11 11H{W-11}V{H-11}H11Z', V, 1.4) + k(f'M27 27H{W-27}V{H-27}H27Z', '#EED698', 1.8) + k(f'M31 31H{W-31}V{H-31}H31Z', w=.9)
for i in range(18): b += at(27.5 + i * 16.5, 19, leaf(.8, O if i % 2 else L), 0) + at(27.500 + i * 16.500, H - 19, leaf(.8, O if i % 2 else L), 0)
for i in range(25): b += at(19, 34 + i * 16.300, leaf(.8, L if i % 2 else O), 90) + at(W - 19, 34 + i * 16.300, leaf(.8, L if i % 2 else O), 90)
cx, cy = W / 2, H / 2
b += at(cx, cy, c(0, 0, 112, '#F3DDA2', 2) + c(0, 0, 107, 'none', .9) + ring(16, 72, 32, 9, (V, O)) + c(0, 0, 73, G, 1.8) + c(0, 0, 68, '#F3DDA2', 1.2) + ring(12, 44, 23, 8, (O, V), 15) + c(0, 0, 47, L, 1.6))
b += ''.join(at(cx, cy, c(0, -110 - 0, 0, K, 0) + at(0, -114, c(0, 0, 3, V, 1)), i * 12) for i in range(30))
for sx, sy in ((.21, .24), (.79, .24), (.21, .76), (.79, .76)): b += at(W * sx, H * sy, ring(14, 35, 11, 5, (V, G), 6) + c(0, 0, 38, L, 1.8))
sun = c(0, 0, 13, O) + ''.join(at(0, 0, k('M-4-15L0-27L4-15Z', V, 1.2), i * 30) for i in range(12)) + k('M-5-2q2-3 4 0M1-2q2-3 4 0M-4 5q4 4 8 0', w=1.3)
b += at(cx, 74, sun) + at(cx - 20, H - 62, fish()) + at(cx + 24, H - 86, f'<g transform="scale(-1 1)">{fish(O)}</g>')
b += at(cx - 46, 98, swan(), 0, .62) + at(cx + 46, 98, f'<g transform="scale(-1 1)">{swan()}</g>', 0, .62)
b += ''.join(k(f'M{cx-46+i*4} {H-40-(i%3)*0}q7-6 14 0t14 0t14 0t14 0t14 0', w=1) for i in (0, 2)) 
put(Q, 'chitra', f'0 0 {W} {H}', b)
# boards
def board(h, mid): 
    o = k(f'M4 8Q4 3 10 3H390Q396 3 396 8V{h-8}Q396 {h-3} 390 {h-3}H10Q4 {h-3} 4 {h-8}Z', 'url(#wd)', 2.4) + k(f'M14 12H386V{h-12}H14Z', V, 1.8) + k(f'M21 19H379V{h-19}H21Z', '#6A1E10', 1.4)
    return o + ''.join(c(22 + i * 11.9, y, 2.2, O, 0) for i in range(31) for y in (15.5, h - 15.5)) + mid
lotus = lambda s: at(0, 0, ''.join(at(0, 0, petal(26, 9, (O, L)[i % 2]), a) for i, a in enumerate((-75, 75, -50, 50, -25, 25, 0))) + k('M-14 2Q0 9 14 2', w=1.6), 0, s)
vine = lambda x0, x1, y, a: k(f'M{x0} {y}' + ''.join(f'q{12} {(-a if i%2 else a)} 24 0' for i in range(int((x1 - x0) / 24))), w=2.6).replace(K, O) + ''.join(at(x0 + 12 + i * 24, y + (-a * .5 if i % 2 else a * .5), leaf(.85, '#8AA84A'), -60 if i % 2 else 60) for i in range(int((x1 - x0) / 24)))
wd = lin('wd', '#A8683A', '#7A4422', '#5E3216')
put(Q, 'takhti', '0 0 400 84', board(84, vine(34, 160, 42, 14) + vine(242, 368, 42, 14) + at(200, 55, lotus(1.250))), wd)
put(Q, 'aavaran', '0 0 400 220', board(220, vine(34, 370, 44, 15) + vine(34, 370, 176, 15) + vine(34, 130, 110, 17) + vine(274, 370, 110, 17) + at(200, 128, lotus(2)) + at(62, 78, lotus(.6)) + at(338, 78, lotus(.6)) + at(62, 160, lotus(.6)) + at(338, 160, lotus(.6))), wd)
# small things, 100 x 100
S = {'deepak': k('M12 56Q50 98 88 56Q74 50 62 50H38Q26 50 12 56Z', V, 2.4) + k('M20 58Q50 72 80 58', w=1.6) + k('M50 52Q34 36 50 8Q66 36 50 52Z', O, 2.4) + k('M50 48Q43 38 50 26Q57 38 50 48Z', L, 1.4) + k('M38 82H62L68 92H32Z', G, 2.2),
 'kamal': at(50, 76, lotus(1.650)) + k('M18 84q8-6 16 0t16 0t16 0t16 0', w=2),
 'ghanti': k('M50 10V20M42 20H58L62 30Q74 40 76 62Q78 72 88 78H12Q22 72 24 62Q26 40 38 30Z', O, 2.4) + k('M24 62H76M28 50H72', w=1.8) + c(50, 86, 7, V, 2.2) + c(50, 9, 6, 'none', 3),
 'hans': at(50, 58, swan(), 0, 1.500) + k('M10 92q8-6 16 0t16 0t16 0t16 0t16 0', w=2),
 'lekhani': k('M10 86L16 74L70 20L80 30L26 84Z', O, 2.4) + k('M10 86L16 74L22 80Z', '#8A8A84', 1.8) + k('M70 20L78 10Q88 8 90 20L80 30Z', V, 2.4) + k('M32 58l10 10M38 52l10 10M56 34l10 10', w=1.6),
 'chashma': c(28, 54, 19, L, 4) + c(72, 54, 19, L, 4) + k('M46 50Q50 44 54 50M10 48L4 34M90 48L96 34', w=4) + k('M20 48l8-8M64 48l8-8', w=2),
 'rehal': k('M14 90L62 44L72 52L26 94ZM86 90L38 44L28 52L74 94Z', V, 2.4) + k('M50 46Q34 30 6 34V50Q34 48 50 62Q66 48 94 50V34Q66 30 50 46Z', L, 2.4) + k('M50 46V62M14 40Q30 40 42 48M86 40Q70 40 58 48', w=1.500)}
for n, x in S.items(): put(Q, n, '0 0 100 100', x)
