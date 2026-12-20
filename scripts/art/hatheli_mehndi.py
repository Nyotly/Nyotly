"""Hatheli (hatheli-wedding-001): original artwork for a wedding invitation built on bridal mehndi, where the partner's
initials are hidden in the pattern on the bride's palm. Drawn from scratch for NYOTLY.
Writes public/engine/templates/hatheli-wedding-001/assets/: motif.json (the pattern as strokes, drawn by the opening),
palm.svg (the finished pattern on the palm, for the page and the cover), cone.svg, leaf.svg, border.svg."""
import json, math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'hatheli-wedding-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
C = 300
HENNA = '#7A2E0E'
strokes = []   # (d, width, ring) in drawing order: from the centre outwards
dots = []      # (x, y, r, ring)

def rot(x, y, a): return (C + (x-C)*math.cos(a) - (y-C)*math.sin(a), C + (x-C)*math.sin(a) + (y-C)*math.cos(a))
def P(pts): return 'M' + ' '.join(f'{f(x)} {f(y)}' if i == 0 else f'{f(x)} {f(y)}' for i, (x, y) in enumerate(pts))

# ring 0: a circle for the initials, double line
for r in (64, 72):
    strokes.append((f"M{C-r} {C} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0", 2.4, 0))
# ring 1: lotus petals around it
for i in range(12):
    a = i*math.tau/12; r0, r1 = 76, 122
    p0 = (C + r0*math.cos(a-.2), C + r0*math.sin(a-.2)); p1 = (C + r0*math.cos(a+.2), C + r0*math.sin(a+.2)); tip = (C + r1*math.cos(a), C + r1*math.sin(a))
    c0 = (C + (r1-8)*math.cos(a-.22), C + (r1-8)*math.sin(a-.22)); c1 = (C + (r1-8)*math.cos(a+.22), C + (r1-8)*math.sin(a+.22))
    strokes.append((f"M{f(p0[0])} {f(p0[1])} Q{f(c0[0])} {f(c0[1])} {f(tip[0])} {f(tip[1])} Q{f(c1[0])} {f(c1[1])} {f(p1[0])} {f(p1[1])}", 2.2, 1))
    q0 = (C + 84*math.cos(a-.11), C + 84*math.sin(a-.11)); q1 = (C + 84*math.cos(a+.11), C + 84*math.sin(a+.11)); qt = (C + 110*math.cos(a), C + 110*math.sin(a))
    strokes.append((f"M{f(q0[0])} {f(q0[1])} Q{f(C+104*math.cos(a-.13))} {f(C+104*math.sin(a-.13))} {f(qt[0])} {f(qt[1])} Q{f(C+104*math.cos(a+.13))} {f(C+104*math.sin(a+.13))} {f(q1[0])} {f(q1[1])}", 1.2, 1))
    mid = (C + 98*math.cos(a), C + 98*math.sin(a)); strokes.append((f"M{f(C+82*math.cos(a))} {f(C+82*math.sin(a))} L{f(mid[0])} {f(mid[1])}", 1.4, 1))
    dots.append((C + 132*math.cos(a), C + 132*math.sin(a), 3.4, 1))
# ring 2: a scalloped circle with dots in each scallop
N = 24
for i in range(N):
    a0, a1 = i*math.tau/N, (i+1)*math.tau/N; am = (a0+a1)/2; r = 146
    strokes.append((f"M{f(C+r*math.cos(a0))} {f(C+r*math.sin(a0))} Q{f(C+(r+20)*math.cos(am))} {f(C+(r+20)*math.sin(am))} {f(C+r*math.cos(a1))} {f(C+r*math.sin(a1))}", 2.2, 2))
    dots.append((C+(r+8)*math.cos(am), C+(r+8)*math.sin(am), 2.4, 2))
