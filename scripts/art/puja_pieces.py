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
# ── Gudi Padwa ──
GP = load('gudi_padwa'); PEA, MAG, ZARI = GP['PEA'], GP['MAG'], GP['ZARI']
def pot(a): return at(40, 86, GP['kal'](a, 80)) + rect(24, 82, 32, 9, '#C3272B', 3) + line('M26 87H54', '#FFDD6B', 1.5)
def lezim(x, y, r): return at(x, y, path('M-19 0Q0 -17 19 0', 'none', stroke='#6A3214', sw=4, cap='round') + line('M-19 0H19', '#C9A24A', 1.5) + ''.join(circ(-14 + i * 5.6, 1, 2.4, '#F4C443', stroke='#8A5A12', sw=.6) for i in range(6)), r=r)
def nauvari(a, s, b):   # a woman in a nine-yard sari with a lezim; foot at (50,132), 100 x 140
    k = '#A8643A'; arm = lambda d: path(d, 'none', stroke=k, sw=6.5, cap='round', join='round')
    return path('M34 128C36 108 40 92 42 78H60C64 94 70 108 76 122L66 126C58 114 54 108 50 100C48 112 46 122 46 130Z', s) + path('M42 78H60L56 96Q50 100 45 96Z', GP['ZARI']) + path('M34 128l12 2M66 126l10 -4', 'none', stroke=GP['ZARI'], sw=3) + path('M46 130h-14v5h16zM66 125l12 -3 4 5 -14 5z', k) + path('M41 52H60L61 80H41Z', b) + path('M41 54L60 78L52 80L40 66Z', s) + arm('M43 55L28 44L30 24') + arm('M58 55L74 46L72 24') + lezim(51, 20, 0) + circ(51, 38, 10.5, k) + path('M40.500 38C40 25 62 25 61.500 38Q51 28 40.500 38Z'.replace('.500', '.5'), '#22120A') + circ(60, 34, 6, '#22120A') + ''.join(circ(60 + x, 34 + y, 2, '#FFF6E8') for x, y in ((-4, 5), (0, 6.5), (4, 5), (6.5, 1))) + path('M48 44q3 2 6 0', 'none', stroke='#5A2410', sw=1.3) + path('M51 32a2 2.5 0 0 1 0 4', 'none', stroke='#C3272B', sw=1.6)
def pheta(a, c, b):   # a man in dhoti and turban with a lezim
    k = '#8E5230'; arm = lambda d: path(d, 'none', stroke=k, sw=7, cap='round', join='round')
    return path('M36 86H64L74 120L64 126L52 102L44 130H32Z', '#FFF8EE') + path('M50 88L52 102L44 130', 'none', stroke=c, sw=2) + path('M32 129h13v6H28zM63 125l12 -5 5 5 -14 6z', '#4A2410') + path('M37 54H63L66 92H34Z', b) + path('M37 84L66 80V88L35 92Z', c) + arm('M39 57L24 46L28 26') + arm('M61 57L78 48L74 26') + lezim(51, 22, 0) + circ(50, 42, 10.5, k) + path('M38 38C36 26 64 24 63 38Q50 31 38 38Z', c) + path('M61 30C72 30 74 40 70 50L64 38Z', c) + path('M44 47q3 -2.500 6 0q3 -2.500 6 0'.replace('.500', '.5'), 'none', stroke='#1E0E06', sw=2.4)
def dhol(a, w, h1, c):   # barrel drum, laced, seen from the side with its skin to the front; w x h1
    m = a.lin('#5A1E12', c, '#5A1E12', a=0); n = 9; o = path(f'M8 26Q-4 {h1/2} 18 {h1-14}H{w-18}Q{w+4} {h1/2} {w-8} 26Z', m)
    o += path(''.join(f'M{14+i*(w-28)/n:.1f} 34L{22+(i+.5)*(w-44)/n:.1f} {h1-20}L{14+(i+1)*(w-28)/n:.1f} 34' for i in range(n)), 'none', stroke='#FFE7B8', sw=2) + path(f'M18 {h1-22}Q{w/2} {h1-6} {w-18} {h1-22}V{h1-10}Q{w/2} {h1+8} 18 {h1-10}Z', GP['ZARI'])
    return o + ell(w / 2, 25, w / 2 - 4, 22, '#C98B3A') + ell(w / 2, 23, w / 2 - 8, 19, a.rad('#FFFDF4', '#F3DFB8')) + ell(w / 2, 23, w * .17, 8, '#4A2410', o=.85)
