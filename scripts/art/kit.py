"""NYOTLY art kit: original vector motifs, drawn by formula, for invitation scenes. All artwork here is our own.
Every motif is drawn around (0,0) unless it says otherwise and returns an SVG string; place it with at(x, y, motif, s=scale, r=degrees).
    from kit import *;  a = Art(400, 700)
    sky = a.lin('#FFD9A0', '#E8762B')            # a gradient fill, returned as url(#…)
    a.add(rect(0, 0, 400, 820, sky), at(200, 480, diya(a)))
    a.save('scene.svg')
Group parts that move:  g('class-name', …)   ·   touchable parts:  g('name', …, tap=True)
python3 scripts/art/kit.py <out.svg> draws the contact sheet."""
import math, random, re, sys
R = lambda v: ('%.1f' % v).rstrip('0').rstrip('.') if isinstance(v, float) else str(v)
def pt(r, deg): t = math.radians(deg); return r * math.cos(t), r * math.sin(t)

class Art:
    def __init__(s, w=400, h=820, seed=7): s.w, s.h, s.defs, s.body, s.n, s.rng, s.memo = w, h, [], [], 0, random.Random(seed), {}
    def _d(s, make):
        k = make('ID')
        if k in s.memo: return s.memo[k]
        s.n += 1; i = f'g{s.n}'; s.defs.append(make(i)); s.memo[k] = f'url(#{i})'; return s.memo[k]
    def _stops(s, cs):
        out = []
        for i, c in enumerate(cs):
            c = c if isinstance(c, tuple) else (c, i / max(1, len(cs) - 1)); col, off, op = (*c, 1)[:3]
            out.append(f'<stop offset="{R(float(off))}" stop-color="{col}"' + (f' stop-opacity="{op}"' if op != 1 else '') + '/>')
        return ''.join(out)
    def lin(s, *cs, a=90):   # colours or (colour, offset[, opacity]); a: 90 = top to bottom, 0 = left to right
        x, y = pt(.5, a); st = s._stops(cs)
        return s._d(lambda i: f'<linearGradient id="{i}" x1="{.5-x:.2f}" y1="{.5-y:.2f}" x2="{.5+x:.2f}" y2="{.5+y:.2f}">{st}</linearGradient>')
    def rad(s, *cs, cx=.5, cy=.5, r=.5):
        st = s._stops(cs); return s._d(lambda i: f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}">{st}</radialGradient>')
    def clip(s, shape): return s._d(lambda i: f'<clipPath id="{i}">{shape}</clipPath>')
    def tile(s, w, h, art): return s._d(lambda i: f'<pattern id="{i}" width="{w}" height="{h}" patternUnits="userSpaceOnUse">{art}</pattern>')
    def sym(s, art):   # draw once, place many times (keeps files small)
        k = ('sym', art)
        if k not in s.memo: s.n += 1; s.defs.append(f'<g id="g{s.n}">{art}</g>'); s.memo[k] = f'<use href="#g{s.n}"/>'
        return s.memo[k]
    def add(s, *x): s.body += x; return s
    def svg(s): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {s.w} {s.h}"><defs>{"".join(s.defs)}</defs>{"".join(s.body)}</svg>'
    def save(s, path):
        t = re.sub(r'(?<=[\d ,(\-"MLCQSAZa-z])(-?\d+\.\d\d)\d+', r'\1', s.svg()); open(path, 'w', encoding='utf-8').write(t); print(path, f'{len(t)/1024:.1f} KB')

# ── basics ──
def rect(x, y, w, h, f, rx=0, **k): return f'<rect x="{R(x)}" y="{R(y)}" width="{R(w)}" height="{R(h)}" fill="{f}"' + (f' rx="{R(rx)}"' if rx else '') + _k(k) + '/>'
def circ(x, y, r, f, **k): return f'<circle cx="{R(x)}" cy="{R(y)}" r="{R(r)}" fill="{f}"{_k(k)}/>'
def ell(x, y, rx, ry, f, **k): return f'<ellipse cx="{R(x)}" cy="{R(y)}" rx="{R(rx)}" ry="{R(ry)}" fill="{f}"{_k(k)}/>'
def path(d, f='none', **k): return f'<path d="{d}" fill="{f}"{_k(k)}/>'
def line(d, c, w=2, **k): return path(d, 'none', stroke=c, sw=w, cap='round', join='round', **k)
def _k(k):
    n = dict(sw='stroke-width', o='opacity', cap='stroke-linecap', join='stroke-linejoin', dash='stroke-dasharray', fo='fill-opacity', so='stroke-opacity', cls='class', t='transform', cp='clip-path', st='style', rule='fill-rule')
    return ''.join(f' {n.get(a, a)}="{v}"' for a, v in k.items() if v is not None)
def at(x, y, art, s=1, r=0, sx=None):   # sx=-1 mirrors
    t = f'translate({R(x)} {R(y)})' + (f' rotate({R(r)})' if r else '') + (f' scale({R(sx*s)} {R(s)})' if sx else f' scale({R(s)})' if s != 1 else ''); return f'<g transform="{t}">{art}</g>'
def g(cls, *art, tap=False, svg_origin=False, **k): return f'<g class="{cls}"' + (' data-tap=""' if tap else '') + (' data-o="svg"' if svg_origin else '') + _k(k) + '>' + ''.join(art) + '</g>'
def ring(n, r, art, a0=0, turn=90): return ''.join(at(*pt(r, a0 + i * 360 / n), art, r=a0 + i * 360 / n + turn) for i in range(n))
def petal(l, w, f, **k): return path(f'M0 0C{-w} {-l*.35} {-w*.8} {-l*.85} 0 {-l}C{w*.8} {-l*.85} {w} {-l*.35} 0 0Z', f, **k)
def leaf(l, w, a='#3E8E41', b='#245E2B'): return path(f'M0 0C{-w} {-l*.3} {-w*.7} {-l*.8} 0 {-l}C{w*.7} {-l*.8} {w} {-l*.3} 0 0Z', a) + path(f'M0 0C{w} {-l*.3} {w*.7} {-l*.8} 0 {-l}Z', b, o=.45) + line(f'M0 0L0 {-l*.9}', b, .8, o=.7)
def glow(a, r, c='#FFD27A', o=.75): return circ(0, 0, r, a.rad((c, 0, o), (c, .45, o * .35), (c, 1, 0)))
def shadow(rx, ry=None, o=.25, c='#1a0d08'): return ell(0, 0, rx, ry or rx * .16, c, o=o)

# ── flowers ──
def marigold(a, r=12, c=('#FFC83A', '#F08A14', '#C9560C')):
    out = circ(0, 0, r, c[2])
    for k, (n, f) in enumerate([(14, 1), (12, .8), (9, .58), (6, .36)]): out += ''.join(circ(*pt(r * f * .82, i * 360 / n + k * 13), r * (.27 - .02 * k), c[1] if (i + k) % 2 else c[0]) for i in range(n))
    return a.sym(out + circ(0, 0, r * .16, c[2]))
