# Single pieces of the festival drawings (d_*.py), each in a file of its own, for the designs that direct their own opening and page.
#   python3 scripts/art/puja_pieces.py
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
def load(n):   # only the definitions of d_<n>.py, not the pictures it writes
    s = open(f'{D}/d_{n}.py').read(); s = s[:re.search(r'^(a|t|B) = |^for |^if __name__', s[s.index('def scene'):], re.M).start() + s.index('def scene')]; G = {'__file__': f'{D}/d_{n}.py', '__name__': 'pieces'}; exec(compile(s, n, 'exec'), G); return G
def out(design, G, pieces):
    for name, (w, h, x, y, f) in pieces.items():
        a = G['Art'](w, h, 3); a.add(G['at'](x, y, f(a))); p = f'{D}/../../public/engine/templates/{design}-001/assets/p-{name}.svg'; a.save(p); t = open(p).read(); open(p, 'w').write(t.replace('<svg ', f'<svg width="{w}" height="{h}" ', 1))   # a drawing needs a size of its own to be put on a canvas
L = load('lohri'); out('lohri', L, {'cane': (190, 450, 95, 444, lambda a: L['cane'](a)), 'peanut': (26, 18, 13, 9, lambda a: L['peanut'](a)), 'corn': (22, 22, 11, 11, lambda a: L['corn'](a)), 'rewri': (20, 16, 10, 8, lambda a: L['rewri'](a)),
  'chhabri-rewri': (120, 90, 60, 84, lambda a: L['basket'](a, L['rewri'](a))), 'chhabri-corn': (120, 90, 60, 84, lambda a: L['basket'](a, L['corn'](a), seed=5)), 'chhabri-peanut': (120, 90, 60, 84, lambda a: L['basket'](a, L['peanut'](a), seed=8)),
  'logs': (190, 80, 95, 70, lambda a: L['logs'](a)), 'man1': (90, 130, 45, 122, lambda a: L['bhangra'](a, '#FFC63A', '#7A1230', '#F0488A')), 'man2': (90, 130, 45, 122, lambda a: L['bhangra'](a, '#FFF4DC', '#1C5A8A', '#FF7A1F', -1)), 'woman1': (90, 130, 45, 122, lambda a: L['giddha'](a, '#F0488A', '#FFC63A')), 'woman2': (90, 130, 45, 122, lambda a: L['giddha'](a, '#1F8A6A', '#FF7A1F', -1))})