def rickshaw(a):   # the black and yellow auto, from the front; 260 x 270, the board above the windscreen is left empty
    y = a.lin('#FFD84A', '#E8A80E'); bk = a.lin('#3A3A40', '#17171A')
    o = shadow(112, 10, .35).join(('<g transform="translate(130 262)">', '</g>')) + rect(22, 222, 24, 38, '#151517', 8) + rect(214, 222, 24, 38, '#151517', 8) + rect(120, 226, 20, 38, '#151517', 8)
    o += path('M40 42Q46 14 76 12H184Q214 14 220 42L238 150Q242 232 226 236H34Q18 232 22 150Z', bk) + path('M22 156Q18 232 34 238H226Q242 232 238 156Z', y) + path('M58 62H202Q210 62 212 72L220 146H40L48 72Q50 62 58 62Z', a.lin('#CFEFF6', '#8CC4D4')) + path('M58 62H112L84 146H40L48 72Q50 62 58 62Z', '#fff', o=.32) + path('M130 62V146', 'none', stroke='#17171A', sw=5) + rect(52, 26, 156, 32, '#FFF8E4', 5)
    o += path('M92 156H168Q178 200 162 238H98Q82 200 92 156Z', a.lin('#FFE57A', '#F2B71E'), stroke='#B47A08', sw=2) + circ(130, 186, 17, '#6A6A70') + circ(130, 186, 13.5, a.rad('#FFFDF0', '#D8E4E8')) + rect(96, 212, 68, 15, '#FFF8E4', 3) + ''.join(circ(x, 176, 8, '#FF9A1E', stroke='#7A4A08', sw=2) for x in (52, 208)) + path('M12 96h14M234 96h14', 'none', stroke='#17171A', sw=5) + ell(8, 100, 8, 13, '#2A2A30') + ell(252, 100, 8, 13, '#2A2A30')
    return o + path('M58 134Q130 158 202 134', 'none', stroke='#F08A14', sw=9, dash='1 9', cap='round') + path('M58 134Q130 158 202 134', 'none', stroke='#FFF6E8', sw=6, dash='1 26', cap='round')
def potli(a):   # curd hung in muslin; 200 x 260
    f = a.lin('#FFFFFF', '#F6EEE4', '#DCCFC0'); o = path('M92 0H108L112 62H88Z', '#EDE3D6') + path('M84 58C60 40 58 26 70 18C78 34 92 44 100 56C108 44 122 34 130 18C142 26 140 40 116 58Z', f, stroke='#CDBDAA', sw=1.5) + path('M86 62H114C124 88 178 108 180 166C182 220 140 248 100 254C60 248 18 220 20 166C22 108 76 88 86 62Z', f, stroke='#CDBDAA', sw=2)
    return o + rect(82, 54, 36, 12, '#C3272B', 5) + path('M92 68C74 100 44 120 42 164M108 68C126 100 156 120 158 164M97 68C90 104 76 124 76 158M103 68C110 104 124 124 124 158', 'none', stroke='#CDBDAA', sw=2, cap='round') + path('M36 196C50 228 76 240 100 243', 'none', stroke='#fff', sw=5, cap='round', o=.9)
def bowl(a):   # brass bowl, 200 x 90
    m = a.lin('#7A4E10', '#FFE08A', '#C98F2A', '#F4CE6A', '#7A4E10', a=0); return path('M10 20C14 66 60 84 100 84S186 66 190 20Z', m) + ell(100, 20, 90, 14, '#8A5A12') + ell(100, 21, 82, 10.5, '#F2F4DE') + path('M72 84h56l8 6H64z', m) + path('M22 34Q100 58 178 34', 'none', stroke='#7A4E10', sw=1.6, o=.7)
