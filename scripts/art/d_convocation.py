"""Convocation (convocation-001): the university hall at dusk. The mace knocks three times, the doors open on the lit hall and the procession walks up the carpet."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/convocation-001/assets/')
WARM = '#FFD9A8'
def column(a, h, w=30, c=('#4A1F2A', '#B9766A', '#7A4046', '#2C1019')):   # fluted, stands on (0,0)
    f = a.lin(c[0], (c[1], .3), (c[2], .62), c[3], a=0); r = w / 2
    o = path(f'M{-r} {-12}L{-r*.86} {-h+22}H{r*.86}L{r} -12Z', f) + ''.join(line(f'M{x*r} -14L{x*r*.86} {-h+24}', '#2A0E16', 1.3, o=.42) for x in (-.66, -.33, 0, .33, .66))
    o += rect(-r - 5, -7, w + 10, 7, f) + rect(-r - 2, -13, w + 4, 6, f, 3) + rect(-r - 1, -h + 16, w + 2, 5, f, 2)
    return o + path(f'M{-r} {-h+16}Q{-r-8} {-h+14} {-r-7} {-h+6}H{r+7}Q{r+8} {-h+14} {r} {-h+16}Z', f) + rect(-r - 8, -h, w + 16, 7, f) + ''.join(circ(s * (r + 1), -h + 11, 4, 'none', stroke='#2A0E16', sw=1.2, so=.6) for s in (-1, 1))
def crest(a, r=30, c='#F1C9B4', bg='#5A1424'):   # open book under a lamp flame, ringed with laurel
    return circ(0, 0, r, bg, stroke=c, sw=r * .06) + ring(16, r * .8, path(f'M0 0C{-r*.09} {-r*.06} {-r*.09} {-r*.18} 0 {-r*.24}C{r*.09} {-r*.18} {r*.09} {-r*.06} 0 0Z', c, o=.9), 0, 150) + path(f'M0 {r*.36}Q{-r*.24} {r*.18} {-r*.5} {r*.26}V{-r*.1}Q{-r*.24} {-r*.18} 0 0Q{r*.24} {-r*.18} {r*.5} {-r*.1}V{r*.26}Q{r*.24} {r*.18} 0 {r*.36}ZM0 0V{r*.36}', 'none', stroke=c, sw=r * .055, join='round') + path(f'M0 {-r*.1}C{-r*.16} {-r*.24} {-r*.05} {-r*.36} 0 {-r*.52}C{r*.05} {-r*.36} {r*.16} {-r*.24} 0 {-r*.1}Z', c)
def leaf_door(a, w, h):   # one leaf, hinge at x=0, opening edge at x=w
    o = rect(0, 0, w, h, a.lin('#3B0F18', '#6E2230', '#4A131F', a=0)) + rect(0, 0, w, h, 'none', stroke='#1A060B', sw=1.5)
    for y, q in ((9, 58), (75, 58), (141, h - 150)): o += rect(9, y, w - 18, q, '#2C0A12') + rect(11, y + 2, w - 22, q - 4, a.lin('#7E2A38', '#4F1622'), 1) + rect(16, y + 7, w - 32, q - 14, 'none', stroke='#A85A5C', sw=.8, so=.7)
    return o + ''.join(circ(4.4, y, 1.6, '#C9B6B4') for y in (20, 70, 137, h - 20)) + circ(w - 9, h * .53, 6.5, 'none', stroke='#D9CBCB', sw=2) + circ(w - 9, h * .53 - 6, 2.4, '#EFE6E6')
def mace(a, h=262):   # silver ceremonial mace, foot at (0,0): lotus bowl, open crown and lamp flame
    s = a.lin('#6F6A78', '#F5F2F7', '#A9A3B2', '#5A5563', a=0); d = a.lin('#2A0A12', '#8E3444', '#3B0F18', a=0); H = h
    o = path('M-5 -18L-8 -4Q0 3 8 -4L5 -18Z', s) + rect(-5, -H * .66, 10, H * .66 - 16, d) + line(f'M-4.6 -{H*.62}' + ''.join(f'q9 4 9.2 11m-9.2 0q9 4 9.2 11m-9.2 0' for _ in range(6)), '#CFC8D6', 1, o=.55)
    for y in (.08, .24, .42, .6): o += rect(-7.5, -H * y - 5, 15, 9, s, 3) + rect(-9.5, -H * y - 2, 19, 3.4, s, 1.6)
    t = -H * .66
    o += path(f'M-7 {t+2}C-8 {t-10} -22 {t-14} -22 {t-30}H22C22 {t-14} 8 {t-10} 7 {t+2}Z', s) + ''.join(at(x, t - 4, petal(26, 7, s, stroke='#5A5563', sw=.7), r=x * 2.6) for x in (-13, 13, -7, 7, 0)) + rect(-25, t - 35, 50, 6, s, 3) + ''.join(circ(x, t - 32, 1.8, '#A3172E') for x in (-18, -9, 0, 9, 18))
    o += ''.join(line(f'M{x} {t-35}C{x*1.5} {t-54} {x*.9} {t-66} 0 {t-68}', c, 3.4) for x, c in ((-20, '#8C8696'), (20, '#8C8696'), (-9, '#D9D3E0'), (9, '#D9D3E0'))) + circ(0, t - 70, 6, s) + path(f'M0 {t-75}C-7 {t-82} -3 {t-90} 0 {t-98}C3 {t-90} 7 {t-82} 0 {t-75}Z', '#F5F2F7')
    return o
def scholar(k):   # a robed graduate from behind, feet at (0,0), about 108 high
    hood = ('#E8A08E', '#D9CBCB', '#C7566A')[k % 3]
    return ell(0, 0, 24, 4, '#14050A', o=.5) + path('M-23 0C-22 -28 -20 -56 -15 -70Q-9 -77 0 -77Q9 -77 15 -70C20 -56 22 -28 23 0Q0 5 -23 0Z', '#240B13') + path('M-15 -70C-24 -58 -27 -42 -27 -28L-18 -26L-13 -52ZM15 -70C24 -58 27 -42 27 -28L18 -26L13 -52Z', '#321019') + line('M-6 -44L-8 -2M6 -44L8 -2M0 -40V0', '#4A1A26', 1.2) + path('M-11 -75Q0 -66 11 -75L8 -46Q0 -36-8 -46Z', hood) + path('M-6.5 -70Q0 -64 6.5 -70L4.6 -50Q0 -44-4.6 -50Z', '#6E1A2A') + circ(0, -84, 8.6, '#1A0A0C') + path('M-9 -88H9V-82Q0 -78 -9 -82Z', '#14060A') + path('M0 -99L22 -91L0 -84L-22 -91Z', '#3A1620', stroke='#7A3A44', sw=.8) + line('M0 -91.5L15 -89V-80', '#E8A08E', 1.4) + line('M-15 -69Q-22 -56 -24 -40M15 -69Q22 -56 24 -40', '#F3B59B', 1.1, o=.55)
def books(a): return ell(0, 0, 50, 7, '#14050A', o=.5) + ''.join(at(x, y, rect(-w / 2, -14, w, 14, a.lin(c, d), 2) + rect(w / 2 - 8, -12, 7, 10, '#EADFDC', 1) + ''.join(rect(-w / 2 + q, -14, 2.4, 14, '#E8A08E', o=.8) for q in (7, 12))) for x, y, w, c, d in ((0, 0, 84, '#8E2A3A', '#5A1424'), (4, -14, 74, '#3A4A6A', '#222C44'), (-3, -28, 78, '#6A5A5E', '#40343A'))) + at(0, -56, gradcap(a, 92, ('#3A1A24', '#1C0A10'), '#E8A08E'))
def hall_glow(a, w, h):   # what is seen through the open doors, top-left at (0,0)
    o = rect(0, 0, w, h, a.rad('#FFF4DC', ('#FFD9A0', .45), ('#E08A54', 1), cy=.5, r=.75)); cx = w / 2
    for i in range(4): k = 1 - i * .2; o += path(f'M{cx-w*.5*k} {h*(1-.09*i)}V{h*(.18+.07*i)}A{w*.5*k} {w*.42*k} 0 0 1 {cx+w*.5*k} {h*(.18+.07*i)}V{h*(1-.09*i)}', 'none', stroke='#B8623C', sw=5 - i, so=.55)
    o += rect(cx - 26, h * .6, 52, 4, '#8E3A2A') + rect(cx - 9, h * .5, 18, h * .1, '#7A2A22') + path(f'M{cx-10} {h*.6+4}H{cx+10}L{cx+24} {h}H{cx-24}Z', '#A3172E') + at(cx, h * .37, crest(a, 13, '#8E3A2A', '#FFE9C8'))
    return o + at(cx, h * .12, line('M0 -26V-6', '#8E3A2A', 1) + ell(0, 0, 17, 4, 'none', stroke='#8E3A2A', sw=1.6) + ''.join(circ(x, -4, 2.4, '#FFFDF2') for x in (-16, -8, 0, 8, 16)) + glow(a, 30, '#FFF6D8', .9))
def scene(a):
    a.add(rect(0, 0, 400, 640, a.lin(('#1A0B18', 0), ('#3A1328', .3), ('#8A2C3C', .62), ('#E0785A', .9))), stars(a, 46, 400, 210, '#F8E4DC'), *(at(x, y, path(f'M{-w} 0Q{-w*.4} -7 0 -4Q{w*.5} -9 {w} 0Q{w*.3} 5 0 3Q{-w*.5} 6 {-w} 0Z', '#F3A98C', o=o)) for x, y, w, o in ((60, 262, 70, .22), (340, 250, 80, .2), (30, 300, 60, .3), (380, 306, 50, .3))))
    # the hall front
    st = a.lin('#B06A62', '#6E3640', '#46202B')
    a.add(rect(12, 322, 376, 282, a.lin('#5A2832', '#31121C')), path('M4 296L200 226L396 296Z', st), path('M34 290L200 234L366 290Z', '#4A1C28'), path('M4 296L200 226L396 296', 'none', stroke='#E8A08E', sw=2, so=.8), at(200, 270, crest(a, 17)), *(line(f'M{200+s*34} 282q{s*24} -14 {s*46} -4t{s*42} 4', '#B06A62', 2, o=.8) for s in (-1, 1)))
    a.add(rect(0, 296, 400, 9, '#C98478'), rect(6, 305, 388, 18, st), *(rect(16 + i * 16, 309, 6, 10, '#3A1620', o=.55) for i in range(24)), rect(0, 322, 400, 5, '#A8625C'))
    win = lambda x: path(f'M{x-11} 592V382A11 11 0 0 1 {x+11} 382V592Z', '#210A12', stroke='#8A4A4C', sw=1.4)
    a.add(*(win(x) for x in (71, 329)), *(at(x, 356, rect(-14, -10, 28, 20, '#210A12', stroke='#8A4A4C', sw=1.2)) for x in ()))
    for i, x in enumerate((71, 329)): a.add(g(f'wlit w{i}', at(x, 480, glow(a, 60, '#FFC07A', .55)), path(f'M{x-10} 592V382A10 10 0 0 1 {x+10} 382V592Z', a.lin('#FFF0CE', '#F0A868')), line(f'M{x} 372V592' + ''.join(f'M{x-10} {y}H{x+10}' for y in range(400, 592, 32)), '#6E2A26', 1.4)))
    a.add(path('M134 604V390A66 66 0 0 1 266 390V604Z', '#8A4A4C'), path('M140 604V390A60 60 0 0 1 260 390V604Z', '#1C080E'))
    a.add(at(142, 392, hall_glow(a, 116, 212)), path('M142 390A58 58 0 0 1 258 390Z', '#2A0E16'), g('fan', path('M142 390A58 58 0 0 1 258 390Z', a.rad('#FFF4DC', '#F0A868', cy=1, r=1))), *(line(f'M200 390L{200+58*math.cos(t):.1f} {390-58*math.sin(t):.1f}', '#6E3640', 3) for t in [math.pi * i / 6 for i in range(1, 6)]), path('M182 390A18 18 0 0 1 218 390Z', '#8A4A4C'), rect(138, 386, 124, 8, '#A8625C'))
    a.add(g('dl', at(142, 394, leaf_door(a, 58, 210))), g('dr', at(258, 394, f'<g transform="scale(-1 1)">{leaf_door(a, 58, 210)}</g>')))
    a.add(*(at(x, 604, column(a, 277)) for x in (40, 104, 296, 360)))
    # steps and forecourt
    a.add(rect(0, 604, 400, 220, a.lin('#4A202C', '#1C0A12')))
    for i in range(6): y = 604 + i * 15 + i * i * .8; h = 15 + i * 1.6; x = 34 - i * 14; a.add(rect(x, y, 400 - 2 * x, h * .42, a.lin('#D08C7C', '#9A5A56')), rect(x, y + h * .42, 400 - 2 * x, h * .62, a.lin('#6E3640', '#3A1822')))
    a.add(path('M0 712H400V820H0Z', a.lin('#5A2832', '#1C0A12')), *(line(f'M{200+x*.8} 712L{200+x*2} 820', '#2A0E16', 1.2, o=.7) for x in range(-240, 241, 48)), line('M0 744H400M0 786H400', '#2A0E16', 1.2, o=.7))
    a.add(g('spill', path('M142 604H258L372 820H28Z', a.lin(('#FFD9A0', 0, .75), ('#FFB87A', 1, 0)))))
    cy = [604 + i * 15 + i * i * .8 for i in range(7)]
    a.add(g('carpet', path('M170 604H230L300 820H100Z', a.lin('#C4283F', '#A3172E', '#6E0E20')), path('M174 604L112 820M226 604L288 820', 'none', stroke='#F1C9B4', sw=1.8, so=.85), *(path(f'M{170-(y-604)*.324:.1f} {y+7+i*.6:.1f}H{230+(y-604)*.324:.1f}V{y+15+i*1.6:.1f}H{170-(y-604)*.324:.1f}Z', '#4A0815', o=.42) for i, y in enumerate(cy[:6]))))
    for i, (x, y, s) in enumerate(((186, 610, .4), (214, 610, .4), (177, 644, .56), (223, 644, .56), (163, 698, .8), (237, 698, .8))): a.add(g(f'sch p{i//2}', at(x, y, scholar(i + i // 2), s=s)))
    a.add(at(66, 724, books(a), s=.94))
    a.add(g('ring', ell(334, 724, 34, 8, 'none', stroke='#F5E6E0', sw=2.4)), ell(334, 724, 20, 5, '#14050A', o=.55), g('mace', at(334, 724, mace(a))))
def cover(a):   # inside the hall: rows of caps, the carpet, the dais
    a.add(rect(0, 0, 400, 480, a.lin('#2A0D16', '#5A1E2A', '#3A1220')), at(200, 200, glow(a, 230, '#FFC58A', .85)))
    for i in range(5): k = .36 + .19 * i; a.add(path(f'M{200-215*k:.0f} {225+80*k:.0f}V{190-60*k:.0f}A{215*k:.0f} {150*k:.0f} 0 0 1 {200+215*k:.0f} {190-60*k:.0f}V{225+80*k:.0f}', 'none', stroke=('#F0B08A', '#D98C70', '#B56A5C', '#8E4A4A', '#6A3038')[i], sw=4 + 5 * i))
    a.add(path('M136 236V150A64 64 0 0 1 264 150V236Z', a.lin('#8E1B2E', '#6E0E20')), *(line(f'M{x} {150-math.sqrt(max(0,64*64-(x-200)**2))+2:.0f}V236', '#4A0815', 2, o=.6) for x in range(144, 262, 9)), at(200, 142, crest(a, 30, '#F6D6C2', '#7A1626')))
    a.add(path('M112 236H288L300 250H100Z', '#C98478'), rect(100, 250, 200, 18, a.lin('#8A4A4C', '#4A1C28')), *(rect(x - 8, 196, 16, 32, '#3A0F1A', 5, stroke='#E8A08E', sw=.9) for x in (146, 164, 236, 254)), rect(138, 220, 36, 17, '#5A2832'), rect(226, 220, 36, 17, '#5A2832'), at(200, 238, path('M-13 0L-10 -26H10L13 0Z', '#3A0F1A', stroke='#E8A08E', sw=1) + path('M-14 -30L14 -26V-23H-14Z', '#C98478') + at(0, -12, crest(a, 6))))
    a.add(path('M0 480V300L112 268H288L400 300V480Z', a.lin('#5A2430', '#2A0D16')), path('M178 268H222L290 480H110Z', a.lin('#C4283F', '#A3172E', '#7A1024')), line('M181 268L121 480M219 268L279 480', '#F1C9B4', 1.8, o=.85))
    for s in (-1, 1): a.add(*(at(200 + s * x, y, column(a, h, w, ('#4A1F2A', '#D98C70', '#7A4046', '#2C1019'))) for x, y, h, w in ((118, 276, 158, 14), (150, 296, 220, 21), (194, 330, 320, 33))))
    for x, y, q in ((200, 72, .8), (110, 40, .55), (290, 40, .55)): a.add(at(x, y, line('M0 -140V-14', '#E8A08E', 1.6) + path('M-34 0Q0 24 34 0M-22 -6Q0 10 22 -6', 'none', stroke='#F1C9B4', sw=2.4) + ''.join(at(p, -6 - (abs(p) < 25) * 5, rect(-1.6, 0, 3.2, 8, '#F6E6DC') + flame(11)) for p in (-34, -22, -8, 8, 22, 34)) + glow(a, 70, '#FFD9A0', .6), s=q))
    for r in range(5):
        k = .3 + r * .2; y = 288 + r * 40 + r * r * 3
        for i in range(5):
            for s in (-1, 1):
                x = 200 + s * (36 + r * 19 + (i + .5) * 78 * k)
                if -30 < x < 430: a.add(at(x, y, a.sym(path('M-26 62C-26 34 -20 20 0 20S26 34 26 62Z', '#1A070D') + path('M-12 24Q0 32 12 24L8 52Q0 60 -8 52Z', '#C7566A') + circ(0, 8, 13, '#14060A') + path('M0 -16L32 -3L0 9L-32 -3Z', '#33121D', stroke='#8E4A50', sw=1) + line('M0 -4L22 1V16', '#F1B49E', 2)), s=k))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 44); a.add(line('M6 22H92M148 22H234', '#C98478', 1.2), line('M26 26H92M148 26H214', '#C98478', .8), at(120, 22, crest(a, 19))); a.save(OUT + 'divider.svg')