strokes.append((f"M{C-142} {C} a142 142 0 1 0 284 0 a142 142 0 1 0 -284 0", 1.4, 2))
# ring 3: eight paisleys (buta) with an inner curl and lines
for i in range(8):
    a = i*math.tau/8 + math.pi/8
    def T(x, y): return rot(x, y, a)
    # a paisley pointing outwards, built at angle 0 then turned
    pts = [(C+176, C+14), (C+170, C-12), (C+196, C-30), (C+226, C-18), (C+244, C+4), (C+262, C+30)]
    q = [T(*p) for p in pts]
    strokes.append((f"M{f(q[0][0])} {f(q[0][1])} C{f(q[1][0])} {f(q[1][1])} {f(q[2][0])} {f(q[2][1])} {f(q[3][0])} {f(q[3][1])} S{f(q[5][0])} {f(q[5][1])} {f(q[5][0])} {f(q[5][1])} C{f(T(C+236, C+28)[0])} {f(T(C+236, C+28)[1])} {f(T(C+196, C+34)[0])} {f(T(C+196, C+34)[1])} {f(q[0][0])} {f(q[0][1])}", 2.4, 3))
    S = lambda p, k=.62, c=(C+212, C+4): (c[0]+(p[0]-c[0])*k, c[1]+(p[1]-c[1])*k)
    pi_ = [T(*S(p)) for p in pts]
    strokes.append((f"M{f(pi_[0][0])} {f(pi_[0][1])} C{f(pi_[1][0])} {f(pi_[1][1])} {f(pi_[2][0])} {f(pi_[2][1])} {f(pi_[3][0])} {f(pi_[3][1])} S{f(pi_[5][0])} {f(pi_[5][1])} {f(pi_[5][0])} {f(pi_[5][1])} C{f(T(*S((C+236, C+28)))[0])} {f(T(*S((C+236, C+28)))[1])} {f(T(*S((C+196, C+34)))[0])} {f(T(*S((C+196, C+34)))[1])} {f(pi_[0][0])} {f(pi_[0][1])}", 1.2, 3))
    for k in range(5):
        dd = T(C+176-k*0, C+22+k*0)  # placeholder (kept simple)
    c = T(C+204, C-4); strokes.append((f"M{f(c[0])} {f(c[1])} m-9 0 a9 9 0 1 0 18 0 a9 9 0 1 0 -18 0", 1.8, 3))
    for k in range(4):
        u = T(C+222+k*8, C+6+k*3); v = T(C+214+k*8, C+20+k*2)
        strokes.append((f"M{f(u[0])} {f(u[1])} L{f(v[0])} {f(v[1])}", 1.2, 3))
    d = T(C+204, C-4); dots.append((d[0], d[1], 2.6, 3))
# ring 4: between the paisleys, small three-leaf sprigs
for i in range(8):
    a = i*math.tau/8
    for da, L in ((-.08, 18), (0, 26), (.08, 18)):
        p0 = (C + 190*math.cos(a), C + 190*math.sin(a)); p1 = (C + (190+L)*math.cos(a+da), C + (190+L)*math.sin(a+da))
        n = (-(p1[1]-p0[1]), p1[0]-p0[0]); ln = math.hypot(*n); n = (n[0]/ln*6, n[1]/ln*6)
        m = ((p0[0]+p1[0])/2, (p0[1]+p1[1])/2)
        strokes.append((f"M{f(p0[0])} {f(p0[1])} Q{f(m[0]+n[0])} {f(m[1]+n[1])} {f(p1[0])} {f(p1[1])} Q{f(m[0]-n[0])} {f(m[1]-n[1])} {f(p0[0])} {f(p0[1])}", 1.6, 4))
# ring 4b: a vine at r 252 with little leaves, and a dotted circle at r 240
strokes.append((f"M{C-252} {C} a252 252 0 1 0 504 0 a252 252 0 1 0 -504 0", 1.2, 4))
for i in range(40):
    a = i*math.tau/40; s_ = 1 if i % 2 else -1
    x0, y0 = C+252*math.cos(a), C+252*math.sin(a); x1, y1 = C+(252+s_*12)*math.cos(a+.05), C+(252+s_*12)*math.sin(a+.05)
    strokes.append((f"M{f(x0)} {f(y0)} Q{f((x0+x1)/2+4*math.cos(a+1.6))} {f((y0+y1)/2+4*math.sin(a+1.6))} {f(x1)} {f(y1)} Q{f((x0+x1)/2-4*math.cos(a+1.6))} {f((y0+y1)/2-4*math.sin(a+1.6))} {f(x0)} {f(y0)}", 1.1, 4))