def rose(a, r=14, c=('#F58CA6', '#D8436E', '#9E1F48')):
    o = ''.join(at(0, 0, ell(0, -r * .5, r * .56, r * .5, c[0] if i % 2 else c[1]), r=i * 72) for i in range(5)) + circ(0, 0, r * .62, c[1])
    return o + line(f'M{-r*.42} {r*.05}A{r*.42} {r*.42} 0 1 1 {r*.3} {r*.32}', c[2], r * .1) + line(f'M{-r*.2} {r*.08}A{r*.22} {r*.22} 0 1 1 {r*.14} {r*.2}', c[2], r * .1) + line(f'M{r*.5} {-r*.2}A{r*.6} {r*.6} 0 0 1 {-r*.1} {r*.56}', c[0], r * .08)
def lotus(a, w=60, c=('#FFE3EC', '#F28BAE', '#C9487A')):   # side view, sits on (0,0)
    f = a.lin(c[2], c[1], c[0], a=270); f2 = a.lin(c[1], c[0], a=270); o = ''
    for ang, l, f_ in [(-78, .62, f), (78, .62, f), (-54, .8, f), (54, .8, f), (-30, .92, f2), (30, .92, f2), (0, 1, f2)]: o += at(0, 0, petal(w * .78 * l, w * .2, f_, stroke=c[2], sw=.6, so=.5), r=ang)
    return o + at(0, 0, petal(w * .5, w * .16, f), r=-16) + at(0, 0, petal(w * .5, w * .16, f), r=16)
def lotus_top(a, r=30, c=('#FFE3EC', '#F28BAE', '#C9487A')): f = a.lin(c[2], c[0], a=270); return a.sym(ring(12, 0, petal(r, r * .26, f)) + ring(8, 0, petal(r * .68, r * .22, a.lin(c[1], '#fff', a=270)), 20) + circ(0, 0, r * .2, '#F2B632') + ring(8, r * .12, circ(0, 0, r * .03, '#A8660E')))
def jasmine(a, r=8, c='#FFFFFF'): return a.sym(ring(5, 0, petal(r, r * .42, c, stroke='#C9D6BE', sw=.4)) + circ(0, 0, r * .16, '#F2C14E'))
def hibiscus(a, r=20, c=('#F4553D', '#B71C1C')): return ring(5, 0, petal(r, r * .55, a.rad((c[1], 0), (c[0], .7), cy=1, r=1), stroke=c[1], sw=.5)) + line(f'M0 0Q{r*.3} {-r*.5} {r*.55} {-r*.9}', '#FFD36B', r * .1) + ''.join(circ(r * (.32 + .06 * i), -r * (.52 + .1 * i), r * .055, '#FFE9A8') for i in range(5))
def sprig(a, l=60, n=6, c=('#6FA765', '#3F7A45')):   # a leafy twig growing up from (0,0)
    o = line(f'M0 0Q{l*.08} {-l*.5} 0 {-l}', c[1], 1.6)
    for i in range(n): y = -l * (.15 + .8 * i / n); o += at(l * .03, y, leaf(l * .26 * (1.1 - .5 * i / n), l * .07, *c), r=58 if i % 2 else -58)
    return o + at(0, -l, leaf(l * .2, l * .05, *c))
def garland(a, x1, y1, x2, y2, sag, n, art):   # art(i) along a hanging curve
    o = ''
    for i in range(n + 1): t = i / n; o += at(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t + sag * 4 * t * (1 - t), art(i))
    return o
def toran(a, w=400, y=0, n=14, sag=16, leaves=True, c=('#FFC83A', '#F08A14', '#C9560C')):   # from the top-left corner (0,y)
    s = line(f'M0 {y}Q{w/2} {y+sag*2} {w} {y}', '#8E2A1C', 2)
    def one(i): return (at(0, 2, a.sym(leaf(-26, 6.5))) if leaves and i % 2 else at(0, 4, marigold(a, 8, c)) + at(0, 17, marigold(a, 5.5, c)))
    return s + garland(a, 0, y, w, y, sag, n * 2, one)
def string_of(a, l, step, art): return line(f'M0 0V{l}', '#7a4a1c', 1) + ''.join(at(0, i * step, art) for i in range(int(l / step) + 1))

# ── lamps, light, sky ──
def flame(h=24, c=('#E8501E', '#FFA62B', '#FFF1B8')): return ''.join(path(f'M0 0C{-h*.34*s} {-h*.12*s} {-h*.3*s} {-h*.52*s} 0 {-h*s}C{h*.3*s} {-h*.52*s} {h*.34*s} {-h*.12*s} 0 0Z', k) for s, k in ((1, c[0]), (.78, c[1]), (.46, c[2])))
def diya(a, w=44, lit=True, cls='flame'):   # sits on (0,0)
    c = a.lin('#D9803F', '#8A3D16'); o = shadow(w * .5) + path(f'M{-w/2} {-w*.3}C{-w*.42} {w*.02} {w*.3} {w*.02} {w*.46} {-w*.24}L{w*.62} {-w*.36}Q{w*.3} {-w*.3} {-w/2} {-w*.3}Z', c) + ell(w * .02, -w * .3, w * .5, w * .085, '#5B2508') + ell(w * .02, -w * .29, w * .42, w * .055, '#E8B04A')
    return o + ''.join(circ(-w * .3 + i * w * .13, -w * .14 + abs(i - 2) * -w * .015, w * .022, '#FFE3B0') for i in range(6)) + (g(cls, at(w * .5, -w * .36, glow(a, w * .7) + flame(w * .56))) if lit else '')
def lamp_samai(a, h=150, cls='flame'):   # tall brass lamp, stands on (0,0)
    b = a.lin('#8A5A12', '#F6D36B', '#B8791F', '#7A4C0E', a=0); o = shadow(h * .24) + path(f'M{-h*.22} 0Q{-h*.2} {-h*.09} {-h*.05} {-h*.1}H{h*.05}Q{h*.2} {-h*.09} {h*.22} 0Z', b) + rect(-h * .03, -h * .74, h * .06, h * .66, b, 2)
    for y, r in ((.2, .055), (.36, .045), (.52, .055), (.66, .045)): o += ell(0, -h * y, h * r, h * .022, b)
    o += path(f'M{-h*.2} {-h*.8}Q0 {-h*.66} {h*.2} {-h*.8}Z', b) + ell(0, -h * .8, h * .2, h * .035, '#6B430C') + path(f'M{-h*.03} {-h*.8}L0 {-h}L{h*.03} {-h*.8}Z', b) + circ(0, -h, h * .022, b)
    return o + g(cls, *(at(h * x, -h * .8, flame(h * .1)) for x in (-.17, -.06, .06, .17)), at(0, -h * .84, glow(a, h * .42, o=.5)))
