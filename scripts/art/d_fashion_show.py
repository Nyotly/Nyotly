"""Fashion show (fashion-show-001): one-point runway; the guest walks forward through light frames to a pleated handloom gown."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/fashion-show-001/assets/')
AC, VX, VY = '#D6FF2E', 200, 470
def gown(a, c, bod=('#2A2A2E', '#0B0B0D'), pal=('#FFFFFF', '#C9CBD0'), edge=(AC, '#0B0B0D'), stand='#8b8b92'):   # on a tailor's form, 250 tall, hem on (0,0)
    r = a.rng; o = ell(6, 2, 118, 11, '#000', o=.35)
    # pallu falling behind, to a train on the right
    tr = 'M20-214C52-196 62-150 74-104C88-52 112-20 150-4Q128 8 92 4C60-10 44-70 34-120Z'; o += path(tr, a.lin(pal[0], pal[1], a=60)) + ''.join(line(f'M{24+i*3} {-206+i*10}C{50+i*3} {-180+i*8} {56+i*2} {-140+i*6} {68-i*2} {-100+i*4}C{80-i*3} {-50+i*3} {104-i*6} {-18+i*2} {138-i*9} {-3+i}', '#8d9098', .7, o=.6) for i in range(1, 6))
    o += line('M22-212C54-194 64-150 76-104C90-52 114-20 150-5', edge[0], 5) + line('M19-207C49-190 58-147 70-102C84-50 108-18 142-2', edge[1], 1.4)
    n = 26; W = lambda t: -21 + 42 * t; H = lambda t: -104 + 196 * t
    for i in range(n):   # knife pleats, each with a lit and a dark side
        t0, t1 = i / n, (i + 1) / n; m = t0 + (t1 - t0) * .62; yb = lambda t: 2 + 9 * math.sin(math.pi * t); bow = lambda t: (t - .5) * 44
        q = lambda t: f'{W(t)+ (H(t)-W(t))*.36 + bow(t):.1f} -78'
        lit = c[0] if t0 < .42 else c[1] if t0 < .74 else c[2]
        o += path(f'M{W(t0):.1f}-152Q{q(t0)} {H(t0):.1f} {yb(t0):.1f}L{H(m):.1f} {yb(m)+4:.1f}Q{q(m)} {W(m):.1f}-152Z', lit) + path(f'M{W(m):.1f}-152Q{q(m)} {H(m):.1f} {yb(m)+4:.1f}L{H(t1):.1f} {yb(t1):.1f}Q{q(t1)} {W(t1):.1f}-152Z', c[3])
    o += path('M-26-120Q0-108 28-122Q48-92 60-66Q6-40-54-70Q-38-96-26-120Z', '#fff', o=.0)
    b = a.lin(bod[1], bod[0], bod[1], a=0)
    o += path('M-12-222Q-32-219-37-208Q-34-190-27-178Q-25-164-22-150Q0-143 22-150Q25-164 28-178Q35-192 38-208Q32-219 12-222Q0-202-12-222Z', b)
    o += path('M-37-208Q-31-218-22-220Q6-200 30-176L25-158Q-8-172-37-208Z', a.lin(pal[0], pal[1], a=30)) + line('M-36-206Q-10-172 25-159', edge[0], 3.4) + ''.join(line(f'M{-32+i*4}-{212-i*1.5}Q{-4+i*2}-{184-i*2} {27}-{170-i*3}', '#8d9098', .6, o=.7) for i in range(4))
    o += path('M-23-153Q0-145 23-153V-147Q0-138-23-147Z', edge[1]) + rect(-4, -153, 8, 9, edge[0], 1)
    o += path('M-9-221Q-8-232-8-240H8Q8-232 9-221Q0-208-9-221Z', a.lin('#5b5b61', stand, '#3a3a40', a=0)) + ell(0, -240, 9, 3.4, '#d9d9df') + rect(-1.5, -249, 3, 8, stand) + circ(0, -250, 2.6, stand)
    return o
def guest(k):   # a seated guest seen from behind-side, one plain silhouette
    f = '#17171B'; e = '#3c3c44'; o = path('M-26 0V-34Q-26-56-6-58Q14-58 24-40L28 0Z', f, stroke=e, sw=1) + ell(0, -76, 13, 16, f, stroke=e, sw=1) + rect(-5, -64, 10, 10, f)
    return o + (circ(-10, -92, 8, f, stroke=e, sw=1) if k == 0 else path('M-13-82Q-22-60-16-44Q-6-50-6-60Z', f, stroke=e, sw=1) if k == 1 else path('M-14-80Q-10-98 6-94Q16-90 13-78Z', '#25252b'))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#050506', '#121215', '#0A0A0C')), at(VX, VY, glow(a, 210, '#8b8d99', .35)))
    a.add(path(f'M{VX} {VY}L-300 820H700Z', a.lin('#1B1B20', '#08080A')))
    run = f'M{VX-4} {VY+9}L{VX-158} 828H{VX+158}L{VX+4} {VY+9}Z'
    a.add(path(f'M{VX-5} {VY+9}L{VX-176} 828H{VX+176}L{VX+5} {VY+9}Z', '#3a3a42'), path(run, a.lin('#2E2E35', '#5E5F68', '#7C7D87')), g('fs-way', path(run, a.lin('#FFFFFF', '#F2F3F5', '#D9DBE0')), line(f'M{VX-5} {VY+9}L{VX-170} 828M{VX+5} {VY+9}L{VX+170} 828', AC, 4)))
    ds = [1.25, 1.9, 2.8, 4.55, 6.8, 9.5, 13]; items = []
    for i, d in enumerate(ds):
        P = 'M-208 262V-430H208V262'; lit = AC if i in (1, 3, 5) else '#FFFFFF'
        s = line('M-112 250H112', '#9a9ba5', 1.6, o=.6)
        for x, m in ((-1, 1), (1, -1)):
            for j in range(3): s += at(x * (140 + j * 34), 262 - j * 2, guest((i + j + (x > 0)) % 3), sx=m, s=.92)
        s += path(P, 'none', stroke='#2c2c33', sw=9) + path(P, 'none', stroke='#4b4b55', sw=2)
        on = path(P, 'none', stroke=lit, sw=44, o=.09) + path(P, 'none', stroke=lit, sw=22, o=.16) + path(P, 'none', stroke=lit, sw=8) + path(P, 'none', stroke='#fff', sw=3)
        items.append((d, at(VX, VY, s + g('fs-on', on, st=f'--k:{i*.13:.2f}'), s=1 / d)))
    gw = 5.5; items.append((gw, at(VX, VY, at(0, 250, g('fs-spot', at(0, -240, glow(a, 420, '#FFFFFF', .55))) + at(0, 0, gown(a, (AC, '#B9E31A', '#93B80C', '#4C6200')), s=2.2)), s=1 / gw)))
    for d, art in sorted(items, key=lambda x: -x[0]): a.add(g('fs-l', art, svg_origin=True, st=f'--d:{d}'))
    a.add(rect(0, 690, 400, 130, a.lin(('#050506', 0, 0), ('#050506', 1, .55))))
def cover(a):   # the look, close: black pleats on an acid ground
    a.add(rect(0, 0, 400, 480, a.lin('#DDFF4A', AC, '#C6F013')), path('M118 0H282V480H118Z', '#fff', o=.0))
    a.add(path('M0 392H400V480H0Z', '#FFFFFF'), path('M0 392H400V396H0Z', '#0B0B0D'))
    for i, w in enumerate((330, 270, 210)): a.add(path(f'M{200-w/2} 392V{26+i*22}H{200+w/2}V392', 'none', stroke='#0B0B0D', sw=(9, 5, 2.5)[i]))
    a.add(at(186, 442, gown(a, ('#4A4A52', '#2B2B31', '#1A1A1E', '#050506'), bod=('#FFFFFF', '#C6C8CE'), pal=('#FFFFFF', '#D5D7DC'), edge=('#0B0B0D', '#0B0B0D'), stand='#33333a'), s=1.5))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
