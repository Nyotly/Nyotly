"""Award ceremony (award-ceremony-001): a violet velvet cover is drawn up on a silver cord; lines of light build a crystal trophy."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/award-ceremony-001/assets/')
P = lambda pts: 'M' + 'L'.join(f'{x} {y}' for x, y in pts) + 'Z'
# the crystal: a tall centre blade and two wings, each a set of facets (standing on 0,0; 300 high)
SHARDS = [   # (facets [(points, colour a, colour b)], outline)
  ([([(0, -300), (-34, -214), (-6, -196)], '#FFFFFF', '#CDBBF2'), ([(0, -300), (-6, -196), (36, -222)], '#B79CEB', '#8A63D2'), ([(-34, -214), (-6, -196), (-14, -40), (-30, -52)], '#E9E0FF', '#A98BE3'), ([(-6, -196), (36, -222), (30, -56), (-14, -40)], '#9A75DC', '#5B2A9D')], [(0, -300), (36, -222), (30, -56), (-14, -40), (-30, -52), (-34, -214)]),
  ([([(-94, -236), (-84, -150), (-62, -160)], '#FFFFFF', '#DCD0F8'), ([(-94, -236), (-62, -160), (-46, -176)], '#C6B0F0', '#9A78DA'), ([(-84, -150), (-62, -160), (-34, -40), (-46, -46)], '#F1EBFF', '#B79CEB'), ([(-62, -160), (-46, -176), (-37, -70), (-34, -40)], '#A98BE3', '#6E3DB4')], [(-94, -236), (-46, -176), (-37, -70), (-34, -40), (-46, -46), (-84, -150)]),
  ([([(94, -236), (84, -150), (62, -160)], '#8A63D2', '#5B2A9D'), ([(94, -236), (62, -160), (46, -176)], '#E9E0FF', '#B79CEB'), ([(84, -150), (62, -160), (34, -40), (46, -46)], '#7A4CC4', '#43197C'), ([(62, -160), (46, -176), (37, -70), (34, -40)], '#D9CBFA', '#9A75DC')], [(94, -236), (46, -176), (37, -70), (34, -40), (46, -46), (84, -150)])]
def silver(a, ang=0): return a.lin('#6E6884', '#F7F6FC', '#A9A4BC', '#E6E3F0', '#5F5975', a=ang)
def foot(a): s = silver(a); return ell(0, 6, 92, 13, '#2A1147', o=.28) + path('M-66 4V-8Q-66 -14 -58 -16L-34 -24V-34H34V-24L58 -16Q66 -14 66 -8V4Q0 16 -66 4Z', s) + ell(0, -34, 34, 6, '#F7F6FC') + line('M-64 -7Q0 5 64 -7', '#FFFFFF', 1.4, o=.8)
def facets(a, fs): return ''.join(path(P(p), a.lin(c, d, a=70), stroke='#fff', sw=.8, so=.75, join='round') for p, c, d in fs)
def ringband(a, front): s = a.lin('#8C86A3', '#FFFFFF', '#A9A4BC', '#F2F0F8', '#6E6884', a=0); return at(0, -104, path('M-92 0A92 23 0 0 0 92 0A92 27 0 0 1 -92 0Z' if front else 'M-92 0A92 23 0 0 1 92 0A92 18 0 0 0 -92 0Z', s, t='rotate(-9)'))
def crystal(a): return ringband(a, False) + facets(a, SHARDS[1][0]) + facets(a, SHARDS[2][0]) + facets(a, SHARDS[0][0]) + ringband(a, True) + ''.join(at(x, y, spark(s)) for x, y, s in ((-34, -214, 11), (60, -164, 8), (-88, -230, 7)))
def spark(r, c='#fff'): return path(f'M0 {-r}Q0 0 {r} 0Q0 0 0 {r}Q0 0 {-r} 0Q0 0 0 {-r}Z', c)
def cloth(a):   # velvet falling from a knob at (0,-330) over the hidden shape to the plinth at 0
    v = lambda *c: a.lin(*c, a=8)
    o = path('M-14 -326C-40 -300 -44 -270 -70 -246C-104 -224 -104 -150 -108 -96C-112 -50 -122 -18 -130 16Q-112 28 -96 16Q-78 32 -58 18Q-36 34 -14 19Q8 34 30 18Q52 33 72 17Q92 30 108 17Q120 24 130 14C120 -22 112 -50 108 -98C104 -152 104 -226 70 -248C44 -270 40 -300 14 -326Z', v('#3A1268', '#6D35B8', '#4B1C86', '#7E46CB', '#35105F'))
    for d, c, w in (('M-8 -322C-26 -270 -58 -236 -66 -150C-72 -80 -82 -30 -88 16', '#2A0A50', 9), ('M-2 -322C-10 -240 -34 -180 -36 -100C-38 -50 -42 -10 -46 20', '#2A0A50', 11), ('M4 -322C10 -240 24 -190 22 -110C22 -60 26 -10 30 18', '#2A0A50', 10), ('M8 -322C26 -270 62 -236 68 -150C74 -80 78 -30 86 16', '#2A0A50', 9)): o += line(d, c, w, o=.42)
    for d, w in (('M-6 -318C-20 -262 -48 -230 -52 -140C-56 -70 -64 -30 -70 10', 5), ('M1 -318C0 -240 -8 -180 -8 -100C-8 -50 -10 -10 -10 14', 6), ('M7 -318C20 -250 44 -220 46 -140C48 -80 52 -30 56 10', 5), ('M-60 -246C-90 -210 -92 -130 -104 -40', 4)): o += line(d, '#A97BEA', w, o=.5)
    e = 'M-130 16Q-112 28 -96 16Q-78 32 -58 18Q-36 34 -14 19Q8 34 30 18Q52 33 72 17Q92 30 108 17Q120 24 130 14'
    return o + line(e, '#8C86A3', 7) + line(e, '#F2F0F8', 4) + line(e, '#A9A4BC', 1.2, t='translate(0 -7)') + circ(0, -330, 13, silver(a), stroke='#6E6884', sw=1) + circ(0, -347, 7, 'none', stroke='#A9A4BC', sw=4)
def hall(a, w, h, floor, cx):   # a pale silver apse: nested arches, each a step lighter
    o = rect(0, 0, w, h, a.lin('#CFCADF', '#E9E6F2', '#F6F4FB'))
    for i, (r, c) in enumerate(((330, '#D8D3E6'), (270, '#E1DDED'), (212, '#EAE7F3'), (156, '#F5F3FA'))):
        top = floor - 330 + (3 - i) * -34; o += path(f'M{cx-r} {floor}V{top}A{r} {r*.86} 0 0 1 {cx+r} {top}V{floor}Z', c) + line(f'M{cx-r} {floor}V{top}A{r} {r*.86} 0 0 1 {cx+r} {top}V{floor}', '#FFFFFF', 2.4) + line(f'M{cx-r-3} {floor}V{top}A{r+3} {r*.86+3} 0 0 1 {cx+r+3} {top}V{floor}', '#A79FC2', 1, o=.7)
    return o + rect(0, floor, w, h - floor, a.lin('#BDB6D2', '#8F86AD')) + ''.join(line(f'M{cx+k*34} {floor}L{cx+k*150} {h}', '#fff', 1.2, o=.4) for k in range(-9, 10)) + ''.join(line(f'M0 {floor+y}H{w}', '#fff', 1, o=.35) for y in (14, 38, 76, 130, 200))
def plinth(a):   # top at (0,0)
    f = a.lin('#7A7396', '#F7F6FC', '#CFCADF', '#8C86A3', a=0); d = a.lin('#4B1C86', '#6D35B8', '#35105F', a=0)
    return ell(0, 152, 150, 20, '#2A1147', o=.3) + rect(-112, 14, 224, 134, d) + ''.join(rect(-104 + i * 26, 24, 5, 114, '#8F5FDB', 2, o=.35) for i in range(9)) + path('M-124 0H124L116 18H-116Z', f) + rect(-128, 142, 256, 14, f, 2) + ell(0, 0, 124, 14, '#EFEDF6', stroke='#A9A4BC', sw=1) + at(0, 82, circ(0, 0, 30, silver(a)) + circ(0, 0, 25, '#43197C') + ''.join(at(0, 13, at(0, 0, path('M0 0C-5 -3 -6 -9 -1 -13C4 -9 5 -4 0 0Z', '#E6E3F0'), r=q) if 0 else '') for q in ()) + ''.join(at(*pt(15, 90 + s * k), path('M0 0C-5 -3 -6 -9 0 -13C6 -9 5 -3 0 0Z', '#E6E3F0'), r=s * k * .9 + s * 60, s=.75) for s in (-1, 1) for k in (20, 52, 84, 116)) + star5(7.5, '#fff'))
def rays(a, l, c='#fff', n=20, o=.7): return ''.join(at(0, 0, path(f'M0 0L{-l*.035} {-l}H{l*.035}Z', a.lin((c, 0, 0), (c, 1, o))), r=i * 360 / n) for i in range(n))
def scene():
    a = Art(); X, Y = 200, 584; a.add(hall(a, 400, 820, 640, 200), g('ac-halo', at(X, 420, circ(0, 0, 230, a.rad(('#FFFFFF', 0, 1), ('#D9C6FF', .5, .75), ('#B79CEB', 1, 0))))), g('ac-rays', at(X, 420, rays(a, 330))))
    for i, x in enumerate((26, 374)): a.add(at(x, 640, rect(-9, -250, 18, 250, silver(a), 3) + rect(-15, -262, 30, 14, silver(a), 3) + rect(-15, -12, 30, 14, silver(a), 3) + at(0, -262, g(f'ac-orb', circ(0, -24, 46, a.rad(('#fff', 0, .9), ('#C9B0FF', 1, 0)))) + circ(0, -24, 20, a.rad('#FFFFFF', '#C9BEE6', cx=.38, cy=.3, r=.8)))))
    a.add(at(X, Y, plinth(a)))
    for i, (x1, y1, x2, y2) in enumerate(((-20, 300, X - 90, Y - 230), (420, 300, X + 90, Y - 230), (-20, 470, X - 40, Y - 60), (420, 470, X + 40, Y - 60), (120, -20, X, Y - 300), (280, -20, X, Y - 300))): a.add(g(f'ac-beam r{i}', line(f'M{x1} {y1}L{x2} {y2}', '#7A3FD0', 2) + line(f'M{x1} {y1}L{x2} {y2}', '#fff', .8)))
    a.add(at(X, Y - 2, g('ac-solid', foot(a) + crystal(a))))
    for i, (fs, out) in enumerate(SHARDS): a.add(g(f'ac-wire q{i}', at(X, Y - 2, ''.join(path(P(p), 'none', stroke='#6D28C9', sw=1.8, join='round') for p, *_ in fs) + path(P(out), 'none', stroke='#6D28C9', sw=3, join='round'))))
    a.add(g('ac-glint', *(at(X + x, Y + y, spark(s)) for x, y, s in ((-4, -300, 26), (-94, -236, 16), (94, -236, 16)))))
    a.add(g('ac-cloth', at(X, Y, line('M0 -350V-1200', '#8C86A3', 3) + line('M-1 -350V-1200', '#F2F0F8', 1) + cloth(a)))); a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(hall(a, 400, 480, 398, 200), at(200, 225, circ(0, 0, 230, a.rad(('#FFFFFF', 0, 1), ('#D9C6FF', .5, .7), ('#B79CEB', 1, 0))) + rays(a, 330)))
    drape = 'M-10 402C40 350 70 392 118 386C160 380 176 402 222 392C270 380 300 402 342 384C372 372 392 384 410 366V490H-10Z'
    a.add(path(drape, a.lin('#7E46CB', '#4B1C86', '#2F0C58')), line('M-10 402C40 350 70 392 118 386C160 380 176 402 222 392C270 380 300 402 342 384C372 372 392 384 410 366', '#F2F0F8', 4), *(line(d, c, w, o=.5) for d, c, w in (('M30 384Q70 430 40 482', '#A97BEA', 7), ('M110 394Q130 440 104 482', '#2A0A50', 11), ('M300 396Q270 440 290 482', '#A97BEA', 7), ('M352 388Q330 430 350 482', '#2A0A50', 11), ('M180 410Q200 440 180 482', '#A97BEA', 5))))
    a.add(at(200, 424, foot(a) + crystal(a), s=1.2), at(195, 64, spark(22)), at(88, 140, spark(13)), at(312, 141, spark(13)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 46); s = a.lin('#8C86A3', '#D8D3E6', a=0); a.add(line('M8 28H92M148 28H232', '#8C86A3', 1.4), at(8, 28, spark(5, '#6D35B8')), at(232, 28, spark(5, '#6D35B8')), at(120, 44, facets(a, SHARDS[1][0]) + facets(a, SHARDS[2][0]) + facets(a, SHARDS[0][0]) + path('M-60 0V-14L-34 -34H34L60 -14V0Z', '#6E6884'), s=.142)); a.save(OUT + 'divider.svg')