def bell(a, h=40): b = a.lin('#8A5A12', '#F6D36B', '#A8701A', a=0); return circ(0, h * .06, h * .07, 'none', stroke='#C08A2A', sw=h * .05) + path(f'M0 {h*.12}C{-h*.26} {h*.16} {-h*.2} {h*.62} {-h*.36} {h*.82}H{h*.36}C{h*.2} {h*.62} {h*.26} {h*.16} 0 {h*.12}Z', b) + ell(0, h * .82, h * .36, h * .06, '#7A4C0E') + circ(0, h * .92, h * .08, b)
def stars(a, n=60, w=400, h=300, c='#FFF3D0', cls='stars'): r = a.rng; return g(cls, *(circ(r.uniform(0, w), r.uniform(0, h), r.choice((.6, .8, 1.1, 1.6)), c, o=round(r.uniform(.35, 1), 2)) for _ in range(n)))
def crescent(r=30, c='#FFE9B0'): return path(f'M{r*.35} {-r}A{r} {r} 0 1 0 {r*.35} {r}A{r*.82} {r*.82} 0 1 1 {r*.35} {-r}Z', c)
def sun(a, r=50, c=('#FFF3C4', '#FFC24A'), rays=0): return glow(a, r * 2.4, c[1], .6) + (ring(rays, r * 1.14, path(f'M{-r*.07} 0L0 {-r*.34}L{r*.07} 0Z', c[1])) if rays else '') + circ(0, 0, r, a.rad(c[0], c[1]))
def cloud(w=90, c='#fff', o=.9): return g('cloud', *(ell(x * w, y * w, r * w, r * w * .72, c) for x, y, r in ((-.28, 0, .2), (-.06, -.1, .27), (.2, -.02, .22), (.36, .05, .13), (0, .07, .42 * .8))), o=o)
def hills(w, y, amp, c, k=3, h=400, seed=0): return path(f'M0 {y}' + ''.join(f'Q{w*(i+.5)/k:.1f} {y-amp*(1 if (i+seed)%2 else .45):.1f} {w*(i+1)/k:.1f} {y}' for i in range(k)) + f'V{y+h}H0Z', c)
def paper_lamp(a, h=70, c=('#FF8A5C', '#C9321F'), cls='lamp'): return g(cls, glow(a, h * .9, c[0], .5), line(f'M0 {-h*.7}V{-h*.42}', '#5a3a22', 1.2), ell(0, 0, h * .36, h * .42, a.lin(c[1], c[0], '#FFE0A0', c[0], c[1], a=0)), *(path(f'M0 {-h*.42}Q{x*h} 0 0 {h*.42}', stroke=c[1], sw=.8, so=.6) for x in (-.5, -.25, .25, .5)), rect(-h * .12, -h * .46, h * .24, h * .08, '#6B3A14', 2), rect(-h * .12, h * .38, h * .24, h * .08, '#6B3A14', 2), line(f'M0 {h*.46}V{h*.72}', c[1], 2.4))
def fanous(a, h=90, c=('#F6D36B', '#A8701A'), glass=('#FFE9A8', '#F29A3A'), cls='lamp'):   # hanging metal lantern, top at (0,0)
    m = a.lin(c[1], c[0], c[1], a=0); w = h * .3
    return circ(0, h * .03, h * .035, 'none', stroke=c[1], sw=2) + path(f'M0 {h*.06}Q{-w*.2} {h*.16} {-w*.8} {h*.24}H{w*.8}Q{w*.2} {h*.16} 0 {h*.06}Z', m) + g(cls, at(0, h * .54, glow(a, h * .7, glass[1], .6)), path(f'M{-w*.72} {h*.26}L{-w} {h*.52}L{-w*.62} {h*.82}H{w*.62}L{w} {h*.52}L{w*.72} {h*.26}Z', a.rad(glass[0], glass[1]))) + ''.join(line(f'M{x1*w} {h*.26}L{x2*w} {h*.52}L{x3*w} {h*.82}', c[1], 1.6) for x1, x2, x3 in ((-.72, -1, -.62), (-.26, -.36, -.22), (.26, .36, .22), (.72, 1, .62))) + rect(-w * .8, h * .235, w * 1.6, h * .035, m, 2) + path(f'M{-w*.66} {h*.82}H{w*.66}L{w*.4} {h*.92}H{-w*.4}Z', m) + line(f'M0 {h*.92}V{h}', c[1], 2)
def bulbs(a, x1, y1, x2, y2, sag, n, c=('#FFE9A8', '#F2B34A')): return line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', '#4a3a34', 1.4) + garland(a, x1, y1, x2, y2, sag, n, lambda i: g('bulb', circ(0, 7, 13, a.rad((c[0], 0, .7), (c[1], 1, 0))), circ(0, 7, 4, c[0])) + rect(-1.6, 0, 3.2, 4, '#4a3a34'))

# ── ritual things ──
def coconut(a, r=16): return ell(0, 0, r * .84, r, a.rad('#B98350', '#6B3F1C', cx=.35, cy=.3, r=.8)) + ''.join(line(f'M{x*r} {-r*.8}Q{x*r*1.5} 0 {x*r} {r*.8}', '#54300F', .7, o=.6) for x in (-.5, -.2, .15, .45)) + path(f'M{-r*.3} {-r*.86}L0 {-r*1.5}L{r*.3} {-r*.86}Z', '#8A5A2C')
def kalash(a, h=90, metal=('#8A5A12', '#F6D36B', '#B8791F'), mark='swastik'):   # stands on (0,0)
    m = a.lin(metal[0], metal[1], metal[2], metal[0], a=0); w = h * .36
    o = shadow(w) + path(f'M{-w*.5} 0H{w*.5}L{w*.42} {-h*.06}C{w*1.35} {-h*.2} {w*1.1} {-h*.5} {w*.42} {-h*.54}V{-h*.6}H{-w*.42}V{-h*.54}C{-w*1.1} {-h*.5} {-w*1.35} {-h*.2} {-w*.42} {-h*.06}Z', m) + rect(-w * .6, -h * .64, w * 1.2, h * .05, m, 3)
    o = o.replace('</g>', '</g>') + ''.join(at(x * w, -h * .63, leaf(h * .3, h * .062), r=r_) for x, r_ in ((-.4, -52), (.4, 52), (-.24, -26), (.24, 26))) + at(0, -h * .78, coconut(a, h * .15)) + line(f'M{-w*.42} {-h*.57}H{w*.42}', '#C3272B', h * .035)
    if mark == 'swastik': o += at(0, -h * .28, swastik(h * .085))
    return o
