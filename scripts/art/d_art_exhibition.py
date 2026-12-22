"""Art exhibition (art-exhibition-001): a crooked canvas on a white wall with a spirit level; straighten it and the colour spreads."""
import os, sys, colorsys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/art-exhibition-001/assets/')
# The painting is our own: an evening river with country boats, built from short brush strokes. u,v run 0-1 across and down.
SKY, HILL, RIV = ('#F2B33D', '#F49A3A', '#EE7446', '#F6C869'), ('#26357F', '#33499C', '#4A3B8F', '#1E2A66'), ('#2B4BA8', '#3C63BF', '#E9665A', '#F2A65A', '#25397F', '#5A7FCB')
SUN = (.63, .33, .135)
def field(u, v, r):   # colour and stroke angle at a point
    ds = math.hypot(u - SUN[0], (v - SUN[1]) * 1.25); ridge = .47 - .10 * math.sin(u * 4.4 + .4) - .035 * math.sin(u * 11)
    if v < ridge:
        if ds < SUN[2]: return r.choice(('#E0352B', '#EB4A33', '#D32A2C')), math.degrees(math.atan2(v - SUN[1], u - SUN[0])) + 90
        if ds < SUN[2] + .09: return r.choice(('#FBD98A', '#F9C564', '#F7E0A8')), math.degrees(math.atan2(v - SUN[1], u - SUN[0])) + 90
        return (r.choice(SKY) if v > .16 or r.random() < .5 else r.choice(('#D98BA0', '#E5A0A0', '#C5788F'))), r.uniform(-14, 6)
    if v < .53: return r.choice(HILL), r.uniform(-45, -10) if u < .5 else r.uniform(10, 45)
    if v < .56: return r.choice(('#7FA05A', '#A9B65C', '#5C8A5A')), r.uniform(-6, 6)
    if abs(u - SUN[0]) < .10 + (v - .56) * .12 and r.random() < .62: return r.choice(('#EB4A33', '#F2853F', '#F9C564')), 0
    if v > .88 and u < .5 - (v - .88): return r.choice(('#1E4D45', '#2F6B4F', '#173A38')), r.uniform(-100, -70)
    k = (v - .56) / .44; return r.choice(RIV[:2] + RIV[4:] if r.random() < .8 else RIV[2:4]) if k > .25 else r.choice(('#F2A65A', '#E98B6A', '#5A7FCB', '#8C8FD0')), r.uniform(-7, 7)
def strokes(a, w, h, n, sz):
    r = random.Random(11); out = []; cols = int(math.sqrt(n * w / h)); rows = n // cols
    for j in range(rows + 1):
        for i in range(cols + 1):
            u, v = min(1, max(0, (i + r.uniform(-.45, .45)) / cols)), min(1, max(0, (j + r.uniform(-.45, .45)) / rows)); c, an = field(u, v, r)
            l = sz * r.uniform(.8, 1.5); x, y = pt(l, an); out.append((u, v, f'<path d="M{u*w-x/2:.0f} {v*h-y/2:.0f}l{x:.1f} {y:.1f}" stroke="{c}"/>'))
    return out
def boat(s, sail, hull='#1B1F3B'):   # a country boat with a square sail
    o = line('M4-2V-54', '#2A1A14', 1.8) + path('M-15-50Q4-55 23-49Q26-30 21-13Q3-8-13-13Q-10-32-15-50Z', sail) + ''.join(line(f'M{-13+i*1.0} {-44+i*8}Q4 {-48+i*8} {23} {-43+i*8}', '#fff', 1.1, o=.35) for i in range(4))
    o += path('M-34-6Q0 6 38-9Q28 9 0 9Q-24 9-34-6Z', hull) + line('M-32-5Q0 6 36-8', '#E98B6A', 1.6) + path('M-24 11Q0 15 28 11L16 26Q0 30-12 25Z', sail, o=.4); return f'<g transform="scale({s})">{o}</g>'
def painting(a, w, h, n, sz, rings=0):   # rings: split into groups that appear one after another from the sun outwards
    st = strokes(a, w, h, n, sz); tag = lambda b: f'<g fill="none" stroke-width="{sz*.42:.1f}" stroke-linecap="round">{b}</g>'
    B = ((.27, .70, 1.15, '#F7EFE0'), (.80, .63, .62, '#E9665A'), (.72, .86, 1.5, '#F2B33D')); boats = [at(u * w, v * h, boat(s * w / 230, c)) for u, v, s, c in B]
    if not rings: return tag(''.join(x[2] for x in st)) + ''.join(boats)
    D = lambda u, v: math.hypot(u - SUN[0], (v - SUN[1]) * h / w); mx = max(D(u, v) for u, v, _ in st) + .001; G = [''] * rings
    for u, v, t in st: G[int(D(u, v) / mx * rings)] += t
    ord_ = [int(D(u, v) / mx * rings) for u, v, *_ in B]
    return ''.join(g('ae-col', tag(G[i]), st=f'--k:{i/rings*.8:.2f}') for i in range(rings)) + ''.join(g('ae-col', b, st=f'--k:{min(.8, i/rings*.8+.08):.2f}') for b, i in zip(boats, ord_))
