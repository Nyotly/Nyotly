"""Republic Day (republic-day-001): a misty January morning on the parade road; three aircraft draw saffron, white and green smoke over the arch while the band marches."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/republic-day-001/assets/')
SAF, GRN, NAVY = '#FF8A3D', '#3FA36B', '#0A1A42'
def gate(a, w=200, lit=False):   # a tall sandstone memorial arch, stands on (0,0)
    s = a.lin('#C99A6B', '#F6D9AE', '#DDB382', '#9E7450', a=0) if lit else a.lin('#8E86A0', '#E3C6A8', '#C3A08C', '#75708E', a=0); d = '#8A6244' if lit else '#6C6480'; dk = a.lin('#5A4034', '#8A6244') if lit else a.lin('#4A4A70', '#6C6480')
    u = w / 200; P = lambda x, y, ww, h, f=s, rx=0: rect(x * u, y * u, ww * u, h * u, f, rx)
    o = P(-104, -8, 208, 8) + P(-98, -196, 196, 190) + P(-104, -204, 208, 10) + P(-100, -214, 200, 11) + P(-96, -246, 192, 33) + P(-102, -253, 204, 8) + P(-84, -264, 168, 12) + P(-66, -273, 132, 10) + P(-44, -281, 88, 9) + at(0, -281 * u, path(f'M{-24*u} 0Q{-26*u} {-9*u} {-34*u} {-10*u}H{34*u}Q{26*u} {-9*u} {24*u} 0Z', s))
    o += path(f'M{-46*u} 0V{-134*u}A{46*u} {46*u} 0 0 1 {46*u} {-134*u}V0Z', dk) + path(f'M{-46*u} 0V{-134*u}A{46*u} {46*u} 0 0 1 {46*u} {-134*u}V0H{38*u}V{-132*u}A{38*u} {40*u} 0 0 0 {-38*u} {-132*u}V0Z', d, o=.55) + path(f'M{-36*u} 0V{-128*u}A{36*u} {37*u} 0 0 1 {36*u} {-128*u}V0Z', a.lin('#7E86B0', '#F0C9A4') if not lit else a.lin('#5E6FA8', '#FFD9A6'))
    for k in (-1, 1): o += path(f'M{(k*72-13)*u} 0V{-58*u}A{13*u} {13*u} 0 0 1 {(k*72+13)*u} {-58*u}V0Z', dk) + rect((k * 72 - 15) * u, -132 * u, 30 * u, 44 * u, 'none', stroke=d, sw=1.4, so=.7) + circ(k * 72 * u, -110 * u, 9 * u, 'none', stroke=d, sw=1.4, so=.7) + circ(k * 72 * u, -166 * u, 7 * u, d, o=.45)
    o += ''.join(line(f'M{-98*u} {-y*u}H{-48*u}M{48*u} {-y*u}H{98*u}', d, .8, o=.4) for y in range(16, 190, 14)) + line(f'M{-98*u} {-186*u}H{98*u}M{-96*u} {-240*u}H{96*u}M{-96*u} {-219*u}H{96*u}', d, 1.2, o=.6) + ''.join(rect((-94 + i * 7.9) * u, -252 * u, 3.6 * u, 5 * u, d, o=.5) for i in range(24))
    return o + path(f'M{98*u} 0V{-253*u}H{70*u}V0Z', a.lin((NAVY, 0, 0), (NAVY, 1, .28), a=0))
def jet(a, l=34):   # small delta-wing aircraft seen from below, nose to the right, nose at (0,0)
    return path(f'M0 0L{-l*.24} {-l*.055}L{-l*.4} {-l*.07}L{-l*.86} {-l*.38}H{-l*.97}L{-l*.9} {-l*.09}L{-l} {-l*.05}V{l*.05}L{-l*.9} {l*.09}L{-l*.97} {l*.38}H{-l*.86}L{-l*.4} {l*.07}L{-l*.24} {l*.055}Z', a.lin('#EEF1FA', '#8D98C0')) + line(f'M{-l*.16} 0H{-l*.9}', '#5B679A', 1) + ell(-l * .22, 0, l * .06, l * .025, NAVY)
def smoke(a, l, c, c2, seed):   # trail from the tail (0,0) back to the left, widening and breaking up
    r = random.Random(seed); f = a.lin((c, 0, .28), (c, .45, .8), (c2, .92, .95), (c2, 1, .9), a=0); up, dn = [], []; n = 26
    for i in range(n + 1): t = i / n; x = -l * t; w = 2.6 + 15 * t ** .7; up.append((x, -w * r.uniform(.82, 1.12))); dn.append((x, w * r.uniform(.82, 1.12)))
    d = f'M0 0L{up[0][0]:.0f} {up[0][1]:.1f}' + ''.join(f'Q{(up[i][0]+up[i+1][0])/2:.0f} {min(up[i][1],up[i+1][1])-3-4*i/n:.1f} {up[i+1][0]:.0f} {up[i+1][1]:.1f}' for i in range(n)) + f'L{dn[-1][0]:.0f} {dn[-1][1]:.1f}' + ''.join(f'Q{(dn[i][0]+dn[i-1][0])/2:.0f} {max(dn[i][1],dn[i-1][1])+3+4*i/n:.1f} {dn[i-1][0]:.0f} {dn[i-1][1]:.1f}' for i in range(n, 0, -1)) + 'Z'
    return path(d, f) + ''.join(ell(-l * t, -4 - 8 * t, 16 + 18 * t, 3 + 4 * t, '#fff', o=.16) for t in (.1, .2, .3, .42, .55, .68, .8))
def flypast(a, l, gap=31, j=36): return ''.join(at(dx, y * gap, at(-j * .95, 0, smoke(a, l, c, c2, 4 + y)) + jet(a, j)) for y, dx, c, c2 in ((-1, -30, '#FF9A52', '#FF7A2A'), (1, -30, '#5FBF88', '#1F8F55'), (0, 0, '#F3F5FC', '#FFFFFF')))
def post(a, h): return line(f'M0 0V{-h}', '#1A2550', h * .03) + line(f'M{-h*.12} {-h*.9}H{h*.12}', '#1A2550', h * .022) + ''.join(at(x * h, -h * .87, glow(a, h * .16, '#FFE2A8', .8) + ell(0, 0, h * .045, h * .055, '#FFF0C8')) for x in (-.12, .12)) + rect(-h * .035, -h * .05, h * .07, h * .05, '#1A2550')
def wtree(a, h, c): r = random.Random(int(h)); return path(f'M{-h*.03} 0Q0 {-h*.3} {-h*.02} {-h*.5}H{h*.02}Q{h*.01} {-h*.3} {h*.03} 0Z', c) + ''.join(ell(x * h, y * h, q * h, q * h * .82, c) for x, y, q in ((0, -.66, .26), (-.18, -.56, .18), (.18, -.57, .18), (-.08, -.82, .17), (.1, -.8, .16)))
def bandsman(a, k, instr=None):   # seen from the back, marching; feet at (0,0), about 104 high
    navy, red, w = a.lin('#223A86', '#142660', a=0), '#C22138', '#F6F7FC'; o = ell(0, 0, 20, 4, '#0A1230', o=.45)
    o += path(f'M-13-42L-11-6L{-13 if k else -12} -2H-3L-1-36Z', w) + path(f'M13-42L{12} {-14 if k else -6}L{13} {-9 if k else -2}H4L1-36Z', '#D8DDF0') + rect(-14, -6, 12, 7, '#10131F', 2) + rect(3, -13 if k else -6, 12, 7, '#10131F', 2)
    o += path('M-17-76Q0-84 17-76L18-38Q0-31-18-38Z', navy) + path('M-16-75C-28-70-30-52-26-42Q-22-39-19-42Q-21-54-14-64Z', '#1A2F74') + path('M16-75C28-70 30-52 26-42Q22-39 19-42Q21-54 14-64Z', '#101F54') + circ(-23, -40, 4.4, w) + circ(23, -40, 4.4, w)
    o += line('M-13-77L14-42M13-77L-14-42', w, 3.4) + rect(-18.5, -50, 37, 6.5, red) + rect(-3, -51, 6, 8.5, '#F2C14E', 1) + path('M-17-76L-22-72L-14-70ZM17-76L22-72L14-70Z', '#F2C14E')
    o += rect(-5, -85, 10, 9, '#8E5636', 3) + circ(0, -91, 9.6, '#8E5636') + path('M-11.500-91C-13-104-7-108 0-108C7-108 13-104 11.500-91Q0-87-11.500-91Z', red) + line('M-10-94Q0-104 10-97M-9-99Q0-107 8-103', '#8E1024', 1.2) + path('M2-106C-1-118 5-124 13-123C10-118 10-112 7-105Z', '#F2C14E') + path('M-3-90Q-7-76-4-62L3-62Q2-78 4-90Z', red) + line('M-4-64H3', '#F2C14E', 2)
    if instr == 'drum': o = ell(0, -52, 38, 30, '#fff') + ell(0, -52, 38, 30, 'none', stroke=red, sw=4) + o
    if instr == 'horn': o += line('M24-46Q34-60 30-78', '#F2C14E', 3) + path('M24-76L38-88L42-78L30-72Z', '#F6D77A')
    return o
def sky(a, w, h): return rect(0, 0, w, h, a.lin(('#081434', 0), ('#12275C', .3), ('#3B5490', .52), ('#A98FA6', .68), ('#F3C6A0', .8), ('#F8DDBE', 1)))
def road(a, y0, W=400, H=820, cx=200): return path(f'M0 {y0}H{W}V{H}H0Z', a.lin('#5F7E78', '#1E4A48')) + path(f'M{cx-46} {y0}H{cx+46}L{cx+250} {H}H{cx-250}Z', a.lin('#C9AFA6', '#6E6480', '#2A2F5C')) + ''.join(path(f'M{cx+s*47} {y0}L{cx+s*51} {y0}L{cx+s*268} {H}H{cx+s*246}Z', '#F6E6D2', o=.8) for s in (-1, 1)) + ''.join(path(f'M{cx-1.2*k} {y0+q}H{cx+1.2*k}L{cx+1.5*k} {y0+q+ln}H{cx-1.5*k}Z', '#FFF6E8', o=.75) for k, q, ln in ((1, 8, 8), (1.6, 26, 13), (2.4, 54, 20), (3.4, 92, 30)))
def mist(a, w, h, o=.7, c='#F8E2CC'): return g('rd-mist', ell(0, 0, w, h, a.rad((c, 0, o), (c, .5, o * .5), (c, 1, 0))))
def scene(a):
    y0 = 600; a.add(sky(a, 400, 640), stars(a, 26, 400, 170, '#DCE4FF'), at(200, y0 - 30, glow(a, 230, '#FFDDB0', .75)))
    for i, (x, h) in enumerate(((-4, 150), (40, 112), (74, 88), (404, 150), (360, 112), (326, 88))): a.add(at(x, y0 + 4, wtree(a, h, ('#3E5482', '#5C6C98', '#8389AC')[i % 3])))
    a.add(at(0, 0, g('rd-fly', at(306, 262, flypast(a, 760), r=-5))), at(200, y0, gate(a, 196)), road(a, y0), at(200, y0 + 4, mist(a, 330, 40)))
    for x, y, h in ((146, 612, 46), (254, 612, 46), (112, 636, 78), (288, 636, 78), (54, 676, 124), (346, 676, 124)): a.add(at(x, y, post(a, h)))
    a.add(g('rd-band', at(200, 664, bandsman(a, 0), s=.62), at(156, 672, bandsman(a, 1, 'horn'), s=.68), at(244, 672, bandsman(a, 1, 'horn'), s=.68), at(200, 706, bandsman(a, 1, 'drum'), s=.86), at(124, 712, bandsman(a, 0, 'horn'), s=.9), at(276, 712, bandsman(a, 0, 'horn'), s=.9)))
    a.add(at(60, 738, mist(a, 220, 34, .4, '#DCE4F6')), at(350, 716, mist(a, 200, 28, .4, '#DCE4F6')), rect(0, 740, 400, 80, a.lin((NAVY, 0, 0), (NAVY, 1, .75))))
def cover(a, wide=False):
    W, H = (1440, 900) if wide else (400, 820)
    if wide:
        a.add(rect(0, 0, W, H, '#0C1D45'), rect(0, 0, W, H, a.rad(('#F8CFA6', 0), ('#C99A98', .25, .8), ('#3B5490', .55, .6), ('#0C1D45', 1, 0), cx=.28, cy=.86, r=.62)), stars(a, 40, 1440, 300, '#DCE4FF'))
        for x, h in ((-10, 330), (90, 250), (170, 190), (820, 330), (700, 250), (620, 190)): a.add(at(x, 812, wtree(a, h, '#33487C')))
        a.add(at(690, 150, flypast(a, 1100, 52, 62), r=-6), at(400, 810, gate(a, 370, True)), f'<g>{path("M0 806H1440V900H0Z", a.lin(("#4A5A7A",0),("#3A4A72",.35),("#0C1D45",.62), a=0))}{path("M300 806H500L700 900H100Z", a.lin("#D9B9A2", "#6E6480"))}</g>', at(400, 812, mist(a, 640, 60)))
        for x, y, h in ((250, 830, 150), (550, 830, 150), (150, 860, 220), (650, 860, 220)): a.add(at(x, y, post(a, h)))
    else:
        a.add(rect(0, 0, W, H, a.lin(('#0C1D45', 0), ('#0C1D45', .58), ('#2E4682', .72), ('#A98FA6', .85), ('#F3C6A0', .95), ('#F3C6A0', 1))), stars(a, 40, 400, 420, '#DCE4FF'))
        for x, h in ((0, 120), (44, 88), (400, 120), (356, 88)): a.add(at(x, 802, wtree(a, h, '#5C6C98')))
        a.add(at(352, 530, flypast(a, 930, 42, 38), r=-6, s=.6), at(200, 800, gate(a, 130, True)), rect(0, 796, 400, 24, '#4A5A7A'), path('M160 796H240L270 820H130Z', '#D9B9A2'), at(200, 800, mist(a, 240, 26)), at(92, 812, post(a, 74)), at(308, 812, post(a, 74)), rect(0, 790, 400, 30, a.lin(('#0C1D45', 0, 0), ('#0C1D45', 1))))
def border(a):   # hand-illuminated page corner, in the spirit of an illustrated manuscript margin
    v = line('M8 112V40Q8 8 40 8H112', '#C9973F', 2.4) + line('M16 112V44Q16 16 44 16H112', '#C9973F', 1)
    return v + at(34, 34, lotus(a, 34, ('#FFE9C8', '#E9A56A', '#B5543A')), r=-45) + ''.join(at(x, y, a.sym(leaf(15, 5, '#3F7F6A', '#24564A')), r=d) for x, y, d in ((56, 12, 70), (74, 12, 110), (92, 12, 70), (12, 56, 20), (12, 74, 160), (12, 92, 20))) + ''.join(circ(x, y, 2.6, '#C22138') for x, y in ((66, 12), (84, 12), (102, 12), (12, 66), (12, 84), (12, 102)))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg')
a = Art(1440, 900); cover(a, True); a.save(OUT + 'wide.svg')
a = Art(240, 44); a.add(line('M6 34H88M152 34H234', '#C9973F', 1.6), at(120, 42, gate(a, 30, True)), *(at(x, 34, a.sym(leaf(13, 4, '#7FB79F', '#3F7F6A')), r=d) for x, d in ((26, 60), (44, 60), (62, 60), (178, -60), (196, -60), (214, -60)))); a.save(OUT + 'divider.svg')
a = Art(116, 116); a.add(border(a)); a.save(OUT + 'corner.svg')
