"""Bachelor party (bachelor-party-001): behind the wheel of an old car on the Jaisalmer road; pull the gear down, the road runs, dusk falls and the dhaba's neon sign flickers on."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/bachelor-party-001/assets/')
GL = {'D': ('M0 0V44H10Q28 44 28 22Q28 0 10 0Z', 28), 'H': ('M0 0V44M25 0V44M0 22H25', 25), 'A': ('M0 44L14 0L28 44M5 29H23', 28), 'B': ('M0 0V44H14Q28 44 28 33Q28 22 14 22H0M14 22Q25 22 25 11Q25 0 14 0H0', 28), 'C': ('M25 9Q19 0 12 .6Q0 3 0 22Q0 41 12 43.4Q19 44 25 35', 25), 'I': ('M0 0V44', 0)}
def neon(word, s, c, lit, gap=9):   # tube lettering, centred on (0,0)
    w = sum(GL[k][1] + gap for k in word) - gap; x = -w / 2; o = ''
    for k in word:
        d = GL[k][0]; tube = (line(d, c, 11, o=.22) + line(d, c, 6.4, o=.75) + line(d, '#FFF8E8', 2.6)) if lit else line(d, '#8A6A66', 5) + line(d, '#C9A79C', 1.4, o=.7)
        o += f'<g transform="translate({x:.1f} -22)">{tube}</g>'; x += GL[k][1] + gap
    return f'<g transform="scale({s:.2f})">{o}</g>'
def sc(k, art, x=0, y=0): return f'<g transform="translate({x:.1f} {y:.1f}) scale({k:.2f})">{art}</g>'
BOX = 'M-78 -40H66Q74 -40 74 -32V4H104L74 38V30Q74 40 64 40H-66Q-78 40 -78 28Z'
def sign(a, part):   # roadside sign; foot of the poles on (0,0); part: 'off' everything unlit, 'on' only light
    o = ''; P = [(x, -40) for x in range(-70, 72, 14)] + [(-78, y) for y in range(-27, 34, 14)] + [(x, 40) for x in range(-62, 70, 14)] + [(74, -26), (74, -12), (86, 4), (99, 6), (92, 18), (82, 29)]
    if part == 'off':
        o += ''.join(rect(x, -146, 7, 146, a.lin('#3A2230', '#7E4B4A', '#2A1622', a=0)) for x in (-46, 34)) + line('M-42 -36L38 -76M38 -36L-42 -76', '#3A2230', 2.4)
        o += at(0, -170, path(BOX, '#1D1020', t='translate(4 5)', o=.5) + path(BOX, a.lin('#0E6470', '#083B46'), stroke='#F4C48A', sw=3) + ''.join(circ(x, y, 3, '#9A6B55') for x, y in P) + at(-2, -10, neon('DHABA', .8, '', 0)) + at(-2, 24, neon('CHAI', .4, '', 0, 14)))
        o += at(-2, -232, star5(20, '#7E4B4A') + star5(13, '#B07A66')) + line('M-2 -214V-210', '#3A2230', 4)
    else:
        o += at(0, -170, glow(a, 170, '#FF7A3A', .55) + at(-2, -10, neon('DHABA', .8, '#FF4F6D', 1)) + at(-2, 24, neon('CHAI', .4, '#35E0D0', 1, 14)) + ''.join(at(x, y, a.sym(glow(a, 9, '#FFD27A', .8) + circ(0, 0, 3, '#FFF3C8'))) for x, y in P)) + at(-2, -232, glow(a, 46, '#FFD27A', .8) + star5(20, '#FFC24A') + star5(13, '#FFF3C8'))
    return o
def fort(a, w=190, c='#8E3F3A', hi='#C96A48'):   # a Rajasthani desert fort on its hill, rounded bastions; stands on (0,0)
    r = a.rng; o = path(f'M{-w*.7} 0Q{-w*.5} {-w*.16} {-w*.42} {-w*.17}H{w*.42}Q{w*.52} {-w*.15} {w*.72} 0Z', c)
    for i in range(9):
        x = -w * .42 + i * w * .84 / 8; h = w * (.12 + (i % 2) * .02); b = w * .062; o += path(f'M{x-b*1.12:.1f} {-w*.13:.1f}L{x-b:.1f} {-w*.16-h:.1f}H{x+b:.1f}L{x+b*1.12:.1f} {-w*.13:.1f}Z', a.lin(hi, c, c, a=0)) + ''.join(rect(x - b + k * b * .72, -w * .16 - h - 3, b * .42, 3.4, hi) for k in range(3))
    for x, bw, bh in ((-.2, .1, .4), (-.06, .13, .47), (.1, .1, .42), (.22, .07, .37)): o += rect(x * w - bw * w / 2, -bh * w, bw * w, bh * w - w * .2, a.lin(hi, c, a=0)) + path(f'M{x*w-bw*w*.36:.1f} {-bh*w:.1f}Q{x*w:.1f} {-bh*w-bw*w*.75:.1f} {x*w+bw*w*.36:.1f} {-bh*w:.1f}Z', hi) + ''.join(rect(x * w - bw * w * .3 + k * bw * w * .24, -bh * w + 5, bw * w * .12, 5, '#5E2430') for k in range(3))
    return o
def stripesun(a, r): cid = a.clip(circ(0, 0, r, '#000')); return glow(a, r * 2.2, '#FFD27A', .7) + f'<g clip-path="{cid}">{rect(-r, -r, 2*r, 2*r, a.lin("#FFF0B0", "#FFC24A", "#FF7A3A"))}' + ''.join(rect(-r, r * y, 2 * r, r * h, '#FF9A56') for y, h in ((-.12, .035), (.08, .05), (.28, .07), (.5, .09), (.74, .11))) + '</g>'
def dune(d, a, c1, c2): return path(d, a.lin(c1, c2))
def scrub(s=1, c='#4B2434'): return sc(s, ''.join(line(f'M0 0Q{x*.4} -8 {x} {y}', c, 1.4) for x, y in ((-12, -10), (-7, -15), (-1, -17), (6, -15), (12, -9))))
SKY = (('#0B4A58', 0), ('#1F7F86', .3), ('#F2B27A', .66), ('#FF8A3D', .86), ('#FFC46B', 1))

# the opening
a = Art(400, 820, 8); hz = 408
a.add(rect(0, 0, 400, 430, a.lin(*SKY)), *(ell(x, y, w, 3.4, '#FFE0B0', o=.45) for x, y, w in ((70, 262, 70), (120, 270, 46), (330, 296, 60), (250, 236, 40), (30, 318, 50))))
a.add(g('night', rect(0, 0, 400, 430, a.lin(('#05202E', 0, .92), ('#0B3A4C', .5, .75), ('#7A2E4E', .85, .55), ('#FF7A3A', 1, .15))), stars(a, 60, 400, 300, '#FFF3D0')))
a.add(g('sun', at(150, 352, stripesun(a, 54))))
a.add(at(78, 414, fort(a, 150)), dune('M0 400Q90 384 190 408T400 396V470H0Z', a, '#E07A46', '#A8483A'), dune('M0 424Q120 398 230 420T400 412V560H0Z', a, '#D0643E', '#7E2F3A'))
a.add(path(f'M196 {hz}H204L757 640H-67Z', a.lin('#5A3A46', '#33222E')), *(line(f'M{200+s*3} {hz}L{x} 640', '#FFE3B0', 3) for s, x in ((-1, -67), (1, 757))))
k = 1.6; dash = ''.join(path('M%.2f %.2fH%.2fL%.2f %.2fH%.2fZ' % (200 + .928*y1, hz + y1, 200 + .972*y1, 200 + .972*y2, hz + y2, 200 + .928*y2), '#FFF1CF') for y1, y2 in ((1.2 * k**n, 1.2 * k**n * 1.28) for n in range(0, 13)))
a.add(g('dash', f'<g>{dash}</g>', svg_origin=True), g('beam', path(f'M120 560L188 {hz+8}H212L280 560Z', a.lin(('#FFF0C0', 0, .1), ('#FFF0C0', 1, .6)))))
for x, y, s in ((24, 446, .8), (58, 470, 1.1), (118, 432, .5), (284, 429, .5), (385, 470, 1.2)): a.add(at(x, y, scrub(s)))
a.add(g('sign', at(303, 434, rect(12, -44, 74, 44, a.lin('#C9674A', '#7E2F3A')) + path('M4 -44L18 -62H82L94 -44Z', '#5E2430') + rect(24, -30, 16, 30, '#3A1828') + rect(52, -30, 22, 14, '#3A1828') + line('M12 -44H86', '#F4C48A', 1.4) + sc(.76, sign(a, 'off')) + g('neon', sc(.76, sign(a, 'on')), rect(24, -30, 16, 30, '#FFC46B'), rect(52, -30, 22, 14, '#FFC46B')))))
# the car, from the driver's side of an Indian car (wheel on the right)
teal, chrome = a.lin('#2FA0A0', '#0E6470', '#083B46'), a.lin('#6F6A72', '#FFFFFF', '#A9A4AC', '#4A4650', a=90)
a.add(path('M-10 0H14L-4 560H-10Z', '#1C1420'), path('M410 0H386L404 560H410Z', '#1C1420'))
a.add(path('M20 560Q60 506 150 498H250Q340 506 380 560Z', teal), path('M150 498H250Q258 520 262 560H138Q142 520 150 498Z', '#fff', o=.12), line('M200 500V556', chrome, 4), at(200, 498, path('M0 -26L7 -4H-7Z', chrome) + path('M-16 -14Q0 -22 16 -14L0 -8Z', chrome)))
a.add(path('M-10 566Q60 532 200 532T410 566V830H-10Z', '#1C1420'), path('M-10 574Q60 540 200 540T410 574V600H-10Z', a.lin('#5A2A34', '#2E1420')), path('M-10 596Q200 572 410 596V700Q200 690 -10 700Z', a.lin('#FF9A56', '#E8652E', '#B8431C')), line('M-10 596Q200 572 410 596M-10 700Q200 690 410 700', chrome, 3.4), rect(-10, 699, 420, 130, a.lin('#3A1C28', '#140A12')))
a.add(at(182, 540, ell(2, 5, 44, 4, '#000', o=.4) + ''.join(path(f'M{s*4} -7Q{s*6} -13 {s*20} -13T{s*36} -8Q{s*37} 6 {s*24} 6Q{s*8} 6 {s*4} -7Z', a.lin('#0E6470', '#FF8A3D'), stroke='#F4C48A', sw=1.6) for s in (-1, 1)) + line('M-4 -8Q0 -11 4 -8', '#F4C48A', 1.8)))   # aviators left on the dash
a.add(rect(146, 612, 74, 46, '#2A1622', 5), rect(146, 612, 74, 46, 'none', 5, stroke=chrome, sw=2.4), g('dial', rect(152, 618, 62, 14, '#FFD98A', 2)), rect(152, 618, 62, 14, 'none', 2, stroke='#7E4B4A', sw=1), line('M156 627V622M164 627V624M172 627V622M180 627V624M188 627V622M196 627V624M204 627V622M210 627V624', '#5E2430', 1), g('needle2', rect(166, 617, 2, 16, '#E4405F')), *(circ(x, 645, 6, chrome) + circ(x, 645, 2.4, '#4A4650') for x in (158, 208)), *(rect(170 + i * 9, 641, 7, 8, '#F4E6D2', 1.4) for i in range(3)))
for x, r in ((262, 27), (322, 27)):
    a.add(circ(x, 624, r + 4, chrome), circ(x, 624, r, '#1B0F18'), at(x, 624, g('gl', circ(0, 0, r, a.rad(('#FFB45A', 0, .5), ('#FFB45A', 1, .12)))) + ''.join(line('M%.1f %.1fL%.1f %.1f' % (*pt(r - 3, t), *pt(r - 8, t)), '#FFF1CF', 1.4) for t in range(150, 391, 30))), g('ndl', at(x, 624, line('M0 0L-17 10', '#FF5A3A', 2.6)), circ(x, 624, 17.4, '#fff', fo=0)), circ(x, 624, 4, chrome))
a.add(at(292, 690, circ(0, 0, 84, 'none', stroke='#0A0509', sw=15, so=.45, t='translate(3 6)') + ''.join(path(f'M-7 0L-5 -80H5L7 0Z', chrome, t=f'rotate({r})') for r in (90, -90, 180)) + circ(0, 0, 84, 'none', stroke='#F6E3C6', sw=13) + circ(0, 0, 88.5, 'none', stroke='#FFFFFF', sw=1.6, so=.7) + circ(0, 0, 78.5, 'none', stroke='#B89A78', sw=1.6) + ''.join(circ(*pt(84, t), 1.1, '#B89A78') for t in range(0, 360, 12)) + circ(0, 0, 25, chrome) + circ(0, 0, 19, a.lin('#0E6470', '#083B46')) + star5(11, '#F4C48A')))
a.add(ell(92, 716, 58, 17, chrome), ell(92, 715, 52, 13.5, '#1C1420'), line('M66 708V722M92 706V724M118 708V722M66 715H118', '#F4C48A', 2.6), ell(92, 714, 17, 6, '#0A0509'))
a.add(g('stick', path('M87 714L89 584H95L97 714Z', a.lin('#4A4650', '#FFFFFF', '#8A858E', a=0)), rect(70, 584, 44, 130, '#fff', fo=0)))
a.add(g('knob', circ(92, 582, 36, '#fff', fo=0), circ(92, 582, 25, a.rad('#FFE9C8', '#FF7A3A', '#9E2F1C', cx=.36, cy=.3, r=.8)), line('M82 574V590M92 574V590M102 574V590M82 582H102', '#FFF6E6', 2), ell(84, 569, 8, 5, '#fff', o=.6), at(92, 536, line('M-9 5L0 -4L9 5', '#FFF1CF', 0)))); a.save(OUT + 'scene.svg')

# India drives on the left: the car keeps the left lane (centre line on its right) and, seen from this side, faces right.
# the page's first picture: parked at the dhaba, sun down, jeep packed
def jeep(a):   # an old open jeep from the side, facing left; wheels on y 0; x 0–214
    c, d = a.lin('#FF9A56', '#E8652E', '#A83A1A'), '#2A1622'; o = ell(108, 2, 118, 8, '#1C0A14', o=.5)
    o += line('M92 -56L104 -104H196L204 -56', d, 5) + line('M150 -104V-56', d, 3) + path('M98 -108H200Q206 -108 206 -102V-98H96Z', a.lin('#0E6470', '#083B46')) + path('M95 -57L106 -98H146V-57Z', '#BFE6E0', o=.35)
    o += ''.join(at(x, -108, art) for x, art in ((126, rect(-24, -20, 48, 20, '#7E4B4A', 5) + rect(-24, -13, 48, 3, '#F4C48A') + line('M-7 -20Q0 -27 7 -20', '#7E4B4A', 3)), (172, rect(-18, -15, 36, 15, '#2FA0A0', 7) + line('M-8 -15V0M8 -15V0', '#F4C48A', 2.4)))) + line('M98 -110L128 -132L190 -126L204 -110', '#F6E3C6', 1.2)
    o += ''.join(path(f'M{x} -56L{x+5} -84Q{x+8} -90 {x+16} -88L{x+20} -56Z', '#7E4B4A') for x in (122, 170)) + line('M106 -57L113 -72', '#F6E3C6', 2.4) + ell(114, -73, 3, 10, 'none', stroke='#F6E3C6', sw=2.4, t='rotate(24 114 -73)')
    o += path('M4 -22V-50Q4 -56 12 -57L88 -60H214V-20H4Z', c) + path('M4 -30H214V-20H4Z', '#7E2314', o=.5) + line('M88 -58V-22M146 -58V-22M150 -58V-22', '#7E2314', 1.4) + line('M8 -52L86 -55H210', '#FFD9A8', 1.6) + rect(0, -24, 14, 7, a.lin('#fff', '#8A858E'), 2) + rect(206, -24, 14, 7, a.lin('#fff', '#8A858E'), 2)
    o += ''.join(line(f'M{x} -48V-32', d, 2) for x in (10, 15)) + circ(24, -42, 7, a.lin('#fff', '#A9A4AC')) + circ(24, -42, 5, '#FFF3C8') + path('M20 -20Q20 -46 48 -46T78 -20Z', d) + path('M150 -20Q150 -46 178 -46T208 -20Z', d)
    for x in (49, 179): o += circ(x, -20, 21, '#1C1016') + circ(x, -20, 12, a.lin('#fff', '#8A858E')) + circ(x, -20, 8, '#E8652E') + circ(x, -20, 3, '#fff')
    return o + at(219, -48, circ(0, 0, 13, '#1C1016') + circ(0, 0, 6, '#A9A4AC'))
def charpai(a, w=84): return ''.join(rect(x, -20, 5, 20, '#5E2430') for x in (0, w - 5)) + ell(w / 2, 1, w * .56, 3, '#1C0A14', o=.4) + rect(-3, -23, w + 6, 6, '#C96A48', 3) + line(''.join(f'M{x} -23l8 6M{x+8} -23l-8 6' for x in range(4, int(w) - 8, 10)), '#F6E3C6', 1.1) + path(f'M6 -23Q8 -33 24 -31T34 -23Z', '#2FA0A0')
a = Art(400, 480, 8)
a.add(rect(0, 0, 400, 480, a.lin(('#07303E', 0), ('#0F5C68', .3), ('#B8566A', .56), ('#FF8A3D', .74), ('#FFC46B', .84))), stars(a, 44, 400, 170, '#FFF3D0'), at(118, 330, stripesun(a, 62)), at(96, 366, fort(a, 190)), dune('M0 352Q120 330 230 356T400 342V480H0Z', a, '#D9704A', '#8E3340'))
a.add(at(306, 392, rect(-70, -78, 164, 78, a.lin('#D9704A', '#8E3340')) + path('M-82 -78L-62 -104H90L104 -78Z', '#5E2430') + rect(-52, -56, 30, 56, '#FFC46B') + rect(0, -56, 46, 28, '#FFC46B') + line('M23 -56V-28M0 -42H46', '#8E3340', 2) + line('M-70 -78H94', '#F4C48A', 2)))
a.add(at(292, 388, glow(a, 60, '#FFC46B', .5)), at(284, 394, sc(.98, sign(a, 'off') + sign(a, 'on'))), bulbs(a, -6, 190, 205, 196, 24, 10), at(16, 404, charpai(a)))
a.add(rect(0, 402, 400, 80, a.lin('#A8483A', '#6E2A38')), rect(0, 428, 400, 52, '#33222E'), rect(0, 426, 400, 3, '#FFE3B0'), *(rect(x, 455, 34, 5, '#FFF1CF', 1) for x in range(-8, 400, 58)), path('M294 392L426 372V436Z', a.lin(('#FFF0C0', 0, .6), ('#FFF0C0', 1, 0), a=0)), f'<g transform="translate(318 436) scale(-1.04 1.04)">{jeep(a)}</g>', *(at(x, 420, scrub(s, '#3A1828')) for x, s in ((40, .8), (356, 1), (384, .7)))); a.save(OUT + 'cover.svg')
a = Art(260, 40); a.add(rect(6, 12, 248, 18, '#33222E', 9), line('M20 21H240', '#FFF1CF', 2.6, dash='14 10'), sc(.17, jeep(a), 112, 26)); a.save(OUT + 'divider.svg')
