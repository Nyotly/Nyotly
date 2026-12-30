"""Loose pieces for The Great Leap (sundarkand-path-001): an ashoka tree without and with its flowers, one bough that can be pulled, and the ring that carried Ram's name.
All original. Run: python3 -I scripts/art/ashoka_van_pieces.py"""
import os, math, random
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tulsi_aangan_pieces.py')).read(); exec(src[:src.index('# the vrindavan, without')].replace('__file__', repr(os.path.abspath(__file__))))
Q = T + 'sundarkand-path-001/assets/'; r = random.Random(7)
G = ('#2F7A3E', '#3F9A4E', '#25623A', '#57AE5A')
def leaf(x, y, a, l, c): w = l * .17; return f'<g transform="translate({x:.0f} {y:.0f}) rotate({a:.0f})">' + p(f'M0 0Q{w:.1f} {l*.1:.1f} {w:.1f} {l*.45:.1f}Q{w*.6:.1f} {l*.85:.1f} 0 {l}Q{-w*.6:.1f} {l*.85:.1f} {-w:.1f} {l*.45:.1f}Q{-w:.1f} {l*.1:.1f} 0 0Z', c) + p(f'M0 3V{l*.9:.0f}', s='#BFE3A0', w=1, x='opacity=".55"') + '</g>'
def spray(x, y, n, l): return ''.join(leaf(x, y, -78 + 156 * i / (n - 1) + r.uniform(-7, 7), l * r.uniform(.84, 1.1), G[(i + int(x)) % 4]) for i in range(n))
def flower(x, y, R): return ''.join(e(round(x + rr * math.cos(k * 2.4), 1), round(y + rr * math.sin(k * 2.4), 1), 4.4, 4.4, ('#F2701E', '#FFB53A', '#E8481E', '#FF8A2A')[k % 4]) for k in range(int(R * 1.7)) for rr in [R * math.sqrt((k + .5) / (R * 1.7))])
# 480 x 460; the foot of the trunk is at the bottom, the crown fills the top
trunk = p('M206 460Q222 420 220 340Q214 270 176 224L190 214Q224 250 236 282Q242 226 234 168H254Q250 230 262 270Q282 236 316 212L328 224Q276 280 272 340Q272 420 292 460Q250 448 206 460Z', 'url(#tr)') + p('M236 440Q246 380 242 310M256 446Q262 390 258 320', s='#4A2A12', w=2.4, x='opacity=".5"')
C = [(240 + rx * math.cos(a), 178 + ry * math.sin(a)) for rx, ry, n, o in ((198, 128, 17, .1), (140, 92, 13, .4), (76, 50, 8, .2), (6, 6, 1, 0)) for a in [o + 6.283 * i / n for i in range(n)]]
crown = ''.join(e(240 + x, 178 + y, a, b, '#1F5230') for x, y, a, b in ((0, 0, 170, 116), (-120, 30, 86, 70), (120, 30, 86, 70), (0, -60, 120, 70))) + ''.join(spray(x, y - 24, 7, 54) for x, y in sorted(C, key=lambda q: q[1]))
put(Q, 'ped', '-36 0 552 460', crown.replace('#1F5230', '#1F5230', 1) if False else trunk + crown, lin('tr', '#5A3418', '#A8703E', '#5A3418', v=0))
fl = [q for i, q in enumerate(sorted(C, key=lambda q: q[1])) if i % 2 == 0]
put(Q, 'phool', '-36 0 552 460', ''.join(flower(round(x + r.uniform(-12, 12)), round(y + 6 + r.uniform(-8, 10)), r.choice((15, 18, 21))) for x, y in fl))
# one bough, its stem at the top left
b = p('M-4 6C70 16 150 30 262 92', s='#6A4020', w=9) + ''.join(spray(x, y, 6, 66) for x, y in ((44, 16), (96, 26), (150, 42), (204, 64), (256, 92))) + ''.join(flower(x, y, R) for x, y, R in ((70, 24, 17), (178, 54, 19), (250, 94, 16)))
put(Q, 'daal', '-10 -30 360 220', b)
# the ring, with the name as outlines
RAM = 'M322 20H312L114 -223Q77 -268 62 -296Q46 -325 46 -342Q46 -374 97 -374Q112 -374 138 -372Q164 -370 182 -368Q187 -393 188 -426Q190 -458 190 -482Q190 -503 190 -518Q189 -533 188 -545H6L-28 -610V-620H388L422 -555V-545H271Q272 -526 273 -503Q274 -480 274 -471Q274 -389 262 -341Q250 -293 226 -269Q201 -245 165 -237L373 -22ZM689 -545H572L574 15H564L484 -37L488 -545H400L366 -610V-620H655L689 -555ZM739 -310H793L794 -545H667L633 -610V-620H1267L1301 -555V-545H1184L1186 10H1176L1096 -42L1097 -235H878V-163Q878 -138 855 -138Q840 -138 816 -154Q793 -169 770 -193Q746 -217 730 -242Q714 -268 714 -287Q714 -296 720 -303Q726 -310 739 -310ZM1100 -545H876L877 -310H1098Z'
b = p('M50 40A38 38 0 1 1 49.900 40Z', 'none', 'url(#g1)', 13).replace('M50 40A38 38 0 1 1 49.900 40Z', 'M60 42A36 36 0 1 1 59.900 42Z') + p('M60 47A31 31 0 1 1 59.900 47Z', 'none', '#FFF6CC', 1.6) + e(60, 36, 48, 30, 'url(#g2)') + p('M12 36A48 30 0 0 1 108 36A48 30 0 0 1 12 36Z', 'none', '#8A5A12', 2) + p('M20 36A40 23 0 0 1 100 36A40 23 0 0 1 20 36Z', 'none', '#8A5A12', 1.4) + f'<path transform="translate({60-.0145*1273:.1f} 46) scale(.029)" d="{RAM}" fill="#6A3A06"/>'
put(Q, 'mudrika', '0 0 120 124', b, lin('g1', '#7A4A0C', '#FFE79A', '#D9942B', '#7A4A0C', v=0) + lin('g2', '#FFF3C4', '#F2C14E', '#C98A2B'))