def dhota(a): return path('M4 20Q60 -8 116 20Q60 48 4 20Z', a.lin('#C98B5A', '#7A3E1C')) + path('M30 20Q60 8 90 20Q60 32 30 20Z', '#3A160E') + rect(44, 14, 32, 12, '#E8408A', 5) + line('M50 14v12M56 14v12M62 14v12M68 14v12', '#FFB0D0', 1.4) + ell(4, 20, 5, 4, '#F4C443') + ell(116, 20, 5, 4, '#F4C443')
out('gudi-padwa', GP, {'silk': (170, 310, 85, 14, lambda a: GP['silk'](a, 140, 280)), 'neem': (70, 118, 35, 6, lambda a: GP['neem_twig'](a, 96)), 'gathi': (90, 136, 45, 10, lambda a: GP['gathi'](a)), 'kalash': (80, 94, 0, 0, pot), 'haar': (80, 60, 40, 10, lambda a: GP['garland'](a, -28, 0, 28, 0, 36, 12, lambda i: marigold(a, 6.4, ('#FFC83A', '#F08A14', '#C9560C') if i % 3 else ('#FFF6DC', '#F4DDA6', '#D8B25E')))),
  'wada0': (170, 240, 21, 236, lambda a: GP['wada'](a, 0, 128, 190, '#C9748A', '#6A2A5A', 0, False)), 'wada1': (180, 280, 20, 276, lambda a: GP['wada'](a, 0, 140, 230, '#B9628A', '#5A2350', 1, False)), 'wada2': (150, 200, 24, 196, lambda a: GP['wada'](a, 0, 102, 150, '#E09A92', '#8A3F62', 2, False)),
  'mini': (50, 110, 25, 24, lambda a: line('M0 -10V84', '#C9A24A', 3.5) + at(0, 0, GP['silk'](a, 140, 280), s=.23) + at(0, 2, GP['kal'](a, 21))), 'border': (460, 56, 0, 4, lambda a: GP['border_h'](a, 460, 44)), 'mor': (60, 60, 26, 32, lambda a: GP['mor'](a, 1.1)), 'nauvari1': (100, 140, 0, 0, lambda a: nauvari(a, '#C2186B', '#0C7A78')), 'nauvari2': (100, 140, 0, 0, lambda a: nauvari(a, '#2F8A4A', '#F08A14')), 'pheta1': (100, 140, 0, 0, lambda a: pheta(a, '#F08A14', '#FFFDF6')), 'pheta2': (100, 140, 0, 0, lambda a: pheta(a, '#C2186B', '#FFE9A8')),
  'dhol': (190, 200, 0, 0, lambda a: dhol(a, 190, 192, '#C2186B')), 'tasha': (150, 104, 0, 0, lambda a: dhol(a, 150, 96, '#C98F2A')), 'rickshaw': (260, 276, 0, 0, rickshaw), 'potli': (200, 260, 0, 0, potli), 'bowl': (200, 92, 0, 0, bowl), 'dhota': (120, 40, 0, 0, dhota)})
# ── Ugadi ──
UG = load('ugadi'); at, leaf = UG['at'], UG['leaf']; RO, CHK, TUR = '#8C3522', '#FFF6E6', '#F2C53A'
def koel(a, open_=False):   # the koel on nothing, looking left; 200 x 150
    b = a.lin('#2E3A5A', '#141826', '#0A0C14'); o = path('M150 92L196 128L184 134L132 108Z', '#0D101A') + path('M46 46C56 26 86 26 96 46C120 54 146 78 152 98C132 118 92 116 72 98C58 86 50 72 46 46Z', b) + path('M84 60C112 62 134 80 146 100C122 108 96 100 84 82Z', '#3D4E78', o=.75) + path('M92 72Q116 78 134 98M88 82Q106 90 122 102', 'none', stroke='#6E82B0', sw=1.6, o=.8)
    o += (path('M50 42L20 32L48 50Z', '#C9D3A8') + path('M50 52L26 58L52 60Z', '#A9B884') + path('M50 48L30 45L51 55Z', '#B5372B')) if open_ else path('M50 42L18 50L50 58Z', '#C9D3A8') + line('M20 50H50', '#6E7A52', 1.4)
    return o + circ(63, 45, 7, '#D8301F') + circ(63, 45, 3.4, '#14060A') + circ(61.5, 43.5, 1.2, '#fff') + path('M88 108v18M104 110v16', 'none', stroke='#6E7A52', sw=4, cap='round') + path('M80 127h16M96 127h16', 'none', stroke='#6E7A52', sw=4, cap='round')
