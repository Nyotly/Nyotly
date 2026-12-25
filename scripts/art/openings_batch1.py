"""Openings for batch 1, built from the pieces of each design's own cover: the guest first sees the scene waiting (unlit, undressed, empty),
one touch completes it, and it melts into the cover, which is the same picture. Parts that move carry classes; each theme.css moves them.
    python3 scripts/art/openings_batch1.py [name …]   writes assets/scene.svg (400 x 820) for openings/scene.js"""
import os, re, sys; sys.path.insert(0, os.path.dirname(__file__)); import kit, stagecraft, upgrade_batch1 as U; from stagecraft import *
class Cap(Art):   # remembers each add(), so a cover can be taken apart
    def __init__(s, *a, **k): super().__init__(*a, **k); s.calls = []; s.count = {}
    def add(s, *x): s.calls.append(list(x)); s.body += x; return s
    def num(s, c): s.count[c] = s.count.get(c, -1) + 1; return s.count[c]
last = {}
def wrap(name, cls, numbered=True):   # every use of this helper inside a cover becomes a moving part
    f = getattr(U, name)
    def w(*p, **k):
        o = f(*p, **k); a = p[0] if p and isinstance(p[0], Cap) else None
        return f'<g class="{cls}"' + (f' style="--n:{a.num(cls)}"' if a and numbered else '') + f'>{o}</g>'
    setattr(U, name, w); return f
def take(fn, wraps=(), i=0):
    arts, old = [], {n: wrap(n, c) for n, c in wraps}; UA, UO = U.Art, U.out
    U.Art, U.out = Cap, lambda slug, name, a: arts.append((slug, name, a))
    try: fn()
    finally:
        U.Art, U.out = UA, UO
        for n, f in old.items(): setattr(U, n, f)
    return arts[i][2]
def part(cls, *x, n=None, o=False): return f'<g class="{cls}"' + (f' style="--n:{n}"' if n is not None else '') + (' data-o="svg"' if o else '') + '>' + ''.join(x) + '</g>'
def each(cls, xs): return ''.join(part(cls, x, n=i) for i, x in enumerate(xs))
J = ''.join
def flat(cs): return J(J(c) for c in cs)
def save(slug, a, *body): a.w, a.h = 400, 820; a.body = list(body); a.save(f'{T}{slug}/assets/scene.svg')
low = lambda dy, *x: at(0, dy, J(x))
D = 340   # the 480-tall covers stand on the floor of the 820-tall screen; their wall or sky is carried up
def bg(a, *cs, tile=None, o=1): return rect(0, 0, 400, 820, a.lin(*cs)) + (rect(0, 0, 400, 820, tile, o=o) if tile else '')

def mandap():
    a = take(U.mandap, (('strings', 'str'), ('swag', 'swg'), ('drape', 'drp'), ('fire', 'fire')))
    save('mandap-wedding-001', a, flat(a.calls[:-2]), part('petals', a.calls[-2][0]), part('rang', *a.calls[-2][1:]), *(part('dy', x, n=i) for i, x in enumerate(a.calls[-1])))
def gath():
    a = take(U.gath); c = a.calls
    save('gathbandhan-wedding-001', a, bg(a, '#4A0713', '#7A0F22', '#5E0A16', tile=a.tile(34, 34, ''), o=.0) + rect(0, 0, 400, 820, jaali(a, 34, '#C9922E', .8), o=.2), at(200, D + 236, part('halo', glow(a, 260, '#FFB46A', .75))),
         low(D, part('clA', c[1][0]), part('clB', c[1][1]), part('knot', *c[2]), part('petals', *c[3], *c[4])))
def nanhe():
    a = take(U.nanhe); c = a.calls; feet = [x[0] for x in c[4:13]]
    save('nanhe-kadam-baby-001', a, flat(c[:4]), part('rang', *c[13]), J(part('foot', x, n=8 - i) for i, x in enumerate(feet)), flat(c[14:18]), part('petals', *c[18]), *c[19])
def jhoola():
    a = take(U.jhoola, (('swag', 'swg'),)); c = a.calls
    rope = lambda x: x[0] + J(part('fw', f, n=30 - i) for i, f in enumerate(x[1:]))
    save('jhoola-baby-001', a, rect(0, 0, 400, D + 40, '#9C2F4C'), rect(0, 0, 400, D + 10, a.tile(44, 44, at(22, 22, ring(8, 3, petal(8, 2.4, '#FFD9C9'))) + circ(0, 0, 1.6, '#FFD9C9')), o=.3), rect(0, D - 7, 400, 9, '#FFD98A'), rect(0, D + 2, 400, 3, '#8E2A44'),
         low(D, flat(c[:6]), part('swing', rope(c[6]), rope(c[7]), *c[8], *c[9]), part('petals', *c[11]), *c[10]), toran(a, 400, 2, 13, 14))
