"""Christian wedding (christian-wedding-001): a white Kerala church by the backwater. The guest rings its two bells; white roses open over the gable and the doors stand open."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/christian-wedding-001/assets/')
SG, SG2, SG3, WH, SH, BR = '#2F7F74', '#17544D', '#9CCFC2', '#FFFFFF', '#D3E3DE', '#C39A4B'
wall = lambda a: a.lin('#FFFFFF', '#F8FBF9', '#DCE9E5', a=0)
def wrose(a, r, blush=0):
    c = (('#FFFFFF', '#F2F4EA', '#C5CFBC'), ('#FFFFFF', '#FBEDE6', '#DDBFB2'), ('#FFFDF4', '#F6EFD8', '#D2C49C'))[blush]; o = circ(0, r*.12, r, '#6F9A8A', o=.22)
    o += ''.join(at(0, 0, path(f'M0 0C{-r*.75} {-r*.2} {-r*.7} {-r*1.05} 0 {-r*1.02}C{r*.7} {-r*1.05} {r*.75} {-r*.2} 0 0Z', a.lin(c[0], c[1], c[2]), stroke=c[2], sw=.4), r=i*72+10) for i in range(5))
    o += ''.join(at(0, 0, path(f'M0 {r*.1}C{-r*.55} 0 {-r*.52} {-r*.72} 0 {-r*.7}C{r*.52} {-r*.72} {r*.55} 0 0 {r*.1}Z', a.lin(c[0], c[1]), stroke=c[2], sw=.5), r=i*90+45) for i in range(4))
    return a.sym(o + circ(0, 0, r*.33, c[1]) + line(f'M{-r*.3} {r*.04}A{r*.3} {r*.3} 0 1 1 {r*.2} {r*.23}M{-r*.14} {r*.08}A{r*.16} {r*.16} 0 1 1 {r*.1} {r*.12}', c[2], r*.07))
def gleaf(a, l): return a.sym(leaf(l, l*.26, '#6FA98C', '#2E6B55'))
def cluster(a, n, w, h, r, seed=1, cls=None):
    q = random.Random(seed); P = [(q.uniform(-w/2, w/2), q.uniform(-h/2, h/2)) for _ in range(n)]
    o = ''.join(at(x*1.15, y*1.15, gleaf(a, r*2.1), r=q.uniform(0, 360)) for x, y in P*2) + ''.join(at(q.uniform(-w*.6, w*.6), q.uniform(-h*.65, h*.65), a.sym(''.join(circ(*pt(3.4, k*72), 1.5, '#fff') for k in range(5)) + circ(0, 0, 1.1, '#E9D9A0'))) for _ in range(n))
    return o + ''.join(at(x, y, wrose(a, r, i % 3 if i % 2 else 0), s=q.uniform(.75, 1.15), r=q.uniform(0, 72)) for i, (x, y) in enumerate(sorted(P, key=lambda t: t[1])))
def cross(s, c): return rect(-s*.09, -s, s*.18, s, c, 1) + rect(-s*.32, -s*.74, s*.64, s*.18, c, 1)
def bellg(a, h):   # bronze bell hanging from (0,0) on a green headstock
    b = a.lin('#7D5A1E', '#F3D689', '#C39A4B', '#6E4D17', a=0); return g('clap', circ(0, h*.98, h*.085, '#6E4D17')) + path(f'M0 {h*.1}C{-h*.27} {h*.12} {-h*.24} {h*.6} {-h*.42} {h*.88}Q0 {h*1.0} {h*.42} {h*.88}C{h*.24} {h*.6} {h*.27} {h*.12} 0 {h*.1}Z', b) + line(f'M{-h*.35} {h*.76}Q0 {h*.86} {h*.35} {h*.76}M{-h*.24} {h*.36}Q0 {h*.42} {h*.24} {h*.36}', '#8A6424', 1.1) + rect(-h*.36, -h*.06, h*.72, h*.17, SG2, 2)
def win(a, w, h, shut=True):   # round-headed window, sill at (0,0)
    r = w/2; d = f'M{-r} 0V{-h+r}A{r} {r} 0 0 1 {r} {-h+r}V0Z'; o = at(0, 0, path(f'M{-r-5} 0V{-h+r}A{r+5} {r+5} 0 0 1 {r+5} {-h+r}V0Z', '#E6F0EC')) + path(d, a.lin('#6FB2A5', '#F6E3B0'))
    o += line(f'M0 0V{-h}M{-r} {-h*.34}H{r}M{-r} {-h+r}H{r}', '#fff', 2) + ''.join(line(f'M0 {-h+r}L{math.cos(t)*r:.1f} {-h+r-math.sin(t)*r:.1f}', '#fff', 1.6) for t in (.8, 2.34)) + rect(-r-8, 0, w+16, 5, '#fff', 1) + rect(-r-8, 5, w+16, 2, SH)
    if shut: o += ''.join(rect(s*(r+5)+(-15 if s < 0 else 0), -h+r, 15, h-r, SG, 1) + ''.join(line(f'M{s*(r+5)+(-12.5 if s < 0 else 2.5)} {-h+r+5+k*5}h10', SG2, 1) for k in range(int((h-r-6)/5))) for s in (-1, 1))
    return o
def church_k(a, live=True):   # the whole front on (0,0): 236 wide, 420 high to the cross
    m = wall(a); o = ell(0, 3, 150, 10, SG2, o=.22)
    for s in (-1, 1): o += path(f'M{s*104} -196L{s*150} -168V0H{s*104}Z', a.lin('#EFF6F3', '#C9DDD6', a=0 if s > 0 else 180)) + path(f'M{s*100} -202L{s*156} -167L{s*154} -161L{s*100} -194Z', '#B5644A')
    o += rect(-112, -180, 224, 180, m) + rect(-112, -8, 224, 8, SH)
    gable = 'M-112 -272H112C112 -296 92 -298 84 -306C74 -316 80 -330 66 -336C56 -340 54 -350 52 -372C40 -384 20 -388 0 -404C-20 -388 -40 -384 -52 -372C-54 -350 -56 -340 -66 -336C-80 -330 -74 -316 -84 -306C-92 -298 -112 -296 -112 -272Z'
    o += rect(-104, -272, 208, 92, m) + path(gable, m) + path(gable, 'none', stroke=SG3, sw=2.4)
    for y in (-180, -272): o += rect(-118, y-6, 236, 9, '#fff', 1) + rect(-118, y+3, 236, 3, '#BFD6CF') + ''.join(rect(-114+i*9.6, y+6, 5, 4, '#DDEAE6') for i in range(24))
    for x in (-108, -56, 48, 100): o += rect(x, -170, 9, 166, '#fff') + rect(x+7, -170, 2.4, 166, SH) + rect(x-2, -172, 13, 5, '#fff') + rect(x+1, -262, 7, 80, '#fff') + rect(x+6, -262, 2, 80, SH)
    for x in (-27, 27):   # bell openings
        o += at(x, -312, path('M-21 0V-26A21 21 0 0 1 21 -26V0Z', '#E3EFEB') + path('M-17 0V-26A17 17 0 0 1 17 -26V0Z', a.lin('#4E9D92', '#8CC7BA')) + rect(-23, 0, 46, 4, '#fff')) + (at(x, -350, g('bell bl' + ('a' if x < 0 else 'b'), bellg(a, 32))) if live else at(x, -350, bellg(a, 32)))
    o += at(0, -290, circ(0, 0, 11, '#E3EFEB') + circ(0, 0, 8.4, SG) + ring(4, 0, petal(8, 3.2, '#F6E3B0'))) + at(0, -402, cross(28, BR)) + ell(0, -402, 9, 3, '#fff') + ''.join(at(s*66, -338, circ(0, -5, 5, '#fff', stroke=SG3, sw=1) + rect(-4, -1, 8, 4, '#fff')) for s in (-1, 1))
    o += at(0, -196, win(a, 38, 58)) + ''.join(at(s*76, -196, win(a, 22, 48, False)) for s in (-1, 1)) + ''.join(at(s*78, -60, win(a, 26, 66, False)) for s in (-1, 1))
    o += path('M-42 0V-90A42 42 0 0 1 42 -90V0Z', '#E3EFEB') + path('M-34 0V-90A34 34 0 0 1 34 -90V0Z', a.lin('#FFF6D8', '#F8DDA0', '#F2C877')) + at(0, -34, glow(a, 40, '#FFFDF0', .9)) + at(0, -44, cross(30, '#A9782E')) + rect(-15, -44, 30, 5, '#fff') + rect(-13, -39, 26, 18, '#FDF9EE') + ''.join(rect(s*10-1, -56, 2, 12, '#fff') + at(s*10, -56, flame(7)) for s in (-1, 1)) + path('M-9 0L-4 -22H4L9 0Z', '#F4F8F5')
    fan = ''.join(line(f'M0 -90L{math.cos(t)*34:.1f} {-90-math.sin(t)*34:.1f}', '#fff', 1.8) for t in (.52, 1.05, 1.57, 2.09, 2.62)) + line('M-34 -90H34', '#fff', 3)
    for s in (-1, 1): o += g('dr ' + ('dl' if s < 0 else 'dd'), rect(-34 if s < 0 else 0, -90, 34, 90, a.lin('#3A9184', SG2)) + ''.join(rect((-29 if s < 0 else 5), y, 24, 24, 'none', 1, stroke=SG3, sw=1.2) for y in (-84, -56, -28)) + circ(s*4, -42, 2, BR))
    return o + path('M-34 -90A34 34 0 0 1 34 -90Z', a.lin('#F6E3B0', '#6FB2A5'), o=.9) + fan
def water(a, y, h, W=400): return rect(0, y, W, h, a.lin('#CDE9E1', '#7DBDB0', '#4E9D92')) + ''.join(line(f'M{(i*97) % W} {y+6+i*h/16}h{20+(i*13) % 40}', '#fff', 1.1, o=.55) for i in range(15))
def boat(a, w): return path(f'M{-w*.5} {-w*.16}Q{-w*.4} 0 {-w*.2} 0H{w*.2}Q{w*.4} 0 {w*.5} {-w*.2}Q{w*.36} {-w*.09} {w*.2} {-w*.08}H{-w*.2}Q{-w*.36} {-w*.08} {-w*.5} {-w*.16}Z', '#3E4F48') + path(f'M{-w*.22} {-w*.08}Q{-w*.2} {-w*.24} 0 {-w*.25}Q{w*.2} {-w*.24} {w*.22} {-w*.08}Z', '#C9A368') + line(f'M{-w*.2} 3H{w*.24}', '#fff', 1, o=.7)
def farshore(y, W=400): r = random.Random(5); return path(f'M0 {y}' + ''.join(f'q{W/44} {-r.uniform(10, 26):.1f} {W/22} 0' for _ in range(22)) + 'V%dH0Z' % (y+4), '#8FC3B3', o=.8)
def scene(a):
    W, H = 400, 820
    a.add(rect(0, 0, W, 590, a.lin('#BFE3DA', '#DDF1EA', '#FBF6EA')), g('sunrise', at(200, 400, glow(a, 250, '#FFF6D8', .95))), *(at(x, y, cloud(w, '#fff', .8)) for x, y, w in ((52, 254, 74), (352, 286, 90))), farshore(560), water(a, 560, 74), at(48, 594, boat(a, 58)))
    a.add(at(34, 640, palm(a, 250, ('#5FA98A', '#256A55'))), at(352, 640, palm(a, 290, ('#5FA98A', '#256A55')), ), at(8, 640, palm(a, 180, ('#7DBDA0', '#3A7F68'))), at(386, 640, palm(a, 190, ('#7DBDA0', '#3A7F68'))))
    a.add(rect(0, 626, W, 200, a.lin('#A9D3B4', '#6FAE8F', '#3F8068')), path('M176 640H224L300 820H100Z', a.lin('#FBF9F1', '#EFE9DA')), ''.join(line(f'M{176-i*i*1.9-i*3} {640+i*i*4.4+i*8}H{224+i*i*1.9+i*3}', '#D8CFBA', 1.2) for i in range(1, 6)))
    a.add(at(200, 640, church_k(a)), rect(140, 636, 120, 6, '#fff', 1), rect(130, 642, 140, 7, '#EEF4F1', 1), rect(130, 649, 140, 2, '#BFD6CF'))
    for i, (x, y, n, w, h, r) in enumerate(((148, 604, 7, 22, 30, 7), (252, 604, 7, 22, 30, 7), (152, 566, 6, 16, 30, 6), (248, 566, 6, 16, 30, 6), (166, 528, 6, 24, 18, 6), (234, 528, 6, 24, 18, 6), (200, 510, 8, 40, 14, 7))):   # roses climbing round the door
        a.add(at(x, y, g('bud', cluster(a, n, w, h, r, i+1), st=f'--i:{i//2}')))
    for s in (-1, 1): a.add(at(200+s*62, 368, g('bud', at(0, 0, cluster(a, 6, 40, 13, 6, 9+s), r=s*24), st='--i:4')), at(200+s*92, 456, g('bud', cluster(a, 6, 34, 12, 6, 12+s), st='--i:5')), at(200+s*40, 456, g('bud', cluster(a, 5, 30, 10, 5.4, 15+s), st='--i:6')))
    a.add(g('waves', *(at(200, 316, line(f'M{-r*.94:.0f} {-r*.34:.0f}A{r} {r} 0 0 0 {-r*.94:.0f} {r*.34:.0f}M{r*.94:.0f} {-r*.34:.0f}A{r} {r} 0 0 1 {r*.94:.0f} {r*.34:.0f}', '#fff', 3), r=0) for r in (92, 112, 132))))
    for s in (-1, 1): a.add(at(200+s*142, 742, cluster(a, 17, 118, 66, 13, 20+s)), at(200+s*176, 806, cluster(a, 13, 100, 60, 15, 30+s)), at(200+s*92, 676, cluster(a, 7, 40, 18, 7, 25+s)))
def lace(a, W, y, n, d):   # a scalloped lace hem hanging from y
    s = W/n; o = ''
    for i in range(n): x = s*(i+.5); o += at(x, y, a.sym(path(f'M{-s/2} 0V{d*.4}A{s/2} {d*.6} 0 0 0 {s/2} {d*.4}V0Z', '#fff', o=.94) + ''.join(at(0, d*.42, petal(d*.36, d*.1, SG3), r=q) for q in range(0, 360, 45)) + ''.join(circ(math.cos(t)*s*.41, d*.4+math.sin(t)*d*.48, s*.045, SG3) for t in (.15, .6, 1.1, 1.57, 2.04, 2.54, 2.99)) + line(f'M{-s/2} {d*.08}H{s/2}', SG3, 1, dash='2 2')))
    return o
def cover(a):
    W, H = 400, 480
    a.add(rect(0, 0, W, H, '#F4FAF7'), rect(0, 0, W, 360, wall(a)))
    d = 'M62 372V150A138 138 0 0 1 338 150V372Z'; cp = a.clip(path(d, '#fff'))
    a.add(path('M46 372V150A154 154 0 0 1 354 150V372Z', '#E3EFEB'), f'<g clip-path="{cp}">' + rect(0, 0, W, 300, a.lin('#BFE3DA', '#E6F4EE', '#FBF3DE')) + at(220, 190, glow(a, 170, '#FFF6D8', .95)) + farshore(262) + water(a, 262, 120) + at(270, 292, boat(a, 72)) + at(112, 280, palm(a, 170, ('#5FA98A', '#256A55'))) + at(86, 290, palm(a, 130, ('#7DBDA0', '#3A7F68'))) + path('M40 274Q90 256 190 260Q290 260 318 270Q290 282 190 280Q90 284 40 274Z', a.lin('#A9D3B4', '#5E9F82')) + at(196, 270, church_k(a, False).replace('class="dr dl"', 'opacity="0"').replace('class="dr dd"', 'opacity="0"'), s=.34) + '</g>', path(d, 'none', stroke='#fff', sw=5), path('M46 372V150A154 154 0 0 1 354 150V372', 'none', stroke=SG3, sw=1.6))
    a.add(rect(0, 356, W, 124, a.lin(('#FFFFFF', 0), ('#E4F1EC', .5), ('#F1F8F5', 1))), rect(0, 356, W, 3, '#fff'), lace(a, W, 398, 9, 46), rect(0, 392, W, 7, '#fff'), line('M0 396H400', SG3, 1.2, dash='3 3'))
    # a closed Bible with two rings on it
    a.add(at(256, 384, ell(4, 6, 88, 10, SG2, o=.2) + path('M-78 0L-62 -30H70L86 0Z', a.lin('#24685F', SG2)) + path('M-78 0H86V13H-78Z', '#F7EFD9') + ''.join(line(f'M-76 {3+i*3}H85', '#CDBD94', .7) for i in range(4)) + path('M-78 12H86V16H-78Z', SG2) + path('M-78 0V16H-82Q-85 8 -78 0Z', SG2) + at(-4, -6, f'<g transform="scale(1 .62)">{cross(30, BR)}</g>') + line('M58 0V34L64 28L70 34V0', '#E9D59B', 1, o=0)))
    for x, y in ((282, 366), (300, 363)): a.add(ell(x, y, 13, 7.6, 'none', stroke='#8F6A22', sw=4.4), ell(x, y-.8, 13, 7.6, 'none', stroke='#F6DC94', sw=2.6))
    a.add(at(126, 384, ell(0, 6, 84, 9, SG2, o=.2) + ''.join(at(-10+i*5, 0, line('M0 -30Q14 -6 46 4', '#3F8068', 2.4), r=-i*4) for i in range(5)) + at(-2, -40, cluster(a, 22, 124, 66, 17, 44))), path('M150 366C176 372 176 400 164 430M150 366C166 380 154 404 140 424', 'none', stroke='#fff', sw=6), path('M150 366C176 372 176 400 164 430M150 366C166 380 154 404 140 424', 'none', stroke=SG3, sw=.8))
    for s in (-1, 1): a.add(at(200+s*158, 40, cluster(a, 13, 90, 60, 13, 50+s)), at(200+s*186, 110, cluster(a, 7, 30, 80, 10, 60+s)))
a = Art(400, 820); scene(a); a.save(OUT+'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT+'cover.svg')
a = Art(240, 40); a.add(line('M16 24Q60 8 104 22M224 24Q180 8 136 22', SG, 1.3), *(at(x, y, gleaf(a, 13), r=r) for x, y, r in ((40, 17, 60), (62, 15, 130), (84, 17, 60), (200, 17, -60), (178, 15, -130), (156, 17, -60))), at(120, 21, wrose(a, 14)), at(100, 24, wrose(a, 8, 1)), at(140, 24, wrose(a, 8, 1))); a.save(OUT+'divider.svg')