M = load('makar_sankranti'); out('makar-sankranti', M, {'temple': (110, 150, 55, 146, lambda a: M['temple'](a)), 'ladoo': (34, 34, 17, 17, lambda a: M['ladoo'](a)), 'dron': (80, 40, 40, 26, lambda a: M['dron'](a)), 'parat': (200, 150, 100, 116, lambda a: M['parat'](a) + M['heap'](a)), 'sugad': (130, 190, 65, 178, lambda a: M['sugad'](a)), 'dial': (300, 300, 150, 150, lambda a: M['dial'](a)), 'suraj': (170, 170, 85, 85, lambda a: M['suraj'](a)), 'ghat': (400, 200, 0, 150, lambda a: M['ghat'](a, 0)), 'boat': (70, 60, 32, 46, lambda a: M['boat']())})
P = load('pongal'); out('pongal', P, {'cane': (240, 420, 120, 414, lambda a: P['cane'](a)), 'manjal': (120, 120, 60, 60, lambda a: P['manjal'](a)), 'pot': (260, 230, 130, 214, lambda a: P['pot_back'](a, 200) + P['pot_front'](a, 200)), 'stove': (260, 110, 130, 96, lambda a: P['stove'](a)), 'jaggery': (110, 70, 55, 50, lambda a: P['jaggery'](a)), 'leafplate': (130, 80, 65, 52, lambda a: P['leafplate'](a)), 'house': (220, 160, 110, 150, lambda a: P['house'](a)), 'gopuram': (80, 110, 40, 104, lambda a: P['gopuram']())})
U = load('uttarayan'); K = U['KS']; out('uttarayan', U, {**{f'kite{i}': (150, 170, 75, 80, (lambda i: lambda a: U['patang'](a, 120, *K[i]))(i)) for i in range(6)}, 'firki': (130, 60, 65, 30, lambda a: U['firki'](a)), 'folk1': (40, 62, 20, 56, lambda a: U['folk'](a, '#FFC21F', '#125390', 1)), 'folk2': (40, 62, 20, 56, lambda a: U['folk'](a, '#F0569B', '#6B3FA0', 2, cap='#E63B2E')), 'folk3': (40, 62, 20, 56, lambda a: U['folk'](a, '#2F9E6E', '#7A2546', 0)), 'minars': (150, 190, 75, 182, lambda a: U['minars'](a, '#F2A08A')), 'pol1': (190, 230, 95, 224, lambda a: U['pol'](a, 150, 190, '#F6C9A4', '#FFF1DC')), 'pol2': (190, 230, 95, 224, lambda a: U['pol'](a, 150, 190, '#8CC6DA', '#FFF1DC', seed=4)), 'tukkal': (70, 80, 35, 40, lambda a: U['tukkal'](a)), 'jaali': (400, 160, 0, 6, lambda a: U['jaali'](a, 0)), 'snack': (130, 80, 65, 70, lambda a: U['snack'](a))})
S = load('saraswati_puja'); out('saraswati-puja', S, {'mustard': (24, 24, 12, 12, lambda a: S['mustard'](a)), 'palash': (50, 50, 25, 40, lambda a: S['palash'](a)), 'bough': (200, 260, 0, 0, lambda a: S['bough'](a)), 'veena': (340, 140, 170, 70, lambda a: S['veena'](a)), 'lotus': (300, 180, 150, 150, lambda a: S['white_lotus'](a)), 'lotusf': (300, 180, 150, 150, lambda a: S['lotus_front'](a, 230)), 'swan': (140, 120, 70, 90, lambda a: S['swan'](a)), 'books': (140, 100, 70, 90, lambda a: S['books'](a)), 'inkpot': (60, 110, 30, 100, lambda a: S['inkpot'](a)), 'pad': (150, 40, 75, 20, lambda a: S['pad'](a))})
# ── Mahashivratri ──
SH = load('mahashivratri'); rect, circ, ell, path, line, at, petal, glow, shadow, ring = (SH[k] for k in 'rect circ ell path line at petal glow shadow ring'.split())
BR = ('#5A3A0A', '#F9DE92', '#C08C2C', '#7A5212', '#E8BE5E', '#4A2E08')
def ghanta(a):   # the temple bell, hung from (100,0); its lip is at y=196
    m = a.lin(*BR, a=0); o = path('M88 30a12 12 0 1 1 24 0v10h-24z', 'none', stroke=m, sw=7) + path('M82 40h36l8 12H74z', m)
    o += path('M66 86C66 40 134 40 134 86C137 134 144 158 172 186H28C56 158 63 134 66 86Z', m) + path('M78 84C80 58 92 54 98 54C88 66 88 130 74 172L58 176C74 150 78 122 78 84Z', '#FFF3C4', o=.42) + path('M122 60C130 70 128 130 150 176L166 184C142 158 137 134 134 86C134 72 130 64 122 60Z', '#3A2204', o=.4)
    for y, w in ((82, 34), (90, 34.5), (146, 43), (154, 47)): o += path(f'M{100-w} {y}Q100 {y+9} {100+w} {y}', 'none', stroke='#5A3A0A', sw=2.4) + path(f'M{100-w} {y-2.5}Q100 {y+6.5} {100+w} {y-2.5}', 'none', stroke='#FFF0B8', sw=1.2)
    o += ''.join(at(100 + x, 140 + (x * x) * -.0035, petal(24, 7, '#8A5E18', stroke='#FFE9A8', sw=1), r=x * .28) for x in (-24, -12, 0, 12, 24)); o += path('M28 184Q100 204 172 184Z', '#3A2204') + path('M24 184Q100 200 176 184L172 196Q100 212 28 196Z', m) + path('M26 186Q100 202 174 186', 'none', stroke='#FFF3C4', sw=2)
    return o