def kangan():
    a = take(U.kangan, (('toran', 'tor0'),)); c = a.calls; body, n = '', 0
    for k in c[3:]:
        if len(k) == 1 and 'ry="38"' in k[0]: body += part('bg', k[0], n=n); n += 1
        else: body += J(k)
    t = a.tile(58, 58, at(29, 29, ring(8, 9, petal(9, 3.4, '#FFC24A')) + circ(0, 0, 8, '#EAF7FF', stroke='#1E7A55', sw=2.4) + path('M-4 -3L2 -6', 'none', stroke='#fff', sw=2)) + J(circ(x, y, 2.6, '#FFE3A0') for x in (0, 58) for y in (0, 58)))
    save('kangan-baby-001', a, bg(a, '#A3124A', '#D23A74', '#F07FA6', tile=t, o=.42), at(200, 190, glow(a, 210, '#C2185B', 1)), low(D, c[1][0], J(c[1][2:]), J(c[2]), body), toran(a, 400, 2, 13, 14))
def bulbule():
    a = take(U.bulbule, (('bubble', 'bub'),)); c = a.calls
    t = a.tile(50, 50, rect(1.5, 1.5, 47, 47, '#fff', 7, o=.34) + rect(5, 5, 26, 5, '#fff', 3, o=.5))
    save('bulbule-baby-001', a, bg(a, '#A9E3F2', '#D8F4FA') + rect(0, 0, 400, D + 372, t), low(D, flat(c[1:5]), part('foam', *c[5]), part('duck', *c[6]), *c[7]),
         J(part('bub', at(x, y, U.bubble(a, q, i)), n=i) for i, (x, y, q) in enumerate(((72, 470, 40), (182, 440, 24), (150, 500, 16), (252, 486, 32), (40, 556, 20), (330, 452, 24), (118, 408, 13), (372, 560, 16), (286, 400, 15), (96, 540, 11), (214, 540, 12)))))
def khilona():
    a = take(U.khilona); c = a.calls
    save('khilona-baby-001', a, bg(a, '#FFD25A', '#FFC23D') + J(path(f'M{x} 0h28V820h-28Z', '#fff', o=.16) for x in range(0, 400, 56)), at(200, 230, glow(a, 230, '#FFF6D0', .95)), low(D, J(c[1]), c[2][0]), bunting(a, 400, 4, 16, 11, ('#E8304A', '#3A7FD0', '#3FA858', '#F98A1E', '#fff')))
def havan():
    a = take(U.havan, (('fire', 'fire'), ('swag', 'swg'), ('strings', 'str'))); c = a.calls
    save('havan-puja-001', a, rect(0, 0, 400, 820, a.lin(('#170609', 0), ('#3A1016', .5), ('#7A2A14', 1))), rect(0, 0, 400, D, a.tile(40, 40, at(20, 20, ring(8, 3, petal(8, 2.2, '#E8762B')))), o=.16),
         low(D, *c[0], *c[1], *c[2]), part('halo', at(200, D + 220, glow(a, 300, '#FFA83A', .7))), low(D, flat(c[3:7]), part('petals', *c[7])),
         rect(0, D - 14, 400, 22, a.lin('#C4622E', '#5E2210')), J(at(14 + i * 24.8, D - 3, star8(5, '#F2C14E')) for i in range(16)), rect(0, D - 16, 400, 3, '#F2C14E'), rect(0, D + 7, 400, 3, '#F2C14E'), toran(a, 400, 2, 13, 14))
def tulsi():
    a = take(U.tulsi, (('swag', 'swg'),)); c = a.calls; k = len(c)
    sky = rect(0, 0, 400, 700, a.lin(('#F58A5A', 0), ('#FFC07A', .45), ('#FFE9BE', .75)))
    lota = path('M-26 0C-40 -16 -34 -40 -16 -44L-20 -56H20L16 -44C34 -40 40 -16 26 0Q0 8 -26 0Z', a.lin('#6E2A0E', '#E8925A', '#FFD0A0', '#B4582A', '#6E2A0E', a=0)) + ell(0, -56, 21, 5, '#5A2414') + line('M-33 -24Q0 -14 33 -24', '#FFE0B8', 2) 
    save('tulsi-puja-001', a, sky, part('sun', low(D, *c[0][1:]), o=True), low(D, flat(c[1:k - 2])), low(D, *c[k - 2]), part('petals', low(D, *c[k - 1])),
         part('cool', rect(0, 0, 400, 820, a.lin('#1E2A5E', '#4A4A86', '#5A3E5E'), o=.62)), part('water', J(line(f'M{268+i*3} {D+88}C{250+i*3} {D+96} {238+i*3} {D+130} {236+i*2} {D+182}', c_, 2.4, o=.9) for i, c_ in enumerate(('#CDEBFF', '#fff', '#A8D8F5')))),
         part('lota', at(300, D + 92, lota, r=-62)))
