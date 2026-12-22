"""Baisakhi (baisakhi-001): a wall of ripe wheat; a gust parts it and the village mela appears: dhol, tied sheaves, sickle, lassi."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/baisakhi-001/assets/')
PINK, DEEP, TEAL, MUST = '#D8246B', '#9C1449', '#0B6670', '#F2B019'
def ear(a, l=62, c=('#FFE08A', '#E9A92C', '#A8690F')):   # an ear of wheat growing up from (0,0)
    o = ''.join(line(f'M{s*2} {-l*(.12+.13*i)}Q{s*l*.13} {-l*(.42+.13*i)} {s*l*(.17-.012*i)} {-l*(.68+.13*i)}', c[1], .7) for i in range(7) for s in (-1, 1))
    f = a.lin(c[0], c[1], c[2], a=60)
    for i in range(7):
        for s in (-1, 1): o += at(s * l * .035, -l * .125 * i, petal(l * .25, l * .068, f, stroke=c[2], sw=.4), r=s * (27 - i * 1.6))
    return o + at(0, -l * .84, petal(l * .24, l * .06, f, stroke=c[2], sw=.4))
def stalk(a, h=420, bend=18, c=('#E9B23A', '#B9801C'), l=62, leafy=True):   # stem with a drooping ear, base at (0,0)
    o = line(f'M0 0C{-bend*.2} {-h*.4} {bend*.1} {-h*.75} {bend} {-h+l*.8}', c[1], 2.6) + line(f'M-.8 0C{-bend*.2-.8} {-h*.4} {bend*.1-.8} {-h*.75} {bend-.6} {-h+l*.8}', '#FFE39A', .8)
    if leafy: o += path(f'M0 {-h*.3}C12 {-h*.42} 26 {-h*.46} 44 {-h*.4}C28 {-h*.42} 14 {-h*.37} 1 {-h*.27}Z', '#D39A2A') + path(f'M0 {-h*.48}C-10 {-h*.6} -22 {-h*.64} -38 {-h*.58}C-24 {-h*.6} -11 {-h*.55} -1 {-h*.45}Z', '#A9731A')
    return o + at(bend, -h + l * .8, ear(a, l), r=bend * .9)
def phul(a, s=40, bg='#A3163F'):   # one phulkari block: a diamond of satin stitches whose sheen turns in each quarter
    def q(c1, c2, r_): return at(0, 0, path(f'M0 0L{s*.44} 0L0 {-s*.44}Z', c1) + ''.join(line(f'M{s*.06*i+1} -1L{s*.06*i+1} {-s*.44+s*.06*i+2}', c2, 1.1, o=.75) for i in range(1, 7)), r=r_)
    return q('#FFC531', '#FFE58F', 0) + q('#F28A17', '#FFC062', 90) + q('#FFC531', '#FFE58F', 180) + q('#F28A17', '#FFC062', 270) + at(0, 0, rect(-s * .1, -s * .1, s * .2, s * .2, PINK) + rect(-s * .045, -s * .045, s * .09, s * .09, '#fff'), r=45)
def phul_tile(a, s=40, bg='#A3163F'): return a.tile(s, s, rect(0, 0, s, s, bg) + at(s / 2, s / 2, phul(a, s)) + ''.join(at(x, y, rect(-s * .07, -s * .07, s * .14, s * .14, '#19A7A8'), r=45) for x in (0, s) for y in (0, s)))
def dhol3(a, w=230):   # the big Punjabi dhol, lying on its side, its right skin turned to us; centre at (0,0)
    h = w * .3; wood = a.lin('#F7A83B', '#D4581C', '#8A2A10', '#5E170A')
    o = path(f'M{-w*.42} {-h*.82}Q0 {-h*1.42} {w*.4} {-h*.86}V{h*.86}Q0 {h*1.42} {-w*.42} {h*.82}Q{-w*.52} 0 {-w*.42} {-h*.82}Z', wood)
    o += path(f'M{-w*.1} {-h*1.12}Q0 {-h*1.17} {w*.1} {-h*1.12}Q{w*.15} 0 {w*.1} {h*1.12}Q0 {h*1.17} {-w*.1} {h*1.12}Q{-w*.05} 0 {-w*.1} {-h*1.12}Z', a.lin('#19A7A8', '#0B6670', '#06444B'))
    o += ''.join(at(w * .025, y * h, phul(a, 32)) for y in (-.72, -.24, .24, .72))
    n = 8
    for i in range(n):   # rope lacing: V shapes from ring to ring
        y1, y2 = -h * .8 + h * 1.6 * i / n, -h * .8 + h * 1.6 * (i + .5) / n
        o += line(f'M{-w*.44} {y1}Q0 {y1*1.45} {w*.4} {y2*1.06}M{-w*.44} {y1+h*.2}Q0 {(y1+h*.2)*1.45} {w*.4} {y2*1.06}', '#FFF1CF', 1.7)
    o += path(f'M{-w*.42} {-h*.86}Q{-w*.53} 0 {-w*.42} {h*.86}L{-w*.385} {h*.9}Q{-w*.49} 0 {-w*.385} {-h*.9}Z', '#6B2410')
    o += ell(w * .4, 0, w * .125, h * .98, '#6B2410') + ell(w * .41, 0, w * .112, h * .9, a.rad(('#FFF9E8', 0), ('#F4E0B8', .75), ('#D9B376', 1), cx=.4, cy=.35, r=.75), stroke='#B9801C', sw=1.2) + ell(w * .41, h * .06, w * .045, h * .36, '#C99A5B', o=.45)
    for k, c in ((-.3, PINK), (-.36, MUST), (-.25, '#19A7A8')): o += line(f'M{w*k} {h*1.0}q-3 14 1 {h*.42}', c, 2) + at(w * k, h * 1.42, path('M-6 0H6L9 24Q0 28 -9 24Z', c) + rect(-5, -4, 10, 6, '#FFE58F', 2))
    return o
def dagga(a, l=120): return line(f'M0 0Q{l*.05} {-l*.5} 0 {-l*.86}Q{-l*.03} {-l*1.02} {-l*.2} {-l*.98}', '#7A3A14', 7) + line(f'M-1.6 -4Q{l*.05-1.6} {-l*.5} -1.6 {-l*.86}', '#D98B45', 1.8) + rect(-6, -18, 12, 14, PINK, 3)
def tilli(a, l=130): return line(f'M0 0Q3 {-l*.5} 9 {-l}', '#C98B3A', 3.4) + line(f'M-.6 -2Q2.4 {-l*.5} 8.4 {-l}', '#FFE3A0', 1) + rect(-4, -14, 8, 10, '#19A7A8', 2)
def sheaf(a, h=210):   # a gaddi: cut wheat tied at the waist
    r = random.Random(5); o = ''
    for i in range(23): x = -11 + i; o += line(f'M{x*1.4} {-h*.38}Q{x*2.2} {-h*.18} {x*5.2} {-3-r.random()*7}', ('#C98716', '#E9B23A', '#B9801C', '#F6CE62')[i % 4], 3.6)
    e = a.sym(ear(a, 62))
    for k, (n, l_) in enumerate(((11, .62), (10, .5), (8, .4))):
        for i in range(n): t = (i / (n - 1) - .5); d = t * (76 - k * 8); x, y = pt(h * l_, d - 90); o += line(f'M{t*24} {-h*.36}L{x} {y-h*.36}', '#D99A22', 2.4) + at(x, y - h * .34, e, s=.98 - k * .05, r=d * 1.1)
    return o + path(f'M-26 {-h*.44}Q0 {-h*.4} 26 {-h*.44}L24 {-h*.33}Q0 {-h*.29} -24 {-h*.33}Z', a.lin('#E8397E', '#9C1449')) + line(f'M-25 {-h*.4}Q0 {-h*.36} 25 {-h*.4}', '#FFC531', 2, dash='3 3') + at(10, -h * .36, path('M0 0Q-18 16 -10 42L2 38Q-4 18 6 2ZM0 0Q14 18 10 36L22 34Q22 14 6 -2Z', '#D8246B'))
def datri(a, s=1): return at(0, 0, line('M0 0C-4 -34 10 -62 46 -66C70 -68 88 -52 92 -34', '#5E6B73', 8) + line('M0 -2C-2 -34 12 -59 46 -63C68 -65 84 -51 89 -36', '#E3ECEF', 2.4) + path('M-6 -4H7L9 40Q0 46 -8 40Z', a.lin('#7A3A14', '#D98B45', '#5E2A0E', a=0)) + rect(-7, -8, 15, 7, '#F6CE62', 2), s=s)
def lassi(a, h=74): b = a.lin('#8A5A12', '#FCE28A', '#C98B22', '#7A4C0E', a=0); return shadow(h * .34) + path(f'M{-h*.24} 0H{h*.24}L{h*.36} {-h}H{-h*.36}Z', b) + line(f'M{-h*.29} {-h*.3}H{h*.29}M{-h*.33} {-h*.72}H{h*.33}', '#7A4C0E', 1.2) + ell(0, -h, h * .37, h * .1, '#8A5A12') + ell(0, -h * 1.02, h * .34, h * .1, '#FFFDF4') + ''.join(circ(x * h, -h * 1.05 + y, r_, '#fff') for x, y, r_ in ((-.17, 0, 6), (0, -3, 8), (.16, 1, 6))) + ell(4, -h * 1.08, 5, 2, '#F6CE62')
def gurdwara(a, h=92):   # far away, white, across the fields; the Nishan Sahib beside it
    w = '#FFFDF4'; s = '#CFE3DD'
    def dome(x, r, y): return at(x, y, path(f'M{-r} 0C{-r*1.3} {-r*.8} {-r*.45} {-r*1.25} 0 {-r*1.75}C{r*.45} {-r*1.25} {r*1.3} {-r*.8} {r} 0Z', a.lin(w, w, s, a=0)) + line(f'M0 {-r*1.7}V{-r*2.2}', '#E9A92C', 1.5) + circ(0, -r * 2.2, 1.6, '#E9A92C') + rect(-r * 1.15, -1, r * 2.3, 3, s))
    o = rect(-h * .55, -h * .36, h * 1.1, h * .36, a.lin(w, s, a=0)) + rect(-h * .3, -h * .6, h * .6, h * .28, w) + ''.join(at(x * h, -2, path(pointed(h * .11, h * .24), '#7FB5B2')) for x in (-.44, -.29, .29, .44)) + at(0, -1, path(pointed(h * .2, h * .32), '#4E9A9B')) + ''.join(at(x * h, -h * .38, path(pointed(h * .08, h * .15), '#7FB5B2')) for x in (-.2, 0, .2))
    return o + dome(0, h * .17, -h * .6) + dome(-h * .45, h * .07, -h * .36) + dome(h * .45, h * .07, -h * .36) + line(f'M{h*.74} 0V{-h*1.3}', '#E0A21A', 2.4) + g('bk-flag', path(f'M{h*.74} {-h*1.28}L{h*1.12} {-h*1.12}L{h*.74} {-h*.97}Z', '#FFC928'))
def land(a, W, y, H):   # sky is drawn before; fields, village, tubewell from the horizon y down
    r = a.rng; o = ''
    for i in range(16): x = r.uniform(-10, W + 10); o += '' if W * .28 < x < W * .78 else at(x, y + 3, tree(a, r.uniform(26, 46), ('#3E8E6E', '#1F6B5C'), '#3B5B4A'))
    o += at(W * .5, y + 3, gurdwara(a, 100)); o += ''.join(at(x, y + 4, rect(-w / 2, -h_, w, h_, c) + rect(-w / 2, -h_, w, 3, '#8A4A22') + rect(-3, -h_ * .55, 6, h_ * .55, '#7A3A14')) for x, w, h_, c in ((W * .2, 34, 20, '#F1C99A'), (W * .13, 26, 26, '#E7B07A'), (W * .85, 36, 22, '#F1C99A')))
    o += rect(0, y, W, H - y, a.lin('#F6CC54', '#E9A92C', '#C98716'))
    for k in range(10):
        yy = y + 4 + k * k * 2.3; o += path(f'M0 {yy}Q{W*.3} {yy-6-k} {W*.55} {yy+1}T{W} {yy-2}V{yy+5+k*4}H0Z', ('#FFDD78', '#E3A02A')[k % 2], o=.55)
    for i in range(110):
        t = r.random() ** 1.5; yy = y + 8 + t * 180; o += line(f'M{r.uniform(0,W):.0f} {yy:.0f}v{-4-t*14:.0f}', '#FFE79C' if i % 3 else '#B9771A', .8 + t * 1.4, o=.8)
    return o
def skyart(a, W, H, y): return rect(0, 0, W, H, a.lin(('#0A7480', 0), ('#2FA7A6', .3), ('#9BD8BF', .5), ('#FFE9A6', y / H), ('#FFD467', 1))) + at(W * .5, y - 26, glow(a, 210, '#FFF3B0', .95))
def birds(cls, pts, c='#0A4A52'): return g(cls, *(line(f'M{x-9*s:.1f} {y-4*s:.1f}Q{x-4*s:.1f} {y-7*s:.1f} {x} {y}Q{x+4*s:.1f} {y-7*s:.1f} {x+9*s:.1f} {y-4*s:.1f}', c, 1.9) for x, y, s in pts))
def cloth(a, W, y, h):   # the phulkari spread on the ground
    return path(f'M-6 {y+12}Q{W*.25} {y-6} {W*.5} {y+4}T{W+6} {y+8}V{y+h}H-6Z', phul_tile(a, 44)) + path(f'M-6 {y+12}Q{W*.25} {y-6} {W*.5} {y+4}T{W+6} {y+8}V{y+h}H-6Z', a.lin(('#FFD467', 0, .25), ('#3b0418', 1, .4))) + line(f'M-6 {y+12}Q{W*.25} {y-6} {W*.5} {y+4}T{W+6} {y+8}', '#FFC531', 5) + line(f'M-6 {y+17}Q{W*.25} {y-1} {W*.5} {y+9}T{W+6} {y+13}', '#0B6670', 3)
def still(a, cx, y, s=1):
    return at(cx, y, at(-132, -22, sheaf(a, 196)) + at(136, -20, sheaf(a, 188)) + ell(0, 4, 150, 16, '#3b0418', o=.4) + g('bk-dhol', at(0, -78, dhol3(a, 236))) + g('bk-st', at(104, 34, dagga(a, 128), r=-46)) + at(-80, 36, tilli(a, 140), r=62) + at(-138, 38, datri(a, .92), r=-14) + at(148, 42, lassi(a, 62)), s=s)
def scene(a):
    W, H, y = 400, 820, 410
    a.add(skyart(a, W, H, y), at(70, 262, cloud(96, '#FFF6D8', .7)), at(332, 300, cloud(74, '#FFF6D8', .6)), land(a, W, y, H), cloth(a, W, 640, 190), still(a, 200, 654))
    a.add(birds('bk-b1', ((148, 330, 1), (176, 312, .8), (130, 308, .7), (206, 334, .9))), birds('bk-b2', ((250, 318, .9), (276, 300, .7), (232, 296, .7))))
    # the wall of wheat, back to front, each half in its own groups
    S = [a.sym(stalk(a, 430, b, l=70 + 6 * k)) for k, b in enumerate((14, 24, 6))]; r = random.Random(11)
    dk = [a.sym(stalk(a, 430, b, ('#C98F26', '#93600F'), 66, False)) for b in (18, 8)]
    for k, (base, sc, step, setc) in enumerate(((800, 1.06, 13, dk), (850, 1.03, 17, S), (880, .9, 22, S))):
        for side in (-1, 1):
            xs = [i * step + r.uniform(-4, 4) for i in range(int(214 / step) + 1)]; art = ''
            for i, x in enumerate(xs): art += at(200 + side * (x + (0 if side > 0 else step * .5)), base + r.uniform(-14, 24), setc[i % len(setc)], s=sc * r.uniform(.92, 1.08), r=r.uniform(-5, 5), sx=side if r.random() > .3 else -side)
            if k < 2: art = path(f'M200 {486+k*120}' + ''.join(f'Q{200+side*(26*i+13)} {466+k*120+(i%2)*16} {200+side*26*(i+1)} {486+k*120}' for i in range(9)) + f'V960H{200-side*8}V{486+k*120}Z', a.lin('#D6972A', '#A66C17', '#7A4A0E') if k < 1 else a.lin(('#C98716', 0, 0), ('#8A5712', .3, .95), '#5E3A0C')) + art
            a.add(g(f'bk-w w{k} {"lf" if side < 0 else "rt"}', art, svg_origin=True))
def cover(a):
    W, H, y = 400, 480, 196
    a.add(rect(0, 0, W, H, a.lin(('#1A8C93', 0), ('#7FCDBC', .22), ('#FFE9A6', .42), ('#FFF4CE', 1))), at(W * .5, y - 26, glow(a, 190, '#FFF3B0', .95)), at(60, 80, cloud(90, '#FFF6D8', .7)), at(340, 58, cloud(70, '#FFF6D8', .6)), birds('b', ((92, 116, .8), (114, 104, .6), (286, 98, .8), (310, 112, .6))))
    a.add(land(a, W, y, 420), cloth(a, W, 372, 120), still(a, 200, 392, .98))
    st = a.sym(stalk(a, 300, 18, l=58)); r = random.Random(3)
    for s in (-1, 1): a.add(*(at(200 + s * (214 - i * 9), 520 + r.uniform(0, 26), st, s=r.uniform(.8, 1.12) - i * .06, r=s * -(7 - i * 5.5), sx=-s) for i in range(6)))
for n, f, h in (('scene', scene, 820), ('cover', cover, 480)): a = Art(400, h); f(a); a.save(OUT + n + '.svg')
a = Art(260, 50); e = a.sym(ear(a, 50)); a.add(line('M8 24H92M168 24H252', '#B9801C', 1.6), at(96, 24, phul(a, 20)), at(164, 24, phul(a, 20)), at(130, 47, ''.join(at(0, 0, line('M0 0V-6', '#B9801C', 2) + at(0, -4, e, s=.62), r=d) for d in (-44, 44, -22, 22, 0)))); a.save(OUT + 'divider.svg')
a = Art(176, 44); a.add(rect(0, 0, 176, 44, phul_tile(a, 44))); a.save(OUT + 'border.svg')
