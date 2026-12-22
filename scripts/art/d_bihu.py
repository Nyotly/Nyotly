"""Rongali Bihu (bihu-001): dhol, pepa, japi and kopou phool by the tea hills; a drumbeat lets down a gamosa woven in red."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/bihu-001/assets/'); os.makedirs(OUT, exist_ok=True)
RED, WHITE = '#C4161C', '#FFFDF8'
# ── weaving: motifs are drawn in thread squares, a quarter at a time ──
def weave(q, u, c=RED):   # q: rows of a top-left quarter (last column and row are the centre); returns a motif centred on (0,0)
    full = [r + r[-2::-1] for r in q]; full += full[-2::-1]; n, m = len(full), len(full[0]); d = ''
    for j, r in enumerate(full):
        i = 0
        while i < m:
            if r[i] == '#':
                k = i
                while k < m and r[k] == '#': k += 1
                d += f'M{(i-m/2)*u:.1f} {(j-n/2)*u:.1f}h{(k-i)*u:.1f}v{u:.2f}h{-(k-i)*u:.1f}z'; i = k
            else: i += 1
    return path(d, c)
PHUL = ['.........#', '........##', '.....#..#.', '....##.##.', '...###.##.', '..####..##', '...###.#.#', '#...#.##..', '##.#.##.##', '#.###.#.##']   # a flower with four stems
DIA = ['....#', '...##', '..#.#', '.#.##', '#.###']; TRI = ['...#', '..##', '.###', '####']
def row(a, w, m, step, x0=0): n = max(1, round(w / step)); s = w / n; return ''.join(at(x0 + s * (i + .5), 0, m) for i in range(n))
def band(a, w, big=2.6, step=62, c=RED):   # the woven panel at the end of a gamosa, drawn down from y=0; returns (art, height)
    ph, di, tr = a.sym(weave(PHUL, big, c)), a.sym(weave(DIA, big, c)), a.sym(weave(TRI, big * .8, c)); H = big * 19; y = 0; o = ''
    o += rect(0, 0, w, big * 1.2, c) + rect(0, big * 2.4, w, big * .7, c) + at(0, big * 9, row(a, w, di, step / 2)) + rect(0, big * 15, w, big * .7, c) + rect(0, big * 16.6, w, big * 2, c)
    y = big * 21 + H / 2; o += at(0, y, row(a, w, ph, step)) + at(0, y - H * .5, row(a, w - step, tr, step, step / 2)) + at(0, y + H * .5, row(a, w - step, tr, step, step / 2))
    y += H / 2 + big * 3.4; o += rect(0, y, w, big * 2, c) + rect(0, y + big * 3.4, w, big * .7, c) + at(0, y + big * 10, row(a, w, di, step / 2)) + rect(0, y + big * 16, w, big * .7, c) + rect(0, y + big * 17.4, w, big * 1.2, c)
    return o, y + big * 18.6
def cotton(a): return a.tile(4, 4, rect(0, 0, 4, 1, '#E9DFCF', o=.5) + rect(0, 0, 1, 4, '#E9DFCF', o=.45))
def gamosa(a, w=272, l=400):   # hanging cloth, from (0,0) to the right and down
    o = rect(5, 0, w, l + 4, '#17331F', o=.22) + rect(0, 0, w, l, a.lin('#F4EFE6', WHITE, '#FFFFFF', WHITE, '#EFE8DB', a=0)) + rect(0, 0, w, l, cotton(a))
    b, h = band(a, w - 2, 2.05, 45); o += at(1, l - h - 12, b)
    for x in (5, w - 14): o += rect(x, 0, 9, l - h - 12, RED)
    for x in (18, w - 20.4): o += rect(x, 0, 2.4, l - h - 12, RED)
    return o + ''.join(line(f'M{2+i*5.4:.1f} {l}v{9+i%3*1.5}', '#F4EFE6' if i % 4 else RED, 1.5) for i in range(int(w / 5.4) + 1)) + path(f'M{w*.3} 0Q{w*.27} {l*.4} {w*.31} {l*.7}L{w*.36} {l*.7}Q{w*.33} {l*.4} {w*.36} 0Z', '#000', o=.025) + path(f'M{w*.68} 0Q{w*.72} {l*.4} {w*.67} {l*.7}L{w*.73} {l*.7}Q{w*.76} {l*.4} {w*.74} 0Z', '#000', o=.03)
# ── things of Bihu ──
def kopou(a, l=150, seed=1, w=15):   # foxtail orchid: a dense hanging spike of white and magenta flowers
    f = a.sym(ring(5, 0, path('M0 0C-4 -2 -3.6 -8 0 -8.4C3.6 -8 4 -2 0 0Z', a.lin('#FFF6FB', '#F3B6D8', a=270), stroke='#B8468C', sw=.5), 36) + ''.join(circ(*pt(5, 54 + 72 * i), .9, '#B0287C') for i in range(5)) + path('M-2.6 0Q0 7.5 2.6 0Q0 -3 -2.6 0Z', '#A81C70')); r = random.Random(seed); o = line(f'M0 -6V{l}', '#5B7A2A', 2)
    n = int(l / 7.5)
    for i in range(n):
        t = i / n; q = min(1, .55 + t * 3) * (1 - max(0, t - .55) * 1.6)
        for s in (-1, 1, 0) if i % 2 else (1, -1, 0): o += at(s * w * q * r.uniform(.6, .9), l * t + (2.5 if s else 0) + r.uniform(-1, 1), f, s=round(.8 + .62 * q, 2), r=s * -28 + r.randint(-10, 10))
    return o + ''.join(circ((-1) ** i * 2, l + i * 3 - 3, 2.6 - i * .4, '#E58FC0') for i in range(5))
def kleaf(a): return ''.join(at(0, 0, path(f'M0 0C-7 -20 -6 -50 {4*s} -70C6 -48 7 -20 0 0Z', a.lin('#7DB04A', '#3A7030')), r=d) for d, s in ((-70, 1), (68, -1), (-38, 1), (36, -1)))
def japi(a, r=104):   # broad woven hat, seen from the front, with red cloth work
    o = circ(4, 8, r, '#1E2A16', o=.25) + circ(0, 0, r, a.rad('#FBEBC0', '#EBCB86', '#C99A4C')) + ring(48, 0, line(f'M0 {-r*.3}V{-r}', '#B98A3E', .8, o=.6)) + ''.join(circ(0, 0, r * k, 'none', stroke='#B98A3E', sw=.8, so=.6) for k in (.42, .54, .66, .78))
    o += circ(0, 0, r * .955, 'none', stroke=RED, sw=r * .085) + circ(0, 0, r * .87, 'none', stroke='#1F5A34', sw=2.2) + ring(36, r * .955, circ(0, 0, 1.8, '#FFE9A8'))
    o += ring(8, r * .44, path(f'M0 {r*.02}L{-r*.105} {-r*.18}L0 {-r*.38}L{r*.105} {-r*.18}Z', RED) + path(f'M0 {-r*.07}L{-r*.05} {-r*.18}L0 {-r*.29}L{r*.05} {-r*.18}Z', '#FFE9A8')) + ring(8, r * .74, path(f'M{-r*.07} 0L0 {-r*.11}L{r*.07} 0Z', '#1F5A34'), 22.5) + ring(8, r * .62, circ(0, 0, 2.6, RED), 22.5)
    return o + circ(0, 0, r * .4, a.rad('#E23A34', RED, '#7E0B10', cx=.4, cy=.36, r=.75)) + ring(12, r * .36, circ(0, 0, 2, '#FFE9A8')) + ring(6, 0, petal(r * .28, r * .08, '#FFE9A8')) + circ(0, 0, r * .07, '#1F5A34')
def dhol(a, w=220):   # Bihu dhol: long barrel, leather laces, a head at each end; centre at (0,0)
    f = a.lin('#D98A44', '#A9541E', '#6B2C0E'); x, y = w * .5, w * .2
    o = path(f'M{-x} {-y*.9}C{-x*.4} {-y*1.55} {x*.4} {-y*1.55} {x} {-y*.9}V{y*.9}C{x*.4} {y*1.55} {-x*.4} {y*1.55} {-x} {y*.9}Z', f) + path(f'M{-x*.9} {-y*.8}C{-x*.4} {-y*1.3} {x*.4} {-y*1.3} {x*.9} {-y*.8}', 'none', stroke='#F6C48A', sw=5, so=.4, cap='round')
    Y = lambda t: y * (.9 + .5 * (1 - (2 * t - 1) ** 2)); n = 11
    o += ''.join(line(f'M{-x+w*i/n:.1f} {-Y(i/n):.1f}L{-x+w*(i+.5)/n:.1f} {Y((i+.5)/n):.1f}L{-x+w*(i+1)/n:.1f} {-Y((i+1)/n):.1f}', '#F4DDB4', 2.6) for i in range(n)) + ''.join(rect(-x + w * (i + .5) / n - 3, -y * .42, 6, 12, '#7A2E12', 2) for i in range(1, n - 1))
    for s in (-1, 1): o += ell(s * x, 0, w * .075, y * 1.04, '#8A4A1C') + ell(s * (x + 3), 0, w * .062, y * .94, a.rad('#FFF6E2', '#E8CFA0')) + ell(s * (x + 4), 0, w * .026, y * .42, '#3A2418')
    return o
def pepa(a, l=210):   # buffalo-horn pipe: bamboo stem with finger holes, black horn bell; mouth end at (0,0), lying to the right
    h = path(f'M{l*.46} {-l*.032}C{l*.7} {-l*.06} {l*.88} {-l*.17} {l*.94} {-l*.4}L{l*1.09} {-l*.36}C{l*1.05} {-l*.06} {l*.76} {l*.11} {l*.46} {l*.034}Z', a.lin('#5A4A44', '#1E1614', '#3A2C28')) + path(f'M{l*.52} {-l*.02}C{l*.74} {-l*.04} {l*.92} {-l*.16} {l*.975} {-l*.37}', 'none', stroke='#B8A498', sw=2.6, so=.6, cap='round') + ell(l * 1.015, -l * .385, l * .08, l * .03, '#0E0908', stroke='#8A7468', sw=1.6, t=f'rotate(14 {l*1.015:.1f} {-l*.385:.1f})')
    return h + rect(0, -l * .022, l * .5, l * .044, a.lin('#F6DD98', '#C99A3E', '#9A6F22'), 3) + ''.join(ell(l * (.16 + i * .06), 0, 2.4, 2.8, '#4A2E0A') for i in range(4)) + ''.join(rect(l * x, -l * .032, l * .03, l * .064, RED if k else '#C98B22', 2) for k, x in enumerate((.02, .44))) + rect(l * .47, -l * .038, l * .018, l * .078, '#E8C45A', 2)
def tea(a, W, y, h, c, d, rows, seed=0):   # a tea slope with clipped rows
    r = random.Random(seed); pts = [(W * i / 6, y - h * (.5 + .5 * math.sin(i * 1.15 + seed))) for i in range(7)]; dd = f'M0 {pts[0][1]:.0f}' + ''.join(f'S{(pts[i][0]+pts[i+1][0])/2-W/24:.0f} {pts[i+1][1]:.0f} {pts[i+1][0]:.0f} {pts[i+1][1]:.0f}' for i in range(6)) + f'V{y+260}H0Z'
    return path(dd, c) + f'<g clip-path="{a.clip(path(dd))}">' + ''.join(line(f'M-10 {y-h+16+j*22}' + ''.join(f'q7 -8 14 0' for _ in range(int(W / 14) + 2)), d, 5, o=.55, t=f'rotate({(-1)**seed*(5-j*.4):.1f} {W/2} {y})') for j in range(rows)) + '</g>'
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(('#CFE8D2', 0), ('#EAF4D6', .3), ('#FBF3CF', .52))), at(300, 330, sun(a, 34, ('#FFF9DC', '#FFE28A'))), path(hill_d(400, 392, 60), '#A9CFB4', o=.8), path(hill_d(400, 420, 46, 2), '#8DBE98'))
    a.add(tea(a, 400, 470, 40, '#6FAE5A', '#548F44', 9, 1), tea(a, 400, 548, 34, '#4E9343', '#3A7734', 11, 2)); a.add(*(at(x, y, tree(a, h, ('#4E8F45', '#2C6432'))) for x, y, h in ((30, 452, 64), (366, 446, 74))))
    a.add(rect(0, 600, 400, 220, a.lin('#D9B777', '#B98A48')), rect(0, 600, 400, 220, a.tile(20, 20, rect(0, 0, 10, 10, '#E8CC92', o=.75) + rect(10, 10, 10, 10, '#E8CC92', o=.75) + line('M10 0V20M0 10H20', '#8E6628', .7, o=.6))), rect(0, 596, 400, 10, '#9A6F2E'), rect(0, 596, 400, 3, RED))
    a.add(at(200, 706, shadow(158, 20, .4)), g('japi', at(200, 526, japi(a, 106))))
    a.add(g('gam', at(64, 0, gamosa(a, 272, 398))))
    for x, l, s, d in ((14, 176, 1, 0), (48, 116, 2, 3), (386, 188, 3, 0), (352, 124, 4, -3)): a.add(g('kp', at(x, -8, at(0, 26, kleaf(a), s=.7) + kopou(a, l, s))))
    a.add(g('wave wl', *(line(f'M{66-i*15} {600-i*9}Q{52-i*17} 638 {66-i*15} {676+i*9}', RED, 4 - i * .8) for i in range(3))), g('wave wr', *(line(f'M{334+i*15} {600-i*9}Q{348+i*17} 638 {334+i*15} {676+i*9}', RED, 4 - i * .8) for i in range(3))))
    a.add(g('dhol', at(200, 640, dhol(a, 218))))
    a.add(g('pepa', at(86, 716, pepa(a, 212), r=-9)))
    a.add(at(282, 596, kopou(a, 92, 8, 13), r=-58)); a.add(at(276, 594, a.sym(leaf(40, 9, '#6FA765', '#3F7A45')), r=-120))
def hill_d(W, y, h, k=0): return f'M0 {y}Q{W*.18} {y-h*(1.2 if k else .7)} {W*.4} {y-h*.3}T{W*.75} {y-h*.5}T{W} {y-h*.3}V{y+200}H0Z'
def frame(a, W, H, u, step, side, spray):
    a.add(rect(0, 0, W, H, WHITE), rect(0, 0, W, H, cotton(a))); b, h = band(a, W, u, step)
    a.add(at(0, 14, b), at(0, H - 14 - h, b)); y0, y1 = 14 + h, H - 28 - 2 * h + 14
    for x in (side * .35, W - side * .35 - side * .42): a.add(rect(x, y0, side * .42, H - 2 * y0, RED))
    for x in (side * 1.0, W - side * 1.0 - 2.4): a.add(rect(x, y0, 2.4, H - 2 * y0, RED))
    a.add(rect(0, 0, W, 5, RED), rect(0, H - 5, W, 5, RED)); return y0
if __name__ == '__main__':
    a = Art(); scene(a); a.save(OUT + 'scene.svg')
    for n, W, H, u, st, sd in (('cover', 400, 820, 1.86, 40, 17), ('wide', 1440, 900, 2.5, 60, 34)):
        a = Art(W, H); y = frame(a, W, H, u, st, sd, 0)
        if W > 500:
            for x, l, s in ((92, 250, 1), (146, 180, 2), (196, 120, 5), (1348, 250, 3), (1294, 180, 4), (1244, 120, 6)): a.add(at(x, y - 4, kleaf(a) + kopou(a, l, s, 19)))
            a.add(at(230, H - y - 96, japi(a, 92)), at(244, H - y - 30, dhol(a, 170)), at(1120, H - y - 24, pepa(a, 210), r=-6))
        else: a.add(*(at(x, y - 3, at(0, 0, kleaf(a), s=.5) + kopou(a, l, s, 11), s=.8) for x, l, s in ((32, 88, 1), (56, 54, 2), (368, 88, 3), (344, 54, 4))))
        s = a.svg; a.svg = lambda s=s: s().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); a.save(OUT + n + '.svg')
    a = Art(240, 44); m = a.sym(weave(DIA, 2)); a.add(at(120, 22, weave(PHUL, 2.1)), *(at(120 + x, 22, m) for x in (-38, 38, -64, 64)), rect(4, 21, 38, 2, RED), rect(198, 21, 38, 2, RED)); a.save(OUT + 'divider.svg')
    a = Art(60, 44); a.add(rect(0, 0, 60, 3, WHITE), rect(0, 41, 60, 3, WHITE), at(30, 22, weave(PHUL, 1.7, WHITE)), at(0, 22, weave(DIA, 1.7, WHITE)), at(60, 22, weave(DIA, 1.7, WHITE))); a.save(OUT + 'weave.svg')
