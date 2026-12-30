"""Loose pieces for Tulsi (tulsi-puja-001) and Aangan (aangan-kolam-puja-001): the vrindavan on its own, the plant, a copper lota, a lit diya, a palm squirrel;
the kolam as clean lines, fallen leaves, a brass kuthuvilakku and a house sparrow. All original, drawn here. Run: python3 -I scripts/art/tulsi_aangan_pieces.py"""
import json, os, re
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/engine/templates/')
A, K = T + 'tulsi-puja-001/assets/', T + 'aangan-kolam-puja-001/assets/'
def put(d, n, box, body, defs=''): open(f'{d}p-{n}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}" width="{float(box.split()[2]):g}" height="{float(box.split()[3]):g}"><defs>{defs}</defs>{body}</svg>\n')
def lin(i, *c, v=1): return f'<linearGradient id="{i}" x1="0" y1="0" x2="{0 if v else 1}" y2="{1 if v else 0}">' + ''.join(f'<stop offset="{j/(len(c)-1):.2f}" stop-color="{q}"/>' for j, q in enumerate(c)) + '</linearGradient>'
def rad(i, *c, at='cx=".38" cy=".3" r=".8"'): return f'<radialGradient id="{i}" {at}>' + ''.join(f'<stop offset="{j/(len(c)-1):.2f}" stop-color="{q}"/>' for j, q in enumerate(c)) + '</radialGradient>'
def p(d, f='none', s=None, w=0, x=''): return f'<path d="{d}" fill="{f}"' + (f' stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if s else '') + f' {x}/>'
def e(x, y, a, b, f, r=0): return f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}"' + (f' transform="rotate({r} {x} {y})"' if r else '') + '/>'
GLOW = '<radialGradient id="gl"><stop offset="0" stop-color="#FFE7A6" stop-opacity=".9"/><stop offset=".5" stop-color="#F5A524" stop-opacity=".28"/><stop offset="1" stop-color="#F5A524" stop-opacity="0"/></radialGradient>'
def flame(x, y, s=1): return f'<g transform="translate({x} {y}) scale({s})"><circle cy="-14" r="40" fill="url(#gl)"/>' + p('M0 4Q-13 -8 -5 -23Q0 -33 0 -44Q8 -28 8 -18Q13 -5 0 4Z', '#FFAE2B') + p('M0 1Q-6 -7 -2 -17Q1 -24 1 -30Q5 -18 5 -11Q7 -3 0 1Z', '#FFF3BF') + '</g>'

# the vrindavan, without wall or floor; a painted sprig on its face
c = open(A + 'courtyard.svg').read(); d = c[c.index('<defs>') + 6:c.index('</defs>')]; c = c[c.index("<ellipse cx='200' cy='562' rx='112'"):-6]
leaf = lambda x, y, r, s=1, f='#2F6A30': f'<g transform="translate({x} {y}) rotate({r}) scale({s})">' + p('M0 0C-9 -8 -9 -22 0 -32C9 -22 9 -8 0 0Z', f) + p('M0 -3V-26', s='#CFE4B0', w=1.2) + '</g>'
sprig = p('M200 468V404', s='#7A4A24', w=2.6) + leaf(200, 412, 0, .95) + ''.join(leaf(200, y, a * 58, .92) + leaf(200, y, -a * 58, .92) for y, a in ((422, 1), (440, 1.1), (457, 1.25))) + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="#D6342A"/>' for x, y in ((158, 400), (242, 400), (158, 452), (242, 452), (150, 426), (250, 426)))
put(A, 'vrinda', '84 296 232 270', c + sprig, d)
s = open(A + 'plant.svg').read(); put(A, 'paudha', '138 176 118 174', s[s.index('</defs>') + 7:-6])
s = open(A + 'lota.svg').read(); L = s[s.index('<path', s.index('</defs>')):s.rindex('</g>')]; put(A, 'lota', '-28 -40 56 70', L, s[s.index('<defs>') + 6:s.index('</defs>')].replace("id='cu'", "id='cul'")); q = open(A + 'p-lota.svg').read().replace('url(#cu)', 'url(#cul)'); open(A + 'p-lota.svg', 'w').write(q)
put(A, 'diya', '0 0 90 96', p('M8 60Q45 104 82 60Q72 54 62 53H28Q16 54 8 60Z', 'url(#bd)') + p('M14 60Q45 72 76 60', s='#F0C27A', w=3) + e(45, 57, 28, 5, '#5A2410') + flame(45, 55, 1.05), lin('bd', '#D0703C', '#7E3518') + GLOW)
# the three-striped palm squirrel, going right; feet at y=86
put(A, 'gilhari', '0 0 130 92', p('M34 70C10 72 2 44 14 26C20 14 38 12 40 26C42 38 28 40 32 54Z', 'url(#sq)') + p('M12 48Q10 32 22 22M20 58Q14 40 28 26', s='#E9D8BC', w=1.6)
  + p('M30 78C28 52 50 44 72 50C84 40 98 34 108 42C120 46 124 56 116 60C106 64 98 64 94 70C92 80 84 84 74 84H44C36 84 30 84 30 78Z', 'url(#sq)') + p('M38 62Q58 48 84 54M36 69Q58 56 86 61M38 76Q58 65 82 69', s='#F6E8CC', w=3.2) + p('M48 84l-10 3h14ZM82 82l12 4H78Z', '#6A4A2C') + p('M96 40C92 30 100 28 103 38Z', '#8A6238') + e(109, 49, 2.8, 3.1, '#1E120A') + e(110, 48, .9, .9, '#fff') + e(119, 54, 2.2, 1.8, '#3A2214') + p('M98 62Q106 70 100 74', s='#8A6238', w=4) + e(103, 73, 4.5, 6, '#7A4A20', 20), lin('sq', '#A57E50', '#6E4E2E'))

