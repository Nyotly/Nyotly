"""Home Blessing (home-blessing-001): a slate-blue front door with an olive wreath; one knock and the candlelit hall opens."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/home-blessing-001/assets/')
OL = (('#9DAE86', '#6F8461'), ('#7F9570', '#54694B'), ('#B9C5A2', '#879A74'))
BR = ('#7D5A22', '#EFD08A', '#B68A3A')
def oleaf(a, l, k=0): return a.sym(leaf(l, l * .17, *OL[k % 3]))
def olive(a, r=4.5, c=('#7D7A4A', '#3F3F2A')): return a.sym(ell(0, r, r * .8, r * 1.1, a.rad(c[0], c[1], cx=.35, cy=.3, r=.8)) + ell(-r * .28, r * .6, r * .16, r * .3, '#fff', o=.5))
def branch(a, l=120, n=9, bend=.12, fruit=True):   # olive branch growing up from (0,0)
    o = line(f'M0 0Q{l*bend*2} {-l*.5} {l*bend} {-l}', '#7A6A4C', max(1.4, l * .014))
    for i in range(n):
        t = .12 + .84 * i / n; x = 2 * (1 - t) * t * l * bend * 2 + t * t * l * bend; y = -t * l
        o += at(x, y, oleaf(a, l * .3 * (1.12 - .5 * t), i), r=(48 if i % 2 else -48) + bend * 60) + at(x, y, oleaf(a, l * .22 * (1.1 - .4 * t), i + 1), r=(-66 if i % 2 else 66))
        if fruit and i % 3 == 1: o += at(x + 3, y + 2, olive(a, l * .036))
    return o + at(l * bend, -l, oleaf(a, l * .22, 2), r=8)
def wreath(a, R_=62):
    r = a.rng; o = circ(0, 0, R_, 'none', stroke='#7A6A4C', sw=5)
    for lay in range(3):
        for i in range(34):
            an = i * 360 / 34 + lay * 4 + r.uniform(-3, 3); x, y = pt(R_ + (lay - 1) * 5, an)
            o += at(x, y, oleaf(a, r.uniform(22, 31), r.randint(0, 2)), r=an + 90 + r.uniform(20, 50) * (1 if lay != 1 else .2) + (90 if lay == 2 and i % 2 else 0) * .4 + 70 * (lay == 0))
    for i in range(13): x, y = pt(R_ + r.uniform(-9, 9), i * 360 / 13 + r.uniform(-8, 8)); o += at(x, y, olive(a, 4.6))
    for i in range(7): x, y = pt(R_ + r.uniform(-6, 6), 40 + i * 18); o += at(x, y, jasmine(a, 7.5))
    rib = a.lin('#FBF5E9', '#D8CAB2')   # a linen bow at the foot
    o += at(0, R_ + 2, path('M-3 2L-20 46L-10 42L-5 50L4 4Z', rib) + path('M3 2L18 50L10 45L3 53L-3 4Z', a.lin('#FFFDF6', '#CDBDA2')) + path('M0 0C-12 -20 -36 -18 -34 -3C-33 12 -12 10 0 0Z', rib, stroke='#C2B296', sw=.8) + path('M0 0C12 -20 36 -18 34 -3C33 12 12 10 0 0Z', rib, stroke='#C2B296', sw=.8) + path('M-7 -1Q-20 -8 -28 -4M7 -1Q20 -8 28 -4', stroke='#B9A888', sw=1) + rect(-6, -7, 12, 13, '#EFE4CF', 4, stroke='#C2B296', sw=.8))
    return o
def pillar(a, h=60, w=26, cls='flame'):   # a church-white pillar candle, stands on (0,0)
    return ell(0, 0, w * .8, w * .2, a.lin(BR[1], BR[2])) + rect(-w / 2, -h, w, h, a.lin('#E9DCC2', '#FFFBF0', '#D8C8A8', a=0), 3) + ell(0, -h, w / 2, w * .13, '#FFF6DD') + line(f'M0 {-h}v-6', '#4a3a34', 1.4) + g(cls, at(0, -h - 3, glow(a, h * .9 + 14, '#FFD88A', .8) + flame(w * .82)))
def lantern(a, h=96):   # standing glass lantern with a candle
    m = a.lin('#2D3945', '#56697B', '#25303B', a=0); w = h * .5
    return shadow(w * .7, 5, .3) + rect(-w / 2, -h * .08, w, h * .08, m, 2) + rect(-w * .44, -h * .74, w * .88, h * .68, '#DCE6EA', o=.34) + at(0, -h * .08, pillar(a, h * .3, h * .19)) + ''.join(rect(x * w - 1.6, -h * .76, 3.2, h * .7, m) for x in (-.44, .44)) + path(f'M{-w*.56} {-h*.74}L{-w*.2} {-h*.92}H{w*.2}L{w*.56} {-h*.74}Z', m) + circ(0, -h * .97, h * .06, 'none', stroke='#3A4957', sw=2.4) + line(f'M{-w*.3} {-h*.68}L{-w*.36} {-h*.2}', '#fff', 2, o=.5)
def jug(a, h=70): return shadow(h * .4, 5, .25) + path(f'M{-h*.2} 0C{-h*.46} {-h*.2} {-h*.4} {-h*.56} {-h*.17} {-h*.7}L{-h*.2} {-h}H{h*.2}L{h*.17} {-h*.7}C{h*.4} {-h*.56} {h*.46} {-h*.2} {h*.2} 0Z', a.lin('#CFC6B6', '#FBF7EE', '#BDB19D', a=0)) + ell(0, -h, h * .2, h * .035, '#8E8371') + line(f'M{h*.2} {-h*.92}C{h*.52} {-h*.94} {h*.5} {-h*.56} {h*.33} {-h*.5}', '#D4CABA', h * .06)
def pot_olive(a, h=210):
    r = a.rng; o = shadow(h * .2, 7, .3) + path(f'M{-h*.15} {-h*.26}H{h*.15}L{h*.11} 0H{-h*.11}Z', a.lin('#B9AD9A', '#EFE7D9', '#A2957F', a=0)) + rect(-h * .165, -h * .29, h * .33, h * .05, a.lin('#C6BAA6', '#F5EFE3', '#AEA18B', a=0), 3) + line(f'M0 {-h*.28}Q{h*.03} {-h*.45} {-h*.01} {-h*.62}M{h*.01} {-h*.48}L{h*.08} {-h*.66}M0 {-h*.5}L{-h*.09} {-h*.68}', '#7A6A4C', 5)
    for i in range(120): an = r.uniform(0, 360); q = math.sqrt(r.random()); x, y = q * h * .2 * math.cos(an), -h * .76 + q * h * .23 * math.sin(an); o += at(x, y, oleaf(a, r.uniform(19, 28), i), r=r.uniform(-120, 120))
    return o + ''.join(at(r.uniform(-.14, .14) * h, -h * r.uniform(.62, .9), olive(a, 4)) for _ in range(9))
def hall(a, x, y, w, h):   # what is behind the door: a warm hall, a window, a console with candle, olive jug and bread
    f = y + h; cx = x + w / 2; ty = f - h * .3
    o = rect(x, y, w, h, a.lin('#FFE6B4', '#F9C983', '#E3A05A')) + at(cx, y + h * .42, glow(a, w * .95, '#FFF6D6', 1))
    o += rect(x, f - h * .13, w, h * .13, a.lin('#B87B45', '#8C5529')) + ''.join(line(f'M{cx+(k)*w*.09} {f-h*.13}L{cx+k*w*.2} {f}', '#7A4520', 1, o=.5) for k in range(-5, 6))
    wx, wy, ww, wh = cx - w * .23, y + h * .1, w * .46, h * .3   # window with evening light and a hill
    o += rect(wx - 6, wy - 6, ww + 12, wh + 12, '#FFF7E6', 3) + rect(wx, wy, ww, wh, a.lin('#BFD3DC', '#F9DDB1')) + path(f'M{wx} {wy+wh*.8}Q{wx+ww*.3} {wy+wh*.55} {wx+ww*.6} {wy+wh*.76}T{wx+ww} {wy+wh*.7}V{wy+wh}H{wx}Z', '#93A88A') + line(f'M{cx} {wy}V{wy+wh}M{wx} {wy+wh*.45}H{wx+ww}', '#FFF7E6', 4)
    for s in (-1, 1): o += path(f'M{cx+s*(ww/2+10)} {wy-10}H{cx+s*ww*.2}Q{cx+s*ww*.3} {wy+wh*.6} {cx+s*(ww/2+2)} {wy+wh*.72}L{cx+s*(ww/2+5)} {wy+wh+26}H{cx+s*(ww/2+20)}V{wy-10}Z', '#FFF9EC', o=.86)
    o += rect(cx - ww / 2 - 26, wy - 13, ww + 52, 4, '#8C5529', 2)
    o += at(cx, f - h * .055, ell(0, 6, w * .42, 7, '#5b2f10', o=.35)) + ''.join(rect(cx + s * w * .32 - 3, ty, 6, h * .25, '#8C5529') for s in (-1, 1)) + rect(cx - w * .38, ty - 6, w * .76, 12, a.lin('#B87B45', '#7E4A22'), 2)
    o += path(f'M{cx-w*.17} {ty-7}H{cx+w*.17}V{ty+20}Q{cx+w*.13} {ty+25} {cx+w*.085} {ty+20}T{cx} {ty+20}T{cx-w*.085} {ty+20}T{cx-w*.17} {ty+20}Z', '#FBF5E9') + line(f'M{cx-w*.16} {ty+12}H{cx+w*.16}', '#7C93A8', 1.6, dash='2 3')
    return o, cx, ty - 6
def panels(a, x, y, w, h, f='#4F6B85'):   # raised door panels
    def p(px, py, pw, ph): return rect(px, py, pw, ph, a.lin('#3A5168', '#587692'), 2) + rect(px + 5, py + 5, pw - 10, ph - 10, a.lin('#5F7E9B', '#48637C'), 2) + line(f'M{px+5} {py+ph-6}V{py+5}H{px+pw-6}', '#8AA5BC', 1.2, o=.7)
    g_ = 14; cw = (w - 3 * g_) / 2
    return ''.join(p(x + g_ + i * (cw + g_), y + q * h, cw, k * h) for i in (0, 1) for q, k in ((.035, .43), (.62, .345))) + rect(x + g_, y + .5 * h, w - 2 * g_, .085 * h, a.lin('#48637C', '#587692'), 2)
def door(a, x, y, w, h):
    f = a.lin('#466079', '#58758F', '#4A657F', a=0)
    return rect(x, y, w, h, f) + panels(a, x, y, w, h) + line(f'M{x+1} {y}V{y+h}', '#91AAC0', 1.4, o=.6) + rect(x, y + h - 16, w, 13, a.lin(*BR, a=0), 1)
def knocker(a):
    m = a.lin(*BR[::1], a=60); return circ(0, 0, 13, m) + circ(0, 0, 8.5, a.rad(BR[1], BR[2], cx=.35, cy=.3)) + circ(0, 40, 6, m)
def ringk(a): return path('M-6 2C-22 8 -24 38 0 43C24 38 22 8 6 2', 'none', stroke=a.lin('#F7E1A6', '#9A712C'), sw=6, cap='round') + circ(0, 42, 6.6, a.rad('#FFF0C2', '#A67B30', cx=.35, cy=.3))
def wall(a, W, H, y2): return rect(0, 0, W, H, a.lin('#EDE6DA', '#E2D8C8')) + rect(0, 0, W, y2, a.tile(46, 23, line('M0 .5H46M12 .5V12M35 12V23M0 12H46', '#CFC3B0', 1, o=.45)))
def sconce(a): return rect(-7, -6, 14, 40, a.lin('#2D3945', '#56697B', a=0), 3) + line('M0 8Q-2 26 0 30', '#2D3945', 3) + path('M-16 -8L-11 -44H11L16 -8Z', '#EAF1F2', o=.55) + path('M-20 -44L0 -60L20 -44Z', '#36465A') + rect(-18, -9, 36, 5, '#36465A', 2) + rect(-5, -26, 10, 18, '#FFFBF0', 2) + g('flame', at(0, -26, glow(a, 60, '#FFD88A', .75) + flame(14)))
def scene():
    a = Art(400, 820); X, Y, W, H = 108, 268, 184, 382
    a.add(wall(a, 400, 660, 652)); a.add(path('M0 0H400V34Q300 20 200 26T0 40Z', '#8C94A0', o=.18))
    a.add(rect(0, 650, 400, 170, a.lin('#B4AFA9', '#8F8B88')))
    # casing, transom
    c = a.lin('#FFFDF8', '#E7DECF'); a.add(rect(X - 30, 226, W + 60, 426, '#5c5344', 2, o=.18), rect(X - 26, 218, W + 52, 434, c, 2), path(f'M{X-38} 218H{X+W+38}L{X+W+30} 204H{X-30}Z', c), rect(X - 38, 217, W + 76, 4, '#CFC3B0'))
    a.add(rect(X - 6, 228, W + 12, 424, '#CFC3B0'))
    a.add(rect(X, 233, W, 28, a.lin('#5D7387', '#8DA0AE')), g('fan', rect(X, 233, W, 28, a.lin('#FFF0C4', '#FFD182'))), ''.join(rect(X + W * k / 4 - 1.5, 233, 3, 28, '#FFFDF8') for k in (1, 2, 3)))
    inn, cx, ty = hall(a, X, Y, W, H)
    a.add(f'<g clip-path="{a.clip(rect(X, Y, W, H, "#000"))}">' + inn + at(cx - 6, ty, pillar(a, 44, 22)) + at(cx + 44, ty, jug(a, 42) + at(-2, -40, branch(a, 74, 8, .1), r=-14) + at(2, -40, branch(a, 66, 7, -.1), r=20)) + at(cx - 46, ty, ell(0, 0, 22, 5, '#F4EBDC') + path('M-17 -2C-17 -20 17 -20 17 -2Z', a.lin('#D9984F', '#A8642A')) + line('M-7 -13l4 7M1 -14.500l4 7', '#F6D9A6', 1.6)) + '</g>')
    a.add(f'<g clip-path="{a.clip(rect(X, Y, W, H, "#000"))}">' + g('leaf', door(a, X, Y, W, H), at(200, Y + 86, wreath(a, 50)), circ(X + W - 13, Y + 214, 6.5, a.rad(BR[1], BR[0], cx=.35, cy=.3)), at(200, Y + 199, knocker(a)), g('knock', at(200, Y + 199, ringk(a)))) + '</g>')
    # steps, mat, light on the stone
    a.add(rect(72, 650, 256, 20, a.lin('#EFE8DC', '#C6BCAC'), 1), rect(48, 670, 304, 24, a.lin('#F2ECE1', '#BDB3A4'), 1), rect(20, 694, 360, 30, a.lin('#EFE8DC', '#B3A999'), 1))
    a.add(g('spill', path('M112 650H288L372 820H28Z', a.lin(('#FFE0A0', 0, .85), ('#FFD48A', 1, 0)))))
    a.add(path('M128 672H272L284 690H116Z', '#7A8F7A') + path('M134 675H266L275 687H125Z', 'none', stroke='#E4E9D8', sw=1.4))
    a.add(at(54, 392, sconce(a)), at(346, 392, sconce(a)))
    a.add(at(56, 694, pot_olive(a, 216)), at(346, 694, lantern(a, 104)), at(309, 671, lantern(a, 66)))
    a.add(g('dusk', rect(0, 0, 400, 820, a.lin(('#6E8FB3', 0, .3), ('#2F4C75', 1, .32)))), g('halo', at(200, 470, glow(a, 330, '#FFDF9E', .55))))
    a.save(OUT + 'scene.svg')
def cover():   # inside the hall: the open door on the left, the blessing table
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#FBE7C2', '#F3D09A')), at(250, 170, glow(a, 260, '#FFF9E2', 1)))
    a.add(rect(150, 40, 200, 196, '#FFFBF2', 3), rect(160, 50, 180, 176, a.lin('#A9C3D1', '#DCE3D6', '#FBDDAC')), circ(292, 138, 20, '#FFF4D2'), path('M160 190Q210 146 262 180T340 168V226H160Z', '#A2B594'), path('M160 208Q220 176 280 204T340 198V226H160Z', '#7E9672'), line('M250 50V226M160 130H340', '#FFFBF2', 6), rect(140, 232, 220, 9, '#FFFBF2', 2))
    for x, s in ((132, 1), (368, -1)): a.add(at(x, 20, path('M-14 0H40Q36 120 6 176L10 330H-14Z', a.lin(('#FFFDF5', 0, .95), ('#F3E6CD', 1, .92), a=0)) + path('M0 0Q2 160 -4 330M14 0Q16 110 2 180M26 0Q26 90 8 160', stroke='#DCC9A4', sw=1.2, so=.7), sx=s))
    a.add(rect(96, 14, 304, 7, a.lin(*BR), 3), circ(96, 17, 7, BR[2]))
    # door, swung in, seen nearly edge on
    a.add(path('M0 -10L92 22V430L0 480Z', a.lin('#3C536A', '#5F7E9B', a=0)), path('M92 22L99 24V427L92 430Z', '#2D4054'), *(path(d, a.lin('#567390', '#48637C'), stroke='#7F9BB4', sw=1.2) for d in ('M12 26L78 44V196L12 190Z', 'M12 268L78 264V398L12 418Z')))
    a.add(f'<g transform="matrix(.8 .13 0 1 46 112)">{wreath(a, 54)}</g>')
    # table and linen
    a.add(rect(60, 388, 340, 92, a.lin('#A9693A', '#7F4A24')), path('M112 380H400V446Q386 456 372 446T344 446T316 446T288 446T260 446T232 446T204 446T176 446T148 446T112 446Z', a.lin('#FFFCF4', '#E7DAC2')), line('M112 432H400', '#6C87A0', 2, dash='3 4'), line('M112 424H400', '#6C87A0', 1), rect(60, 372, 340, 10, a.lin('#C58A55', '#93592D')), rect(112, 371, 288, 12, '#FFFCF4'))
    a.add(at(316, 374, jug(a, 92) + at(-6, -88, branch(a, 150, 11, .12), r=-30) + at(0, -88, branch(a, 168, 12, -.06), r=4) + at(6, -88, branch(a, 140, 10, .1), r=32)))
    a.add(at(206, 376, pillar(a, 86, 36)), at(160, 378, pillar(a, 52, 30)), at(247, 380, pillar(a, 36, 28)))
    a.add(at(138, 392, ell(0, 0, 27, 6, a.lin(BR[1], BR[2])) + ell(0, -1.500, 22, 4, '#8A6426') + circ(-8, -7, 7, 'none', stroke='#D8B25E', sw=2.6) + line('M-1 -6L16 -4M12 -4v5M16 -4v4', '#D8B25E', 3)))
    a.add(rect(0, 440, 400, 40, a.lin(('#F4F1EA', 0, 0), ('#F4F1EA', 1, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(at(118, 20, branch(a, 92, 9, .05), r=-90), at(122, 20, branch(a, 92, 9, -.05), r=90), at(120, 20, circ(0, 0, 7, '#F4F1EA') + circ(0, 0, 4, '#B68A3A'))); a.save(OUT + 'divider.svg')