def swastik(s=8, c='#B3261E', w=None): return line(f'M0 {-s}V{s}M{-s} 0H{s}M0 {-s}H{s}M{s} 0V{s}M0 {s}H{-s}M{-s} 0V{-s}', c, w or s * .26) + ''.join(circ(x * s * .5, y * s * .5, s * .13, c) for x in (-1, 1) for y in (-1, 1))   # Hindu form, arms clockwise
def conch(a, w=60): f = a.lin('#FFFDF6', '#EAD5B8', '#C9A67E'); return path(f'M{-w*.5} 0C{-w*.36} {-w*.3} {-w*.02} {-w*.36} {w*.24} {-w*.2}L{w*.5} {-w*.12}L{w*.32} {w*.04}C{w*.12} {w*.32} {-w*.24} {w*.26} {-w*.5} 0Z', f, stroke='#A67C52', sw=1) + line(f'M{-w*.1} {-w*.27}Q{-w*.02} 0 {-w*.12} {w*.23}M{w*.06} {-w*.27}Q{w*.14} {-w*.04} {w*.06} {w*.2}M{w*.2} {-w*.21}Q{w*.26} {-w*.06} {w*.2} {w*.12}', '#B98F62', 1) + path(f'M{-w*.34} {-w*.06}Q{-w*.1} {-w*.06} {w*.04} {w*.12}Q{-w*.18} {w*.16} {-w*.34} {-w*.06}Z', '#F3B7A0')
def modak(a, w=30): return shadow(w * .5) + path(f'M{-w*.5} {-w*.18}C{-w*.5} {-w*.62} {-w*.12} {-w*.72} 0 {-w*1.02}C{w*.12} {-w*.72} {w*.5} {-w*.62} {w*.5} {-w*.18}Q0 {w*.12} {-w*.5} {-w*.18}Z', a.lin('#FFFFFF', '#F6E6CB', '#D9BE93')) + line(''.join(f'M0 {-w}Q{x*w*1.1} {-w*.6} {x*w} {-w*.1}' for x in (-.38, -.2, 0, .2, .38)), '#C9A878', w * .03)
def trishul(a, h=120, c=('#8A5A12', '#F6D36B')): m = a.lin(c[0], c[1], c[0], a=0); return rect(-h * .014, -h * .7, h * .028, h * .7, m) + path(f'M0 {-h}L{h*.035} {-h*.84}L{h*.016} {-h*.68}H{-h*.016}L{-h*.035} {-h*.84}Z', m) + line(f'M{-h*.13} {-h*.93}C{-h*.17} {-h*.76} {-h*.09} {-h*.69} 0 {-h*.69}C{h*.09} {-h*.69} {h*.17} {-h*.76} {h*.13} {-h*.93}', c[1], h * .03) + ell(0, -h * .66, h * .04, h * .02, m)
def damru(a, w=36): m = a.lin('#7A3414', '#D98B45', '#7A3414', a=90); return path(f'M{-w*.5} {-w*.36}L{w*.5} {w*.36}V{-w*.36}L{-w*.5} {w*.36}Z', m) + ell(-w * .5, 0, w * .1, w * .36, '#F6E6CB', stroke='#7A3414', sw=1.4) + ell(w * .5, 0, w * .1, w * .36, '#F6E6CB', stroke='#7A3414', sw=1.4) + line(f'M0 0Q{w*.1} {w*.4} {-w*.12} {w*.52}', '#C3272B', 1.6) + circ(-w * .12, w * .54, w * .05, '#C3272B')
def flute(a, l=150): return rect(-l / 2, -l * .026, l, l * .052, a.lin('#F2C97A', '#B8792C'), l * .026) + ''.join(ell(-l * .05 + i * l * .075, 0, l * .011, l * .013, '#4a2a0c') for i in range(6)) + ell(-l * .33, 0, l * .016, l * .014, '#4a2a0c') + ''.join(rect(x * l, -l * .03, l * .025, l * .06, '#C3272B') for x in (-.46, -.2, .42))
def feather(a, h=110): o = line(f'M0 0Q{h*.05} {-h*.4} 0 {-h*.74}', '#5B7A2A', 1.6); r = a.rng; o += ''.join(line(f'M{h*.02} {-h*(.2+.02*i)}q{s*h*(.1+.004*i)} {-h*.03} {s*h*(.15+.006*i)} {-h*.13}', '#3F8F52' if i % 2 else '#8FB23A', 1.1, o=.85) for i in range(26) for s in (-1, 1)); return o + at(0, -h * .78, ell(0, 0, h * .17, h * .2, '#5FA04A') + ell(0, h * .01, h * .125, h * .15, '#C98B2A') + ell(0, h * .02, h * .09, h * .11, '#17A2A6') + path(f'M0 {h*.09}C{-h*.09} {h*.03} {-h*.06} {-h*.06} 0 {-h*.02}C{h*.06} {-h*.06} {h*.09} {h*.03} 0 {h*.09}Z', '#1B2B73'))
def matki(a, w=70, c=('#C9602E', '#7A2E12')): m = a.rad(c[0], c[1], cx=.35, cy=.3, r=.9); return path(f'M{-w*.3} {-w*.76}Q{-w*.24} {-w*.68} {-w*.34} {-w*.62}C{-w*.62} {-w*.5} {-w*.52} 0 0 0C{w*.52} 0 {w*.62} {-w*.5} {w*.34} {-w*.62}Q{w*.24} {-w*.68} {w*.3} {-w*.76}Z', m) + ell(0, -w * .76, w * .31, w * .06, '#4a1a08') + ''.join(circ(*(math.cos(t) * w * .48, -w * .36 + math.sin(t) * w * .06), w * .03, '#FFF1D0') for t in [i * math.pi / 8 for i in range(9)]) + line(f'M{-w*.5} {-w*.24}Q0 {-w*.06} {w*.5} {-w*.24}', '#FFF1D0', 1.6, dash='1 5')
def book_open(a, w=130, c='#FFF8E6', cover='#8E2A1C'): f = a.lin(c, '#E9D6B0', a=0); return path(f'M{-w*.52} {-w*.06}Q{-w*.25} {-w*.1} 0 {w*.04}Q{w*.25} {-w*.1} {w*.52} {-w*.06}V{-w*.42}H{-w*.52}Z', cover) + path(f'M0 0Q{-w*.24} {-w*.13} {-w*.49} {-w*.08}V{-w*.46}Q{-w*.24} {-w*.5} 0 {-w*.38}Z', f) + path(f'M0 0Q{w*.24} {-w*.13} {w*.49} {-w*.08}V{-w*.46}Q{w*.24} {-w*.5} 0 {-w*.38}Z', a.lin('#E9D6B0', c, a=0)) + ''.join(line(f'M{s*w*.06} {-w*(.32-.055*i)}Q{s*w*.24} {-w*(.43-.055*i)} {s*w*.43} {-w*(.4-.055*i)}', '#8a6a3c', 1.1, o=.6) for i in range(5) for s in (-1, 1))
def banana_plant(a, h=240): return rect(-h * .03, -h * .5, h * .06, h * .5, a.lin('#6F9A3E', '#C3D98A', '#5E8431', a=0), 4) + ''.join(at(0, -h * .48, path(f'M0 0C{-h*.1} {-h*.16} {-h*.09} {-h*.42} 0 {-h*.52}C{h*.09} {-h*.42} {h*.1} {-h*.16} 0 0Z', a.lin('#5FA04A', '#2F7034')) + line(f'M0 0V{-h*.5}', '#B7DB8A', 1.4), r=d, s=s) for d, s in ((-74, .85), (74, .85), (-42, .95), (42, .95), (-14, 1), (16, 1)))
def pendant_om(c='#B3261E', s=60): return f'<text x="0" y="{s*.34}" font-family="Noto Serif Devanagari,Noto Sans Devanagari,Tiro Devanagari Hindi,serif" font-size="{s}" text-anchor="middle" fill="{c}">ॐ</text>'   # inline scenes only: fonts are not available inside <img>

