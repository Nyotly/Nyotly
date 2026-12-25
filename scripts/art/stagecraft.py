"""Extra pieces for full cover scenes (used with kit.py): light, cloth, brass, walls, and placing an existing drawing inside a new one."""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
T = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/')
_n = [0]
def embed(slug, name, x, y, w):   # one of a design's own drawings placed inside a larger scene (ids made unique)
    s = open(f'{T}{slug}/assets/{name}', encoding='utf-8').read(); _n[0] += 1; p = f'e{_n[0]}_'
    vb = re.search(r'viewBox=["\']([^"\']+)', s)[1]; vx, vy, vw, vh = map(float, vb.replace(',', ' ').split()); b = re.sub(r'^.*?<svg[^>]*>', '', s, count=1, flags=re.S).rsplit('</svg>', 1)[0]
    b = re.sub(r'\bid=(["\'])', lambda m: f'id={m[1]}{p}', b); b = re.sub(r'url\((["\']?)#', lambda m: f'url({m[1]}#{p}', b); b = re.sub(r'href=(["\'])#', lambda m: f'href={m[1]}#{p}', b)
    k = w / vw; return f'<g transform="translate({x-vx*k:.2f} {y-vy*k:.2f}) scale({k:.4f})">{b}</g>'
def fade(a, y, h, c, w=400): return rect(0, y, w, h, a.lin((c, 0, 0), (c, .82, 1), (c, 1, 1)))   # melts the foot of a picture into the page
def bokeh(a, n, w, h, cs, r0=6, r1=26, y0=0, o=.35, seed=3):
    r = random.Random(seed); return ''.join(circ(r.uniform(0, w), y0 + r.uniform(0, h), r.uniform(r0, r1), a.rad((c, 0, o), (c, .75, o * .7), (c, 1, 0))) for c in [r.choice(cs) for _ in range(n)])
def petals(n, w, y0, y1, cs, seed=5, s=1): r = random.Random(seed); return ''.join(at(r.uniform(0, w), r.uniform(y0, y1), path('M0 0C5 -5 12 -4 14 1C9 5 4 4 0 0Z', r.choice(cs)), s=round(s * r.uniform(.6, 1.2), 2), r=round(r.uniform(0, 360))) for _ in range(n))
def swag(a, x1, y1, x2, y2, sag, n, r=9, cs=None, mix=None):   # a thick flower rope hung between two points
    m = marigold(a, r, *( [cs] if cs else [])); k = mix or marigold(a, r * .9, ('#FFE27A', '#F6B21A', '#D98A0C')); return garland(a, x1, y1, x2, y2, sag, n, lambda i: m if i % 3 else k)
def strings(a, xs, y, ls, step=13, r=7.5, tip=True, cs=(('#FFC83A', '#F08A14', '#C9560C'), ('#FFE27A', '#F6B21A', '#D98A0C'))):
    m = [marigold(a, r, c) for c in cs]; o = ''
    for k, (x, l) in enumerate(zip(xs, ls)): o += line(f'M{x} {y}V{y+l}', '#7A4A1C', 1) + ''.join(at(x, y + i * step, m[(i + k) % len(m)]) for i in range(int(l / step))) + (at(x, y + l, a.sym(leaf(-16, 4.5))) if tip else '')
    return o
def drape(a, x, y, w, h, cs, folds=7, sway=0, hem=None):   # hanging cloth with soft folds, gathered at the top
    f = a.lin(cs[2], cs[1], cs[0], cs[2], a=0); fw = w / folds; o = ''
    for i in range(folds): x0, x1 = x + i * fw * .8 + w * .1, x + i * fw + sway; o += path(f'M{x0:.1f} {y}C{x0:.1f} {y+h*.4:.1f} {x1:.1f} {y+h*.6:.1f} {x1:.1f} {y+h}q{fw/2:.1f} {fw*.3:.1f} {fw+1:.1f} 0C{x1+fw:.1f} {y+h*.6:.1f} {x0+fw*.8+1:.1f} {y+h*.4:.1f} {x0+fw*.8+1:.1f} {y}Z', f) + (line(f'M{x1:.1f} {y+h-5}q{fw/2:.1f} {fw*.3:.1f} {fw:.1f} 0', hem, 4) if hem else '')
    return o
def brass(a, a_=0): return a.lin('#6B430C', '#C08A2A', '#FCE9A2', '#D9A63A', '#7A4C0E', a=a_)
def bowl(a, w, h=None, f=None, inner='#6B430C'):   # open bowl, its rim centred on (0,0)
    h = h or w * .42; f = f or brass(a); return shadow(w * .3).replace('cy="0"', f'cy="{h*1.04:.1f}"') + path(f'M{-w*.2} {h}H{w*.2}L{w*.16} {h*.88}C{w*.42} {h*.8} {w*.5} {h*.4} {w*.5} 0H{-w*.5}C{-w*.5} {h*.4} {-w*.42} {h*.8} {-w*.16} {h*.88}Z', f) + ell(0, 0, w * .5, w * .13, a.lin('#FCE9A2', '#A8701A', a=0)) + ell(0, w * .012, w * .455, w * .108, inner)
