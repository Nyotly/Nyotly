"""Dance performance (dance-performance-001): a dancer drawn with one ribbon. The line starts on the floor, becomes the leg, the back and
the arm, leaves the hand as silk, circles the stage and comes back as the raised leg."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dance-performance-001/assets/')
CRIM, DEEP, BLACK, CREAM, ROSE = '#C3142F', '#8F0F22', '#120609', '#FFF3E0', '#F0968F'
def spline(P, n=9):   # smooth curve through (x, y, width, body 0/1)
    out = []
    for i in range(len(P)-1):
        p = [P[max(0, i-1)], P[i], P[i+1], P[min(len(P)-1, i+2)]]
        for j in range(n):
            t = j/n; out.append(tuple(.5*((2*p[1][k]) + (p[2][k]-p[0][k])*t + (2*p[0][k]-5*p[1][k]+4*p[2][k]-p[3][k])*t*t + (3*p[1][k]-p[0][k]-3*p[2][k]+p[3][k])*t**3) for k in range(3)) + (p[1][3] if t < .5 else p[2][3],))
    return out + [P[-1]]
def ribbon(P, start=0, step=4, twist=15, cs=(CREAM, ROSE), cls='dp-r', n=9, body=CREAM):
    """The line as short overlapping pieces, so it can be drawn by showing them one after another. Silk turns over; the body does not."""
    S = spline(P, n); L = []; R_ = []; col = []
    for i, (x, y, w, b) in enumerate(S):
        u, v = S[max(0, i-1)], S[min(len(S)-1, i+1)]; dx, dy = v[0]-u[0], v[1]-u[1]; m = math.hypot(dx, dy) or 1
        c = math.cos(i/twist*math.pi); h = max(.9, w*.5*(1 if b else max(.16, abs(c)))); L.append((x-dy/m*h, y+dx/m*h)); R_.append((x+dy/m*h, y-dx/m*h)); col.append(BLACK if b == 2 else body if b else cs[0] if c >= 0 else cs[1])
    o = ''; k = start
    for i in range(0, len(S)-1, step):
        j = min(len(S)-1, i+step); e = min(len(S)-1, j+1); runs = []; a0 = i
        for q in range(i, j):
            if col[q+1] != col[a0] and q+1 < j: runs.append((a0, q+1)); a0 = q+1
        runs.append((a0, e)); s = ''
        for (u, v) in runs: s += path('M' + 'L'.join('%.1f %.1f' % p for p in L[u:v+1]) + 'L' + 'L'.join('%.1f %.1f' % p for p in reversed(R_[u:v+1])) + 'Z', col[u])
        o += g(cls, s, st=f'--i:{k}'); k += 1
    return o, k
def head(x, y, r=13, c=CREAM, tilt=0): return at(x, y, ell(0, 0, r*.84, r, c) + path(f'M{-r*.86} {-r*.1}C{-r*.9} {-r*1.2} {r*.9} {-r*1.3} {r*.92} {-r*.05}C{r*.5} {-r*.5} {-r*.3} {-r*.62} {-r*.86} {-r*.1}Z', BLACK) + circ(r*.86, -r*.72, r*.42, BLACK), r=tilt)
# the pose: standing leg, long back, reaching arm, silk, raised leg
def figure():
    line1 = [(-26, 700, 24, 0), (24, 716, 26, 0), (74, 698, 24, 0), (120, 712, 18, 0), (164, 690, 9, 0), (196, 664, 5, 1), (203, 646, 7, 1), (208, 616, 14, 1), (203, 580, 11, 1), (205, 540, 21, 1), (214, 500, 29, 2), (206, 466, 20, 2), (188, 432, 26, 2), (175, 408, 21, 2), (150, 388, 10, 1), (118, 374, 8.5, 1), (90, 346, 6.5, 1), (70, 318, 4, 1),
        (54, 296, 6, 0), (44, 262, 16, 0), (72, 232, 24, 0), (132, 226, 24, 0), (196, 246, 22, 0), (262, 246, 24, 0), (326, 236, 24, 0), (366, 268, 22, 0), (356, 318, 18, 0), (346, 356, 9, 0), (342, 384, 4, 1), (330, 402, 6.5, 1), (304, 432, 13, 1), (274, 462, 14, 1), (244, 484, 23, 1), (218, 500, 27, 1)]
    a_, k = ribbon(line1); return a_, k
def wing(a, x, k): return ''.join(at(x + k*i*17, 0, path(f'M0 0H{k*30}C{k*24} 260 {k*32} 500 {k*26} 740Q{k*12} 748 {-k*6} 738Z', a.lin('#2B0A10', '#080204', '#1C070B', a=0))) for i in range(2, -1, -1))
def stage(a, w, h, fl, cx, cy, r):
    return rect(0, 0, w, h, a.lin(('#7E0C1E', 0), (CRIM, .5), ('#A5102A', 1))) + g('dp-spot', at(cx, cy, circ(0, 0, r, '#E2334A') + circ(0, 0, r*.8, '#EE4A5A', o=.55))) + rect(0, fl, w, h-fl, a.lin('#3A0912', BLACK)) + line(f'M0 {fl}H{w}', '#F0968F', 1, o=.5)
# ── scene ──
a = Art(400, 820)
a.add(stage(a, 400, 820, 626, 200, 432, 208), g('dp-pool', ell(206, 690, 190, 48, a.rad(('#FF8E86', 0, .95), ('#E2334A', .6, .7), ('#E2334A', 1, 0)))))
a.add(g('dp-shade', at(214, 672, path('M-18 -6C10 -12 60 -10 118 2C60 8 0 8 -18 -6Z', BLACK, o=.55))))
f, N = figure()
i_ = lambda s, art: g('dp-r', art, st=f'--i:{s}')
arm2, _ = ribbon([(180, 404, 11, 1), (214, 402, 9, 1), (246, 392, 7, 1), (276, 372, 5, 1), (290, 358, 3, 1)], 32, 6)
a.add(wing(a, -30, 1), wing(a, 430, -1), rect(0, 0, 400, 26, BLACK), *(path(f'M{x} 20h52q-4 26 -26 28q-22 -2 -26 -28Z', a.lin('#2B0A10', '#0A0304')) for x in range(-6, 400, 51)))
a.add(g('dp-dancer', arm2, f, i_(17, path('M195 466C205 460 214 460 219 468C252 474 300 468 352 508C312 506 268 528 246 572C236 548 218 538 194 536C200 512 200 488 195 466Z', BLACK) + line('M212 474C236 492 250 516 246 566M216 472C252 486 296 484 344 506', '#5A1722', 1.4)), i_(31, path('M172 404C168 394 165 388 160 380L170 374C174 384 184 392 190 400Z', CREAM) + head(157, 362, 16, tilt=-24))))
a.save(OUT + 'scene.svg'); print('pieces', N)
# ── cover: the leap ──
a = Art(400, 480)
a.add(rect(0, 0, 400, 480, DEEP), at(200, 216, circ(0, 0, 196, CRIM) + circ(0, 0, 160, '#D92A42')))
A = lambda P, **k: ribbon(P, cls='r', **k)[0]
a.add(A([(430, 16, 24, 0), (360, 44, 26, 0), (290, 40, 24, 0), (220, 26, 24, 0), (150, 34, 22, 0), (112, 60, 12, 0), (120, 90, 4, 1), (136, 124, 6.5, 1), (162, 158, 8.5, 1), (196, 182, 12, 1)]))
a.add(A([(200, 182, 12, 1), (240, 170, 9, 1), (276, 158, 7.5, 1), (306, 138, 5, 1), (320, 124, 3, 1)]))
a.add(A([(372, 206, 4, 1), (350, 212, 7, 1), (318, 226, 12, 1), (284, 244, 14, 1), (244, 260, 23, 1), (206, 266, 29, 1), (168, 260, 23, 1), (130, 250, 14, 1), (96, 244, 12, 1), (60, 244, 7, 1), (36, 250, 4, 1), (14, 272, 10, 0), (20, 312, 22, 0), (76, 336, 26, 0), (150, 326, 26, 0), (230, 330, 26, 0), (300, 356, 26, 0), (330, 396, 22, 0), (270, 420, 24, 0), (180, 408, 26, 0), (90, 424, 26, 0), (20, 460, 24, 0), (-30, 470, 20, 0)]))
a.add(A([(207, 270, 27, 2), (207, 238, 19, 2), (203, 206, 26, 2), (200, 182, 21, 2), (199, 158, 10, 1), (199, 146, 9, 1)]), path('M196 240C206 235 212 235 218 240C256 240 296 252 326 290C282 282 240 296 214 322C184 298 140 290 92 290C116 256 160 244 196 240Z', BLACK) + line('M204 244C200 268 206 292 213 316M200 244C170 256 136 268 104 286M214 244C250 252 284 266 314 284', '#5A1722', 1.4), head(199, 134, 16, tilt=-6), rect(0, 380, 400, 100, a.lin((DEEP, 0, 0), (DEEP, .9))))
a.save(OUT + 'cover.svg')
a = Art(280, 40); a.add(ribbon([(4, 22, 3, 0), (40, 12, 9, 0), (80, 26, 10, 0), (120, 12, 10, 0), (146, 8, 9, 0), (152, 28, 8, 0), (130, 30, 8, 0), (134, 12, 9, 0), (176, 14, 10, 0), (214, 27, 10, 0), (248, 13, 8, 0), (276, 20, 2, 0)], cls='r', twist=11)[0]); a.save(OUT + 'divider.svg')
