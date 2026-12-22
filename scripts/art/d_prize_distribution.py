"""Prize distribution (prize-distribution-001): a dim school stage, three awards on plinths, each lit by its own spotlight."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/prize-distribution-001/assets/')
FONT = 'font-family="Figtree,Arial,Helvetica,sans-serif" font-weight="700"'
def txt(x, y, s, size, c, sp=1, ex=''): return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" letter-spacing="{sp}" text-anchor="middle" fill="{c}" {ex}>{s}</text>'
def pal(a, lit):   # metal, dark metal, light, wood, silver, outline
    if lit: return dict(m=a.lin('#A66A12', '#FFE58F', '#F3BE3E', '#B97A18', a=0), d='#9A5F10', h='#FFF6CF', w=a.lin('#B5562F', '#7A2C1A', a=60), s=a.lin('#FFFFFF', '#C9D3E8', '#8E9CBC', a=50), b=a.lin('#2A2F55', '#12163A'), p='#FFFDF6', st='#FFFFFF')
    return dict(m=a.lin('#1B2F78', '#3D59B4', '#2A4394', '#182A6C', a=0), d='#14235C', h='#5C77CF', w=a.lin('#24397F', '#182862', a=60), s=a.lin('#4862B4', '#30479A', '#24397F', a=50), b=a.lin('#152358', '#0E1A47'), p='#3A53A6', st='#4A65BC')
def cup(p, h=190):   # tall house cup with a lid, stands on (0,0)
    k = h / 190; o = rect(-40, -20, 80, 20, p['b'], 3) + rect(-32, -30, 64, 11, p['m'], 3) + path('M-26 -30Q-7 -36 -7 -58H7Q7 -36 26 -30Z', p['m']) + ell(0, -60, 13, 5, p['m']) + ell(0, -61, 13, 3, p['d'], o=.35)
    for s in (-1, 1): o += line(f'M{s*44} -138C{s*82} -146 {s*78} -92 {s*24} -82', p['m'], 7) + line(f'M{s*44} -138C{s*82} -146 {s*78} -92 {s*24} -82', p['d'], 1.2, o=.5) + circ(s * 66, -127, 4.5, p['m'])
    o += path('M-48 -146H48C48 -104 34 -74 0 -64C-34 -74 -48 -104 -48 -146Z', p['m']) + path('M-39 -140C-38 -108 -29 -88 -15 -78C-27 -98 -31 -118 -31 -140Z', p['h'], o=.7) + path('M48 -118C44 -96 34 -78 8 -67C28 -84 36 -100 38 -118Z', p['d'], o=.35)
    o += rect(-52, -152, 104, 9, p['m'], 4) + rect(-52, -146, 104, 3, p['d'], 1, o=.4) + path('M-44 -152C-40 -172 -20 -176 0 -177C20 -176 40 -172 44 -152Z', p['m']) + path('M-34 -154C-30 -168 -18 -172 -8 -173C-18 -168 -22 -162 -23 -154Z', p['h'], o=.6) + at(0, -186, star5(13, p['m'])) + at(0, -186, star5(6, p['h'], .8))
    return f'<g transform="scale({k:.3f})">{o}{at(0, -112, star5(20, p["d"], .5))}{at(0, -113.5, star5(19, p["st"], .95))}</g>'
def shield(p, h=150):   # the rolling shield: polished wood, a silver centre and small winners' plates round it
    s0 = 'M0 -146C16 -134 40 -132 54 -136C58 -92 52 -46 0 -14C-52 -46 -58 -92 -54 -136C-40 -132 -16 -134 0 -146Z'
    plates = ''.join(at(x, y, path('M-9 -8H9V2Q9 9 0 12Q-9 9 -9 2Z', p['s']) + line('M-5 -3H5M-5 1H5', p['d'], 1, o=.6)) for x, y in ((-38, -114), (38, -114), (-40, -82), (40, -82), (-30, -53), (30, -53), (0, -35)))
    return f'<g transform="scale({h/150:.3f})">' + path('M-34 0L-20 -46H20L34 0Z', p['b']) + rect(-42, -9, 84, 9, p['b'], 3) + path(s0, p['w'], stroke=p['m'], sw=4, join='round') + plates + path('M-22 -122Q0 -130 22 -122V-90Q22 -66 0 -54Q-22 -66 -22 -90Z', p['s'], stroke=p['m'], sw=2) + path('M-16 -117Q-6 -121 -2 -121V-66Q-16 -76 -16 -90Z', '#fff', o=.25) + at(0, -94, star5(15, p['m'])) + '</g>'
def bookprize(p, h=150):   # an open metal book with a star: the prize for studies
    o = rect(-34, -18, 68, 18, p['b'], 3) + rect(-26, -27, 52, 10, p['m'], 3) + path('M-20 -27Q-6 -34 -6 -62H6Q6 -34 20 -27Z', p['m'])
    o += path('M0 -58C-14 -72 -38 -76 -56 -72V-116C-38 -120 -14 -116 0 -102C14 -116 38 -120 56 -116V-72C38 -76 14 -72 0 -58Z', p['m'], stroke=p['d'], sw=1.4, join='round') + path('M0 -64C-14 -78 -36 -81 -50 -78V-120C-36 -124 -14 -120 0 -106C14 -120 36 -124 50 -120V-78C36 -81 14 -78 0 -64Z', p['p'], stroke=p['d'], sw=1)
    o += line('M0 -106V-64', p['d'], 1.2) + ''.join(line(f'M{s*8} {-103+i*9}Q{s*26} {-113+i*9} {s*43} {-112+i*9}', p['d'], 1.5, o=.45) for s in (-1, 1) for i in range(4))
    return f'<g transform="scale({h/150:.3f})">{o}{at(0, -136, star5(17, p["d"], .5))}{at(0, -137.5, star5(16.5, p["m"]))}{at(-1, -138, star5(8, p["h"], .7))}</g>'
def laurel(c, r=92):
    lf = path('M0 0C-7 -5 -8 -15 0 -24C8 -15 7 -5 0 0Z', c); return ''.join(at(*pt(r, 90 + s * (14 + i * 14.5)), at(0, 0, lf, r=s * (100 + i * 14.5) + (180 if s < 0 else 180)) + at(0, 0, lf, r=s * (60 + i * 14.5) + 180, s=.85)) for s in (-1, 1) for i in range(10))
def drape(a, w, h, cs, n=11):
    f = a.lin(*cs, a=0); return ''.join(rect(i * w / n, 0, w / n + .5, h, f) for i in range(n))
def lantern(a):   # stage light hanging from the bar, (0,0) at the clamp
    return rect(-3, -4, 6, 14, '#0B143A') + path('M-15 10Q-15 2 0 2Q15 2 15 10', 'none', stroke='#0B143A', sw=3) + path('M-10 6H10L15 32H-15Z', a.lin('#2C3E86', '#0F1B4C', a=0)) + rect(-17, 31, 34, 6, '#0B143A', 2) + g('pz-lens', ell(0, 37, 14, 4.5, '#FFF7D6'))
def pupil(a, girl, c='#1B1430'):   # a child seen from behind, watching the stage; sits on (0,0)
    o = path('M-46 60V40C-46 4 -26 -8 0 -8C26 -8 46 4 46 40V60Z', a.lin('#F4F7FF', '#B9C8F0')) + rect(-9, -20, 18, 18, '#8C5638') + path('M-16 -8Q0 4 16 -8L13 -13Q0 -5 -13 -13Z', '#fff')
    if not girl: return o + ell(-25, -38, 4, 7, '#9A6242') + ell(25, -38, 4, 7, '#9A6242') + path('M-25 -36C-27 -72 27 -72 25 -36C25 -22 15 -15 0 -15C-15 -15 -25 -22 -25 -36Z', c)
    return o + ell(-25, -38, 4, 7, '#9A6242') + ell(25, -38, 4, 7, '#9A6242') + path('M-25 -36C-27 -72 27 -72 25 -36C25 -22 15 -15 0 -15C-15 -15 -25 -22 -25 -36Z', c) + line('M0 -62V-17', '#4a3a68', 1.2) + ''.join(''.join(ell(s * (24 + i * 1.6), -20 + i * 9, 6.4 - i * .3, 6, c) for i in range(4)) + path(f'M{s*30} 14l-9 -6v12zM{s*30} 14l9 -6v12z', '#E23B4E') + circ(s * 30, 14, 3, '#B81F36') for s in (-1, 1))
def plinth(a, x, y, w, h, label):
    return rect(x - w / 2, y, w, h, a.lin('#FFFFFF', '#DCE6FF', '#A9BCEE', a=0)) + rect(x - w / 2 - 5, y - 8, w + 10, 10, a.lin('#FFFFFF', '#C6D4FA', a=0), 2) + rect(x - w / 2, y + 2, w, 4, '#1A2C74', o=.18) + rect(x - 38, y + 24, 76, 20, a.lin('#FBE08A', '#D79C29'), 3) + txt(x, y + 38, label, 10, '#3A2503', 1.1)
def certificate(a, w=190, h=134):
    o = rect(-w/2, -h/2, w, h, '#fff', 3) + rect(-w/2 + 7, -h/2 + 7, w - 14, h - 14, 'none', 2, stroke='#1F3FBF', sw=3) + rect(-w/2 + 12, -h/2 + 12, w - 24, h - 24, 'none', 1, stroke='#8FA6F0', sw=1)
    o += ''.join(at(sx * (w/2 - 9), sy * (h/2 - 9), circ(0, 0, 8, '#1F3FBF') + ring(6, 0, petal(7, 2.6, '#fff'))) for sx in (-1, 1) for sy in (-1, 1))
    o += txt(0, -h/2 + 36, 'CERTIFICATE', 15, '#14286F', 2.4) + txt(0, -h/2 + 49, 'OF MERIT', 8, '#46557F', 2.4) + line(f'M-52 -4H52', '#46557F', 1.2) + line('M-62 12H62M-62 21H62M-40 30H40', '#C3CEEE', 2) + line(f'M-66 48q8 -9 13 -2t12 -1 14 -1', '#1F3FBF', 1.5)
    return o + at(56, 38, path('M-9 8L-14 32L-4 26L2 32L4 10ZM9 8L15 31L6 27L1 32L-2 10Z', '#D8273F') + ring(16, 14, circ(0, 0, 4, '#F3BE3E')) + circ(0, 0, 14, '#F3BE3E') + circ(0, 0, 10.5, '#FFE58F') + star5(7, '#B97A18'))
def scene():
    a = Art(400, 820); H = 700
    a.add(drape(a, 400, H, ('#0C1A52', '#1B3184', '#122468', '#0A1647')))
    a.add(g('pz-house', drape(a, 400, H, ('#1C3DB4', '#3E67EA', '#2A50CF', '#1935A2')), at(200, 470, glow(a, 330, '#BFD3FF', .7))))
    a.add(rect(0, 0, 400, 250, a.lin(('#0A1647', 0, .75), ('#0A1647', .55, .4), ('#0A1647', 1, 0))))
    a.add(rect(0, 640, 400, 180, a.lin('#5B7BE0', '#23409F', '#13256B')), *(line(f'M{200+(x-200)*.55} 640L{x*1.9-180} 820', '#fff', 1, o=.13) for x in range(-60, 480, 40)), rect(0, 640, 400, 3, '#A9BEFF', o=.6))
    a.add(rect(-4, 240, 408, 6, '#0B143A'), rect(-4, 254, 408, 4, '#0B143A'), line('M0 256' + ''.join(f'L{x} {243 if i%2 else 256}' for i, x in enumerate(range(0, 420, 14))), '#0B143A', 2))
    a.add(g('pz-wreath', at(200, 466, laurel('#FFE08A'))))
    for i, (x, y, w, h, lab, fn) in enumerate(((74, 604, 104, 82, 'STUDIES', bookprize), (200, 572, 116, 114, 'HOUSE CUP', cup), (326, 604, 104, 82, 'SPORTS', shield))):
        size = 196 if i == 1 else 158; top = y - 8
        beam = g('pz-beam', path(f'M{x-13} 292L{x-w*.56} {y}Q{x} {y+16} {x+w*.56} {y}L{x+13} 292Z', a.lin(('#FFF6CF', 0, .85), ('#FFF6CF', .6, .3), ('#FFF6CF', 1, .22))), ell(x, y - 5, w * .5, 7, '#FFF9DD', o=.8))
        a.add(at(x, 692, shadow(w * .62, 12, .4, '#060d30')), plinth(a, x, y, w, h + 6, lab))
        a.add(g(f'pz-award pz-a{i}', rect(x - 62, y - 190, 124, 270, '#fff', fo=0), at(x, 254, lantern(a)), beam, at(x, top, fn(pal(a, 0), size)), g('pz-shine', at(x, top, fn(pal(a, 1), size)), *(at(x + dx, y + dy, path('M0 -9Q1 -1 9 0Q1 1 0 9Q-1 1 -9 0Q-1 -1 0 -9Z', '#fff')) for dx, dy in ((-34, -128), (30, -70)))), tap=True))
        a.add(g(f'pz-dim', rect(x - w / 2 - 5, y - 8, w + 10, h + 14, '#0A1647', o=.62)))
    for x, y, gl in ((30, 768, 1), (118, 776, 0), (204, 768, 1), (290, 776, 0), (374, 768, 1)): a.add(at(x, y, a.sym(pupil(a, gl)), s=1.02))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#CFE0FF', '#F3F7FF')))
    a.add(at(200, 230, ring(18, 0, path('M0 0L-34 -420H34Z', '#fff', o=.5))), at(200, 215, circ(0, 0, 150, '#1F3FBF') + circ(0, 0, 138, 'none', stroke='#fff', sw=2, so=.55) + circ(0, 0, 131, 'none', stroke='#fff', sw=1, so=.35)), at(200, 212, laurel('#8FB0FF', 112)))
    a.add(bunting(a, 400, -4, 13, 13, ('#1F3FBF', '#F3BE3E', '#D8273F', '#6E93F5')))
    a.add(at(200, 372, shadow(170, 16, .25, '#14286F')), at(92, 362, bookprize(pal(a, 1), 168)), at(312, 362, shield(pal(a, 1), 178)), at(200, 368, cup(pal(a, 1), 262)))
    a.add(at(108, 404, shadow(96, 12, .18, '#14286F')), at(112, 372, certificate(a, 180, 124), r=-7), at(300, 392, medal(a, 27, rib=('#1F3FBF', '#fff')), r=14))
    a.add(*(at(x, y, path('M0 -10Q1 -1 10 0Q1 1 0 10Q-1 1 -10 0Q-1 -1 0 -10Z', '#fff'), s=s) for x, y, s in ((146, 168, 1.1), (258, 212, .9), (56, 240, .8), (352, 232, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(line('M8 20H92M148 20H232', '#1F3FBF', 2), line('M8 25H80M160 25H232', '#F3BE3E', 1.4), at(120, 19, circ(0, 0, 0, '#fff') + star5(15, '#F3BE3E') + star5(7, '#1F3FBF')), at(98, 20, star5(5, '#1F3FBF')), at(142, 20, star5(5, '#1F3FBF'))); a.save(OUT + 'divider.svg')