def purna():
    a = take(U.purna); c = a.calls
    save('purna-kalash-puja-001', a, bg(a, '#E9A83A', '#FFE3A8', '#FBD9A0', tile=a.tile(48, 48, at(24, 24, ring(6, 3, petal(8, 2.6, '#B8101E')))), o=.12), part('halo', low(D, *c[0][1:])), low(D, *c[1][:2], J(c[1][3:]), *c[2]),
         low(D, J(c[3][:-1]), embed('purna-kalash-puja-001', 'kalash.svg', 118, 146 + 41, 164), part('whole', c[3][-1])), J(part('off', low(D, x), n=i) for i, x in enumerate(c[4])), toran(a, 400, 2, 13, 16))
def deepdaan():
    a = take(U.deepdaan, (('leafboat', 'boat'), ('flame', 'flm'), ('glow', 'gw'))); c = a.calls; front = c[-1]
    save('deepdaan-puja-001', a, flat(c[:-1]), J(front[:2]), part('mine', front[2]))
def pushpanjali():
    a = take(U.pushpanjali); c = a.calls; fl = c[6][:40] 
    save('pushpanjali-puja-001', a, bg(a, '#3A060E', '#6E1220', '#4A0812', tile=a.tile(44, 44, at(22, 22, ring(8, 3, petal(9, 2.6, '#E8A93A')))), o=.16), low(D, flat(c[1:2]), J(c[2][:1]), J(c[2][1:])), low(D, J(c[4]), J(c[5])), low(D, J(part('fl', x, n=i) for i, x in enumerate(fl)), J(c[6][40:-1]), part('petals', c[6][-1])), strings(a, [10, 30, 50, 350, 370, 390], 0, [610, 480, 380, 380, 480, 610], 13, 8.4))
def dehleez():
    a = take(U.dehleez); c = a.calls; shoes = c[4:9]
    save('dehleez-housewarming-001', a, bg(a, '#CFE8DF', '#A4CCC0', tile=a.tile(38, 38, at(19, 19, ring(4, 3, petal(8, 3, '#fff')))), o=.3), low(D, flat(c[1:4]), J(c[9]), part('spill', at(200, 410, ell(0, 0, 150, 40, a.rad(('#FFF0B8', 0, .85), ('#FFF0B8', 1, 0))))), J(part('shoe', *x, n=i) for i, x in enumerate(shoes))))
def saamaan():
    a = take(U.saamaan, (('bulbs', 'blb'),)); c = a.calls; blb = c[1][4:6] if 0 else ''
    cat = f'<g clip-path="{a.clip(rect(200, 200, 200, 172, "#fff"))}">' + part('cat', *c[4]) + '</g>'
    save('saamaan-housewarming-001', a, bg(a, '#E89C7C', '#F2B99A', '#F8D3B4'), low(D, J(c[0][1:]), flat(c[1:4]), cat, *c[5], *c[6]), part('blb', bulbs(a, 0, 96, 200, 96, 20, 9), bulbs(a, 200, 96, 400, 96, 20, 9)), part('petals', confetti(a, 40, 400, 600, ('#E8304A', '#FFD98A', '#5A9A82', '#fff'))))
def barkat():
    a = take(U.barkat, (('flame', 'flm'),)); c = a.calls
    save('barkat-housewarming-001', a, bg(a, '#EBCB90', '#F6E3BE', '#F2D49A'), rect(0, 0, 400, D + 6, a.tile(40, 40, at(20, 20, ring(4, 4, petal(7, 2, '#B4552E')))), o=.16), low(D, *c[0][1:], *c[1], *c[2][1:], *c[3], part('foam', *c[5]), *c[4]) if 0 else low(D, *c[0][1:], *c[1], *c[2][1:], *c[3], *c[4], part('foam', *c[5]), part('milk', c[6][0]), part('steam', *c[6][1:]), *c[7]), toran(a, 400, 2, 13, 14))