def tongue(a): m = a.lin(*BR, a=0); return line('M20 0V46', '#6B4A14', 6) + circ(20, 58, 15, a.rad('#FFEFB4', '#C08C2C', '#4A2E08', cx=.36, cy=.3, r=.8))
def bead(a):   # one five-faced rudraksha
    o = circ(20, 20, 18, a.rad('#D58A52', '#8E4A22', '#43200E', cx=.36, cy=.3, r=.78)); r = a.rng
    for k in (-13, -6.5, 0, 6.5, 13): o += path(f'M20 2.500Q{20+k*1.5:.1f} 20 20 37.5', 'none', stroke='#35170A', sw=1.5, o=.75)
    return o + ''.join(circ(20 + x, 20 + y, r.uniform(.8, 1.5), '#F0B584' if i % 2 else '#4A2410', o=.6) for i, (x, y) in enumerate((r.uniform(-12, 12), r.uniform(-12, 12)) for _ in range(34))) + circ(20, 3, 2, '#2A1006')
def damaru(a):   # stands on end, 300 x 330: two drums joined at the waist, laced with cord
    w = a.lin('#2B0F0A', '#8E3A22', '#5C2114', '#1E0A06', a=0); c = a.lin('#7A3E1C', '#FFCB98', '#D98446', '#6A3214', a=0)
    o = shadow(120, 14, .4).join(('<g transform="translate(150 316)">', '</g>')) + path('M22 26C40 96 108 120 116 165C108 210 40 234 22 304H278C260 234 192 210 184 165C192 120 260 96 278 26Z', w)
    P = [(24 + i * 28, 30) for i in range(10)]; Q = [(118 + i * 7, 158) for i in range(10)]; z = ''.join(f'M{P[i][0]} 30L{Q[min(9, i+1)][0]} 158L{P[min(9, i+1)][0]} 30' for i in range(0, 9)); o += path(z, 'none', stroke='#E9D9BE', sw=1.5, o=.34) + f'<g transform="translate(0 330) scale(1 -1)">{path(z, "none", stroke="#E9D9BE", sw=1.5, o=.34)}</g>'
    o += path('M14 12Q150 -6 286 12V34Q150 52 14 34Z', c) + path('M14 296Q150 278 286 296V318Q150 336 14 318Z', c) + ell(150, 12, 134, 9, '#F3E4C8') + ell(150, 12, 134, 9, 'none', stroke='#6A3214', sw=2) + path('M20 24Q150 42 280 24M20 306Q150 288 280 306', 'none', stroke='#FFE3C4', sw=1.5, o=.7)
    return o + rect(108, 152, 84, 26, c, 9) + ''.join(line(f'M{114+i*9} 153l5 24', '#6A3214', 1.6) for i in range(9))
def shankh(a):   # conch, mouth to the lower right, copper tip at the left
    s = a.lin('#FFFFFF', '#F5E9DC', '#D9BFA8'); cu = a.lin('#FFD0A0', '#C9703A', '#7A3A16')
    o = path('M34 74C60 30 120 8 172 26C214 40 238 66 236 82C216 84 200 106 168 120C122 140 62 120 34 74Z', s, stroke='#A98A74', sw=1.5)
    o += path('M92 104C130 84 186 80 228 84C206 92 194 110 166 120C140 130 110 124 92 104Z', a.lin('#E98F8A', '#F9CFC4')) + path('M92 104C130 84 186 80 228 84', 'none', stroke='#fff', sw=3)
    o += ''.join(path(f'M{x} {y0}Q{x+q} {(y0+y1)/2} {x+6} {y1}', 'none', stroke='#B99680', sw=1.6, o=.75) for x, q, y0, y1 in ((66, 18, 44, 96), (92, 20, 28, 100), (122, 20, 19, 90), (152, 18, 21, 84), (182, 14, 31, 81))) + path('M178 40C196 34 212 48 206 60C200 70 186 64 190 54', 'none', stroke='#B99680', sw=2)
    return o + path('M44 62L12 52Q2 58 6 70L38 84Q34 72 44 62Z', cu) + ell(9, 61, 5, 9, '#5A2A10') + path('M96 34C124 20 158 22 178 32', 'none', stroke='#fff', sw=6, cap='round', o=.8)