def mamidi(a, ripe=False):   # a whole mango on its stalk; 160 x 200, stalk at (80,4)
    f = a.rad('#FFE98A', '#F9B62A', '#DE7A14', cx=.36, cy=.34, r=.85) if ripe else a.rad('#C4E270', '#6BA53A', '#37701F', cx=.36, cy=.34, r=.85)
    o = line('M80 0C82 14 78 22 80 34', '#6B4A22', 6) + path('M80 30C128 24 158 66 150 116C144 162 110 196 72 194C32 190 6 152 12 110C16 64 40 34 80 30Z', f) + (path('M118 40C146 60 156 96 146 130C142 96 136 66 118 40Z', '#E8542A', o=.45) if ripe else '')
    return o + path('M34 78C40 60 52 50 64 46', 'none', stroke='#fff', sw=9, cap='round', o=.5) + ''.join(circ(80 + 50 * math.cos(i * 2.4) * (i / 26) ** .5, 116 + 62 * math.sin(i * 2.4) * (i / 26) ** .5, 1.4, '#fff', o=.4) for i in range(26))
math = UG['math']
def bough(a):   # a mango bough from the right; 400 x 210
    b = a.lin('#7A4E2A', '#3F2412'); o = path('M400 38C330 44 270 66 196 70C150 72 90 92 30 116L26 108C84 82 144 60 194 58C262 54 330 28 400 18Z', b); r = random.Random(6)
    for i in range(52): x = r.uniform(14, 396); y = 108 - (x - 30) * .21 + r.uniform(-14, 12); o += at(x, y, leaf(r.uniform(46, 70), 10, *(('#5FA63C', '#2F7428'), ('#4A8A2E', '#24601E'), ('#8CBF45', '#4A8A2E'))[i % 3]), r=r.uniform(100, 260))
    return o
random = UG['random']
def tier(a, top=False):   # one brass tiffin tier, 300 x 96
    m = a.lin('#6B430C', '#FCE39A', '#C08A2A', '#F6D675', '#7A4C0E', a=0); return path('M10 14H290V74Q290 88 274 88H26Q10 88 10 74Z', m) + rect(4, 6, 292, 14, m, 7) + path('M12 64Q150 78 288 64', 'none', stroke='#6B430C', sw=1.6, o=.55) + path('M12 34H288', 'none', stroke='#FFF3C4', sw=1.4, o=.6) + ''.join(at(30 + i * 30, 49, ring(6, 0, petal(8, 3, '#8A5A12'))) for i in range(9))
def lid(a):   # its lid and handle; 340 x 130, foot at y=126
    m = a.lin('#6B430C', '#FCE39A', '#C08A2A', '#F6D675', '#7A4C0E', a=0); return path('M24 126V60Q24 14 90 14H250Q316 14 316 60V126', 'none', stroke=m, sw=12) + path('M34 116Q40 76 170 72Q300 76 306 116Z', m) + rect(26, 110, 288, 16, m, 7) + rect(150, 58, 40, 18, m, 6) + rect(120, 4, 100, 20, '#6B3A1C', 10) + path('M70 100Q170 80 270 100', 'none', stroke='#FFF3C4', sw=2, o=.7)