# ── buildings, arches, cloth ──
def cusped(w, h, n=7):   # path data of a scalloped (Mughal / temple) arch opening standing on (0,0)
    r = w / 2; top = -h + r; pts = [(-math.cos(math.pi * i / n) * r, top - math.sin(math.pi * i / n) * r * 1.12) for i in range(n + 1)]
    return f'M{-r} 0V{top:.1f}' + ''.join(f'A{r*.27:.1f} {r*.27:.1f} 0 0 1 {x:.1f} {y:.1f}' for x, y in pts[1:]) + f'V0Z'
def pointed(w, h): r = w / 2; return f'M{-r} 0V{-h*.56}C{-r} {-h*.8} {-r*.42} {-h*.88} 0 {-h}C{r*.42} {-h*.88} {r} {-h*.8} {r} {-h*.56}V0Z'
def shikhara(a, h=200, c=('#F3C98B', '#B8703A'), flag='#E8501E'):   # north Indian temple tower standing on (0,0)
    f = a.lin(c[1], c[0], c[1], a=0); w = h * .46
    o = rect(-w / 2, -h * .26, w, h * .26, f) + path(f'M{-w*.46} {-h*.26}C{-w*.44} {-h*.6} {-w*.2} {-h*.78} {-w*.1} {-h*.84}H{w*.1}C{w*.2} {-h*.78} {w*.44} {-h*.6} {w*.46} {-h*.26}Z', f)
    o += ''.join(line(f'M{-w*(.45-.055*i-.012*i*i*.5)} {-h*(.3+.075*i)}H{w*(.45-.055*i-.012*i*i*.5)}', c[1], 1.2, o=.55) for i in range(7)) + ''.join(path(f'M{x*w} {-h*.26}Q{x*w*.8} {-h*.62} {x*w*.24} {-h*.83}', 'none', stroke=c[1], sw=1, so=.5) for x in (-.3, -.12, .12, .3))
    return o + ell(0, -h * .86, w * .14, h * .022, c[1]) + path(f'M{-w*.05} {-h*.87}Q0 {-h*.93} 0 {-h*.96}Q0 {-h*.93} {w*.05} {-h*.87}Z', '#E8B04A') + line(f'M0 {-h*.95}V{-h*1.12}', '#7A4C0E', 1.6) + g('flag', path(f'M0 {-h*1.12}L{h*.15} {-h*1.08}L0 {-h*1.03}Z', flag)) + path(pointed(w * .34, h * .2), '#5B2508') + rect(-w * .6, -h * .02, w * 1.2, h * .02, c[1])
def mosque(a, w=300, c='#1E4D45', gold='#E8C36A'):   # skyline standing on (0,0)
    def dome(x, r, y): return at(x, y, path(f'M{-r} 0C{-r*1.25} {-r*.7} {-r*.4} {-r*1.15} 0 {-r*1.7}C{r*.4} {-r*1.15} {r*1.25} {-r*.7} {r} 0Z', c) + line(f'M0 {-r*1.66}V{-r*1.98}', gold, 1.8) + at(0, -r * 2.1, crescent(r * .13, gold), r=-20))
    def minar(x): return rect(x - w * .018, -w * .62, w * .036, w * .62, c) + rect(x - w * .03, -w * .5, w * .06, w * .02, c) + rect(x - w * .03, -w * .3, w * .06, w * .02, c) + dome(x, w * .026, -w * .62)
    return minar(-w * .46) + minar(w * .46) + rect(-w * .36, -w * .22, w * .72, w * .22, c) + dome(0, w * .15, -w * .22) + dome(-w * .25, w * .08, -w * .22) + dome(w * .25, w * .08, -w * .22) + ''.join(at(x * w, 0, path(pointed(w * .08, w * .15), gold, o=.8)) for x in (-.25, -.125, .125, .25)) + path(pointed(w * .12, w * .19), gold)
def church(a, h=200, c=('#FBF7EF', '#D5CBBB'), roof='#7C8FA6'): f = a.lin(c[0], c[1], a=0); return rect(-h * .1, -h * .62, h * .2, h * .62, f) + path(f'M{-h*.12} {-h*.62}L0 {-h*.9}L{h*.12} {-h*.62}Z', roof) + line(f'M0 {-h*.9}V{-h*1.02}M{-h*.03} {-h*.98}H{h*.03}', '#A8803A', 2.4) + ''.join(path(f'M{s*h*.1} 0V{-h*.34}L{s*h*.36} {-h*.26}V0Z', f) + path(f'M{s*h*.09} {-h*.34}L{s*h*.39} {-h*.25}L{s*h*.36} {-h*.22}L{s*h*.1} {-h*.3}Z', roof) + at(s * h * .22, -h * .05, path(pointed(h * .06, h * .15), '#6E8FB0')) for s in (-1, 1)) + path(pointed(h * .1, h * .19), '#8A5A33') + circ(0, -h * .42, h * .045, '#6E8FB0', stroke='#A8803A', sw=1.2)
def skyline(a, w=400, y=0, c='#33415C', lit='#FFD98A', n=9, hmax=170):
    r = a.rng; o = ''; x = 0
    while x < w:
        bw, bh = r.uniform(28, 58), r.uniform(hmax * .4, hmax); o += rect(x, y - bh, bw, bh + 2, c) + (rect(x + bw * .4, y - bh - 12, bw * .2, 12, c) if r.random() > .6 else '')
        o += ''.join(rect(x + 6 + i * 9, y - bh + 9 + j * 13, 4.4, 6.5, lit, o=round(r.uniform(.35, 1), 2)) for i in range(int((bw - 8) / 9)) for j in range(int((bh - 14) / 13)) if r.random() > .45); x += bw + r.choice((0, 0, 3))
    return o
def tree(a, h=110, c=('#5E9A4C', '#2F6B36'), trunk='#6B4423'): r = a.rng; return path(f'M{-h*.05} 0Q{-h*.02} {-h*.3} {-h*.03} {-h*.5}H{h*.03}Q{h*.02} {-h*.3} {h*.06} 0Z', trunk) + ''.join(circ(x * h, y * h, q * h, c[k % 2]) for k, (x, y, q) in enumerate(((0, -.5, .24), (-.2, -.55, .19), (.2, -.56, .19), (-.1, -.74, .2), (.12, -.75, .19), (0, -.62, .22)))) + ''.join(circ(r.uniform(-.28, .28) * h, r.uniform(-.88, -.45) * h, h * .02, '#A9CF7E', o=.6) for _ in range(12))
def palm(a, h=180, c=('#4E9A5A', '#256B3E')): return path(f'M{-h*.03} 0Q{h*.05} {-h*.45} {h*.03} {-h*.9}L{h*.07} {-h*.9}Q{h*.1} {-h*.45} {h*.03} 0Z', a.lin('#8A6038', '#5B3A1C', a=0)) + ''.join(at(h * .05, -h * .9, path(f'M0 0Q{s*h*.2} {-h*q} {s*h*.42} {h*e}Q{s*h*.2} {-h*(q-.09)} 0 0Z', c[k % 2])) for k, (s, q, e) in enumerate(((-1, .22, .02), (1, .22, .02), (-1, .12, .16), (1, .12, .16), (-1, .32, -.12), (1, .32, -.12)))) + ''.join(circ(h * (.03 + .03 * i), -h * .88, h * .024, '#7A4C1E') for i in range(3))
def curtain(a, w=200, h=700, c=('#8E1B2E', '#D4384F', '#5A0F1C'), folds=6, hem='#E8B04A'):   # from (0,0) to the right and down
    f = a.lin(c[2], c[1], c[0], c[2], a=0); fw = w / folds; return ''.join(rect(i * fw, 0, fw + .6, h, f) for i in range(folds)) + ''.join(path(f'M{i*fw} {h}q{fw/2} 14 {fw} 0V{h-14}H{i*fw}Z', hem) for i in range(folds))