def nandi(a):   # seated in stone, looking left to his lord; stands on y=232
    s = a.lin('#8FA4AA', '#5B7178', '#33474E'); d = '#22343A'; c = a.lin('#FFE0A8', '#C98A34', '#7A4A12')
    o = path('M106 60C124 40 122 22 108 10C134 16 142 44 124 66Z', '#4C626A') + path('M286 170C312 176 308 214 290 222C304 204 300 188 282 184Z', '#3E545C')
    o += path('M88 232C78 208 84 184 92 164C98 148 100 132 98 120C90 126 78 130 68 133C54 137 40 132 40 119C41 106 54 100 62 88C70 72 84 56 104 56C122 58 132 72 142 90C148 98 150 104 154 112C160 92 190 92 200 122C224 128 250 128 268 142C296 160 300 200 290 232Z', s)
    o += path('M98 120C112 116 122 106 126 94C130 120 118 160 124 232H88C78 208 84 184 92 164C98 148 100 132 98 120Z', '#CFE0E4', o=.24) + path('M200 122C204 138 196 150 182 154', 'none', stroke=d, sw=2.5, o=.6, cap='round')
    o += path('M196 232C190 196 216 168 248 172C284 176 296 206 288 232Z', a.lin('#8FA4AA', '#4C626A')) + path('M196 230C192 198 216 172 246 174', 'none', stroke=d, sw=2.5, o=.55) + path('M206 232C200 218 214 212 232 213L270 215Q284 222 280 232Z', '#5B7178', stroke=d, sw=1.5)
    o += path('M92 202C110 186 142 192 144 212C144 226 132 232 118 232H38V226Q38 218 52 217H100C114 216 112 206 92 202Z', a.lin('#9DB2B8', '#566C74'), stroke=d, sw=1.5) + path('M38 232Q36 218 54 216L60 232Z', '#33474E')
    o += path('M94 60C76 48 72 26 86 10C86 28 94 42 112 54Z', a.lin('#E9EEEC', '#9FB2B7')) + path('M120 70C136 64 154 70 160 84C146 92 130 90 118 82Z', '#6E858C', stroke=d, sw=1.5) + path('M126 74C136 72 146 76 150 82C140 85 130 82 126 74Z', '#C99A8C', o=.6)
    o += path('M76 88C82 82 92 82 97 88C91 94 82 94 76 88Z', '#E9EEEC') + circ(86, 88, 4.2, '#16262B') + path('M73 85Q86 76 99 84', 'none', stroke=d, sw=2.5, cap='round') + ell(50, 116, 3.5, 5, d) + path('M46 127Q60 128 72 121', 'none', stroke=d, sw=2.2, cap='round')
    o += path('M92 56C86 68 78 76 70 78', 'none', stroke=c, sw=5) + circ(82, 72, 6, '#C8352B', stroke='#FFE0A8', sw=2) + path('M100 124C112 142 140 134 150 108', 'none', stroke=c, sw=7, cap='round')
    o += ''.join(at(x, y, path('M-6 0C-6 -9 6 -9 6 0L9 9H-9Z', c, stroke='#5A3A0A', sw=1) + circ(0, 11, 3, '#5A3A0A')) for x, y in ((106, 142), (122, 146), (138, 138)))
    o += path('M196 126C222 126 250 128 266 142C268 156 262 168 252 172C228 170 206 178 198 196C186 176 186 146 196 126Z', a.lin('#1D5663', '#0E3540'), stroke='#E59A62', sw=4, join='round') + ''.join(at(x, y, ring(4, 0, petal(8, 3, '#E59A62'))) for x, y in ((214, 146), (238, 150), (212, 170)))
    return o + rect(14, 232, 296, 12, a.lin('#6E858C', '#33474E'), 2) + rect(2, 244, 320, 20, a.lin('#4C626A', '#1F3238'), 2)
out('mahashivratri', SH, {'bell': (200, 212, 0, 0, ghanta), 'clap': (40, 76, 0, 0, tongue), 'bead': (40, 40, 0, 0, bead), 'damaru': (300, 332, 0, 0, damaru), 'conch': (244, 140, 0, 0, shankh), 'nandi': (324, 264, 0, 0, nandi),
  'kailash': (440, 220, 20, 214, lambda a: SH['kailash'](a, 400, 0, 200)), 'ling': (320, 256, 142, 244, lambda a: SH['shivling'](a, False)), 'diya': (150, 130, 75, 100, lambda a: SH['diya'](a, 48)), 'bilva': (80, 76, 40, 64, lambda a: SH['bilva'](a, 44)), 'aak': (40, 40, 20, 20, lambda a: SH['aak'](a, 17)), 'lota': (110, 116, 55, 6, lambda a: SH['ghata'](a))})