for i in range(96):
    a = i*math.tau/96; dots.append((C+240*math.cos(a), C+240*math.sin(a), 1.3, 4))
# ring 2b: a fine net band just outside the scallops
for r in (170, 182):
    strokes.append((f"M{C-r} {C} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0", 1, 2))
for i in range(80):
    a = i*math.tau/80
    strokes.append((f"M{f(C+170*math.cos(a))} {f(C+170*math.sin(a))} L{f(C+182*math.cos(a+.06))} {f(C+182*math.sin(a+.06))}", 1, 2))
    strokes.append((f"M{f(C+170*math.cos(a+.06))} {f(C+170*math.sin(a+.06))} L{f(C+182*math.cos(a))} {f(C+182*math.sin(a))}", 1, 2))
# richer fill, added for a fuller bridal pattern
for i in range(12):                                   # three dots inside each lotus petal
    a = i*math.tau/12
    for k, rr in enumerate((88, 96, 104)):
        dots.append((C + rr*math.cos(a), C + rr*math.sin(a), 1.3 if k else 1.6, 1))
for i in range(36):                                   # a band of small loops just outside the lattice
    a = i*math.tau/36; a1 = (i+1)*math.tau/36
    strokes.append((f"M{f(C+186*math.cos(a))} {f(C+186*math.sin(a))} A6 6 0 0 1 {f(C+186*math.cos(a1))} {f(C+186*math.sin(a1))}", 1.1, 2))
for i in range(8):                                    # paisley hatching and a five-petal flower between paisleys
    a = i*math.tau/8 + math.pi/8
    for k in range(5):
        u = rot(C+186+k*9, C-4-k*2.2, a); v = rot(C+192+k*9, C+24-k*1.4, a)
        strokes.append((f"M{f(u[0])} {f(u[1])} L{f(v[0])} {f(v[1])}", .9, 3))
    b = i*math.tau/8; fx, fy = C + 226*math.cos(b), C + 226*math.sin(b)
    for k in range(5):
        t = k*math.tau/5 + b; px, py = fx + 8*math.cos(t), fy + 8*math.sin(t)
        strokes.append((f"M{f(fx)} {f(fy)} Q{f(fx+9*math.cos(t-.6))} {f(fy+9*math.sin(t-.6))} {f(px)} {f(py)} Q{f(fx+9*math.cos(t+.6))} {f(fy+9*math.sin(t+.6))} {f(fx)} {f(fy)}", 1, 4))
    dots.append((fx, fy, 1.8, 4))
for i in range(24):                                   # a second dotted arc just inside the border
    a = i*math.tau/24 + math.pi/24; dots.append((C+262*math.cos(a), C+262*math.sin(a), 2, 5))
# ring 5: the outer border, a band of small arches and a dotted line
for r in (268, 278):
    strokes.append((f"M{C-r} {C} a{r} {r} 0 1 0 {2*r} 0 a{r} {r} 0 1 0 {-2*r} 0", 1.6, 5))
for i in range(48):
    a = i*math.tau/48; a1 = (i+1)*math.tau/48; am = (a+a1)/2
    strokes.append((f"M{f(C+278*math.cos(a))} {f(C+278*math.sin(a))} Q{f(C+290*math.cos(am))} {f(C+290*math.sin(am))} {f(C+278*math.cos(a1))} {f(C+278*math.sin(a1))}", 1.6, 5))
for i in range(60):
    a = i*math.tau/60; dots.append((C+273*math.cos(a), C+273*math.sin(a), 1.6, 5))

json.dump({'viewBox': '0 0 600 600', 'ink': HENNA, 'strokes': [{'d': d, 'w': w, 'ring': r} for d, w, r in strokes],
           'dots': [[round(x, 1), round(y, 1), r, ring] for x, y, r, ring in dots], 'initials': {'cx': C, 'cy': C, 'r': 60}},
          open(os.path.join(OUT, 'motif.json'), 'w'), separators=(',', ':'))