def bunting(a, w=400, y=0, sag=22, n=11, cs=('#E4572E', '#F3A712', '#2A9D8F', '#5B5EA6', '#E84A7F')): return line(f'M0 {y}Q{w/2} {y+sag*2} {w} {y}', '#6b5a52', 1.4) + ''.join(at(w * (i + .5) / n, y + sag * 4 * ((i + .5) / n) * (1 - (i + .5) / n), path(f'M{-w/n*.42} 0H{w/n*.42}L0 {w/n*.95}Z', cs[i % len(cs)]), r=(1 - 2 * (i + .5) / n) * sag * .45) for i in range(n))

# ── parties, school, work ──
def balloon(a, r=26, c=('#FF8FA3', '#D6284B'), string=70): return line(f'M0 {r*1.2}q6 {string*.3} 0 {string*.6}t2 {string*.4}', '#8a7a78', 1) + path(f'M0 {r*1.22}C{-r*.6} {r*.9} {-r} {r*.4} {-r} {-r*.1}A{r} {r*1.04} 0 0 1 {r} {-r*.1}C{r} {r*.4} {r*.6} {r*.9} 0 {r*1.22}Z', a.rad(c[0], c[1], cx=.35, cy=.28, r=.85)) + path(f'M{-r*.12} {r*1.32}L0 {r*1.16}L{r*.12} {r*1.32}Z', c[1]) + ell(-r * .4, -r * .5, r * .13, r * .24, '#fff', o=.55, t=f'rotate(28 {R(-r*.4)} {R(-r*.5)})')
def confetti(a, n=50, w=400, h=300, cs=('#E4572E', '#F3A712', '#2A9D8F', '#5B5EA6', '#E84A7F'), cls='confetti'): r = a.rng; return g(cls, *(at(r.uniform(0, w), r.uniform(0, h), r.choice((lambda c: rect(-3, -1.6, 6, 3.2, c), lambda c: circ(0, 0, 2.2, c), lambda c: line('M-5 0q2.5-4 5 0t5 0', c, 1.8)))(r.choice(cs)), r=r.randint(0, 180)) for _ in range(n)))
def candle(a, h=40, c=('#FF9DB5', '#fff'), lit=True): return rect(-h * .08, -h, h * .16, h, c[0], 2) + ''.join(path(f'M{-h*.08} {-h*(.2+.24*i)}L{h*.08} {-h*(.32+.24*i)}V{-h*(.24+.24*i)}L{-h*.08} {-h*(.12+.24*i)}Z', c[1]) for i in range(3)) + (g('flame', at(0, -h - 2, glow(a, h * .6) + flame(h * .4))) if lit else line(f'M0 {-h}v-5', '#4a3a34', 1.4))
def cake(a, w=150, cs=('#FBE3D0', '#F6A6B2', '#FFF6EC'), tiers=2, plate='#E9DCCB'):   # stands on (0,0); top centre is (0, cake_top(w, tiers))
    o = ell(0, 0, w * .62, w * .06, plate); y = 0
    for t in range(tiers): tw, th = w * (1 - .3 * t), w * .34; o += rect(-tw / 2, y - th, tw, th, a.lin(cs[0], '#fff', cs[0], a=0), 6) + path(f'M{-tw/2} {y-th+2}' + ''.join(f'q{tw/16} {th*(.34 if i%2 else .2)} {tw/8} 0' for i in range(8)) + f'V{y-th}Q0 {y-th-8} {-tw/2} {y-th}Z', cs[1]) + ell(0, y - th, tw / 2, w * .035, cs[2]) + ''.join(circ(-tw / 2 + tw * (i + .5) / 9, y - 3, w * .02, cs[1]) for i in range(9)); y -= th
    return o