q = f'{D}/../../public/engine/templates/mahashivratri-001/assets/p-kailash'; t = open(q + '.svg').read()   # the same mountain in the first light
for x, y in {'#F4FBFC': '#FFF6D2', '#A9C4CC': '#FFB765', '#4C707B': '#B4553A', '#2F5562': '#7A2F3A', '#3A606C': '#9A4A34', '#24454F': '#6A2A30'}.items(): t = t.replace(x, y)
open(q + 'g.svg', 'w').write(t)
# ── Holika Dahan ──
HD = load('holika_dahan'); at, marigold = HD['at'], HD['marigold']
def flames(a, front):   # the layered tongues of the drawing, foot at (180,372)
    bk, fr = HD['fire'](a); return at(180, 372, fr if front else bk)
def rooftops(a):   # a row of Rajasthani houses, foot at y=150
    o = ''
    for i, (x, w, h, k) in enumerate(((40, 90, 92, 0), (122, 74, 66, 1), (196, 84, 104, 2), (276, 78, 74, 3), (356, 92, 98, 0), (440, 74, 70, 2), (520, 90, 108, 1), (600, 80, 80, 3))): o += at(x, 150, HD['haveli'](a, w, h, ('#1C1422', '#231829', '#1F1624', '#19121F')[i % 4], k))
    return o
LE, LI, GO = '#4A0F12', '#8E1F1A', '#FFC04A'
def dots(P, r=2): return ''.join(circ(x, y, r, GO) for x, y in P)
def raja(a):   # the proud king, cut like a leather puppet; 190 x 250
    arm = lambda d: path(d, 'none', stroke=LE, sw=15, cap='round', join='round'); o = arm('M82 98L50 116L66 144') + path('M70 132H130C142 170 152 200 148 228H112L101 172L90 228H50C48 200 60 166 70 132Z', LI) + path('M50 226H92V240H36Z M110 226H150L166 240H110Z', LE)
    o += path('M82 84H118L132 132C126 148 76 148 70 132Z', LE) + path('M84 46C84 30 118 28 121 48L131 61L121 65L122 74C118 86 98 88 90 80C82 72 82 58 84 46Z', LE) + path('M78 48L72 14L88 28L100 2L112 28L128 16L124 48Z', LI) + path('M122 67C112 64 106 72 94 66C98 77 112 77 122 72Z', GO) + circ(112, 54, 3, GO)
    o += arm('M118 98L150 88L158 56') + line('M158 98V22', '#6A3214', 7) + circ(158, 14, 15, LI) + dots(((158, 14), (150, 10), (166, 10), (158, 4)), 2)
    return o + dots([(78 + i * 6, 126) for i in range(8)] + [(100, 92 + i * 9) for i in range(4)] + [(66 + i * 5, 212) for i in range(5)] + [(116 + i * 6, 212) for i in range(6)] + [(82 + i * 7, 42) for i in range(7)]) + path('M82 84Q100 104 118 84', 'none', stroke=GO, sw=3)
def bal(a):   # Prahlad, seated with folded hands; foot at (40,96), 80 x 100
    return path('M8 92C6 76 28 70 40 70C52 70 74 76 72 92Q40 100 8 92Z', '#C98A1E') + path('M28 44H52L56 74H24Z', '#7A2A12') + circ(40, 28, 15, '#7A2A12') + path('M26 24C24 8 56 8 54 24Q40 14 26 24Z', '#2A0A0A') + circ(40, 7, 5, '#2A0A0A') + path('M30 50L40 58L50 50', 'none', stroke='#7A2A12', sw=8, cap='round', join='round') + path('M36 62L40 42L44 62Z', '#F2C48A') + path('M40 16V24', 'none', stroke=GO, sw=2.5) + path('M34 28q3 2 5 0M42 28q3 2 5 0', 'none', stroke=GO, sw=1.5) + dots([(16 + i * 8, 86) for i in range(7)], 1.6)