print('motif.json strokes', len(strokes), 'dots', len(dots))

def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

skin = ("<radialGradient id='sk' cx='.42' cy='.38' r='.7'><stop offset='0' stop-color='#F6D7B8'/><stop offset='.7' stop-color='#E7B48C'/><stop offset='1' stop-color='#C98C62'/></radialGradient>")
art = ''.join(f"<path d='{d}' fill='none' stroke='{HENNA}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>" for d, w, _ in strokes) + \
      ''.join(f"<circle cx='{f(x)}' cy='{f(y)}' r='{r}' fill='{HENNA}'/>" for x, y, r, _ in dots)
save('palm.svg', svg(600, 600, f"<circle cx='300' cy='306' r='296' fill='#000' opacity='.18'/><circle cx='300' cy='300' r='296' fill='url(#sk)'/>{art}", skin))
save('skin.svg', svg(600, 600, f"<circle cx='300' cy='306' r='296' fill='#000' opacity='.18'/><circle cx='300' cy='300' r='296' fill='url(#sk)'/>", skin))

def cone():       # a mehndi cone of rolled cellophane, its tip dark with henna
    d = ("<linearGradient id='cn' x1='0' x2='1'><stop offset='0' stop-color='#E9E2D2'/><stop offset='.5' stop-color='#FFFFFF'/><stop offset='1' stop-color='#CFC6B3'/></linearGradient>"
         "<linearGradient id='hn' x1='0' x2='0' y1='0' y2='1'><stop offset='0' stop-color='#5A3A12'/><stop offset='1' stop-color='#3A2208'/></linearGradient>")
    b = ["<path d='M30 10 L90 10 L64 210 L56 210 Z' fill='url(#hn)'/>",
         "<path d='M24 8 L96 8 L66 214 L54 214 Z' fill='url(#cn)' opacity='.28'/>",
         "<path d='M28 16 L92 34 M30 46 L88 64 M34 78 L84 96 M38 110 L80 128 M44 142 L76 160' stroke='#FFFFFF' stroke-width='1.2' opacity='.6'/>",
         "<rect x='22' y='0' width='76' height='14' rx='3' fill='#C9A24A'/><path d='M56 212 L60 228 L64 212 Z' fill='#3A2208'/>"]
    return svg(120, 230, ''.join(b), d)

def leaf():       # a henna sprig: a stem with paired leaves
    b = ["<path d='M10 50 C40 44 80 36 150 30' fill='none' stroke='#3E5E2A' stroke-width='2'/>"]
    for i, x in enumerate(range(26, 146, 20)):
        y = 50 - (x-10)*.14
        for s in (-1, 1):
            b.append(f"<path d='M{x} {f(y)} q{6} {f(s*-12)} {18} {f(s*-12)} q-6 {f(s*10)} -18 {f(s*12)}z' fill='{'#557A3E' if s < 0 else '#6B9150'}'/>")
    return svg(160, 64, ''.join(b))

def border():     # a mehndi border strip: arches with dots, repeats across
    b = [f"<path d='M0 4 H60' stroke='{HENNA}' stroke-width='1.4'/>", f"<path d='M0 4 Q15 26 30 4 Q45 26 60 4' fill='none' stroke='{HENNA}' stroke-width='1.6'/>",
         f"<circle cx='15' cy='22' r='2' fill='{HENNA}'/><circle cx='45' cy='22' r='2' fill='{HENNA}'/><circle cx='30' cy='9' r='1.4' fill='{HENNA}'/>",
         f"<path d='M10 10 Q15 16 20 10' fill='none' stroke='{HENNA}' stroke-width='1'/><path d='M40 10 Q45 16 50 10' fill='none' stroke='{HENNA}' stroke-width='1'/>"]
    return svg(60, 28, ''.join(b))

save('cone.svg', cone()); save('leaf.svg', leaf()); save('border.svg', border())