def bricks(a, w, h, c='#B4552E', m='#7E3218', bw=34, bh=14): return a.tile(bw, bh * 2, rect(0, 0, bw, bh * 2, m) + rect(1, 1, bw - 2, bh - 2, c, 1.5) + rect(-bw / 2 + 1, bh + 1, bw - 2, bh - 2, c, 1.5) + rect(bw / 2 + 1, bh + 1, bw - 2, bh - 2, c, 1.5) + rect(1, 1, bw - 2, 3, '#fff', 1, o=.12))
def fire(a, h, seed=2):   # a full fire, base centre at (0,0)
    r = random.Random(seed); L = lambda hh, w, f, lean=0: path(f'M{-w*.5:.1f} 0C{-w*.75:.1f} {-hh*.32:.1f} {-w*.12+lean:.1f} {-hh*.45:.1f} {-w*.18+lean:.1f} {-hh*.72:.1f}C{-w*.02+lean:.1f} {-hh*.66:.1f} {w*.06+lean:.1f} {-hh*.86:.1f} {lean:.1f} {-hh:.1f}C{w*.34+lean:.1f} {-hh*.8:.1f} {w*.2+lean:.1f} {-hh*.55:.1f} {w*.4:.1f} {-hh*.42:.1f}C{w*.42:.1f} {-hh*.52:.1f} {w*.5:.1f} {-hh*.56:.1f} {w*.46:.1f} {-hh*.62:.1f}C{w*.74:.1f} {-hh*.34:.1f} {w*.6:.1f} {-hh*.1:.1f} {w*.5:.1f} 0Z', f)
    o = at(0, -h * .4, glow(a, h * 1.25, '#FF9A3A', .8))
    for hh, w, cs, x, s, ln in ((1, .62, ('#D9341A', '#F2701E'), 0, 1, 0), (.72, .4, ('#E8501E', '#FF9A2E'), -.2, 1, -6), (.66, .4, ('#E8501E', '#FF9A2E'), .2, -1, -4), (.74, .42, ('#F98A1E', '#FFC23D'), 0, -1, 3), (.46, .26, ('#FFD65A', '#FFF6C8'), -.03, 1, 0)): o += at(x * h, 0, L(h * hh, h * w, a.lin(cs[1], cs[0], a=90), ln), sx=s)
    return o + ''.join(circ(r.uniform(-.5, .5) * h, -h * r.uniform(.7, 1.7), r.uniform(.8, 2.4), r.choice(('#FFD27A', '#FF9A3A', '#FFF1B8')), o=round(r.uniform(.4, 1), 2)) for _ in range(34))
def pillar(a, h, w=26, cs=('#D9B98A', '#FFF6E2', '#B98F5A'), band=None):   # carved pillar standing on (0,0)
    f = a.lin(cs[2], cs[1], cs[0], cs[2], a=0); b = band or f; o = rect(-w * .5, -h, w, h, f)
    return o + rect(-w * .8, -w * .55, w * 1.6, w * .55, b, 2) + rect(-w * .65, -w * .95, w * 1.3, w * .42, b, 2) + rect(-w * .8, -h, w * 1.6, w * .4, b, 2) + rect(-w * .65, -h + w * .4, w * 1.3, w * .32, b, 2) + ring_band(a, w, -h * .5, b) + ''.join(line(f'M{x*w} {-h+w}V{-w}', cs[2], .8, o=.5) for x in (-.25, 0, .25))
def ring_band(a, w, y, f): return rect(-w * .62, y - w * .2, w * 1.24, w * .4, f, 3) + ''.join(circ(x * w, y, w * .07, '#fff', o=.6) for x in (-.36, 0, .36))
def window(a, w, h, glass, frame='#fff', bars=(2, 3)): return rect(-w / 2 - 6, -h - 6, w + 12, h + 12, frame, 3) + rect(-w / 2, -h, w, h, glass) + ''.join(rect(-w / 2 + w * i / bars[0] - 2, -h, 4, h, frame) for i in range(1, bars[0])) + ''.join(rect(-w / 2, -h + h * j / bars[1] - 2, w, 4, frame) for j in range(1, bars[1]))
def pot_plant(a, h=90, pot=('#D9794A', '#8E3F1C'), c=('#5BA64E', '#256B36'), n=9, seed=1): r = random.Random(seed); return ''.join(at(0, -h * .32, leaf(h * r.uniform(.5, .78), h * .1, *c), r=-74 + 148 * i / (n - 1) + r.uniform(-6, 6)) for i in range(n)) + shadow(h * .24) + path(f'M{-h*.2} {-h*.34}H{h*.2}L{h*.14} 0H{-h*.14}Z', a.lin(pot[1], pot[0], pot[1], a=0)) + rect(-h * .23, -h * .38, h * .46, h * .08, a.lin(pot[1], pot[0], pot[1], a=0), 2)
def rangoli(a, r, cs, sq=.3):   # flat on the floor, seen at an angle
    return f'<g transform="scale(1 {sq})">' + circ(0, 0, r, cs[0]) + ring(20, r * .82, petal(r * .24, r * .1, cs[1])) + circ(0, 0, r * .78, cs[2]) + ring(14, r * .5, petal(r * .28, r * .11, cs[3])) + circ(0, 0, r * .46, cs[1]) + ring(10, r * .2, petal(r * .24, r * .09, cs[0])) + circ(0, 0, r * .16, cs[3]) + ring(28, r * 1.08, circ(0, 0, r * .035, cs[1])) + '</g>'
def out(slug, name, a): d = f'{T}{slug}/assets/'; os.makedirs(d, exist_ok=True); a.save(d + name)
