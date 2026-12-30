"""Loose pieces for Purna (purna-kalash-puja-001): a white conch with a copper mouth, a banana plant for the side of the altar, and a betel leaf. All original. Run: python3 -I scripts/art/purna_naad_pieces.py"""
import os, math
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tulsi_aangan_pieces.py')).read(); exec(src[:src.index('# the vrindavan, without')].replace('__file__', repr(os.path.abspath(__file__))))
Q = T + 'purna-kalash-puja-001/assets/'
# the conch as it is blown: copper mouthpiece on the spire, a round body, a long tapering tail
o = p('M44 78Q52 44 78 36Q92 12 128 10Q206 4 262 62Q300 100 350 128Q364 138 350 146Q290 150 246 160Q176 190 112 170Q82 164 72 136Q46 118 44 78Z', 'url(#sh)', '#B98A62', 3)
o += p('M132 132Q176 86 246 96Q300 112 346 137Q290 140 244 152Q184 178 140 160Q118 148 132 132Z', 'url(#mu)', '#C98A6A', 2.4) + p('M160 142Q196 116 244 116Q286 122 322 137Q276 134 240 142Q196 160 164 154Q152 150 160 142Z', '#8E3E2E', x='opacity=".66"')
o += ''.join(p(d, s='#C9A27E', w=2.6, x='opacity=".85"') for d in ('M78 36Q104 70 72 136', 'M62 48Q84 76 58 118', 'M128 10Q170 50 126 126', 'M96 26Q132 62 98 150')) + ''.join(p(f'M{x} {y}Q{x+34} {y+18} {x+44} {y+q}', s='#E4C6A4', w=2) for x, y, q in ((160, 14, 58), (196, 24, 56), (228, 42, 44)))
o += p('M104 32Q150 16 200 38', s='#fff', w=8, x='opacity=".85"') + p('M6 72L46 62L52 98L12 104Q2 90 6 72Z', 'url(#cu)', '#7A3A14', 2.4) + ''.join(p(f'M{16+i*11} {71-i*2.6:.0f}l5 32', s='#7A3A14', w=1.8) for i in range(3))
put(Q, 'shankh', '0 0 364 188', o, lin('sh', '#FFFDF6', '#F6E9D6', '#DDBE9E') + lin('mu', '#FBD9C4', '#E8A488', '#C97A5E') + lin('cu', '#F0B07A', '#B4572A', '#7A3414', v=0))
# a young banana plant, leaves to the right of its stem
def patta(x, y, r, l, w, c='#4E9A34', d='#2E7026'):
    s = f'M0 0C{w} {-l*.18} {w*1.1} {-l*.7} 0 {-l}C{-w*1.1} {-l*.7} {-w} {-l*.18} 0 0Z'
    return f'<g transform="translate({x} {y}) rotate({r})">' + p(s, c) + p(f'M0 0C{w} {-l*.18} {w*1.1} {-l*.7} 0 {-l}Z', d, x='opacity=".55"') + ''.join(p(f'M0 {-l*k:.0f}Q{w*.4:.0f} {-l*(k+.05):.0f} {w*(3.2*k*(1-k)*.92):.0f} {-l*(k+.1):.0f}M0 {-l*k:.0f}Q{-w*.4:.0f} {-l*(k+.05):.0f} {-w*(3.2*k*(1-k)*.92):.0f} {-l*(k+.1):.0f}', s='#8CC45A', w=1.2, x='opacity=".6"') for k in (.14, .26, .38, .5, .62, .74)) + p(f'M0 0V{-l*.97:.0f}', s='#CFE68A', w=3.4) + '</g>'
b = patta(70, 190, -64, 150, 30, '#3E8A2E') + patta(74, 176, 74, 176, 34, '#3E8A2E') + patta(72, 180, -30, 176, 32) + patta(74, 170, 40, 190, 34) + p('M56 520Q60 340 62 176H84Q88 340 92 520Z', 'url(#st)') + p('M70 520Q72 340 74 190', s='#E6F0B0', w=3, x='opacity=".7"') + patta(73, 186, 4, 180, 30, '#6FB440', '#3E8A2E')
put(Q, 'kela', '-110 -20 380 540', b, lin('st', '#6FA03A', '#CFE08A', '#7FA83E', v=0))
# a betel leaf, tip down
o = p('M150 300C120 262 18 214 14 120C12 60 62 22 104 26C130 28 144 44 150 60C156 44 170 28 196 26C238 22 288 60 286 120C282 214 180 262 150 300Z', 'url(#pn)', '#1E5A1A', 3) + p('M150 60V286', s='#BFE08A', w=4) + ''.join(p(f'M150 {y}C{150+s*30} {y-14} {150+s*q*.7} {y-30} {150+s*q} {y-z}', s='#BFE08A', w=2.2, x='opacity=".75"') for y, q, z in ((92, 92, 34), (124, 118, 14), (160, 122, 4), (200, 92, 6), (238, 54, 4)) for s in (-1, 1)) + p('M46 92Q60 50 104 44', s='#fff', w=9, x='opacity=".28"') + p('M150 62Q146 30 160 6', s='#4E8A2E', w=8)
put(Q, 'paan', '0 0 300 306', o, lin('pn', '#5AA63A', '#2E7A26', '#1E5E1C'))
c = open(Q + 'coconut.svg').read(); open(Q + 'p-shrifal.svg', 'w').write(c)
