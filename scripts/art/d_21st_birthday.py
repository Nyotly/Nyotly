"""21st birthday (21st-birthday-001): a black and coral art deco fan opens while held; a mirror-tile 21 rises above it, a key hangs below."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/21st-birthday-001/assets/')
BLK, CH, COR, PRL = '#12100E', '#EBD3A6', '#FF7461', '#FFF6E8'
TWO = 'M0 50A50 50 0 0 1 100 50C100 82 76 94 54 118H100V150H0V122C22 94 64 74 64 50A14 14 0 0 0 36 50V58H0Z'; ONE = 'M0 36L36 0H62V150H26V46L12 58Z'
def metal(a, ang=0): return a.lin('#A9803F', '#F8E7BF', '#D6B06C', '#8E6830', a=ang)
def blade(a, i, R1=235, n=15, step=7.4):   # one leaf of the fan, pointing up from the pivot (0,0)
    t = math.radians(step*.56); r0 = 74; x1, y1, x0, y0 = R1*math.sin(t), -R1*math.cos(t), r0*math.sin(t), -r0*math.cos(t); k = i % 2
    body = (('#2B2521', '#0D0B0A'), ('#FF8A73', '#E4513F'))[k]
    d = f'M{-x0:.1f} {y0:.1f}L{-x1:.1f} {y1:.1f}A{x1:.1f} {x1:.1f} 0 0 1 {x1:.1f} {y1:.1f}L{x0:.1f} {y0:.1f}Z'
    o = path(f'M-3 6L{-x0*.8:.1f} {y0-6}H{x0*.8:.1f}L3 6Z', metal(a), stroke='#5E431C', sw=.6) + path(d, a.lin(*body, a=0), stroke=CH, sw=1.5)
    w = lambda r: r*math.sin(t)*.98
    o += ''.join(path(f'M{-w(r):.1f} {-r}L0 {-r-w(r)*1.1:.1f}L{w(r):.1f} {-r}V{-r+h}L0 {-r-w(r)*1.1+h:.1f}L{-w(r):.1f} {-r+h}Z', c) for r, h, c in ((196, 9, CH), (178, 4, CH), (120, 6, CH), (108, 3, (COR, '#2B2521')[k])))
    o += path(f'M0 {-R1-8}L{x1*.44:.1f} {-R1+10}L0 {-R1+27}L{-x1*.44:.1f} {-R1+10}Z', (COR, BLK)[k], stroke=CH, sw=1.2) + circ(0, -R1+10, 2.6, PRL) + line(f'M0 -84V-104M0 -132V-168', CH, 1.3)
    return o + path(f'M0 {y0:.1f}V{-R1-x1*.6:.1f}L{x1:.1f} {y1:.1f}L{x0:.1f} {y0:.1f}Z', '#000', o=.16)
def fan(a, cls='dk-b', n=15, live=True, R1=235, step=7.4):   # pivot at (0,0)
    o = ''; m = n//2
    for i in range(n):
        b = a.sym(blade(a, i, R1, n, step)); o += f'<g class="{cls}" style="--a:{i-m}">{b}</g>' if live else at(0, 0, b, r=(i-m)*step)
    return o
def hub(a): return circ(0, 0, 17, metal(a, 40), stroke='#5E431C', sw=1) + circ(0, 0, 11, COR) + circ(0, 0, 11, 'none', stroke=BLK, sw=1.4) + star8(7.5, PRL) + circ(0, 0, 2.4, COR)
def mirror(a, d, w, h, seed):   # a numeral covered in mirror tiles, top-left at (0,0)
    r = random.Random(seed); cl = a.clip(path(d, '#fff')); T = [a.sym(rect(.4, .4, 9.2, 9.2, a.lin(c, e, a=45), 1)) for c, e in (('#FFFFFF', '#E9D9C4'), ('#F3DFC0', '#C79F63'), ('#D9BC8B', '#8E6B3A'), ('#FFE3D6', '#F29D89'), ('#C9B8A4', '#6E5C4A'), ('#FFFDF8', '#D9C6A8'), ('#8C7560', '#4A3B2E'))]
    o = ''
    for y in range(-2, h+2, 10):
        for x in range(0, w, 10):
            s = math.sin((x+y*.8)*.045)+r.uniform(-.9, .9); o += at(x, y, T[0 if s > 1 else 5 if s > .6 else 1 if s > .2 else 3 if s > -.1 else 2 if s > -.6 else 4 if s > -1.1 else 6])
    return path(d, '#000', stroke='#000', sw=13, join='round') + path(d, metal(a, 60), stroke=metal(a, 60), sw=8, join='round') + path(d, '#2A211A') + f'<g clip-path="{cl}">{o}</g>'
def spark(s, c='#fff'): return path(f'M0 {-s}Q{s*.1} {-s*.1} {s} 0Q{s*.1} {s*.1} 0 {s}Q{-s*.1} {s*.1} {-s} 0Q{-s*.1} {-s*.1} 0 {-s}Z', c)
def num(a): return at(-91, 0, mirror(a, TWO, 100, 150, 3)) + at(29, 0, mirror(a, ONE, 62, 150, 8))
SP = ((-78, 18, 13), (4, 62, 9), (-28, 136, 12), (74, 10, 11), (88, 112, 13), (-94, 128, 8))
def key(a):   # hangs from (0,0), 96 tall, with a coral tassel
    m = metal(a); o = line('M0 0V14', COR, 3) + circ(0, 26, 13, 'none', stroke='#5E431C', sw=8) + circ(0, 26, 13, 'none', stroke=m, sw=6.4) + ''.join(at(*(0, 26), path('M0 -13L3 -3L0 0L-3 -3Z', m), r=d) for d in (0, 90, 180, 270)) + circ(0, 26, 3.6, COR)
    return o + rect(-7, 40, 14, 5, m, 1) + rect(-3.4, 44, 6.8, 48, m, 1) + rect(-6, 54, 12, 3, m) + path('M3 70H18V75H12V79H18V88H3Z', m, stroke='#5E431C', sw=.5) + circ(0, 93, 4.4, m)
def tassel(a, c=COR): return circ(0, 0, 4.4, CH) + path('M-5 4Q0 0 5 4L6 11H-6Z', c) + rect(-6.6, 10, 13.2, 3.6, CH, 1) + path('M-6 13H6L9 46H-9Z', a.lin(c, '#C93F30')) + line('M-4 15L-6 44M0 15V45M4 15L6 44', '#FFB3A4', 1)
def frame(w, h, m=14, s=16):   # stepped double line
    def p(k): i = m+k; return f'M{i+s*2} {i}H{w-i-s*2}V{i+s}H{w-i-s}V{i+s*2}H{w-i}V{h-i-s*2}H{w-i-s}V{h-i-s}H{w-i-s*2}V{h-i}H{i+s*2}V{h-i-s}H{i+s}V{h-i-s*2}H{i}V{i+s*2}H{i+s}V{i+s}H{i+s*2}Z'
    return path(p(0), stroke=CH, sw=2.4) + path(p(7), stroke=COR, sw=1)
def rays(cx, cy, r0, r1, n, a0, a1, o=.3):
    d = ''
    for i in range(n+1): t = a0+(a1-a0)*i/n; x, y = pt(r0, t); X, Y = pt(r1 if i % 2 else r1*.9, t); d += f'M{cx+x:.1f} {cy+y:.1f}L{cx+X:.1f} {cy+Y:.1f}'
    return path(d, stroke=CH, sw=1, o=o)
def pillar(a, x, h, sx=1):   # stepped deco tower at the side, foot on y=0
    o = ''
    for w, k, c in ((92, .62, '#1F1A17'), (70, .8, '#26201C'), (46, 1, '#2E2722')): o += rect(-w/2, -h*k, w, h*k, a.lin(c, '#15110F'), stroke=CH, sw=1, so=.55)
    return at(x, 0, o + ''.join(line(f'M{k} -6V{-h*(.97 if abs(k) < 20 else .77)}', CH, 1, o=.4) for k in (-15, -5, 5, 15, -29, 29)) + path(f'M-14 {-h}L0 {-h-22}L14 {-h}Z', COR, stroke=CH, sw=1) + ''.join(at(0, -h*.9+i*22, path('M-14 0L0 -9L14 0L0 9Z', (COR, CH)[i % 2], o=.85)) for i in range(4)))
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, a.rad(('#3A2620', 0), ('#1C1512', .55), ('#12100E', 1), cy=.62, r=.75)), rays(200, 610, 60, 640, 36, -172, -8, .2), g('dk-rays', path(''.join(f'M200 610L{200+720*math.cos(math.radians(t)):.0f} {610+720*math.sin(math.radians(t)):.0f}L{200+720*math.cos(math.radians(t+5)):.0f} {610+720*math.sin(math.radians(t+5)):.0f}Z' for t in range(-172, -8, 10)), a.rad((COR, 0, .5), (COR, .5, .2), (COR, 1, 0)))))
    a.add(at(0, 640, pillar(a, 52, 230)), at(0, 640, pillar(a, 348, 230)))
    a.add(rect(0, 640, 400, 180, a.lin('#1D1714', '#0B0908')), rect(0, 637, 400, 4, metal(a)), rect(0, 645, 400, 1.4, COR), ''.join(path(f'M{x} 822A48 48 0 0 1 {x+96} 822M{x+12} 822A36 36 0 0 1 {x+84} 822M{x+24} 822A24 24 0 0 1 {x+72} 822', stroke=CH, sw=1, o=.35) for x in range(-40, 400, 96)) + ''.join(path(f'M{x} 774A48 48 0 0 1 {x+96} 774M{x+12} 774A36 36 0 0 1 {x+84} 774M{x+24} 774A24 24 0 0 1 {x+72} 774', stroke=CH, sw=1, o=.22) for x in range(-88, 400, 96)))
    a.add(g('dk-glow', at(200, 300, glow(a, 190, '#FFB79E', .75))), g('dk-num', at(200, 226, num(a), s=.8)), g('dk-tw', *(g(f'dk-s dk-s{i}', at(200+x*.8, 226+y*.8, spark(s))) for i, (x, y, s) in enumerate(SP))))
    a.add(ell(200, 646, 120, 9, '#000', o=.5), at(200, 610, fan(a)), g('dk-key', at(200, 622, key(a)), at(200, 720, tassel(a)), svg_origin=True), at(200, 610, hub(a)))
    a.save(OUT + 'scene.svg')
def fix(n): p = OUT+n; t = open(p).read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(p, 'w').write(t)
def cover():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, '#15110F'), rays(200, 850, 150, 760, 40, -176, -4, .16), rect(0, 0, 400, 240, a.rad(('#5A2E24', 0, .9), ('#15110F', 1, 0), cy=.45, r=.55)), rays(200, 98, 62, 178, 36, 0, 350, .4), at(200, 48, num(a), s=.68))
    a.add(*(at(200+x*.68, 48+y*.68, spark(s*.8)) for x, y, s in SP), frame(400, 820), at(200, 812, fan(a, live=False, step=10.4), s=.72), at(200, 812, hub(a), s=1.2)); a.save(OUT + 'cover.svg'); fix('cover.svg')
def wide():
    a = Art(1440, 900)
    a.add(rect(0, 0, 1440, 900, '#15110F'), rays(720, 960, 200, 1100, 72, -178, -2, .16), rect(320, 0, 800, 320, a.rad(('#5A2E24', 0, .9), ('#15110F', 1, 0), cy=.4, r=.55)), rays(720, 122, 84, 230, 44, 0, 352, .4), at(720, 60, num(a), s=.82), frame(1440, 900, 18, 20), *(at(720+x*.82, 60+y*.82, spark(s)) for x, y, s in SP))
    for x, r in ((150, 16), (1290, -16)): a.add(at(x, 812, fan(a, live=False, R1=300, step=7.4), r=r, s=1.16), at(x, 812, hub(a), s=1.45), at(x, 826, key(a), s=.62))
    a.save(OUT + 'wide.svg'); fix('wide.svg')
scene(); cover(); wide()
a = Art(260, 64); a.add(line('M8 58H92M168 58H252', '#8E6830', 1.6), line('M30 52H88M172 52H230', '#E4513F', 1.2), at(130, 60, fan(a, live=False, n=9, R1=235, step=14), s=.23), at(130, 58, circ(0, 0, 5, '#8E6830') + circ(0, 0, 2.6, COR))); a.save(OUT + 'divider.svg')
