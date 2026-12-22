"""Business summit (business-summit-001): bar columns rise into a mountain range and the sun comes up behind them."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/business-summit-001/assets/')
def ridge(x, peaks, base): return max([base] + [h - abs(x - px) * k for px, h, k in peaks])
def bars(a, x0, x1, w, y, peaks, base, cols, cls, depth=.34, seed=1, sunx=200, still=False):   # a row of square columns seen a little from the side; light comes from the sun
    r = random.Random(seed); lit, face, dark, top = cols; o = ''; n = int((x1 - x0) / w); d = w * depth; fc = a.lin((face, 0), (dark, 1))
    for i in range(n):
        x = x0 + i * w; h = ridge(x + w / 2, peaks, base) + r.uniform(-.03, .03) * 160; h = max(base * .7, h); right = x + w / 2 < sunx; fw = w - d - 1.2
        fx = x if right else x + d; sx = x + fw if right else x + d   # the lit side turns to the sun
        s = rect(fx, y - h, fw, h, fc) + (path(f'M{sx:.1f} {y-h:.1f}l{d:.1f} {-d*.6:.1f}V{y}H{sx:.1f}Z', a.lin((lit, 0), (face, .7), (dark, 1))) if right else path(f'M{sx:.1f} {y-h:.1f}l{-d:.1f} {-d*.6:.1f}V{y}H{sx:.1f}Z', a.lin((lit, 0), (face, .7), (dark, 1))))
        s += path(f'M{fx:.1f} {y-h:.1f}h{fw:.1f}l{d if right else -d:.1f} {-d*.6:.1f}h{-fw:.1f}Z', top)
        for k in range(1, int(h / 34)): s += rect(fx, y - h + k * 34, fw, .8, dark, o=.35)
        o += s if still else f'<g class="bar" style="--d:{abs(x+w/2-sunx)/330+r.uniform(0,.12):.2f}">{s}</g>'
    return g(cls, o)
FAR = ('#F2C58A', '#8C8394', '#5B5A72', '#FFE3B0'); MID = ('#F6A93A', '#49506A', '#262D47', '#FFD27A'); NEAR = ('#E58A16', '#1E2742', '#0D1429', '#FFB73F')
def pennant(): return line('M0 0V-40', '#0D1429', 2) + path('M0 -40L24 -33L0 -26Z', '#E2700C')
def person(h, c): return path(f'M{-h*.13} 0L{-h*.1} {-h*.42}Q{-h*.17} {-h*.78} 0 {-h*.8}Q{h*.17} {-h*.78} {h*.1} {-h*.42}L{h*.13} 0H{h*.03}L0 {-h*.38}L{-h*.03} 0Z', c) + circ(0, -h * .9, h * .095, c)
def disc(a, r): return glow(a, r * 2.6, '#FFC560', .8) + circ(0, 0, r, a.lin('#FFF6D8', '#FFC24A', '#F08A14'))
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#0B1126', '#1A2342', '#3A3C5C')))
    a.add(g('dawn', rect(0, 0, 400, 640, a.lin(('#1C2546', 0), ('#6A5468', .34), ('#E08A3C', .68), ('#FFD48A', 1)))))
    a.add(*(line(f'M0 {y}H400', '#fff', .6, o=.07) for y in range(260, 640, 38)))
    a.add(g('sunup', at(200, 372, g('rays', *(at(0, 0, path('M-1.6 0L-9 -520H9L1.6 0Z', a.lin(('#FFE3A0', 0, 0), ('#FFE3A0', 1, .2))), r=i * 18 - 81) for i in range(10))) + disc(a, 54))))
    a.add(bars(a, -4, 404, 17, 640, [(92, 268, 1.9), (322, 246, 1.7), (200, 170, .8)], 120, FAR, 'l1', seed=3))
    a.add(rect(0, 640, 400, 180, '#474459'), rect(0, 520, 400, 130, a.lin(('#F5B56A', 0, 0), ('#F5B56A', 1, .4))))
    a.add(bars(a, -8, 412, 24, 690, [(200, 330, 2.05), (30, 190, 1.2), (372, 206, 1.3)], 112, MID, 'l2', seed=8))
    a.add(rect(0, 690, 400, 130, '#1B2038'), rect(0, 580, 400, 120, a.lin(('#2B2B46', 0, 0), ('#2B2B46', 1, .55))))
    a.add(bars(a, -10, 412, 35, 830, [(10, 260, 1.15), (392, 280, 1.3)], 132, NEAR, 'l3', seed=5))
    a.add(g('people', *(at(x, y, person(h, '#070B1A')) for x, y, h in ((168, 700, 38), (186, 700, 42), (217, 700, 40))), at(236, 700, pennant())))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); bg = '#F1F2F5'; a.add(rect(0, 0, 400, 480, a.lin(('#20294A', 0), ('#8A6470', .3), ('#EE9A45', .6), ('#FFE0A8', .84), (bg, 1))))
    a.add(at(286, 188, disc(a, 46)), *(line(f'M0 {y}H400', '#fff', .6, o=.12) for y in range(60, 300, 34)))
    a.add(bars(a, -4, 404, 15, 420, [(330, 176, 1.5), (210, 150, 1.4)], 90, FAR, 'c1', seed=3, sunx=286, still=True))
    a.add(rect(0, 300, 400, 130, a.lin(('#F5C88A', 0, 0), ('#F5C88A', 1, .55))))
    a.add(bars(a, -8, 412, 26, 490, [(112, 372, 1.95), (400, 180, .9)], 112, MID, 'c2', seed=6, sunx=286, still=True))
    a.add(rect(0, 370, 400, 110, a.lin((bg, 0, 0), (bg, .8, .95), (bg, 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(150, 34); a.add(*(rect(3 + i * 12, 30 - h, 9, h, '#F39A1F' if i == 6 else '#141B33') for i, h in enumerate((5, 9, 8, 14, 18, 23, 28, 21, 15, 17, 9, 5))), line('M0 32H150', '#141B33', 1.4)); a.save(OUT + 'divider.svg')
