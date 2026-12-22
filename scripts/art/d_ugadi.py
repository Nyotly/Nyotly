"""Ugadi (ugadi-001): the six tastes. Seen from above on a red-oxide floor with muggu: six leaf cups round a bell-metal bowl of Ugadi pachadi."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/ugadi-001/assets/'); os.makedirs(OUT, exist_ok=True)
CH = '#FFF6E6'
def floor(a, w, h, seed=4):
    r = random.Random(seed); return rect(0, 0, w, h, a.rad('#A94A30', '#8C3522', '#6A2416', cy=.5, r=.8)) + ''.join(ell(r.uniform(0, w), r.uniform(0, h), r.uniform(20, 90), r.uniform(8, 40), '#C9633F' if i % 2 else '#5A1C10', o=.07) for i in range(int(w * h / 9000))) + ''.join(circ(r.uniform(0, w), r.uniform(0, h), .8, '#E89A78', o=.35) for _ in range(int(w * h / 2600)))
def donne(a, r=36):   # cup stitched from dry leaves, from above
    n = 7; o = circ(3, 6, r * 1.02, '#2A0A04', o=.35) + ring(n, 0, path(f'M0 0C{-r*.62} {-r*.4} {-r*.5} {-r*1.02} 0 {-r*1.13}C{r*.5} {-r*1.02} {r*.62} {-r*.4} 0 0Z', a.lin('#8FAE4C', '#5E7F2E')) + line(f'M0 0V{-r*1.06}', '#C9DB8E', .9))
    return a.sym(o + circ(0, 0, r * .76, a.rad('#3F5A1E', '#5E7F2E', '#87A548')) + ring(14, r * .84, line('M-2.4 0H2.4', '#F0E3B8', 1.2)))
# ── the six things ──
def neem(a, r=26):   # vepa puvvu: tiny cream flowers on thin stalks
    q = random.Random(5); fl = a.sym(ring(5, 0, petal(5.4, 2.1, '#FFFDF0', stroke='#C9C08A', sw=.3)) + circ(0, 0, 1.3, '#E8C84A')); o = ''
    for d in (-60, -10, 45, 110, 170, 230): x, y = pt(r * .9, d); o += line(f'M0 0Q{x*.4:.1f} {y*.8:.1f} {x:.1f} {y:.1f}', '#86A648', 1.2)
    return o + ''.join(at(*pt(r * math.sqrt(q.random()) * .98, q.uniform(0, 360)), fl, r=q.randint(0, 71)) for _ in range(30)) + ''.join(circ(*pt(r * q.uniform(.3, 1), q.uniform(0, 360)), 1.7, '#DDE2A0') for _ in range(12))
def jaggery(a, r=26):   # bellam: broken lumps
    o = ''
    for x, y, s, d in ((-.42, .2, .6, 10), (.42, .28, .56, 60), (.05, -.38, .66, 200), (-.05, .5, .36, 120), (.55, -.34, .34, 20), (-.6, -.3, .3, 80)):
        o += at(x * r, y * r, path('M-.9 .2L-.5 -.7L.3 -.9L.95 -.2L.7 .7L-.3 .9Z'.replace(' ', ' '), '#7A3E10') + path('M-.9 .2L-.5 -.7L.3 -.9L.2 0Z', '#D08A35') + path('M.3 -.9L.95 -.2L.7 .7L.2 0Z', '#A9611C') + path('M-.72 -.1L-.44 -.62L.1 -.76L-.1 -.3Z', '#EDB862', o=.7), s=r * s, r=d)
    return o
def raw_mango(a, r=26):   # mamidikaya: green slices with pale flesh, and a small mango
    sl = lambda l: path(f'M{-l} 0Q0 {-l*1.15} {l} 0Q0 {l*.12} {-l} 0Z', '#5E9A35') + path(f'M{-l*.86} {-l*.05}Q0 {-l*.88} {l*.86} {-l*.05}Q0 {l*.06} {-l*.86} {-l*.05}Z', a.lin('#F6F3BE', '#DDE58A'))
    return at(-r * .2, -r * .3, path(f'M0 {-r*.62}C{r*.6} {-r*.66} {r*.76} {r*.1} {r*.36} {r*.5}C0 {r*.74} {-r*.68} {r*.5} {-r*.62} 0C{-r*.6} {-r*.42} {-r*.34} {-r*.6} 0 {-r*.62}Z', a.rad('#A9D45C', '#6BA53A', '#3F7A28', cx=.38, cy=.32, r=.8)) + line(f'M0 {-r*.6}q3 -4 6 -5', '#5B3A1C', 1.8), r=-24) + ''.join(at(x * r, y * r, sl(r * .5), r=d) for x, y, d in ((.36, .1, 24), (.02, .52, -14), (.5, .56, 40), (-.5, .55, -40)))
def tamarind(a, r=26):   # chintapandu: brown pods and pulp
    pod = path('M-1 .1C-.9 -.5 -.55 -.34 -.36 -.42C-.1 -.6 .1 -.36 .3 -.44C.6 -.56 1 -.3 .95 .12C.8 .42 .5 .22 .3 .3C.05 .42 -.1 .2 -.34 .3C-.6 .4 -.9 .4 -1 .1Z', a.lin('#A86A36', '#6B3714')) + line('M-.8 -.05Q-.5 -.22 -.36 -.12M-.15 -.14Q.05 -.26 .22 -.16M.42 -.16Q.62 -.26 .8 -.08', '#D9A066', .08)
    pulp = path('M-.8 0C-.8 -.7 -.1 -.8 .3 -.6C.9 -.4 .8 .4 .3 .6C-.2 .8 -.8 .6 -.8 0Z', a.rad('#7A3818', '#421808')) + ell(-.2, -.25, .2, .1, '#D98F5E', o=.6) + ell(.25, .2, .22, .14, '#2A0E04') + ell(.2, .15, .1, .05, '#A86A36')
    return at(r * .28, r * .34, pulp, s=r * .58) + at(-r * .22, -r * .3, pod, s=r * .74, r=-20) + at(-r * .28, r * .42, pod, s=r * .56, r=62)
def salt(a, r=26):   # uppu: a heap of sea salt
    q = random.Random(8); return circ(0, 0, r * .86, a.rad('#FFFFFF', '#F1EFEA', '#CFCBC4', cx=.4, cy=.35, r=.7)) + ''.join(at(*pt(r * .9 * math.sqrt(q.random()), q.uniform(0, 360)), rect(-1.7, -1.7, 3.4, 3.4, '#fff', stroke='#BDB8B0', sw=.5), r=q.randint(0, 90)) for _ in range(46))
def chilli(a, r=26):   # mirapakaya: green chillies
    c = path('M-1 -.1C-.6 -.34 .4 -.3 1 .3C.4 .14 -.3 .3 -.9 .16Z', a.lin('#7CC243', '#2F7A24')) + line('M-.7 -.1Q0 -.2 .5 .06', '#D6F09A', .06) + line('M-.96 .02L-1.22 -.16', '#5B7A2A', .13); red = c.replace(a.lin('#7CC243', '#2F7A24'), a.lin('#E8432E', '#A3171B')).replace('#D6F09A', '#FFB09A')
    return ''.join(at(x * r, y * r, red if k == 2 else c, s=r * .84, r=d) for k, (x, y, d) in enumerate(((0, -.44, -14), (.04, .06, 10), (-.02, .4, -24), (.14, .56, 6))))
SIX = (('neem', neem, 'Bitter', 200, 268), ('jag', jaggery, 'Sweet', 330, 343), ('mango', raw_mango, 'Tangy', 330, 535), ('tam', tamarind, 'Sour', 200, 606), ('salt', salt, 'Salty', 70, 535), ('chil', chilli, 'Hot', 70, 343))
BX, BY = 200, 437
def bowl(a, r=88):
    m = a.lin('#7A4C0E', '#F9DC84', '#B8791F', '#F0CB66', '#6B430C', a=35)
    return circ(6, 12, r * 1.03, '#240803', o=.42) + circ(0, 0, r, m) + circ(0, 0, r * .93, a.lin('#5B380A', '#C08A2A', '#8A5A12', a=35)) + circ(0, 0, r * .86, a.rad('#8E6420', '#B98630', '#6B430C', cy=.6)) + circ(0, 0, r * .965, 'none', stroke='#FFF0B8', sw=1.2, so=.7)
def pachadi(a, r=76):   # everything mixed: jaggery-brown, with mango dice, neem flowers and chilli rings floating
    q = random.Random(11); o = circ(0, 0, r, a.rad('#B86A24', '#93480F', '#6E300A', cx=.42, cy=.38, r=.75)) + ''.join(path(f'M{-r*k} 0A{r*k} {r*k} 0 0 1 {r*k*.5:.1f} {-r*k*.86:.1f}', 'none', stroke='#E8A552', sw=2.6, so=.4, cap='round', t=f'rotate({k*300:.0f})') for k in (.86, .64, .42, .22))
    di = a.sym(path('M-5 -3L3 -5L6 2L-2 5Z', '#E9EDA0') + path('M-5 -3L3 -5L3.6 -3L-4.4 -1Z', '#6BA53A')); nf = a.sym(ring(5, 0, petal(6.4, 2.5, '#FFFDF0', stroke='#C9A86A', sw=.4)) + circ(0, 0, 1.5, '#E8C84A')); cr = a.sym(circ(0, 0, 3.6, 'none', stroke='#4E9A2E', sw=2.2)); rc = a.sym(circ(0, 0, 3.4, 'none', stroke='#D8301F', sw=2.2))
    for i in range(34): o += at(*pt(r * .9 * math.sqrt((i + .5) / 34), i * 137.5), (di, nf, cr, nf, di, rc)[i % 6], r=q.randint(0, 180))
    return o + ell(-r * .32, -r * .42, r * .3, r * .1, '#FFE0A8', o=.25, t=f'rotate(-34 {-r*.32:.1f} {-r*.42:.1f})')
def muggu(a, r, c=CH):   # a lotus muggu in rice flour, drawn in one hand-wide line; r = outer radius
    k = dict(o=.95); o = ''
    for n, r0, l, w, sw in ((12, .56, .34, .15, 2.6), (12, .56, .22, .085, 1.8)): o += ring(n, r * r0, path(f'M0 0C{-r*w} {-r*l*.35} {-r*w*.7} {-r*l*.8} 0 {-r*l}C{r*w*.7} {-r*l*.8} {r*w} {-r*l*.35} 0 0Z', 'none', stroke=c, sw=sw))
    o += ring(12, r * .8, path(f'M0 0C{-r*.1} {-r*.06} {-r*.09} {-r*.17} 0 {-r*.2}C{r*.09} {-r*.17} {r*.1} {-r*.06} 0 0Z', '#F2C53A' if c == CH else c, stroke=c, sw=2), 15) + ring(12, r * .94, circ(0, 0, 3.1, c)) + ring(12, r * 1.07, circ(0, 0, 2.5, c), 15)
    return o
def border(w, y, c=CH):   # chain of a threshold border muggu
    n = int(w / 40); return ''.join(line(f'M{i*40} {y}q20 -17 40 0q-20 17 -40 0', c, 2) + circ(i * 40 + 20, y, 3, '#F2C53A') + circ(i * 40, y - 11, 1.9, c) + circ(i * 40, y + 11, 1.9, c) for i in range(-1, n + 1))
def mango_toran(a, w, y=0, seed=3, l=62):   # fresh mango leaves on a turmeric string with marigolds
    r = random.Random(seed); o = ''; n = int(w / 21); lf = [a.sym(leaf(-l, 12.5, '#5FA63C', '#2F7428') + line(''.join(f'M0 {l*t:.0f}L{s*8*(1-abs(t-.45))} {l*(t+.1):.0f}' for t in (.2, .35, .5, .65) for s in (-1, 1)), '#A9D47A', .6, o=.6)), a.sym(leaf(-l * .92, 12, '#8CBF45', '#4A8A2E') + line(f'M0 4V{l*.8}', '#DDF0A8', .8))]
    for i in range(n + 1): o += at(i * w / n, y + 3, lf[i % 2], r=r.uniform(-9, 9))
    return rect(0, y - 40, w, 41, '#5E7F2E', o=0) + o + rect(0, y - 2, w, 6, '#F2B632') + ''.join(at(i * w / n, y + 3, marigold(a, 9, ('#FFC83A', '#F08A14', '#C9560C') if i % 4 == 1 else ('#FFE45C', '#F2B81E', '#C98A0C'))) for i in range(1, n, 2))
def scene(a):
    a.add(floor(a, 400, 820)); a.add(g('mg', at(BX, BY, muggu(a, 224) + circ(0, 0, 134, 'none', stroke=CH, sw=1.6))), at(BX, BY, circ(0, 0, 112, 'none', stroke=CH, sw=2.4) + circ(0, 0, 119, 'none', stroke=CH, sw=1.2) + ring(36, 126, circ(0, 0, 1.7, CH))))
    a.add(border(400, 706), g('tor', mango_toran(a, 400, 0, l=48)))
    a.add(at(BX, BY, bowl(a) + g('mix', pachadi(a))))
    T = 'font-family="Mandali,Mukta,sans-serif" font-size="14.5" text-anchor="middle"'
    for n, f, lab, x, y in SIX: a.add(at(x, y, donne(a, 36) + f'<text y="57" {T} fill="#FFF6E6" stroke="#6A2416" stroke-width="4" paint-order="stroke">{lab}</text>'))
    for n, f, lab, x, y in SIX: a.add(g(f'taste t-{n}', at(x, y, circ(0, 0, 38, '#fff', fo=0) + f(a, 25)), tap=True))
def cover(a, W=400, H=480):   # closer: the finished bowl on a mango-wood board, whole mangoes and neem beside it
    a.add(floor(a, W, H + 40), at(200, 292, muggu(a, 262)))
    a.add(at(52, 150, at(0, 0, raw_big(a, 46), r=-30)), at(352, 392, raw_big(a, 40), r=140), at(338, 162, at(0, 0, donne(a, 40) + jaggery(a, 30))), at(58, 396, donne(a, 42) + neem(a, 31)))
    a.add(at(200, 280, bowl(a, 128) + pachadi(a, 111))); a.add(at(262, 236, spoon(a), r=38)); a.add(mango_toran(a, W, 0, l=66))
def raw_big(a, r): return ell(5, 9, r * .9, r * .8, '#240803', o=.35) + path(f'M0 {-r}C{r*.95} {-r*1.08} {r*1.2} {r*.1} {r*.56} {r*.8}C{r*.1} {r*1.18} {-r} {r*.8} {-r*.95} {-r*.02}C{-r*.93} {-r*.62} {-r*.5} {-r*.96} 0 {-r}Z', a.rad('#B9DC68', '#6BA53A', '#37701F', cx=.38, cy=.32, r=.85)) + line(f'M{-r*.02} {-r}q4 -8 12 -10', '#5B3A1C', 3.4) + ell(-r * .32, -r * .4, r * .14, r * .3, '#fff', o=.35, t=f'rotate(28 {-r*.32:.1f} {-r*.4:.1f})') + at(6, -r * 1.08, leaf(r * 1.5, r * .32), r=70)
def spoon(a): m = a.lin('#7A4C0E', '#F9DC84', '#B8791F', a=0); return path('M-5 20L-4 -150Q0 -160 4 -150L5 20Z', m, stroke='#5B380A', sw=.8) + ell(0, 34, 21, 27, m, stroke='#5B380A', sw=.8) + ell(0, 35, 16, 21, '#8C430E') + ell(-4, 28, 5, 8, '#E8A552', o=.6)
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(260, 46); a.add(*(at(130 + i * 17, 3 + abs(i) * .0, leaf(-31 + abs(i) * 2.4, 6.6), r=-i * 3) for i in range(-6, 7)), line('M8 3H252', '#C9560C', 2), *(at(130 + i * 34, 4, marigold(a, 6.4)) for i in range(-3, 4))); a.save(OUT + 'divider.svg')
a = Art(40, 28); a.add(at(0, 14, border(40, 0))); a.save(OUT + 'muggu.svg')