def cake_top(w, tiers=2): return -w * .34 * tiers
def gift(a, w=60, c=('#E4572E', '#B23A18'), rib='#FFE3A0'): return rect(-w / 2, -w * .72, w, w * .72, a.lin(c[0], c[1], a=20), 3) + rect(-w * .55, -w * .82, w * 1.1, w * .18, c[0], 3) + rect(-w * .08, -w * .82, w * .16, w * .82, rib) + ''.join(path(f'M0 {-w*.82}C{s*w*.1} {-w*1.16} {s*w*.46} {-w*1.12} {s*w*.34} {-w*.9}Q{s*w*.2} {-w*.8} 0 {-w*.82}Z', rib, stroke='#D9A94A', sw=1) for s in (-1, 1)) + circ(0, -w * .84, w * .06, '#D9A94A')
def trophy(a, h=110, c=('#8A5A12', '#FCE28A', '#C98B22')): m = a.lin(c[0], c[1], c[2], c[0], a=0); return rect(-h * .24, -h * .12, h * .48, h * .12, '#3b2a24', 3) + rect(-h * .15, -h * .18, h * .3, h * .07, m, 2) + path(f'M{-h*.03} {-h*.17}L{-h*.05} {-h*.4}H{h*.05}L{h*.03} {-h*.17}Z', m) + ''.join(line(f'M{s*h*.25} {-h*.88}C{s*h*.48} {-h*.9} {s*h*.44} {-h*.54} {s*h*.16} {-h*.52}', c[2], h * .04) for s in (-1, 1)) + path(f'M{-h*.28} {-h}H{h*.28}C{h*.28} {-h*.6} {h*.16} {-h*.42} 0 {-h*.38}C{-h*.16} {-h*.42} {-h*.28} {-h*.6} {-h*.28} {-h}Z', m) + ell(0, -h, h * .28, h * .035, c[0]) + at(0, -h * .72, star5(h * .1, '#fff', .8))
def star5(r, c, o=1): return path('M' + 'L'.join('%.1f %.1f' % pt(r if i % 2 == 0 else r * .42, -90 + i * 36) for i in range(10)) + 'Z', c, o=o)
def medal(a, r=26, c=('#FCE28A', '#C98B22'), rib=('#C3272B', '#fff')): return path(f'M{-r*.7} {-r*2.6}L{-r*.1} {-r*.7}H{r*.5}L0 {-r*2.6}Z', rib[0]) + path(f'M{r*.7} {-r*2.6}L{r*.1} {-r*.7}H{-r*.5}L0 {-r*2.6}Z', rib[0]) + line(f'M{-r*.35} {-r*2.6}L{r*.2} {-r*.7}M{r*.35} {-r*2.6}L{-r*.2} {-r*.7}', rib[1], r * .12) + circ(0, 0, r, a.lin(c[0], c[1])) + circ(0, 0, r * .78, 'none', stroke='#fff', sw=1.4, so=.7) + star5(r * .5, '#fff', .9)
def gradcap(a, w=120, c=('#2A3350', '#141A2E'), tas='#F2B632'): return path(f'M{-w*.26} {-w*.04}V{w*.16}Q0 {w*.3} {w*.26} {w*.16}V{-w*.04}Z', c[1]) + path(f'M0 {-w*.24}L{w*.54} {-w*.02}L0 {w*.2}L{-w*.54} {-w*.02}Z', a.lin(c[0], c[1], a=30)) + g('tassel', line(f'M0 {-w*.02}L{w*.4} {w*.05}V{w*.28}', tas, 2.4), circ(0, -w * .02, w * .025, tas), path(f'M{w*.4} {w*.26}L{w*.35} {w*.44}H{w*.45}Z', tas))
def pencil(a, l=130, c=('#F3B21A', '#D18E0C')): return rect(-l * .06, -l * .8, l * .12, l * .7, a.lin(c[0], '#FFD767', c[1], a=0)) + path(f'M{-l*.06} {-l*.1}L0 0L{l*.06} {-l*.1}Z', '#F2D3A8') + path(f'M{-l*.018} {-l*.03}L0 0L{l*.018} {-l*.03}Z', '#33302E') + rect(-l * .06, -l * .85, l * .12, l * .06, '#B9BEC6') + rect(-l * .06, -l * .94, l * .12, l * .1, '#F08A9B', 4)
def mic(a, h=150): return rect(-h * .05, -h * .62, h * .1, h * .62, a.lin('#2b2b33', '#6b6b78', '#1a1a20', a=0), 5) + circ(0, -h * .74, h * .15, a.rad('#E9E9F2', '#6b6b78', cx=.35, cy=.3)) + ''.join(line(f'M{-h*.14} {-h*.74+y*h}H{h*.14}M{y*h} {-h*.88}V{-h*.6}', '#3b3b46', 1, o=.6) for y in (-.08, -.03, .03, .08)) + rect(-h * .1, -h * .63, h * .2, h * .04, '#C9C9D6', 2)
def glass(a, h=100, wine='#C98B22', kind='flute'): b = h * .11 if kind == 'flute' else h * .24; return ell(0, 0, h * .17, h * .025, '#fff', o=.75) + line(f'M0 0V{-h*.44}', '#fff', 2.2, o=.8) + path(f'M{-b} {-h}C{-b} {-h*.6} {-b*.6} {-h*.46} 0 {-h*.44}C{b*.6} {-h*.46} {b} {-h*.6} {b} {-h}Z', '#fff', o=.32) + path(f'M{-b*.96} {-h*.84}C{-b*.9} {-h*.6} {-b*.55} {-h*.48} 0 {-h*.46}C{b*.55} {-h*.48} {b*.9} {-h*.6} {b*.96} {-h*.84}Z', wine, o=.9) + line(f'M{-b*.65} {-h*.92}Q{-b*.7} {-h*.7} {-b*.4} {-h*.58}', '#fff', 1.6, o=.8)
def spotlight(a, l=420, spread=60, c='#FFF3C4', o=.5): return path(f'M-8 0L{-spread} {l}H{spread}L8 0Z', a.lin((c, 0, o), (c, 1, 0)))
def dhol(a, w=90): return path(f'M{-w*.5} {-w*.26}Q0 {-w*.4} {w*.5} {-w*.26}V{w*.26}Q0 {w*.4} {-w*.5} {w*.26}Z', a.lin('#F2933A', '#A8431A')) + ''.join(line(f'M{-w*.5+w*i/6} {-w*(.28+.05*(1-abs(i-3)/3))}L{-w*.5+w*(i+.5)/6} {w*.32}L{-w*.5+w*(i+1)/6} {-w*(.28+.05*(1-abs(i-2)/3))}', '#FFF1D0', 1.4) for i in range(6)) + ''.join(ell(s * w * .5, 0, w * .09, w * .27, '#F8EBD3', stroke='#7A2E12', sw=2.4) for s in (-1, 1)) + ell(-w * .5, 0, w * .035, w * .11, '#3b2a24')
def kite(a, w=80, c=('#E4572E', '#F3A712')): return path(f'M0 {-w*.6}L{w*.5} 0L0 {w*.55}L{-w*.5} 0Z', c[0]) + path(f'M0 {-w*.6}L{w*.5} 0H{-w*.5}Z', c[1]) + line(f'M0 {-w*.6}V{w*.55}M{-w*.5} 0Q0 {-w*.34} {w*.5} 0', '#5a3a22', 1.4) + path(f'M0 {w*.55}L{-w*.12} {w*.76}H{w*.12}Z', c[1])

# ── pattern ──
def mandala(a, r=100, cs=('#C3272B', '#F2A71B', '#2F7034', '#fff')):
    return circ(0, 0, r, cs[0]) + ring(24, r * .8, petal(r * .2, r * .09, cs[3])) + circ(0, 0, r * .8, cs[1]) + ring(16, r * .52, petal(r * .27, r * .1, cs[0])) + circ(0, 0, r * .52, cs[2]) + ring(12, r * .28, petal(r * .22, r * .09, cs[3])) + circ(0, 0, r * .28, cs[1]) + ring(8, 0, petal(r * .25, r * .07, cs[0])) + circ(0, 0, r * .06, cs[3])
