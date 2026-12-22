"""25th birthday (25th-birthday-001): a flat orange poster; the guest strikes a long match along the box and twenty-five matches catch in a wave."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/25th-birthday-001/assets/')
ORG, CREAM, RED, DARK, YEL, PLUM = '#FF6A1A', '#FFF1D6', '#D3281C', '#2A0E04', '#FFC02E', '#7A1F0A'
TWO = 'M0 50A50 50 0 0 1 100 50C100 82 76 94 54 118H100V150H0V122C22 94 64 74 64 50A14 14 0 0 0 36 50V58H0Z'
FIVE = 'M8 0H94V33H40V53C46 49 52 48 58 48C84 48 100 68 100 97C100 131 78 151 48 151C21 151 2 137 0 109H36C37 116 42 120 49 120C58 120 64 112 64 99C64 87 58 79 49 79C43 79 39 81 36 86H3Z'
def n25(c, **k): return at(-108, 0, path(TWO, c, **k)) + at(8, 0, path(FIVE, c, **k))
def match(h=56, w=6.4, head=RED): return rect(-w/2, -h, w, h, CREAM) + rect(0, -h, w/2, h, '#E9C48F') + ell(0, -h, w*.86, w*1.2, head) + ell(-w*.26, -h-w*.4, w*.2, w*.36, '#FF9A7A')
def flm(h): return path(f'M0 0C{-h*.42} {-h*.1} {-h*.36} {-h*.5} {-h*.06} {-h}C{-h*.02} {-h*.72} {h*.14} {-h*.74} {h*.2} {-h*.62}C{h*.4} {-h*.4} {h*.34} {-h*.08} 0 0Z', YEL) + path(f'M0 {-h*.02}C{-h*.24} {-h*.08} {-h*.2} {-h*.34} 0 {-h*.6}C{h*.22} {-h*.34} {h*.22} {-h*.08} 0 {-h*.02}Z', '#FFF8E4')
def rays(cx, cy, r, n, c): return path(''.join(f'M{cx} {cy}L{cx+r*math.cos(math.radians(t)):.0f} {cy+r*math.sin(math.radians(t)):.0f}L{cx+r*math.cos(math.radians(t+180/n)):.0f} {cy+r*math.sin(math.radians(t+180/n)):.0f}Z' for t in [i*360/n for i in range(n)]), c)
def striker(a, x, y, w, h):
    dots = a.tile(9, 9, circ(2.2, 2.2, 1.5, '#8E5B45') + circ(6.7, 6.7, 1.5, '#8E5B45')); return rect(x, y, w, h, '#4A2114') + rect(x, y+5, w, h-10, dots)
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, PLUM), rays(200, 440, 720, 25, '#8A270E'))
    a.add(g('mt-day', rect(0, 0, 400, 820, ORG), rays(200, 440, 720, 25, '#FF7F2B')))
    a.add(g('mt-num', at(204, 274, n25(YEL), s=1.6), at(198, 268, n25(PLUM), s=1.6)))
    m, f, gl = a.sym(ell(0, 0, 13, 3, '#000', o=.22) + match(42, 6)), a.sym(flm(28)), a.sym(glow(a, 32, '#FFE08A', .7))
    for r in range(5):
        for c in range(5):
            x, y = 64+68*c, 300+74*r
            a.add(at(x, y, m), at(x, y-46, f'<g class="mt-f" style="--w:{c+(r%2)*.35+r*.08:.2f}">{gl}<g class="mt-k mt-k{(r*2+c)%3}">{f}</g></g>'))
    a.add(rect(0, 622, 400, 200, a.lin('#F6D9A8', CREAM)), rect(0, 618, 400, 6, '#fff'), striker(a, 0, 624, 400, 44), rect(0, 668, 400, 5, RED))
    ck = ''.join(path(f'M{x} 692L{x+20} 712L{x} 732L{x-20} 712Z', (ORG, RED)[i % 2]) + path(f'M{x} 702L{x+10} 712L{x} 722L{x-10} 712Z', CREAM) for i, x in enumerate(range(0, 440, 40)))
    a.add(ck, rect(0, 752, 400, 4, RED), rect(0, 762, 400, 60, ORG))
    a.add(g('mt-scorch', rect(60, 640, 280, 9, '#1B0803', 4, o=.5)))
    a.add(g('mt-big', at(72, 644, at(0, 0, rect(-6.5, 0, 13, 260, CREAM) + rect(0, 0, 6.5, 260, '#E9C48F') + ell(0, 2, 12.5, 16, RED) + ell(-4, -4, 3, 5, '#FF9A7A'), r=68) + g('mt-bf', at(4, -4, glow(a, 74, '#FFE08A', .8)), g('mt-k mt-k1', at(4, -2, flm(66)))))))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480)
    a.add(rect(0, 0, 400, 480, ORG), rays(200, 190, 460, 25, '#FF7F2B'), at(200, 170, glow(a, 210, '#FFE08A', .85)), ell(206, 452, 150, 13, '#8A270E', o=.55))
    a.add(rect(98, 168, 204, 90, '#5B1A0A', 4), rect(104, 172, 192, 80, '#3A0F05'))
    m, f = a.sym(match(74, 6.4)), a.sym(flm(40)); 
    for n, y in ((13, 232), (12, 246)):
        for i in range(n):
            x = 200+(i-(n-1)/2)*14.6; a.add(at(x, y, m), at(x, y-78, f, sx=1 if i % 2 else -1, s=.92+.16*((i*5) % 3)/2))
    a.add(rect(92, 214, 216, 238, CREAM, 5), rect(284, 214, 24, 238, '#E9C48F', 4), rect(287, 226, 18, 214, '#4A2114'), rect(287, 226, 18, 214, a.tile(9, 9, circ(2.2, 2.2, 1.5, '#8E5B45') + circ(6.7, 6.7, 1.5, '#8E5B45'))))
    cl = a.clip(rect(102, 224, 172, 218, '#fff', 3)); a.add(f'<g clip-path="{cl}">{rect(102, 224, 172, 218, RED)}{rays(188, 334, 190, 25, ORG)}{circ(188, 334, 80, CREAM)}</g>', at(189.5, 277, n25(DARK), s=.7), at(187, 274, n25(RED), s=.7), rect(102, 224, 172, 218, 'none', 3, stroke=DARK, sw=2.4))
    a.add(''.join(at(x, y, star5(7, YEL)) for x in (118, 258) for y in (241, 427)))
    a.add(at(352, 446, rect(-60, -5, 66, 9, CREAM) + rect(-60, 0, 66, 4, '#E9C48F') + ell(8, -.5, 9, 6.6, DARK), r=-12), at(44, 300, star5(9, CREAM)), at(360, 250, star5(12, YEL)), at(52, 90, star5(12, YEL)), at(346, 80, star5(8, CREAM)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(110, 44); a.add(*(at(8+20*i, 42, match(21, 4)) + at(8+20*i, 19, flm(17)) for i in range(5))); a.save(OUT + 'divider.svg')