def sketch(w, h):   # what is there before the colour: a pencil drawing on primed canvas
    c = '#8B8780'; ridge = 'M' + 'L'.join(f'{u/30*w:.1f} {(.47-.10*math.sin(u/30*4.4+.4)-.035*math.sin(u/30*11))*h:.1f}' for u in range(31))
    o = rect(0, 0, w, h, '#F1EEE7') + line(ridge, c, 1.2) + line(ridge, c, .6, o=.6, t='translate(1 3)') + ell(SUN[0] * w, SUN[1] * h, SUN[2] * w, SUN[2] * h / 1.25, 'none', stroke=c, sw=1.2) + line(f'M0 {.54*h}H{w}M0 {.56*h}H{w}', c, .8)
    for u, v, s in ((.27, .70, 1.15), (.80, .63, .62), (.72, .86, 1.5)): o += at(u * w, v * h, line('M4-2V-54M-15-50Q4-55 23-49Q26-30 21-13Q3-8-13-13Q-10-32-15-50ZM-34-6Q0 6 38-9Q28 9 0 9Q-24 9-34-6Z', c, 1.2), s=s * w / 230)
    return o + ''.join(line(f'M{x*w} {y*h}h{l*w}', c, .7, o=.6) for x, y, l in ((.1, .8, .2), (.4, .75, .2), (.08, .93, .3), (.5, .64, .12), (.3, .62, .1))) + ''.join(line(f'M{.05*w+i*7} {.5*h}l-6 8', c, .6, o=.6) for i in range(12))
def level():   # a small brass and beech spirit level resting on the frame
    return rect(-52, -17, 104, 17, '#C98B4B', 2) + rect(-52, -17, 104, 5, '#E3B173', 2) + rect(-52, -17, 7, 17, '#B98A3A') + rect(45, -17, 7, 17, '#B98A3A') + rect(-22, -14, 44, 11, '#5E4618', 5) + rect(-20, -12.5, 40, 8, '#CDE86A', 4) + line('M-7-13V-4M7-13V-4', '#3B4A12', 1) + g('ae-bub', ell(0, -8.8, 5.5, 3, '#F9FFE0', stroke='#6E8424', sw=.8))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#ECEAE6', '#FBFAF8', '#F2F0EC')), path('M60 0L-20 640H420L340 0Z', a.lin(('#FFFFFF', 0, .9), ('#FFFFFF', 1, 0))))
    a.add(rect(0, 0, 400, 16, '#2B2B2E'), *(at(x, 14, rect(-3, 0, 6, 12, '#2B2B2E') + at(0, 14, rect(-11, -4, 22, 30, a.lin('#48484D', '#1C1C1F', a=0), 4), r=r)) for x, r in ((96, -16), (304, 16))))
    a.add(rect(0, 640, 400, 180, a.lin('#C9A57A', '#A67F55')), ''.join(line(f'M{200+x*46} 652L{200+x*92} 820', '#7D5A37', 1, o=.45) for x in range(-6, 7)), rect(0, 628, 400, 14, '#FFFFFF'), rect(0, 641, 400, 3, '#8d7a62', o=.5), rect(0, 627, 400, 1.4, '#CFCAC1'))
    a.add(g('ae-floor', ell(200, 676, 170, 22, a.rad(('#E9665A', 0, .5), ('#F2B33D', .6, .25), ('#F2B33D', 1, 0)))))
    a.add(circ(200, 262, 4, '#77736B'), circ(199, 261, 1.6, '#fff'))
    W, H = 236, 268; X, Y = 200 - W / 2, 312
    fr = lambda i, c: rect(X - i, Y - i, W + 2 * i, H + 2 * i, c, 1)
    art = rect(X - 6, Y + 4, W + 40, H + 26, '#3B352B', 3, o=.16) + rect(X - 10, Y - 2, W + 30, H + 22, '#3B352B', 3, o=.14) + line(f'M{X+30} {Y-15}L200 262L{X+W-30} {Y-15}', '#8d8a83', 1.5)
    art += fr(16, a.lin('#7A5334', '#4A2F1B', a=60)) + fr(14, a.lin('#A3754B', '#6B4428', a=60)) + fr(7, '#3A2415') + fr(5, '#EFE6D5') + f'<g transform="translate({X:.0f} {Y})">{sketch(W, H)}</g>'
    cp = a.clip(rect(0, 0, W, H, '#fff')); art += f'<g transform="translate({X:.0f} {Y})" clip-path="{cp}">{painting(a, W, H, 1250, 13, 9)}</g>' + rect(X, Y, W, 5, '#000', o=.18) + rect(X, Y, 4, H, '#000', o=.12)
    art += at(200, Y - 16, level())
    a.add(g('ae-pic', art, svg_origin=True))
    a.add(at(356, 520, rect(-17, -14, 36, 40, '#00000022', 1) + rect(-19, -16, 36, 40, '#fff', 1, stroke='#D8D4CB', sw=.8) + rect(-14, -10, 20, 3, '#55524C') + ''.join(rect(-14, y, w, 1.6, '#A9A59C') for y, w in ((-3, 25), (1, 22), (5, 26), (9, 14)))))
    a.add(at(200, 742, ell(0, 14, 130, 9, '#3B2412', o=.35) + ''.join(rect(x, -14, 8, 28, '#3A2A1E') for x in (-100, 92)) + rect(-116, -34, 232, 22, a.lin('#4A5296', '#26357F'), 6) + rect(-116, -34, 232, 6, '#7A83C4', 4) + line('M-40-33V-13M40-33V-13', '#1E2A66', 1)))
def cover(a):   # the painting close up, bleeding off the sheet
    a.add(rect(0, 0, 400, 520, '#26357F'), painting(a, 400, 520, 1500, 22))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 520); cover(a); a.save(OUT + 'cover.svg')
