"""Graduation day (graduation-ceremony-001): a tied scroll above the campus lawn. Pull to unroll it, and the class throws its caps into the sky."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/graduation-ceremony-001/assets/')
NAVY, ACC = '#16264F', '#FF6A3D'
def campus(a, w=400, c=('#FFFFFF', '#C9DBF3', '#8FB0DC')):   # the college front: dome, clock, long arcaded wings; stands on (0,0), centre 0
    win = a.sym(path(pointed(11, 22), '#5C83BD')); f = a.lin(c[0], c[1]); o = rect(-w / 2, -74, w, 74, f) + rect(-w / 2 - 4, -80, w + 8, 8, c[0]) + rect(-w / 2, -42, w, 3, c[2], o=.7)
    n = int(w / 2 / 24)
    for i in range(2, n): o += ''.join(at(s * i * 24, y, win) for s in (-1, 1) for y in (-48, -10))
    for s in (-1, 1): x = s * (w / 2 - 20); o += rect(x - 20, -98, 40, 98, f) + path(f'M{x-24} -98L{x} -124L{x+24} -98Z', '#E07A55') + at(x, -58, win) + at(x, -14, win) + line(f'M{x} -124V-140', c[2], 1.6) + path(f'M{x} -140l13 4l-13 5Z', ACC)
    o += rect(-44, -112, 88, 112, f) + rect(-50, -118, 100, 8, c[0]) + path('M-50 -118L0 -146L50 -118Z', c[1]) + circ(0, -129, 7, '#fff', stroke='#5C83BD', sw=1.4) + line('M0 -129V-133.5M0 -129H3.4', NAVY, 1.2)
    o += rect(-24, -166, 48, 24, f) + ''.join(rect(x, -162, 4, 18, '#5C83BD') for x in (-17, -7, 3, 13)) + path('M-28 -166C-28 -200 -8 -206 0 -212C8 -206 28 -200 28 -166Z', a.lin('#7FA6DB', '#B9D2F1', '#5C83BD', a=0)) + line('M0 -212V-232', c[2], 2) + path('M0 -232l20 6l-20 7Z', ACC)
    return o + ''.join(rect(x, -98, 7, 84, c[0]) + rect(x - 2, -100, 11, 4, c[2]) for x in (-41, -23, 16, 34)) + path(pointed(22, 58), '#33548F') + rect(-60, -8, 120, 8, c[1]) + rect(-70, -3, 140, 6, c[0])
def grad_back(a, k, r=21):   # a graduate seen from behind; centre of the head at (0,0)
    hood = (ACC, '#FFC145', '#3FA7E0', '#F2F6FC')[k % 4]; H = ('#20140F', '#2B1A12', '#17110F')[k % 3]; g_ = a.lin('#24386F', '#101C3D')
    o = path(f'M{-r*2.3} {r*7}V{r*2.5}C{-r*2.2} {r*1.2} {-r*.9} {r*1.3} 0 {r*1.1}C{r*.9} {r*1.3} {r*2.2} {r*1.2} {r*2.3} {r*2.5}V{r*7}Z', g_, stroke='#0C1631', sw=1) + path(f'M{-r*.95} {r*1.15}Q0 {r*2} {r*.95} {r*1.15}L{r*.55} {r*3.6}Q0 {r*4.5} {-r*.55} {r*3.6}Z', hood) + path(f'M{-r*.5} {r*1.7}Q0 {r*2.2} {r*.5} {r*1.7}L{r*.3} {r*3.2}Q0 {r*3.8} {-r*.3} {r*3.2}Z', NAVY)
    o += rect(-r * .36, r * .6, r * .72, r * .8, '#9C6B47')
    if k % 3 == 0: o += path(f'M{-r} {-r*.1}C{-r*1.25} {r*1.2} {-r*1.1} {r*2.2} {-r*.7} {r*2.6}Q0 {r*3} {r*.7} {r*2.6}C{r*1.1} {r*2.2} {r*1.25} {r*1.2} {r} {-r*.1}Z', H)
    o += ''.join(ell(s * r * .98, r * .1, r * .16, r * .26, '#B07A52') for s in (-1, 1)) + ell(0, 0, r * .96, r * 1.06, H)
    if k % 3 == 1: o += ell(0, r * .5, r * .56, r * .5, H, stroke='#5A3E2E', sw=1.2) + line(f'M{-r*.3} {r*.5}Q0 {r*.1} {r*.3} {r*.5}Q0 {r*.86} {-r*.12} {r*.55}', '#5A3E2E', 1.2) + at(r * .56, r * .3, ring(5, 0, petal(5.4, 2.6, '#fff')) + circ(0, 0, 1.6, '#FFC145'))
    return o + path(f'M{-r*.6} {-r*.5}Q{-r*.1} {-r*.95} {r*.5} {-r*.6}', 'none', stroke='#6B4A36', sw=1.6, so=.7, cap='round')
def arm_up(s, skin): return path(f'M{-11} 96C-15 60 -13 30 -9 6H9C13 30 17 60 {14} 96Z', '#1D2F62', stroke='#0C1631', sw=1) + path('M-12 14Q0 22 12 14L10 4H-10Z', '#2F478A') + path('M-5.5 4C-8 0 -11 -4 -14.6 -9.6C-17 -13.4 -13.6 -15.6 -11.2 -12.6L-5.6 -5.6Z', skin, stroke='#5A3520', sw=.7) + path(f'M-6 8C-7 -8 -9 -16 -10 -24C-10 -28 -6 -28 -5.4 -24L-4 -17L-4.6 -33C-4.4 -37 -.8 -37 -.6 -33L0 -20L1.6 -34C2.4 -37.6 5.6 -37 5.4 -33L4.6 -19L8 -28C9.6 -31 12.4 -29.4 11.6 -26C10 -16 7 -6 6 8Z', skin, stroke='#5A3520', sw=.7)
SKN = ('#C48A5E', '#9C6440', '#D6A077', '#B07A52')
def crowd(a, W, y, n, r=21, cls=True):   # heads and raised arms along the bottom edge
    st = W / n; arms = ''.join(at((i + .98) * st, y - 24 - (i * 13) % 17, arm_up(1, SKN[i % 4]), r=(-9, 6, -4, 10)[i % 4]) for i in range(-1, n)); hd = ''.join(at((i + .5) * st, y + (i * 7) % 9, grad_back(a, i, r)) for i in range(n))
    return (g('arms', arms) if cls else arms) + hd
def cap(a, s): return at(0, 0, gradcap(a, 104, ('#2B4387', '#111E42'), ACC), s=s)
def sky(a, w, h, y): return rect(0, 0, w, h, a.lin(('#3F8FE8', 0), ('#8CC2F7', .45), ('#D9ECFD', .82))) + ''.join(at(x * w, q * h, cloud(z), s=1) for x, q, z in ((.12, .36, 120), (.9, .44, 140), (.62, .24, 90), (.3, .56, 80))) + path(f'M0 {y}H{w}V{h}H0Z', a.lin('#8CCB6A', '#4E9C4B'))
def bow(a, s=1): return at(0, 0, ''.join(path(f'M{q*4} 0C{q*14} -30 {q*56} -34 {q*50} -4C{q*46} 14 {q*18} 10 {q*4} 0Z', a.lin('#FF8A5E', ACC, '#D94A20'), stroke='#B93A14', sw=.8) + path(f'M{q*12} -5Q{q*28} -20 {q*42} -8Q{q*28} -8 {q*12} -5Z', '#B93A14', o=.55) + path(f'M{q*2} 4C{q*10} 24 {q*14} 44 {q*30} 62L{q*16} 60L{q*10} 72C{q*2} 50 {q*-3} 26 {q*-2} 4Z', a.lin('#E9562A', '#FF8A5E')) for q in (-1, 1)) + rect(-9, -10, 18, 20, ACC, 6, stroke='#B93A14', sw=.8) + line('M-3 -6V6M3 -6V6', '#D94A20', 1.4), s=s)
def roll(a, w, h, ends=True): f = a.lin('#C4D3EA', '#FFFFFF', '#EEF4FC', '#A9BFDE'); return rect(-w / 2, -h / 2, w, h, f, h * .2) + ''.join(ell(s * w / 2, 0, h * .15, h / 2, '#E3ECF8', stroke='#93AACD', sw=1) + ell(s * w / 2, 0, h * .085, h * .3, 'none', stroke='#93AACD', sw=1) + ell(s * w / 2, 0, h * .03, h * .12, '#93AACD') for s in (-1, 1)) + (line(f'M{-w/2+16} {h*.2}H{w/2-16}', '#C4D3EA', 1) if ends else '')
def certificate(a, w, h):   # the paper, top centre at (0,0)
    o = rect(-w / 2, -10, w, h + 20, a.lin('#DCE7F6', ('#FFFFFF', .08), '#FBFDFF'))
    o += rect(-w / 2 + 11, 16, w - 22, h - 46, 'none', stroke='#2E5FB8', sw=1.4) + rect(-w / 2 + 20, 25, w - 40, h - 64, 'none', stroke='#2E5FB8', sw=.7)
    wave = lambda x0, x1, y: line(f'M{x0} {y}' + ''.join(f'q3 {(-1)**i*5.6} 6 0' for i in range(int((x1 - x0) / 6))), '#5C8BDD', .9)
    for y in (20.5, h - 34.5): o += wave(-w / 2 + 14, w / 2 - 14, y)
    for x in (-w / 2 + 15.5, w / 2 - 15.5): o += line(f'M{x} 20' + ''.join(f'q{(-1)**i*5.6} 3 0 6' for i in range(int((h - 60) / 6))), '#5C8BDD', .9)
    o += ''.join(at(x, y, ring(8, 0, petal(10, 3.4, '#2E5FB8')) + circ(0, 0, 2.4, ACC)) for x in (-w / 2 + 16, w / 2 - 16) for y in (21, h - 35))
    return o + ''.join(line(f'M{s*w*.34-26} {h-72}q6 -13 11 -3t9 -4t10 2t9 -5t9 4', '#3A4F86', 1.3) + line(f'M{s*w*.34-30} {h-62}h60', '#A9BFDE', 1) for s in (-1, 1))
def seal(a): return ''.join(path(f'M{s*2} 10L{s*22} 50L{s*10} 46L{s*5} 57L{s*-6} 14Z', '#D94A20') for s in (-1, 1)) + ring(18, 0, path('M-5 0L0 -31L5 0Z', ACC)) + circ(0, 0, 25, a.lin('#FF8A5E', ACC)) + circ(0, 0, 20, 'none', stroke='#fff', sw=1.2, dash='2 2.4') + path('M-11 5Q-6 1 0 5Q6 1 11 5V-7Q6 -11 0 -7Q-6 -11-11 -7ZM0 -7V5', 'none', stroke='#fff', sw=1.8, join='round')
CAPS = ((58, 118, .74, -20, 0), (196, 84, .92, 9, 2), (338, 124, .78, 18, 4), (120, 190, .6, 14, 1), (276, 184, .64, -14, 3), (384, 214, .5, -24, 5), (16, 226, .5, 16, 0))
def scene(a):
    a.add(sky(a, 400, 820, 640), at(200, 646, campus(a, 400)), *(at(x, 664, tree(a, 78, ('#5FAE5A', '#3A8648'))) for x in (18, 384)), path('M170 646H230L290 830H110Z', '#EAF1FA', o=.8))
    H = 344; T = 268
    a.add(g('win', g('sheet', at(200, T, certificate(a, 286, H))), cp=a.clip(rect(50, T, 300, H, '#fff'))))
    a.add(g('curl', at(200, T, roll(a, 292, 22))))
    a.add(g('broll', at(200, T, roll(a, 300, 48, False)), g('band', at(200, T, path('M-10 -25Q0 -22 10 -25V25Q0 28 -10 25Z', a.lin('#D94A20', '#FF8A5E', '#D94A20', a=0))))))
    a.add(g('bow', at(200, T + 2, bow(a, 1.12))), g('seal', at(200, T + H - 60, seal(a))))
    a.add(crowd(a, 400, 708, 6))
    hx = [(i + .5) * 400 / 6 for i in range(6)]
    for i, (x, y, s, r, h) in enumerate(CAPS):
        if i < 6: sx = hx[i]; sy = 692 + (i * 7) % 9
        else: sx, sy = 40, 930
        a.add(g(f'cap c{i}', at(x, y, cap(a, s), r=r), st=f'--x:{sx-x:.0f}px;--y:{sy-y:.0f}px;--t:{-r}deg;--z:{.6/s:.2f}'))
def cover(a, W=400, H=820):
    a.add(rect(0, 0, W, H, a.lin(('#A9D3FA', 0), ('#EAF4FE', .2), ('#EAF4FE', .66), ('#B9DBF8', 1))))
    if W == 400:
        a.add(*(at(x, y, cloud(z)) for x, y, z in ((60, 590, 120), (350, 560, 130))), at(200, 766, campus(a, 460), s=.8), rect(0, 758, W, 70, a.lin('#8CCB6A', '#4E9C4B')), crowd(a, W, 762, 6, cls=False))
        a.add(*(at(x, y, cap(a, s), r=r) for x, y, s, r in ((46, 64, .56, -18), (352, 78, .62, 16), (52, 612, .6, 14), (128, 662, .5, -16), (346, 606, .7, -12), (268, 660, .54, 18))))
    else:
        a.add(*(at(x, y, cloud(z)) for x, y, z in ((180, 330, 260), (1290, 300, 300), (420, 560, 180), (1100, 540, 200))), at(720, 800, f'<g transform="scale(1.14)">{campus(a, 1010)}</g>'), rect(0, 798, W, 110, a.lin('#8CCB6A', '#4E9C4B')), *(at(x, 806, tree(a, 150, ('#5FAE5A', '#3A8648'))) for x in (40, 1400)), at(0, 0, crowd(a, 1440 / 1.25, 838 / 1.25, 17, cls=False), s=1.25))
        a.add(*(at(x, y, cap(a, s), r=r) for x, y, s, r in ((150, 170, 1.3, -18), (360, 96, .9, 12), (1290, 190, 1.4, 16), (1080, 90, .85, -14), (250, 420, 1.0, 16), (1180, 440, 1.05, -18), (90, 600, .9, -10), (1370, 610, .95, 12), (420, 610, .7, 20), (1010, 610, .75, -8))))
for n, f, w, h in (('scene', scene, 400, 820), ('cover', cover, 400, 820), ('wide', lambda a: cover(a, 1440, 900), 1440, 900)): a = Art(w, h); f(a); a.save(OUT + n + '.svg')
a = Art(240, 40); a.add(line('M8 22H84M156 22H232', '#2E5FB8', 1.4), at(118, 21, cap(a, .62)), *(circ(x, 22, 3, ACC) for x in (84, 156))); a.save(OUT + 'divider.svg')