def jaali(a, s=36, c='#fff', w=1.4): return a.tile(s, s, line(f'M{s/2} 0L{s} {s/2}L{s/2} {s}L0 {s/2}Z', c, w) + circ(s / 2, s / 2, s * .16, 'none', stroke=c, sw=w) + ''.join(circ(x, y, s * .16, 'none', stroke=c, sw=w) for x in (0, s) for y in (0, s)))
def star8(r, c, **k): return path('M' + 'L'.join('%.1f %.1f' % pt(r if i % 2 == 0 else r * .765, i * 22.5) for i in range(16)) + 'Z', c, **k)
def ganesh(a, h=150, c=('#F6D36B', '#B8791F'), ink='#7A2E12', cloth='#C3272B'):
    """Ganpati, seated, front view: crown, broad ears, trunk curving to HIS RIGHT (dakshinavarti, which many homes avoid): for a home murti use bappa() in d_ganesh_chaturthi.py, trunk to his left,
    one tusk whole and one broken, four hands (ankush, pasha, modak, abhaya). Stands on (0,0). Keep it whole, upright and unobstructed."""
    f = a.lin(c[0], c[1]); L = dict(stroke=ink, sw=h * .009, join='round'); H = h / 100
    P = lambda d, fill=f, **k: at(0, 0, path(d, fill, **{**dict(stroke=ink, sw=.9, join='round'), **k}), s=H)
    o = at(0, 0, ell(0, -64, 40, 40, a.rad(('#FFE9A8', 0, .9), ('#FFC24A', .7, .5), ('#FFC24A', 1, 0))), s=H)
    o += P('M-13-46C-30-48-40-56-39-66C-38-72-30-70-29-64C-29-58-22-56-12-55Z') + P('M13-46C30-48 40-56 39-66C38-72 30-70 29-64C29-58 22-56 12-55Z')            # upper arms
    o += at(0, 0, line('M-34-70V-88M-34-88q-7 0-7 6', ink, 1.8) + ell(35, -77, 4.5, 6.5, 'none', stroke=ink, sw=1.8), s=H)                                           # ankush, pasha
    o += P('M-34 0C-44-2-44-14-30-17C-16-20 16-20 30-17C44-14 44-2 34 0Z', cloth) + P('M-30-4C-14-14 14-14 30-4C16 2-16 2-30-4Z', a.lin('#F2A71B', '#C9560C'))      # folded legs
    o += P('M-21-44C-29-34-28-14 0-12C28-14 29-34 21-44Z') + at(0, 0, line('M-20-22Q0-14 20-22', cloth, 2.4) + line('M12-46Q6-26-16-24', '#fff', 1.4), s=H)            # belly, sacred thread
    o += P('M-20-44C-34-40-38-30-30-25C-25-22-21-27-22-31C-22-35-18-37-14-38Z') + P('M20-44C34-40 38-32 33-26L31-34C28-38 22-37 16-39Z') + P('M28.6-27C27.6-31 28-33 28-35.5V-41.4q1-1 1.9 0V-37V-43q1-1.1 2 0V-37V-43.2q1-1.1 2 0V-37V-41.6q1-1 1.9 0V-34.4Q37.6-36.6 38.6-35.4Q37.6-30 34.6-27Q31.6-25 28.6-27Z') + at(0, 0, circ(32, -31.6, 1.3, cloth), s=H)   # lower arms, raised palm (abhaya)
    o += at(-27 * H, -28 * H, modak(a, h * .1))
    o += P('M-13-72C-30-84-42-76-38-62C-36-52-24-46-13-54Z') + P('M13-72C30-84 42-76 38-62C36-52 24-46 13-54Z') + P('M-17-70C-29-77-36-71-33-62C-31-56-23-53-16-57Z', '#F29A8A', sw=.4) + P('M17-70C29-77 36-71 33-62C31-56 23-53 16-57Z', '#F29A8A', sw=.4)   # ears
    o += P('M-16-66C-18-80 18-80 16-66C16-58 10-54 7-50C7-42 2-33-7-32C-15-31-19-36-17-40C-15-43-11-42-11-39C-7-38-5-43-6-50C-10-54-16-58-16-66Z') # head and trunk
    o += at(0, 0, ''.join(line(f'M{x1} {y1}Q{(x1+x2)/2} {y1+2} {x2} {y2}', ink, .6, o=.7) for x1, y1, x2, y2 in ((-6, -50, 7, -50), (-6, -46, 6, -46), (-7, -42, 4, -41), (-9, -39, 0, -36))) + path('M8-52Q14-50 16-45Q10-46 7-49Z', '#FFFDF2', stroke=ink, sw=.5) + path('M-8-52L-12-50L-8-49Z', '#FFFDF2', stroke=ink, sw=.5), s=H)
    o += at(0, 0, ''.join(path(f'M{s*4.5}-64Q{s*9}-67.5 {s*12.5}-63.5Q{s*8.5}-61.5 {s*4.5}-64Z', '#fff', stroke=ink, sw=.6) + circ(s * 8.4, -64.2, 1.5, ink) + line(f'M{s*4}-67.5Q{s*9}-71 {s*13}-67', ink, .8) for s in (-1, 1)) + line('M-4-72.5Q0-71 4-72.5M-3.4-70.4Q0-69 3.4-70.4', '#fff', 1) + ell(0, -69.5, 1.3, 2.6, cloth), s=H)
    o += P('M-16-74C-15-80-12-82-11-88C-8-86-7-90-5-96Q0-101 0-105Q0-101 5-96C7-90 8-86 11-88C12-82 15-80 16-74Q0-80-16-74Z', a.lin('#FCE28A', '#C98B22')) + at(0, 0, circ(0, -84, 2.8, cloth, stroke=ink, sw=.5) + ''.join(circ(x, -78 + abs(x) * .16, 1.1, '#2F7034' if x % 2 else cloth) for x in (-12, -8, -4, 4, 8, 12)) + line('M-19-45Q0-12 19-45', '#F08A14', 2.8, dash='.2 3.1'), s=H)
    return o

if __name__ == '__main__':
    a = Art(1000, 1080); a.add(rect(0, 0, 1000, 1080, '#EFE6D8')); items = [marigold(a, 34), rose(a, 34), at(0, 30, lotus(a, 70)), lotus_top(a, 40), jasmine(a, 30), hibiscus(a, 40), at(0, 45, sprig(a, 90)), at(0, 20, diya(a, 70)), at(0, 50, lamp_samai(a, 100)), at(0, -40, bell(a, 80)), crescent(30, '#B8791F'), sun(a, 26, rays=14), cloud(90), paper_lamp(a, 60), at(0, -50, fanous(a, 100)), coconut(a, 26), at(0, 45, kalash(a, 95)), conch(a, 80), at(0, 30, modak(a, 60)), at(0, 50, trishul(a, 100)), damru(a, 70), flute(a, 95), at(0, 48, feather(a, 100)), at(0, 36, matki(a, 80)), at(0, 20, book_open(a, 95)), at(0, 50, banana_plant(a, 100)), at(0, 48, shikhara(a, 90)), at(0, 30, mosque(a, 95)), at(0, 45, church(a, 95)), at(0, 45, tree(a, 100)), at(0, 45, palm(a, 95)), balloon(a, 28, string=30), at(0, 40, candle(a, 70)), at(0, 35, cake(a, 80)), at(0, 36, gift(a, 66)), at(0, 45, trophy(a, 95)), at(0, 20, medal(a, 24)), gradcap(a, 90), at(0, 48, pencil(a, 100)), at(0, 48, mic(a, 100)), at(0, 45, glass(a, 95)), dhol(a, 84), kite(a, 70), mandala(a, 46), at(0, 46, path(cusped(70, 92), '#8E2A1C')), at(0, 46, path(pointed(66, 92), '#1E4D45')), star8(36, '#B8791F'), swastik(24), at(0, 48, ganesh(a, 92)), ganesh and at(0, 46, paper_lamp(a, 40))]
    for i, x in enumerate(items): a.add(at(50 + i % 10 * 100, 55 + i // 10 * 110, x))
    a.add(at(120, 1040, ganesh(a, 380)), at(330, 620, toran(a, 640)), at(330, 700, bunting(a, 300)), bulbs(a, 660, 700, 980, 700, 16, 9), at(560, 1040, mosque(a, 330)), at(880, 1040, shikhara(a, 260))); a.save(sys.argv[1])
