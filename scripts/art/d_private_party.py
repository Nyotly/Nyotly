"""Private party (private-party-001): a padded oxblood club door; the slot slides, the doorman looks, the door opens on the listening room."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/private-party-001/assets/')
BR = ('#6E4318', '#F3CD8C', '#C08A45', '#7A4A1C')
def brass(a, ang=90): return a.lin(*BR, a=ang)
def tuft(a, x0, y0, x1, y1, w=60, h=72):   # buttoned leather
    f = a.rad(('#A8283A', 0), ('#7A1526', .45), ('#3E0812', 1), cx=.42, cy=.32, r=.62)
    cell = a.sym(path(f'M0 {-h/2}Q{w*.2} {-h*.2} {w/2} 0Q{w*.2} {h*.2} 0 {h/2}Q{-w*.2} {h*.2} {-w/2} 0Q{-w*.2} {-h*.2} 0 {-h/2}Z', f) + line(f'M{-w*.24} {-h*.12}Q{-w*.12} {-h*.26} {w*.04} {-h*.27}', '#E08A86', 1.6, o=.35))
    btn = a.sym(circ(0, 1.5, 5.6, '#1c0307', o=.7) + circ(0, 0, 4.4, a.rad('#FBE0AE', '#A86E2C', '#5E3812', cx=.35, cy=.3, r=.8)))
    c = b = ''; rows = int((y1 - y0) / (h / 2)) + 2
    for j in range(rows):
        for i in range(int((x1 - x0) / w) + 2):
            x = x0 + i * w + (w / 2 if j % 2 else 0); y = y0 + j * h / 2; c += at(x, y, cell); b += at(x, y + h / 2, btn)
    return f'<g clip-path="{a.clip(rect(x0, y0, x1-x0, y1-y0, "#000"))}">' + rect(x0, y0, x1 - x0, y1 - y0, '#2C050C') + c + b + '</g>'
def coupe(a, h=100, wine='#F0503A', o=.92):   # a broad champagne saucer, stands on (0,0)
    b = h * .34
    return ell(0, 0, h * .2, h * .032, '#FFE6D8', o=.7) + path(f'M{-h*.012} 0L{-h*.018} {-h*.6}H{h*.018}L{h*.012} 0Z', '#FFE6D8', o=.75) + path(f'M{-b} {-h}Q{-b*.98} {-h*.62} 0 {-h*.59}Q{b*.98} {-h*.62} {b} {-h}Z', '#FFE6D8', o=.22) + path(f'M{-b*.97} {-h*.9}Q{-b*.86} {-h*.64} 0 {-h*.61}Q{b*.86} {-h*.64} {b*.97} {-h*.9}Z', wine, o=o) + ell(0, -h * .9, b * .97, h * .035, '#FFB38F', o=.85) + ell(0, -h, b, h * .042, 'none', stroke='#FFE6D8', sw=1.6, so=.9) + line(f'M{-b*.84} {-h*.88}Q{-b*.72} {-h*.7} {-b*.3} {-h*.64}', '#fff', 2, o=.65)
def vinyl(a, r):   # grooves, light wedge, label without words
    o = circ(0, 0, r, '#0B0506') + ''.join(circ(0, 0, r * (.42 + .54 * i / 13), 'none', stroke='#5A2A2C' if i % 3 else '#8C4A44', sw=.7, so=.7) for i in range(14))
    for d in (-52, 128): o += at(0, 0, path(f'M0 0L{-r*.2} {-r*.97}A{r} {r} 0 0 1 {r*.2} {-r*.97}Z', a.lin(('#FFC9A8', 0, .5), ('#FFC9A8', 1, .02))), r=d)
    return o + circ(0, 0, r * .36, '#F0503A') + circ(0, 0, r * .36, 'none', stroke='#FFD9BF', sw=r * .012) + path(f'M{-r*.36} 0A{r*.36} {r*.36} 0 0 0 {r*.36} 0Z', '#8E1526') + ''.join(rect(-r * .3 + i * r * .066, -r * (.05 + .05 * (i * 3 % 4)), r * .026, r * (.1 + .1 * (i * 3 % 4)), '#FFD9BF', r * .013) for i in range(10)) + circ(0, 0, r * .03, '#0B0506')
def arm(a, l):   # tone arm, pivot at (0,0) pointing down
    return line(f'M0 0V{l*.72}L{-l*.12} {l*.95}', '#C08A45', l * .035) + line(f'M{-l*.008} 0V{l*.72}L{-l*.128} {l*.95}', '#FBE0AE', l * .01) + at(-l * .12, l * .95, rect(-l * .035, -l * .02, l * .07, l * .13, '#F3CD8C', 2), r=28) + circ(0, 0, l * .1, '#2a1210') + circ(0, 0, l * .072, a.rad('#FBE0AE', '#8A5A24')) + rect(-l * .05, -l * .26, l * .1, l * .15, '#8A5A24', 3)
def anthurium(a, l, d, c=('#FF6A50', '#B5162F'), z=1):   # waxy red flower on a stem from (0,0)
    x, y = pt(l, -90 + d)
    return line(f'M0 0Q{x*.2} {y*.6} {x} {y}', '#2E5A44', 2.6) + at(x, y, path('M0 6C-22 2-26-20-12-24C-6-26 0-22 0-18C0-22 8-27 15-23C28-16 18 4 0 6Z', a.lin(*c, a=40)) + line('M-10-16Q-14-10-8-4', '#FFC2AE', 1.6, o=.8) + line('M0-4L8-26', '#FFD98A', 4.4), r=d * .8, s=z)
def seat(a, w=120):   # velvet tub chair, stands on (0,0)
    v = a.lin('#C22B3E', '#7A1526'); d = a.lin('#8E1A2C', '#4A0A16')
    return shadow(w * .56, w * .07, .55) + ''.join(rect(x * w - 2, -w * .16, 4, w * .16, brass(a, 0)) for x in (-.36, .36)) + path(f'M{-w*.44} {-w*.14}V{-w*.62}Q{-w*.4} {-w*.86} 0 {-w*.86}Q{w*.4} {-w*.86} {w*.44} {-w*.62}V{-w*.14}Z', d) + ''.join(line(f'M{x*w} {-w*.4}V{-w*(.8-abs(x)*.22)}', '#3E0812', 1.8, o=.7) for x in (-.3, -.18, -.06, .06, .18, .3)) + rect(-w * .34, -w * .42, w * .68, w * .16, v, w * .07) + path(f'M{-w*.5} {-w*.12}V{-w*.44}Q{-w*.5} {-w*.54} {-w*.42} {-w*.54}Q{-w*.33} {-w*.54} {-w*.33} {-w*.42}V{-w*.28}H{w*.33}V{-w*.42}Q{w*.33} {-w*.54} {w*.42} {-w*.54}Q{w*.5} {-w*.54} {w*.5} {-w*.44}V{-w*.12}Z', v) + line(f'M{-w*.47} {-w*.45}Q{-w*.44} {-w*.51} {-w*.38} {-w*.5}M{-w*.3} {-w*.25}H{w*.3}', '#FF9A86', 1.6, o=.6)
def floor(a, y, h, W=400, cx=200, n=9):   # black and blush tiles running away from us
    o = rect(0, y, W, h, '#16070A'); rows = [0, .1, .235, .42, .67, 1]; f = a.lin('#8E4A46', '#F0B7A2')
    X = lambda i, t: cx + (i - n) * W / 7 * (.42 + .95 * t)
    for j in range(5):
        for i in range(2 * n):
            if (i + j) % 2: t, u = rows[j], rows[j + 1]; o += f'<path d="M{X(i,t):.1f} {y+h*t:.1f}H{X(i+1,t):.1f}L{X(i+1,u):.1f} {y+h*u:.1f}H{X(i,u):.1f}Z" fill="{("#7A3A38","#9A544C","#B86E62","#D48E7E","#EBAE9A")[j]}"/>'
    return o + rect(0, y, W, h, a.lin(('#16070A', 0, .55), ('#16070A', .5, .05), ('#16070A', 1, .5)))
def room(a):
    a.add(rect(0, 0, 400, 640, a.lin('#1A0509', '#4A0A16', '#6E1020')), ''.join(rect(i * 25, 0, 25, 620, a.lin(('#120306', 0, .75), ('#C2303F', .45, .28), ('#120306', 1, .75), a=0)) for i in range(16)))
    a.add(at(200, 452, glow(a, 270, '#FF6A3C', .75)), g('ppSun', circ(200, 448, 128, a.lin('#FFB27A', '#F0503A', '#A5162C'))), circ(200, 448, 128, 'none', stroke='#FFD9BF', sw=2, so=.5))
    for x, y, r in ((62, 300, 17), (338, 282, 17), (104, 338, 11), (300, 342, 11)): a.add(line(f'M{x} 0V{y-r}', '#C08A45', 1.4), at(x, y, glow(a, r * 3.6, '#FFB27A', .6)), circ(x, y, r, a.rad('#FFF6E8', '#FFC48E', cx=.4, cy=.35, r=.8)), rect(x - 5, y - r - 5, 10, 7, '#C08A45', 2))
    a.add(floor(a, 620, 200))
    a.add(at(200, 640, shadow(140, 14, .6)), ''.join(rect(x, 582, 5, 56, brass(a, 0)) for x in (90, 305)))      # the console
    a.add(rect(78, 520, 244, 66, a.lin('#5A2A18', '#2C120B'), 8), rect(78, 520, 244, 6, '#A8663A', 3), ''.join(rect(86 + i * 9.6, 534, 5, 44, '#1E0B07', 2.5, o=.8) for i in range(24)), circ(200, 556, 5, '#F3CD8C'))
    a.add(rect(126, 506, 148, 15, a.lin('#33191A', '#0F0507'), 4), rect(126, 506, 148, 2, '#F3CD8C', 1), at(196, 503, '<g transform="scale(1 .2)">' + g('ppSpin', vinyl(a, 62)) + '</g>'), line('M262 505V488L222 497', '#F3CD8C', 3))
    a.add(at(100, 520, path('M-10 0L-13-22Q0-28 13-22L10 0Z', '#1C1214') + anthurium(a, 62, -14) + anthurium(a, 80, 6) + anthurium(a, 50, 34)), at(296, 520, coupe(a, 52)), at(318, 522, coupe(a, 46, '#FFB27A')))
    a.add(at(52, 716, seat(a, 132)), at(350, 722, seat(a, 138)))
def door(a):
    d = rect(14, 0, 372, 806, '#1C0408') + rect(20, 8, 360, 790, brass(a, 0), 5) + rect(24, 12, 352, 782, '#22050B', 4) + tuft(a, 28, 16, 372, 790)
    d += rect(28, 16, 344, 774, a.lin(('#0A0103', 0, .72), ('#0A0103', .3, .3), ('#0A0103', .52, 0), ('#0A0103', 1, .6))) + ''.join(circ(32, 24 + i * 22, 2.6, '#E3B06A') + circ(368, 24 + i * 22, 2.6, '#E3B06A') for i in range(35))
    eyes = rect(90, 360, 220, 100, a.lin('#FFC58A', '#F0733E', a=0)) + path('M106 470V360H294V470Z', a.lin('#7A452B', '#9C5E3B', '#7A452B', a=0)) + path('M190 392Q186 432 180 470H220Q214 432 210 392Z', '#B57247', o=.55)
    for s, x in ((1, 152), (-1, 248)):
        eyes += at(x, 414, '<g transform="scale(%d 1)">' % s + path('M-32 4Q-10-23 28 3Q6 21-32 4Z', '#FFF4E6') + f'<g clip-path="{a.clip(path("M-32 4Q-10-23 28 3Q6 21-32 4Z", "#000"))}">' + g('ppLook', circ(2 * s, 1, 13, '#3A1A0E') + circ(2 * s, 1, 6, '#0B0506') + circ(6 * s, -4, 3.4, '#fff')) + '</g>' + line('M-34 5Q-10-24 30 3', '#1D0C08', 4.6) + line('M-34 5l-7-5', '#1D0C08', 3) + '</g>')
        eyes += g('ppLid', at(x, 414, '<g transform="scale(%d 1)">' % s + path('M-35 5Q-10-27 31 4Q6 24-35 5Z', '#8C5233') + line('M-34 5Q6 24 30 4', '#1D0C08', 4) + '</g>'))
        eyes += g('ppBrow', at(x, 381, '<g transform="scale(%d 1)">' % s + path('M-38 8Q-14-13 30 2Q28 9 20 7Q-10-2-38 8Z', '#1D0C08') + '</g>'))
    slot = rect(92, 364, 216, 92, brass(a), 9) + rect(97, 369, 206, 82, '#160406', 6) + f'<g clip-path="{a.clip(rect(102, 374, 196, 72, "#000", 4))}">{eyes}' + rect(102, 374, 196, 14, a.lin(('#0A0103', 0, .75), ('#0A0103', 1, 0))) + '</g>'
    rail = rect(86, 354, 314, 9, brass(a), 4) + rect(86, 457, 314, 9, brass(a), 4)
    shut = rect(94, 366, 212, 88, '#0A0103', 6, o=.5) + rect(92, 363, 216, 94, a.lin('#F6D59A', '#C08A45', '#7A4A1C', '#D9A45B', a=68), 6) + rect(99, 370, 202, 80, 'none', 4, stroke='#5E3812', sw=1.4) + ''.join(circ(x, y, 3.4, '#5E3812') + line(f'M{x-2} {y-2}l4 4', '#F6D59A', 1) for x in (107, 293) for y in (378, 442))
    shut += ''.join(rect(128 + i * 9, 396, 3.6, 28, '#5E3812', 1.8) for i in range(5)) + ''.join(rect(233 + i * 9, 396, 3.6, 28, '#5E3812', 1.8) for i in range(5)) + circ(202, 414, 21, '#3A1E08', o=.55) + circ(200, 410, 20, a.rad('#FFF0CF', '#D9A45B', '#6E4318', cx=.36, cy=.3, r=.85)) + line('M193 410h13m-5-5l5 5-5 5', '#4A2A0C', 2.6)
    ring_ = at(200, 610, circ(0, 0, 15, brass(a)) + circ(3, 34, 33, 'none', stroke='#0A0103', sw=9, so=.4) + circ(0, 30, 33, 'none', stroke=brass(a), sw=8) + circ(0, 0, 9, '#8A5A24') + circ(-2, -2, 4, '#FBE0AE'))
    return d + ring_ + g('ppSpill', path('M100 452H300L372 790H28Z', a.lin(('#FF9A5A', 0, .55), ('#FF9A5A', 1, 0)))) + slot + rail + g('ppShut', shut)
a = Art(); room(a); a.add(g('ppDark', rect(0, 0, 400, 820, '#0A0103')))
a.add(rect(0, 804, 400, 16, '#1A0A08'), g('ppLeak', rect(20, 800, 360, 5, '#FF9A5A', 2), rect(0, 792, 400, 28, a.lin(('#FF7A3C', 0, 0), ('#FF7A3C', .4, .6), ('#FF7A3C', 1, 0)))))
a.add(g('ppDoor', door(a), svg_origin=True), rect(0, 0, 15, 820, a.lin('#0B0304', '#2C1013', a=0)), rect(385, 0, 15, 820, a.lin('#2C1013', '#0B0304', a=0))); a.save(OUT + 'scene.svg')
def poster(a, W, H, cx, cy, r, k):   # the record as a rising sun, two glasses in front
    a.add(rect(0, 0, W, H, '#17060A'), at(cx, cy, glow(a, r * 1.75, '#C2233A', .7)), at(cx, cy, circ(0, 0, r * 1.045, a.lin('#FFB27A', '#F0503A', '#7A1526')) + vinyl(a, r)), at(cx + r * .98, cy - r * .86, arm(a, r * 1.02), r=24))
    a.add(at(cx - r * .44, H + 6 * k, coupe(a, 215 * k)), at(cx + r * .2, H + 14 * k, coupe(a, 178 * k, '#FFB27A', .95)))
    a.add(at(cx - r * .98, H + 10, anthurium(a, 158 * k, 12, z=1.7*k) + anthurium(a, 100 * k, 40, z=1.5*k) + anthurium(a, 96 * k, -4, z=1.4*k)))
a = Art(400, 820); poster(a, 400, 820, 200, 668, 186, 1); a.save(OUT + 'cover.svg')
a = Art(1440, 900); poster(a, 1440, 900, 400, 520, 352, 1.9); a.save(OUT + 'wide.svg')
a = Art(240, 40); a.add(line('M8 20H84M156 20H232', '#C2233A', 2), rect(94, 6, 52, 28, a.lin('#F3CD8C', '#A8722F'), 5), rect(99, 11, 42, 18, '#17060A', 3), *(at(x, 20, path('M-7 1Q0-6 7 1Q0 5-7 1Z', '#FFF4E6') + circ(0, 0, 2.4, '#17060A')) for x in (111, 129))); a.save(OUT + 'divider.svg')