# ── Aangan ──
J = json.load(open(K + 'kolam-main.json')); dots = J['dots']
put(K, 'kolam', '160 160 680 680', '<g transform="rotate(45 500 500)">' + p(J['d'], s='#FFFBEF', w=9) + ''.join(f'<circle cx="{x}" cy="{y}" r="10" fill="#FFFBEF"/>' for x, y in dots) + '</g>')
def dry(c1, c2, v): return p('M50 118C14 96 6 52 50 6C94 52 86 96 50 118Z', 'url(#dl)') + p('M50 132V22', s=v, w=2.4) + ''.join(p(f'M50 {y}Q{50-w*.6} {y-6} {50-w} {y-15}M50 {y}Q{50+w*.6} {y-6} {50+w} {y-15}', s=v, w=1.3) for y, w in ((100, 24), (82, 29), (64, 28), (46, 21))), lin('dl', c1, c2)
for n, a in enumerate((('#D98A2E', '#A4521A', '#6A3010'), ('#B4662A', '#7A3A16', '#4E2410'), ('#C9A23A', '#94701E', '#5E460E'))): b, g = dry(*a); put(K, f'patta{n+1}', '0 0 100 136', b, g)
br = lin('br', '#7A5010', '#F6D47A', '#C08A26', '#6A430C', v=0)
def dish(y, r, h=11): return p(f'M{60-r} {y}Q60 {y+h*2} {60+r} {y}Z', 'url(#br)') + e(60, y, r, r * .16, '#8E6420') + e(60, y, r * .82, r * .11, '#4E320A')
put(K, 'vilakku', '0 0 120 330', e(60, 318, 46, 8, '#3A1208') + p('M14 314Q18 296 60 292Q102 296 106 314Q60 326 14 314Z', 'url(#br)') + p('M50 296Q58 284 54 268H66Q62 284 70 296Z', 'url(#br)') + ''.join(p(f'M{54-w} {y}H{66+w}V{y+7}H{54-w}Z', 'url(#br)') for y, w in ((262, 5), (228, 3), (192, 5), (156, 3), (122, 5))) + p('M55 268V110H65V268Z', 'url(#br)') + dish(104, 44, 14) + p('M56 100V64H64V100Z', 'url(#br)') + p('M60 66C48 58 50 44 60 30C70 44 72 58 60 66Z', 'url(#br)') + ''.join(flame(x, y, .62) for x, y in ((20, 100), (40, 106), (60, 109), (80, 106), (100, 100))), br + GLOW)
# a cock sparrow, looking left; feet at y=92. 'daana' is the same bird bent to the grain
bird = lambda: p('M96 62L138 78L134 88L92 80Z', '#4A3222') + p('M28 40C34 22 62 22 76 40C94 48 106 62 102 74C92 90 58 92 42 78C30 68 24 56 28 40Z', '#C9B69A') + p('M58 44C78 40 100 56 112 76C94 82 70 78 60 64Z', '#8A4E26') + p('M66 54L100 72M64 62L94 76M74 50L106 72', s='#3A2214', w=2.6) + p('M70 60Q80 70 92 76', s='#F2E6CE', w=3.4) + p('M24 42C22 22 46 14 58 28C64 36 62 46 56 50L40 52C30 52 24 48 24 42Z', '#8E8276') + p('M44 22C60 22 68 36 60 52Q54 42 46 38Z', '#7A3E1C') + p('M26 46Q34 46 40 52Q48 62 40 70Q28 62 26 46Z', '#231610') + e(48, 50, 8, 6, '#F4EBDA') + p('M25 36L10 41L25 46Z', '#2A1E18') + e(35, 36, 2.6, 2.8, '#120A06') + e(34, 35, .8, .8, '#fff')
legs = p('M62 84V94M62 94l-8 2M62 94l7 1M76 84V94M76 94l-8 2M76 94l7 1', s='#8A5A3A', w=2.4)
put(K, 'gauraiya', '0 0 142 100', legs + bird()); put(K, 'daana', '0 0 142 104', legs + f'<g transform="rotate(-24 74 78)">{bird()}</g>')
