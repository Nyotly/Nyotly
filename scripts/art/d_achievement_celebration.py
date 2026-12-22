"""Achievement celebration (achievement-celebration-001): a snow mountain drawn like a contour map. The guest pulls a flag up the switchbacks,
past three camps, to the top; then the sky turns vermilion. Also prints the flag's path (calc of --p) for theme.css."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/achievement-celebration-001/assets/')
INK, VERM, DEEP, SNOW, ICE, SUN = '#1B2A3A', '#D63C1E', '#A82A12', '#FFFFFF', '#C9D8E4', '#FFC53A'
PK = (214, 296)
PATH = [(84, 690), (276, 606), (138, 524), (262, 442), (178, 372), PK]
def n1(x, s=0): return math.sin(x*.9+s) + .55*math.sin(x*2.3+s*1.7) + .3*math.sin(x*4.7+s*.6)
def jag(rng, x0, y0, x1, y1, n, amp):   # a rocky edge between two points
    return [(x0+(x1-x0)*i/n + rng.uniform(-amp, amp)*(0 < i < n), y0+(y1-y0)*i/n + rng.uniform(-amp, amp)*.7*(0 < i < n)) for i in range(n+1)]
P = lambda pts: 'L'.join(f'{x:.1f} {y:.1f}' for x, y in pts)
def massif(a, px, py, H, wl, wr, step=13, red=.62, seed=3):   # snow peak with contour lines, from its summit down to y=H
    r = random.Random(seed); L = jag(r, px, py, px-wl, H, 13, 9); R = jag(r, px, py, px+wr, H, 13, 9); mid = jag(r, px, py, px-wl*.12, H, 11, 17)
    sil = f'M{P(L)}L{P(R[::-1])}Z'; cp = a.clip(path(sil))
    o = path(sil, a.lin('#FFFFFF', '#F1F6FA', '#DCE7EF')) + f'<g clip-path="{cp}">' + path(f'M{P(L)}L{P(mid[::-1])}Z', a.lin('#C3D3E1', '#D3DFE9', '#B9CBDA'))
    for i in range(2, 11, 2):   # spurs that catch the light
        x, y = mid[i]; o += path(f'M{x:.0f} {y:.0f}L{x-wl*.05*i:.0f} {y+30+i*6:.0f}L{x-wl*.02*i:.0f} {y+44+i*8:.0f}L{mid[min(11, i+1)][0]:.0f} {mid[min(11, i+1)][1]:.0f}Z', '#F4F8FB', o=.8) + path(f'M{x+wr*.05*i:.0f} {y+20:.0f}L{x+wr*.085*i:.0f} {y+58+i*4:.0f}L{x+wr*.045*i:.0f} {y+50+i*4:.0f}Z', '#C9D8E4', o=.75)
    for k in range(1, int((H-py)/step)+3):
        y = py + k*step; d = y-py; xl, xr = px-wl*d/(H-py)*1.12, px+wr*d/(H-py)*1.12; sag = 4+d*.1; q = []
        for i in range(25): u = i/24; q.append((xl+(xr-xl)*u, y - d*.02 + sag*math.sin(math.pi*u) + min(1, d/110)*5.2*n1(u*6.5+k*.13, k*.21)))
        d_ = f'M{q[0][0]:.1f} {q[0][1]:.1f}' + ''.join(f'Q{p[0]:.1f} {p[1]:.1f} {(p[0]+n_[0])/2:.1f} {(p[1]+n_[1])/2:.1f}' for p, n_ in zip(q[1:], q[2:])); o += path(d_, 'none', stroke=VERM, sw=1.5 if k % 4 == 0 else .75, so=red if k % 4 == 0 else red*.72)
    return o + '</g>' + line(f'M{P(L[::-1])}L{P(R[1:])}', '#8EA5B8', 1, o=.55)
def rings(a, x, y, n, r0, st, c, o, seed=1):   # contour rings around a point
    out = ''
    for k in range(n):
        r = r0+k*st; m = 40; q = [(x+(r+(3+k*1.3)*n1(3*math.cos(t), seed+k*.25)*.9)*math.cos(t)*1.08, y+(r+(3+k*1.3)*n1(3*math.sin(t)+1, seed+k*.2)*.9)*math.sin(t)) for t in (i/m*2*math.pi for i in range(m))]
        mids = [((q[i][0]+q[(i+1) % m][0])/2, (q[i][1]+q[(i+1) % m][1])/2) for i in range(m)]
        out += path(f'M{mids[-1][0]:.0f} {mids[-1][1]:.0f}' + ''.join(f'Q{q[i][0]:.0f} {q[i][1]:.0f} {mids[i][0]:.0f} {mids[i][1]:.0f}' for i in range(m)) + 'Z', 'none', stroke=c, sw=1.7 if k % 4 == 3 else .9, so=o)
    return out
def flag(a, h=72):   # planted at 0,0; the cloth is its own group
    f = a.lin('#FFD968', SUN, '#F0A41C', a=0); return ell(0, 0, 11, 3, '#6F879B', o=.6) + rect(-2, -h, 4, h+1, a.lin('#33475B', '#8397AA', INK, a=0), 1.5) + circ(0, -h-2, 3.6, VERM) + g('acc', path(f'M2 {-h+2}C{h*.24} {-h-7} {h*.38} {-h+12} {h*.72} {-h+1}L{h*.6} {-h*.76}L{h*.74} {-h*.5}C{h*.4} {-h*.4} {h*.24} {-h*.62} 2 {-h*.5}Z', f) + path(f'M{h*.3} {-h-1}Q{h*.38} {-h*.8} {h*.32} {-h*.54}Q{h*.46} {-h*.5} {h*.5} {-h*.5}Q{h*.54} {-h*.8} {h*.48} {-h+5}Z', '#D98A10', o=.28))
def tent(c, d): return ell(0, 1, 24, 3.6, '#6F879B', o=.45) + path('M-21 0L-3 -24L19 0Z', c) + path('M-3 -24L19 0H4Z', d) + path('M-9 0L-3 -17L2 0Z', '#FFF3CF') + line('M-3 -24L-5 -28M-21 0l-5 2M19 0l5 2', INK, 1.4)
def pine(h, c='#1F3A4C', s='#F4F8FB'): return rect(-h*.035, -h*.1, h*.07, h*.1, '#3B2A22') + ''.join(path(f'M0 {-h*(t+.36)}L{h*w} {-h*t}Q0 {-h*(t-.05)} {-h*w} {-h*t}Z', c) + path(f'M0 {-h*(t+.36)}L{h*w*.98} {-h*t}Q{h*w*.5} {-h*(t+.06)} {h*w*.12} {-h*(t+.05)}Z', s, o=.85) for t, w in ((.08, .27), (.3, .215), (.52, .16), (.68, .1)))
def rucksack(a, h=84):   # stands on 0,0
    f = a.lin(VERM, '#B52E15', a=0); w = h*.36
    o = ell(0, 1, w*1.35, 5, '#4F667A', o=.4) + rect(-w*1.02, -h*1.12, w*2.04, h*.2, a.lin('#5D7F99', '#2C4A61'), h*.1) + ''.join(circ(s*w*.94, -h*1.02, h*.075, '#8FB0C6') + circ(s*w*.94, -h*1.02, h*.035, '#2C4A61') for s in (-1, 1))
    o += path(f'M{-w*.9} 0Q{-w*1.08} 0 {-w*1.05} {-h*.16}L{-w*.86} {-h*.8}Q{-w*.8} {-h*.94} 0 {-h*.94}T{w*.86} {-h*.8}L{w*1.05} {-h*.16}Q{w*1.08} 0 {w*.9} 0Z', f) + path(f'M{-w*.9} {-h*.74}Q0 {-h*1.12} {w*.9} {-h*.74}L{w*.78} {-h*.54}Q0 {-h*.44} {-w*.78} {-h*.54}Z', '#8E2410')
    o += rect(-w*.62, -h*.38, w*1.24, h*.32, '#C5361A', 7) + line(f'M{-w*.62} {-h*.28}H{w*.62}', '#7E1E0C', 2) + ''.join(rect(s*w*.42-2.5, -h*.66, 5, h*.3, SUN, 1) for s in (-1, 1)) + line(f'M{-w*.96} {-h*.34}Q{-w*1.4} {-h*.24} {-w*1.12} {-h*.06}M{w*.96} {-h*.34}Q{w*1.4} {-h*.24} {w*1.12} {-h*.06}', INK, 3.4)
    return o
def boot(a): return path('M-16 0V-5Q-18 -14 -14 -22L-15 -40H7L7 -24Q9 -17 20 -14Q29 -11 28 0Z', a.lin('#A9683A', '#6E3E1E', a=30)) + path('M-17 0H29V5H24V3H18V5H12V3H6V5H0V3H-6V5H-17Z', INK) + rect(-17, -44, 26, 8, '#E4D3BA', 4) + line('M7 -34H-3M7 -28H-2M9 -22H1M14 -17L6 -14', SUN, 2)
def flask(): return rect(-9, -40, 18, 40, '#2C6E8F', 5) + rect(-9, -40, 6, 40, '#5FA3C0', 4, o=.8) + rect(-6, -49, 12, 10, INK, 2) + line('M-9 -14H9', '#fff', 2)
def far(a, W, y, pts, c, c2):   # a pale range behind
    o = path(f'M0 {y}L' + P([(W*u, y-h) for u, h in pts]) + f'L{W} {y}Z', c)
    for (u0, h0), (u1, h1), (u2, h2) in zip(pts, pts[1:], pts[2:]):
        if h1 > h0 and h1 > h2: x, t = W*u1, y-h1; o += path(f'M{x:.0f} {t:.0f}L{W*u2:.0f} {y-h2:.0f}L{x+W*(u2-u1)*.2:.0f} {y-h2*.8:.0f}L{x+W*.012:.0f} {t+h1*.42:.0f}Z', c2)
    return o
def mist(a, W, y, n=9, s=1, seed=4): r = random.Random(seed); return ''.join(ell(r.uniform(-20, W+20), y+r.uniform(-6, 10)*s, r.uniform(50, 100)*s, r.uniform(9, 17)*s, '#fff', o=round(r.uniform(.6, .95), 2)) for _ in range(n))
def knots(): d = [math.dist(p, q) for p, q in zip(PATH, PATH[1:])]; t = [0]; [t.append(t[-1]+x/sum(d)) for x in d]; return t
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#EAF1F6', '#FBFCFD', '#FFFFFF')), rings(a, *PK, 13, 66, 26, '#9FB6C7', .38))
    a.add(at(*PK, g('acsky', circ(0, 0, 46, VERM))), g('acrings', rings(a, *PK, 13, 66, 26, '#FFB59E', .55)))
    for i in range(3): a.add(at(*PK, g(f'acw acw{i}', circ(0, 0, 60, 'none', stroke='#fff', sw=2.4))))
    a.add(far(a, 400, 600, ((0, 150), (.08, 196), (.16, 150), (.25, 226), (.36, 150), (.5, 180), (.66, 150), (.78, 246), (.88, 176), (.95, 206), (1, 170)), '#CBD9E4', '#B3C6D5'), far(a, 400, 640, ((0, 176), (.06, 150), (.14, 196), (.26, 120), (.5, 100), (.72, 120), (.86, 206), (.94, 158), (1, 186)), '#DDE7EE', '#C6D5E1'))
    a.add(rect(-5, 636, 410, 190, '#DDE7EE'), g('accl', mist(a, 400, 508, 8, .9), at(338, 470, cloud(110, '#fff', .9)), at(46, 482, cloud(90, '#fff', .9))))
    a.add(massif(a, *PK, 840, 330, 330))
    k = knots(); base = 'M' + 'L'.join(f'{x} {y}' for x, y in PATH); a.add(line(base, '#fff', 7, o=.85), line(base, '#6F879B', 2.6, dash='1 8'))
    dot = a.sym(circ(0, 0, 2.8, VERM)); ds = ''
    for i, (p, q) in enumerate(zip(PATH, PATH[1:])):
        m = max(3, round(math.dist(p, q)/11))
        for j in range(m): u = j/m; ds += f'<g class="acd" style="--t:{k[i]+(k[i+1]-k[i])*u:.3f}">{at(p[0]+(q[0]-p[0])*u, p[1]+(q[1]-p[1])*u, dot)}</g>'
    a.add(ds)
    for i, dx in ((1, 34), (2, -34), (3, 32)):
        x, y = PATH[i]; s = 1.24-.2*i
        a.add(at(x+dx*s*1.05, y+4, f'<g class="acl" style="--t:{k[i]:.3f}">{glow(a, 46, "#FFC53A", .85)}</g>' + tent(('', VERM, INK, VERM)[i], ('', DEEP, '#0E1A26', DEEP)[i]), s=s))
    a.add(path('M0 742C60 706 130 726 200 744S340 716 400 734V820H0Z', a.lin('#FFFFFF', '#E3ECF3')), *(at(x, y, pine(h)) for x, y, h in ((22, 742, 118), (58, 750, 84), (-2, 772, 130), (386, 742, 112), (400, 776, 140))))
    a.add(at(338, 758, rucksack(a, 72)), at(284, 764, ell(6, 5, 30, 4, '#4F667A', o=.35) + at(12, -4, boot(a), s=.8) + at(0, 0, boot(a), s=.86)))
    a.add(g('acflag', at(0, 0, flag(a, 70)), svg_origin=True))
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin('#D63C1E', '#E04A28', '#F07A4E')), rings(a, 168, 196, 15, 40, 26, '#FFC2AC', .5))
    a.add(far(a, 400, 380, ((0, 96), (.1, 140), (.2, 90), (.34, 116), (.5, 80), (.68, 110), (.82, 172), (.93, 112), (1, 140)), '#F6C9BA', '#E9A894'), mist(a, 400, 352, 9, 1.1), far(a, 400, 430, ((0, 92), (.07, 64), (.16, 40), (.6, 40), (.8, 72), (.9, 112), (1, 78)), '#F3E4DF', '#E2C5BC'), at(352, 352, cloud(120, '#fff', .95)), at(30, 368, cloud(120, '#fff', .95)))
    a.add(massif(a, 168, 196, 500, 330, 360, 14, .6, 8), rect(0, 400, 400, 80, a.lin(('#FBFCFD', 0, 0), ('#FBFCFD', .8), ('#FBFCFD', 1))))
    md = path('M-9 0L-3 46H3L-3 0Z', '#2C6E8F') + path('M9 0L3 46H-3L3 0Z', '#5FA3C0') + circ(0, 57, 14, a.lin('#FFE79A', '#E09A1C')) + circ(0, 57, 10, 'none', stroke='#B9760E', sw=1.2) + at(0, 57, star5(7, '#B9760E'))
    a.add(at(168, 198, flag(a, 132)), at(158, 112, md), rect(147, 107, 24, 7, '#2C6E8F', 3))
    a.add(at(268, 358, rucksack(a, 92), r=3), at(88, 366, ell(8, 5, 34, 4, '#4F667A', o=.35) + at(16, -5, boot(a), s=.92) + boot(a)), at(212, 366, ell(0, 1, 13, 3, '#4F667A', o=.35) + flask()))
if __name__ == '__main__':
    a = Art(); scene(a); a.save(OUT + 'scene.svg')
    a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
    a = Art(600, 420); a.add(rings(a, 130, 120, 16, 14, 24, VERM, .3, 2), rings(a, 520, 380, 8, 12, 20, VERM, .3, 5)); a.save(OUT + 'topo.svg')
    a = Art(240, 40); a.add(line('M10 36L46 28L74 33M166 33L194 26L230 36', INK, 2.4, dash='1 7'), path('M82 38L104 22L110 25L120 14L133 26L138 23L158 38Z', '#fff', stroke=VERM, sw=1.8, join='round'), line('M96 34q24 -6 48 0M106 28q14 -5 27 0', VERM, 1), at(120, 14, flag(a, 70), s=.18)); a.save(OUT + 'divider.svg')
    k = knots(); ax = lambda j: f'{PATH[0][j]}px' + ''.join(f' + {q[j]-p[j]}px*clamp(0,(var(--p) - {k[i]:.3f})/{k[i+1]-k[i]:.3f},1)' for i, (p, q) in enumerate(zip(PATH, PATH[1:])))
    if len(sys.argv) > 1: open(sys.argv[1], 'w').write(f'.sc .acflag{{transform-origin:0 0;transform:translate(calc({ax(0)}),calc({ax(1)}))}}\n')