def cycle(a):   # a bicycle with a basket of mangoes; 260 x 190
    k = '#1E2A2A'; o = ''
    for x in (56, 200): o += circ(x, 138, 44, 'none', stroke=k, sw=6) + circ(x, 138, 39, 'none', stroke='#C9D3D3', sw=2) + ''.join(line(f'M{x} 138L{x+40*math.cos(t):.1f} {138+40*math.sin(t):.1f}', '#8A9A9A', 1.2) for t in [q * .5236 for q in range(12)]) + circ(x, 138, 6, k)
    o += path('M56 138L98 78H172L128 138H56L88 62M172 78L128 138M200 138L170 62', 'none', stroke='#2F6B1F', sw=7, join='round', cap='round') + path('M170 62V50H188Q196 50 194 58', 'none', stroke=k, sw=6, cap='round') + path('M70 58H106Q112 58 108 66L78 68Z', k) + circ(128, 138, 11, 'none', stroke=k, sw=4) + line('M128 138l14 12M136 152h14', k, 4)
    o += ''.join(at(16 + x, y, at(0, 0, mamidi(a, True), s=.155)) for x, y in ((2, 30), (22, 26), (42, 30), (12, 14), (32, 12))) + path('M8 56H74L66 96H16Z', a.lin('#D9A860', '#8A5A2A')) + ''.join(line(f'M{12+i*3} {64+i*9}H{70-i*3}', '#6B3F16', 1.6) for i in range(4)) + line('M41 96V112L56 138', k, 4)
    return o
def dish(a, f): return circ(45, 47, 40, '#240803', o=.4) + circ(45, 44, 40, a.lin('#8A5A12', '#FCE39A', '#A8741E', a=40)) + circ(45, 44, 34, a.rad('#6B430C', '#8E6420')) + (at(45, 44, f(a, 28)) if f else '')
def powder(c, d): return lambda a, r: circ(0, 0, r, a.rad(c, d, cx=.4, cy=.35)) + ell(-r * .2, -r * .25, r * .45, r * .25, '#fff', o=.18)
def seeds(c, d): return lambda a, r: circ(0, 0, r, d) + ''.join(ell(r * .9 * math.sqrt((i + .5) / 70) * math.cos(i * 2.4), r * .9 * math.sqrt((i + .5) / 70) * math.sin(i * 2.4), 2.6, 1.9, c, t='') for i in range(70))
out('ugadi', UG, {'koel': (200, 150, 0, 8, koel), 'koelo': (200, 150, 0, 8, lambda a: koel(a, True)), 'mango': (160, 200, 0, 0, mamidi), 'mangor': (160, 200, 0, 0, lambda a: mamidi(a, True)), 'bough': (400, 210, 0, 0, bough), 'leaf': (34, 84, 17, 6, lambda a: leaf(-72, 14, '#5FA63C', '#2F7428') + line('M0 4V62', '#C9E88A', 1)), 'gold': (30, 30, 15, 15, lambda a: marigold(a, 14, ('#FFE45C', '#F2B81E', '#C98A0C'))),
  'tier': (300, 96, 0, 0, tier), 'lid': (340, 130, 0, 0, lid), 'cycle': (260, 190, 0, 0, cycle), 'muggu': (300, 300, 150, 150, lambda a: UG['muggu'](a, 132)), 'pachadi': (240, 240, 120, 114, lambda a: UG['bowl'](a, 108) + UG['pachadi'](a, 93)), 'bowlb': (240, 240, 120, 114, lambda a: UG['bowl'](a, 108)), 'spoon': (60, 250, 30, 172, lambda a: UG['spoon'](a)),
  **{f't{i}': (90, 92, 45, 46, (lambda f: lambda a: UG['donne'](a, 38) + f(a, 25))(f)) for i, f in enumerate((UG['neem'], UG['jaggery'], UG['raw_mango'], UG['tamarind'], UG['salt'], UG['chilli']))},
  **{f'd{i}': (90, 90, 0, 0, (lambda f: lambda a: dish(a, f))(f)) for i, f in enumerate((powder('#FFC928', '#E09A0A'), powder('#E8432E', '#A3171B'), seeds('#3A2A24', '#1E1210'), seeds('#F2D27A', '#C98F2A')))}})
