"""Press conference (press-conference-001): a dark briefing room; one touch, the flashes go off and the room turns into a printed front page."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/press-conference-001/assets/')
K, W, RD, DR = '#141313', '#F7F4EC', '#D3121F', '#8E0A14'
def burst(r1, r2, n=19, seed=3):   # an irregular camera-flash star
    q = random.Random(seed); return 'M' + 'L'.join('%.1f %.1f' % pt((r1 * q.uniform(.88, 1.06)) if i % 2 == 0 else r2, -90 + i * 180 / n) for i in range(2 * n)) + 'Z'
def halftone(a, x, y, w, rows, s, c, f, rot=0):   # rows of dots, radius from f(0..1)
    o = ''
    for i in range(rows):
        q = f(i / max(1, rows - 1)) * s
        if q > .25: o += rect(x, y + i * s, w, s, a.tile(s, s, (circ(s/2, s/2, round(q, 2), c) if i % 2 else circ(0, s/2, round(q, 2), c) + circ(s, s/2, round(q, 2), c))))
    return o
def grille(a, r, c='#2a2828'):
    return circ(0, 0, r, a.rad('#8d8a86', c, '#0b0a0a', cx=.34, cy=.28, r=.8)) + circ(0, 0, r, a.tile(4.4, 4.4, line('M0 0L4.4 4.4M4.4 0L0 4.4', '#000', .9, o=.55))) + rect(-r, -r * .13, 2 * r, r * .26, '#1c1b1b') + rect(-r, -r * .13, 2 * r, r * .07, '#cfcac2') + ell(-r * .36, -r * .46, r * .24, r * .15, '#fff', o=.75)
MARK = [lambda c: circ(0, 0, 9, c), lambda c: path('M-10 8L0-10L10 8Z', c), lambda c: rect(-10, -9, 20, 5, c) + rect(-10, -1.5, 20, 5, c) + rect(-10, 6, 13, 4, c), lambda c: circ(0, 0, 9.5, 'none', stroke=c, sw=5), lambda c: rect(-9, -9, 9, 9, c) + rect(0, 0, 9, 9, c), lambda c: path('M-10 2L0-9L10 2H4V10H-4V2Z', c)]
def mic(a, h, cube, ink, m, r=19):   # hand microphone with a channel cube, standing on (0,0)
    b = a.lin('#050505', '#4d4a48', '#141313', a=0); y = -h + r * 2.4
    o = path(f'M-6.5 0L-10 {y}H10L6.5 0Z', b) + rect(-11.5, y - 3, 23, 6, '#cfcac2', 2)
    o += at(0, -h + r, grille(a, r))
    q = y + 30; o += path(f'M-19 {q-19}H19V{q+19}H-19Z', cube, stroke=K, sw=1.6) + path(f'M19 {q-19}L26 {q-24}V{q+13}L19 {q+19}Z', K) + path(f'M-19 {q-19}L-12 {q-24}H26L19 {q-19}Z', '#fff' if cube != '#fff' else '#cfcac2', stroke=K, sw=1.2)
    return o + at(0, q, MARK[m](ink))
def goose(a, h, bend): return line(f'M0 0C0 {-h*.5} {bend*.2} {-h*.8} {bend} {-h}', K, 6) + line(f'M-1 0C-1 {-h*.5} {bend*.2-1} {-h*.8} {bend-1} {-h}', '#8d8a86', 1.4) + at(bend, -h, rect(-7, -30, 14, 34, a.lin('#050505', '#55514e', '#141313', a=0), 7) + rect(-7, -6, 14, 4, RD), r=math.degrees(math.atan2(bend * .8, h * .3)) * .7)
def furry(a, w=46):
    r = a.rng; n = 46; e = ''.join(line('M%.1f %.1fL%.1f %.1f' % (math.cos(t)*w*.92, math.sin(t)*w*.4, math.cos(t+.12)*w*(1.05+r.random()*.14), math.sin(t+.12)*w*(.48+r.random()*.1)), '#4a4745', 2.6) for t in [i*2*math.pi/n for i in range(n)])
    return e + ell(0, 0, w, w * .44, a.rad('#a8a39c', '#55514e', '#262423', cx=.38, cy=.25, r=.8)) + ''.join(line('M%.1f %.1fq-3 5 -7 7' % (r.uniform(-w*.75, w*.8), r.uniform(-w*.28, w*.18)), r.choice(('#d6d1c8', '#262423')), 1.3, o=.7) for _ in range(38))
def bank(a, desk=True):   # the microphones, rising from a desk at (0,0)
    o = ''
    for x, h, bend in ((-64, 176, -52), (62, 188, 48)): o += at(x, 0, goose(a, h, bend))
    o += at(-18, 0, mic(a, 214, '#fff', K, 3, 18), r=-7) + at(28, 0, mic(a, 226, RD, '#fff', 4, 18), r=8)
    o += at(-58, 4, mic(a, 178, RD, '#fff', 0), r=-22) + at(60, 4, mic(a, 176, '#fff', RD, 2), r=23)
    o += at(-28, 8, mic(a, 148, K, '#fff', 1, 20), r=-9) + at(30, 8, mic(a, 150, '#fff', K, 5, 20), r=10) + at(2, 12, mic(a, 122, RD, '#fff', 3, 21))
    return o
def cam(a, screen):   # a raised camera, seen from behind, held by two hands; origin at the middle of the body
    o = path('M-54 150C-52 90 -66 50 -58 12C-54 -4 -40 -8 -36 6L-30 40C-28 60 -14 90 -10 150Z', K) + path('M54 150C52 90 66 50 58 12C54 -4 40 -8 36 6L30 40C28 60 14 90 10 150Z', K)
    o += rect(-46, -28, 92, 60, a.lin('#3a3735', '#0b0a0a'), 9) + path('M-20-28L-13-43H13L20-28Z', '#1c1b1b') + rect(-13, -62, 26, 20, a.lin('#4d4a48', '#141313'), 3) + rect(-46, -28, 92, 2, '#8d8a86', o=.7) + rect(-32, -17, 54, 38, '#050505', 3)
    o += g('pcLcd', at(-5, 2, screen)) + circ(34, -10, 4.5, '#55514e') + circ(34, 4, 6, '#55514e') + circ(34, 18, 3, RD)
    return o + ''.join(rect(s*52 - 7, 2 + i*9, 16, 10, '#2a2725', 5) for s in (-1, 1) for i in range(3))
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, W))
    a.add(halftone(a, 0, 250, 400, 46, 9, '#C9C2B5', lambda t: .1 + .42 * t))
    # printed wall panels, a red sun of attention
    a.add(*(line(f'M{x} 0V640', '#141313', 1, o=.12) for x in (68, 332)))
    a.add(g('pcRays', at(206, 456, path(burst(212, 160), K))), at(200, 448, path(burst(196, 146), RD)))
    clip = a.clip(path(burst(196, 146), '#fff', t='translate(200 448)')); a.add(f'<g clip-path="{clip}">' + halftone(a, 40, 440, 320, 24, 7, DR, lambda t: .08 + .46 * t) + '</g>')
    a.add(g('pcBank', at(200, 604, bank(a))))
    a.add(rect(0, 600, 400, 10, K), rect(0, 610, 400, 210, '#2a2725'), halftone(a, 0, 612, 400, 24, 9, '#4d4a48', lambda t: .5 - .46 * t), rect(0, 622, 400, 9, RD), rect(150, 588, 26, 14, K, 2), rect(236, 592, 40, 10, '#fff', 1, stroke=K, sw=1.5), rect(232, 588, 40, 5, W, 1, stroke=K, sw=1.2))
    a.add(g('pcDark', rect(-10, -10, 420, 840, a.rad(('#0b0a0a', 0, .42), ('#0b0a0a', .5, .8), ('#0b0a0a', 1, .96), cy=.6, r=.62))))
    scr = g('x', rect(-24, -16, 48, 32, W, 1) + at(0, 2, path(burst(15, 11), RD)) + at(0, 16, bank(a), s=.105))
    scr = scr.replace(' class="x"', '')
    for i, (x, y, s, r) in enumerate(((64, 690, 1, -7), (340, 676, 1.06, 8), (206, 716, .86, 2))):
        a.add(at(x, y, cam(a, scr), s=s, r=r))
        q = math.radians(r); a.add(g('pcFlash', at(x + math.sin(q)*52*s, y - math.cos(q)*52*s, circ(0, 0, 120, '#fff', fo=0) + glow(a, 118, '#FFFFFF', 1) + ''.join(path(f'M-3.4 0L0 {-l}L3.4 0L0 {l*.7}Z', '#fff', t=f'rotate({d})') for d, l in ((0, 100), (45, 58), (90, 84), (135, 58), (22, 40), (112, 40))) + circ(0, 0, 14, '#fff')), st=f'--w:{(0, 550, 1100)[i]}ms'))
    a.add(g('pcBurst', rect(-10, -10, 420, 840, '#fff')))
    a.save(OUT + 'scene.svg')
def greek(x, y, w, n, c='#5a5652', s=6): return ''.join(rect(x, y + i*s, w * (.62 if i == n-1 else 1), 1.9, c, o=.75) for i in range(n))
def page(a):   # a front page, 300 x 400, top left at (0,0); no words
    o = rect(5, 8, 300, 400, '#000', o=.28) + rect(0, 0, 300, 400, W) + rect(14, 16, 272, 40, RD) + ''.join(rect(24 + i*21, 26, 14 - (i % 3)*2, 20, W) for i in range(12)) + line('M14 64H286M14 67.5H286', K, 1.2)
    o += rect(14, 76, 272, 15, K) + rect(14, 97, 196, 15, K) + rect(216, 97, 70, 15, RD)
    clip = a.clip(rect(14, 122, 182, 170, '#fff')); o += f'<g clip-path="{clip}">' + rect(14, 122, 182, 170, '#E4DED1') + halftone(a, 14, 122, 182, 26, 7, '#9a948a', lambda t: .06 + .42*t) + at(105, 208, path(burst(84, 62), RD)) + at(105, 292, bank(a), s=.74) + '</g>' + rect(14, 122, 182, 170, 'none', stroke=K, sw=1.4)
    return o + greek(206, 124, 80, 28) + greek(14, 304, 85, 15) + greek(110, 304, 85, 15) + greek(206, 304, 80, 15) + line('M200.5 122V396M104.5 302V396', K, .6, o=.5) + path('M0 200H300V212H0Z', a.lin(('#000', 0, .13), ('#000', 1, 0)))
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin(('#DB1826', 0), ('#C20F1B', 1))), halftone(a, 0, 0, 400, 30, 8, DR, lambda t: .34 - .34*t))
    a.add(at(120, 6, page(a), r=13), at(30, 52, page(a), r=-7))
    a.add(at(352, 470, mic(a, 250, '#fff', RD, 3, 34), r=16))
    a.add(halftone(a, 0, 420, 400, 8, 8, W, lambda t: .12 + .62*t), rect(0, 470, 400, 10, W)); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(320, 40); a.add(line('M0 18H132M188 18H320', K, 4), line('M0 24H132M188 24H320', K, 1), at(160, 24, circ(0, -4, 13, RD) + path('M-4-10h8v8a4 4 0 0 1-8 0Z', '#fff') + line('M-7-3a7 7 0 0 0 14 0M0 4v4', '#fff', 1.8))); a.save(OUT + 'divider.svg')