def holika(a):   # Holika seated with the child in her lap, her shawl round her
    o = path('M16 232C14 190 66 172 100 170C134 172 186 190 184 232Q100 244 16 232Z', LE) + path('M76 98H124L132 178H68Z', LE) + path('M80 62C80 40 120 40 120 62C122 82 112 94 100 94C88 94 78 82 80 62Z', LE) + circ(122, 44, 12, LE) + rect(91, 86, 18, 18, LE)
    o += path('M88 62q5 3 9 0M104 62q5 3 9 0', 'none', stroke=GO, sw=2) + path('M92 78Q100 83 108 78', 'none', stroke=GO, sw=2) + circ(100, 52, 2.5, GO) + path('M72 112C48 140 44 176 66 190M128 112C152 140 156 176 134 190', 'none', stroke=LE, sw=15, cap='round') + at(60, 126, bal(a)) + dots([(30 + i * 12, 224) for i in range(12)])
    return o
def odhni(a):   # the shawl that was meant to keep her safe
    return path('M70 74C60 14 140 14 130 74C150 110 176 160 170 214C150 200 140 150 128 110C120 100 80 100 72 110C60 150 50 200 30 214C24 160 50 110 70 74Z', '#D9382A', o=.86) + dots([(60 - i * 5, 110 + i * 18) for i in range(6)] + [(140 + i * 5, 110 + i * 18) for i in range(6)] + [(76 + i * 12, 34 - (2 - abs(i - 2)) * 5) for i in range(5)], 2.4)
def thela(a, n):   # the children's hand cart with n logs
    w = a.lin('#8C5A3A', '#4A2A1C'); o = ''.join(HD['log'](a, 26 + (i % 4) * 9, 66 - (i // 4) * 15 - (i % 4) * 2, 176 - (i % 3) * 12, 62 - (i // 4) * 15 - (i % 4) * 4, 15, i) for i in range(n))
    o += rect(14, 70, 176, 13, w, 3) + line('M188 74L236 46', '#6E4630', 7)
    for x in (56, 146): o += circ(x, 98, 25, 'none', stroke='#2B1A16', sw=7) + circ(x, 98, 21, 'none', stroke='#A8844A', sw=2) + ''.join(line(f'M{x} 98L{x+21*HD["math"].cos(t):.1f} {98+21*HD["math"].sin(t):.1f}', '#8C5A3A', 3) for t in [k * .7854 for k in range(8)]) + circ(x, 98, 6, '#2B1A16')
    return o
def kurta(a):   # an old white kurta, pegged for tomorrow
    s = a.lin('#FFFFFF', '#E3E7EE'); return path('M62 8Q80 22 98 8L124 20L156 78L130 92L118 66L122 190Q80 198 38 190L42 66L30 92L4 78L36 20Z', s, stroke='#B9C2D0', sw=1.5) + path('M80 16V76', 'none', stroke='#B9C2D0', sw=1.5) + ''.join(circ(80, y, 2, '#8FA0B8') for y in (28, 42, 56, 70)) + path('M42 66L40 40M118 66L120 40M56 190L58 120M104 190L102 130', 'none', stroke='#CBD3DF', sw=1.5)
out('holika-dahan', HD, {'pyre': (260, 300, 130, 284, lambda a: HD['pyre'](a)), 'pyrelit': (260, 300, 130, 284, lambda a: HD['pyre'](a, True)), 'flameb': (360, 400, 0, 0, lambda a: flames(a, 0)), 'flamef': (360, 400, 0, 0, lambda a: flames(a, 1)), 'moon': (220, 220, 110, 110, lambda a: at(0, 0, HD['moon'](a, 100))), 'roofs': (640, 152, 0, 0, rooftops),
  'ear': (70, 210, 35, 200, lambda a: HD['barley'](a, 160, ('#B9CF6A', '#6E8E34'), 12)), 'eargold': (70, 210, 35, 200, lambda a: HD['barley'](a, 160, ('#F2CE84', '#A8682A'), 12)), 'badkulla': (40, 40, 20, 20, lambda a: HD['at'](0, 0, HD['badkulla'](a), s=2.4)),
  'raja': (190, 250, 0, 0, raja), 'holika': (200, 246, 0, 0, holika), 'odhni': (200, 246, 0, 0, odhni), 'bal': (80, 100, 0, 0, bal), 'cart1': (244, 128, 0, 0, lambda a: thela(a, 3)), 'cart2': (244, 128, 0, 0, lambda a: thela(a, 7)), 'cart3': (244, 128, 0, 0, lambda a: thela(a, 11)), 'kurta': (160, 200, 0, 0, kurta)})
