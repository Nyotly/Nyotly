"""Music festival (music-festival-001): a festival in an orange orchard, as a flat sunset poster. The sun and the main stage are orange slices."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/music-festival-001/assets/')
PLUM, OR, PINK, GRN, DGRN, PITH, YEL = '#4A0D33', '#FF7A1F', '#FF4F8B', '#1F7A4D', '#0D4A38', '#FFF0D2', '#FFC24A'
def slice_(a, r, n=10, c=('#FF8A1F', PITH, '#FFA62E'), half=False):   # a cut orange; half: the upper half only, flat side on y = 0
    seg = lambda m, w: path('M%.1f %.1fL%.1f %.1fA%.1f %.1f 0 0 1 %.1f %.1fZ' % (*pt(r*.14, m), *pt(r*.78, m-w*.5), r*.78, r*.78, *pt(r*.78, m+w*.5)), c[2], stroke=c[2], sw=r*.05, join='round')
    if half: return path(f'M{-r} 0A{r} {r} 0 0 1 {r} 0Z', c[0]) + path(f'M{-r*.91} 0A{r*.91} {r*.91} 0 0 1 {r*.91} 0Z', c[1]) + ''.join(seg(-180 + (i+.5)*180/n, 180/n - 9) for i in range(n))
    return circ(0, 0, r, c[0]) + circ(0, 0, r*.91, c[1]) + ring(n, 0, seg(0, 360/n - 9), turn=0) + ''.join(ell(*pt(r*(.45 + .2*(i % 2)), i*360/n), r*.035, r*.016, '#FFD27A') for i in range(n))
def rays(cx, cy, l, c, n=28, o=.5): return ''.join(path('M%.0f %.0fL%.0f %.0fL%.0f %.0fZ' % (cx, cy, cx+pt(l, i*360/n)[0], cy+pt(l, i*360/n)[1], cx+pt(l, (i+.5)*360/n)[0], cy+pt(l, (i+.5)*360/n)[1]), c, o=o) for i in range(n))
def otree(a, r, seed=0):   # an orange tree in fruit
    q = random.Random(seed); o = rect(-r*.09, -r*.7, r*.18, r*.7, PLUM) + circ(0, -r*1.3, r*.78, DGRN) + circ(-r*.42, -r*1.02, r*.5, DGRN) + circ(r*.42, -r*1.02, r*.5, DGRN) + circ(-r*.16, -r*1.46, r*.5, GRN) + circ(-r*.45, -r*1.12, r*.3, GRN) + circ(r*.3, -r*1.2, r*.26, GRN)
    return o + ''.join(circ(q.uniform(-r*.62, r*.62), -r*q.uniform(.75, 1.8), r*.115, OR) for _ in range(8))
def tent(w, c, c2): h = w*.62; return path(f'M0 {-h}L{w*.5} 0H{-w*.5}Z', c) + path(f'M0 {-h}L{w*.5} 0H{w*.2}Z', c2) + path(f'M{-w*.14} 0L0 {-h*.72}L{w*.1} 0Z', PLUM) + line(f'M0 {-h}L{w*.03} {-h-w*.07}M0 {-h}L{-w*.03} {-h-w*.07}', PLUM, 1.6)
def wheel(a, r, lit=False):   # ferris wheel; the turning part is the class mf-wheel, the cabins keep their place on it
    cs = (PITH, PINK, YEL, PITH, OR, PINK, YEL, PITH, PINK, OR, YEL, PINK); n = 12
    legs = line(f'M0 0L{-r*.46} {r*1.3}M0 0L{r*.46} {r*1.3}M{-r*.24} {r*.68}H{r*.24}', PLUM, r*.055)
    w = circ(0, 0, r, 'none', stroke=PLUM, sw=r*.045) + circ(0, 0, r*.86, 'none', stroke=PLUM, sw=r*.022) + ''.join(line('M0 0L%.1f %.1f' % pt(r, i*30), PLUM, r*.022) for i in range(12))
    w += ''.join(at(*pt(r, i*30+15), circ(0, 0, r*.115, PLUM) + circ(0, 0, r*.088, cs[i])) for i in range(n))
    bulbs_ = ''.join(circ(*pt(r*.93, i*10), r*.026, '#FFF6D8') for i in range(36))
    return legs + at(0, 0, g('mf-wheel', w, g('mf-wl', bulbs_), circ(0, 0, r*1.13, '#fff', fo=0))) + circ(0, 0, r*.12, PLUM) + circ(0, 0, r*.07, YEL)
def beams(a, l, sp, c=PITH): f = a.lin((c, 0, 0), (c, .35, .3), (c, 1, .85)); return ''.join(at(x, -18, path(f'M-3 0L{-sp*.5} {-l}H{sp*.5}L3 0Z', f), r=r) for x, r in ((-44, -24), (-18, -9), (18, 9), (44, 24)))
def people(w, y, n, seed, c=PLUM, r=3.4): q = random.Random(seed); return ''.join((lambda x, d: circ(x, y+d, r, c) + path(f'M{x-r*1.5:.1f} {y+d+r*4.4:.1f}v{-r*2}q{r*1.5} {-r*2.2} {r*3} 0v{r*2}Z', c) + (line(f'M{x-r:.1f} {y+d+r*1.8:.1f}l{-r*1.1:.1f} {-r*3.4:.1f}M{x+r:.1f} {y+d+r*1.8:.1f}l{r*1.1:.1f} {-r*3.6:.1f}', c, r*.75) if q.random() < .45 else ''))(w*(-.5 + (i+.5)/n) + q.uniform(-2, 2), q.uniform(-2, 3)) for i in range(n))
def stack(x, c): return ''.join(rect(x-9, -20-i*17, 18, 16, c, 2) + circ(x, -12-i*17, 5, '#7A2A58') for i in range(3))
def st_main(a):
    dim = ('#8E2350', '#B4476A', '#75204A')
    return ell(0, 3, 96, 9, '#0A3528', o=.6) + stack(-88, PLUM) + stack(88, PLUM) + at(0, -14, slice_(a, 74, 7, dim, True)) + rect(-82, -14, 164, 15, PLUM, 2) + g('mf-on', at(0, -14, circ(0, -20, 118, a.rad((YEL, 0, .85), (YEL, 1, 0)))), stack(-88, PLUM), stack(88, PLUM), at(0, -14, slice_(a, 74, 7, (OR, PITH, '#FFA62E'), True)), rect(-82, -14, 164, 15, PLUM, 2), *(circ(x, -7, 2.6, YEL) for x in range(-72, 73, 16))) + at(0, -15, line('M-14 0V-15M14 0V-15M0 0V-20', PLUM, 3) + circ(-14, -18, 3.6, PLUM) + circ(14, -18, 3.6, PLUM) + circ(0, -24, 4, PLUM) + rect(-6, -8, 12, 8, PLUM, 3) + line('M-20 -12L-8 -8M20 -12L8 -8', PLUM, 2.4))
def st_top(a, w=108):   # a striped big top
    n = 8; h = w*.4; ww = w/n
    def cloth(c1, c2): return ''.join(path(f'M0 {-h*2.05}Q{(-w/2+i*ww)*.42:.1f} {-h*1.32:.1f} {-w/2+i*ww:.1f} {-h}H{-w/2+(i+1)*ww:.1f}Q{(-w/2+(i+1)*ww)*.42:.1f} {-h*1.32:.1f} 0 {-h*2.05}Z', c1 if i % 2 else c2) + path(f'M{-w/2+i*ww:.1f} {-h-.4}a{ww/2} {ww/2} 0 0 0 {ww} 0Z', c1 if i % 2 else c2) for i in range(n))
    return ell(0, 3, w*.55, 7, '#0A3528', o=.6) + rect(-w*.44, -h, w*.88, h, '#2A0A22') + cloth('#A83A5E', '#8E2350') + g('mf-on', at(0, -h, circ(0, 0, w*.5, a.rad(('#FF9BC0', 0, .85), ('#FF9BC0', 1, 0)))), rect(-w*.44, -h, w*.88, h, a.lin(PINK, YEL)), cloth(PITH, PINK)) + rect(-w*.46, -h, 5, h, PLUM) + rect(w*.46-5, -h, 5, h, PLUM) + rect(-w*.46, -8, w*.92, 9, PLUM) + line(f'M0 {-h*2.05}v-14', PLUM, 2) + path(f'M0 {-h*2.05-14}l13 4l-13 5Z', YEL) + at(0, -8, circ(-10, -15, 3.6, PLUM) + circ(12, -15, 3.6, PLUM) + line('M-10 -12V0M12 -12V0M-18 -7H-3', PLUM, 3))
def st_bamboo(a, w=104):   # a bamboo pyramid with paper lamps
    p = lambda c: line(f'M{-w*.48} 0L0 {-w*.86}L{w*.48} 0M{-w*.24} 0L{w*.12} {-w*.64}M{w*.24} 0L{-w*.12} {-w*.64}M{-w*.3} {-w*.33}H{w*.3}', c, 4.4)
    lamps = lambda c: ''.join(line(f'M{x} {y-12}V{y-5}', PLUM, 1) + ell(x, y, 5, 6, c) for x, y in ((-20, -w*.33+13), (0, -w*.33+16), (20, -w*.33+13), (0, -w*.62)))
    return ell(0, 3, w*.55, 7, '#0A3528', o=.6) + path(f'M{-w*.48} 0L0 {-w*.86}L{w*.48} 0Z', '#2C5A34') + p('#7A5A24') + lamps('#A83A5E') + g('mf-on', at(0, -w*.3, circ(0, 0, w*.5, a.rad(('#E8FF9A', 0, .8), ('#E8FF9A', 1, 0)))), path(f'M{-w*.48} 0L0 {-w*.86}L{w*.48} 0Z', a.lin('#C9F06A', '#4FB36A')), p('#FFD36A'), lamps(OR)) + rect(-w*.5, -8, w, 9, PLUM) + at(0, -8, circ(0, -17, 3.8, PLUM) + line('M0 -13V0M-9 -6H9', PLUM, 3))
def bough(a, n=5):   # near branch heavy with fruit, growing right from (0,0)
    o = line('M0 0C40 -14 90 -18 140 -4', PLUM, 6)
    for i, (x, y, r) in enumerate(((14, -4, -150), (30, -10, -30), (48, -12, -160), (66, -14, -24), (84, -14, -140), (104, -12, -10), (122, -8, 200), (138, -4, 80), (138, -4, 40), (26, -8, 160), (58, -12, 170), (96, -13, 165))): o += at(x, y, leaf(46, 13, '#2E9A5E', GRN), r=r)
    return o + ''.join(at(x, y, circ(0, 0, 17, OR) + circ(-4, -4, 11, '#FF9A3A') + circ(0, -15, 2.4, PLUM) + path('M-10 -6Q-8 -12 -2 -12', stroke=PITH, sw=2.4, cap='round')) for x, y in ((44, 10), (80, 14), (112, 8)))
def sky(a, w, h, cx, cy, y0=0): return rect(0, 0, w, h, a.lin(('#FFB63F', 0), ('#FF8F4A', .32), ('#FF6A84', .62), ('#F2478F', 1))) + rays(cx, cy, max(w, h)*1.2, '#FFE08A', o=.22)
B = {'main': (235, 26, PITH), 'top': (215, 22, '#FFE0EA'), 'bam': (215, 22, '#F4FFD0')}
def lights(a, k): return g('mf-bm', beams(a, *B[k]))   # outside the touchable part, so that part keeps its true size
# ── scene ──
a = Art(400, 820, 4); q = a.rng
a.add(sky(a, 400, 700, 200, 352), g('mf-sun', at(200, 352, circ(0, 0, 128, '#FFE9B0', o=.55) + slice_(a, 112))))
a.add(path('M0 420Q60 372 130 402T270 396T400 380V600H0Z', '#C2356F'), path('M0 452Q90 410 190 440T400 424V640H0Z', '#8E2350'))
a.add(at(322, 392, wheel(a, 60)))
a.add(path('M0 486Q100 452 210 478T400 466V820H0Z', GRN), *(at(x, y, a.sym(otree(a, 17, x % 5)), s=s) for x, y, s in ((12, 494, 1), (44, 486, .9), (72, 480, .8), (100, 477, .75), (126, 475, .7), (274, 480, .75), (300, 478, .75), (390, 480, .95))))
a.add(path('M0 540Q120 512 240 532T400 520V820H0Z', '#2E9A5E'), path('M200 540C190 600 120 640 60 700C20 740 0 800 -10 820H410C400 760 330 700 280 650C240 610 215 580 212 540Z', '#F7B267', o=.9), path('M200 540C190 600 120 640 60 700C20 740 0 800 -10 820H70C110 740 170 660 205 540Z', '#FFD08A', o=.7))
a.add(at(72, 566, g('mf-w', lights(a, 'top'), g('mf-s s0', st_top(a), circ(0, -40, 58, '#fff', fo=0), tap=True))), at(326, 584, g('mf-w', lights(a, 'bam'), g('mf-s s2', st_bamboo(a), circ(0, -40, 58, '#fff', fo=0), tap=True))))
a.add(at(200, 634, g('mf-w', lights(a, 'main'), g('mf-s s1', st_main(a), rect(-98, -92, 196, 96, '#fff', fo=0), tap=True))))
a.add(at(72, 0, people(100, 574, 9, 3)), at(326, 0, people(96, 592, 9, 5)), at(200, 0, people(214, 646, 17, 7, r=4)), at(200, 0, people(300, 664, 19, 9, '#35082A', r=5)))
a.add(path('M0 700Q110 676 200 700T400 690V820H0Z', DGRN), *(at(x, y, tent(w, *c)) for x, y, w, c in ((60, 722, 84, (OR, '#D9560C')), (152, 730, 70, (PITH, '#F2C99A')), (250, 730, 72, (PINK, '#C92C68')), (338, 722, 86, (YEL, '#E08F1C')))))
a.add(path('M0 742Q120 722 240 744T400 734V820H0Z', '#08332A'), at(-8, 792, bough(a), s=1.05), at(408, 796, bough(a), s=1.05, sx=-1))
a.save(OUT + 'scene.svg')
# ── covers: every stage is on ──
def night_field(a, w, y, cx, k=1):
    a.add(path(f'M0 {y-86}Q{w*.2} {y-140} {w*.42} {y-104}T{w} {y-124}V{y+60}H0Z', '#C2356F'), path(f'M0 {y-50}Q{w*.25} {y-92} {w*.5} {y-62}T{w} {y-78}V{y+60}H0Z', '#8E2350'))
    a.add(at(cx+128*k, y-74*k, wheel(a, 62*k)))
    a.add(path(f'M0 {y-16}Q{w*.25} {y-46} {w*.55} {y-22}T{w} {y-34}V{y+400}H0Z', GRN), *(at(x, y - 14 + (i % 3)*3, a.sym(otree(a, 17, i % 5)), s=(.85 + .1*(i % 3))*max(1, k*.8)) for i, x in enumerate(range(8, w, 34 if w < 500 else 58)) if abs(x-cx) > 60*k))
a = Art(400, 820, 6); a.add(sky(a, 400, 820, 200, 640))
night_field(a, 400, 640, 200); a.add(path('M0 684Q120 656 240 676T400 664V820H0Z', '#2E9A5E'), at(200, 744, lights(a, 'main') + st_main(a), s=1.4), at(200, 0, people(430, 752, 24, 7, r=5)), at(200, 0, people(430, 774, 17, 9, '#35082A', r=8)), path('M0 802Q120 790 240 804T400 796V820H0Z', '#08332A'))
a.save(OUT + 'cover.svg')
a = Art(1440, 900, 8); a.add(sky(a, 1440, 900, 400, 400), at(400, 330, circ(0, 0, 250, '#FFE9B0', o=.5) + slice_(a, 220)))
night_field(a, 1440, 706, 400, 1.7); a.add(path('M0 746Q420 700 800 740T1440 720V900H0Z', '#2E9A5E'), at(400, 806, lights(a, 'main') + st_main(a), s=2.1), at(905, 798, lights(a, 'top') + st_top(a), s=1.2), at(1230, 802, lights(a, 'bam') + st_bamboo(a), s=1.2))
a.add(at(400, 0, people(680, 816, 38, 7, r=6)), at(905, 0, people(260, 808, 17, 3, r=5)), at(1230, 0, people(250, 812, 16, 5, r=5)), at(380, 0, people(760, 842, 44, 9, '#35082A', r=9)), path('M0 866Q360 840 760 868T1440 846V900H0Z', '#08332A'), *(at(x, 872, tent(w, *c)) for x, w, c in ((880, 110, (OR, '#D9560C')), (1010, 96, (PITH, '#F2C99A')), (1130, 104, (PINK, '#C92C68')), (1262, 116, (YEL, '#E08F1C')))), at(-8, 884, bough(a), s=1.5), at(1450, 890, bough(a), s=1.5, sx=-1))
a.save(OUT + 'wide.svg')
a = Art(260, 48); a.add(line('M10 44H250', PLUM, 2.4), at(130, 44, slice_(a, 34, 7, half=True)), at(58, 44, tent(40, PINK, '#C92C68')), at(202, 44, tent(40, YEL, '#E08F1C')), at(22, 44, otree(a, 14, 2)), at(238, 44, otree(a, 14, 3))); a.save(OUT + 'divider.svg')