def khidki():
    a = take(U.khidki, (('toran', 'tor'),)); c = a.calls; k = next(i for i, x in enumerate(c) if len(x) == 3 and "#C2405A" in J(x)); W = []
    n = 0
    for x in c[3:k]:
        s = J(x)
        if '#FFCF87' in s: W.append(s.replace('fill="#FFCF87"', 'fill="#1E2358"') + part('win', s, n=n)); n += 1
        else: W.append(s)
    y = 800 - 372 * .9 + 208 * .9; w, h = 108 * .9, 116 * .9
    save('khidki-housewarming-001', a, flat(c[:3]), J(W), part('halo', c[k][0]), J(c[k][1:]), flat(c[k + 1:-1]), part('dark', rect(200 - w / 2 - 6, y - h / 2 - 6, w + 12, h + 12, '#1B2050', 3) + J(rect(200 - w / 2 + 4 + i * w / 2, y - h / 2 + 4, w / 2 - 8, h - 8, '#2C3270') for i in (0, 1))), *c[-1])
def patang():
    a = take(U.patang); c = a.calls; small = c[1]
    save('patang-birthday-001', a, *c[0], J(part('sk', x, n=i) for i, x in enumerate(small)), part('kite', c[2][1]), flat(c[3:-1]), part('thread', c[2][0]), *c[-1])
def tasveer():
    a = take(U.tasveer); c = a.calls; ph, rest = c[3][0], c[3][1:]
    save('tasveer-birthday-001', a, bg(a, '#FF8F7A', '#FF6F59'), low(D, *c[0][1:]), J(part('pol', low(D, x), n=i) for i, x in enumerate(c[1])), low(D, *c[2]), f'<g clip-path="{a.clip(rect(0, D+351, 400, 200, "#fff"))}">' + part('prt', low(D, ph)) + '</g>', low(D, rest[0]), part('petals', confetti(a, 60, 400, 800, ('#FFD36E', '#7ED6C1', '#fff', '#B9A6F2', '#2B2B3A'))), part('flash', rect(0, 0, 400, 820, '#fff')))
def wish():
    a = take(U.wish); c = a.calls
    save('make-a-wish-birthday-001', a, bg(a, '#1E0828', '#3A1246', '#A83A5E'), bokeh(a, 40, 400, 700, ('#FFB45A', '#FF8FA3', '#FFE27A'), 4, 18, 0, .32), part('warm', low(D, c[0][-1])), J(part('bal', low(D, x), n=i) for i, x in enumerate(c[1])), low(D, flat(c[2:])), part('smoke', J(line(f'M{200+x} {D+128}C{190+x} {D+106} {212+x} {D+92} {202+x} {D+66}', '#fff', 3, o=.5) for x in (-34, -12, 12, 34))), part('petals', confetti(a, 70, 400, 800, ('#FFD36E', '#7ED6C1', '#fff', '#FF8FA3', '#C9A6FF'))))
def thapa():
    a = take(U.thapa); c = a.calls; r = random.Random(2)
    save('thapa-haldi-wedding-001', a, bg(a, '#D9781E', '#F0A52A', '#F7C24A'), J(ell(r.uniform(0, 400), r.uniform(0, 670), r.uniform(20, 80), r.uniform(8, 26), '#FFE08A', o=.12) for _ in range(44)), at(200, 300, glow(a, 330, '#FFF1B8', .6)), low(D, J(part('hd', x, n=i) for i, x in enumerate(c[2])), part('sw', *c[3]), flat(c[6:-1]), part('petals', *c[-1])), toran(a, 400, 2, 13, 14), strings(a, [8, 26, 374, 392], 10, [150, 96, 96, 150]))
def sparkle():
    a = take(U.sparkle, (('burst', 'bst'),)); save('sparkle-nye-001', a, flat(a.calls))
ALL = dict(mandap=mandap, gath=gath, nanhe=nanhe, jhoola=jhoola, kangan=kangan, bulbule=bulbule, khilona=khilona, havan=havan, tulsi=tulsi, purna=purna, deepdaan=deepdaan, pushpanjali=pushpanjali, dehleez=dehleez, saamaan=saamaan, barkat=barkat, khidki=khidki, patang=patang, tasveer=tasveer, wish=wish, thapa=thapa, sparkle=sparkle)
if __name__ == '__main__':
    for n in sys.argv[1:] or ALL:
        try: ALL[n]()
        except Exception as e: print('FAIL', n, type(e).__name__, e)
