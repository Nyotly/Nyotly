"""Openings for batch 2, built like openings_batch1.py from the pieces of each design's own cover.
    python3 scripts/art/openings_batch2.py [name …]"""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); import openings_batch1 as O, upgrade_batch2 as U; O.U = U; from openings_batch1 import *; from upgrade_batch2 import bauble, bow, pine, snow
def cls(xs, c, f=None, start=0):   # each piece of a list becomes a numbered moving part
    return J(part(c, x, n=start + i) for i, x in enumerate(xs))
def enchanted():
    a = take(U.enchanted, (('fire', 'fire'),)); c = a.calls; t = c[-2 - 0] if 0 else None
    i = next(k for k, x in enumerate(c) if 'FFD75A' in J(x)); tree = c[i][0]
    # the lights on the tree: every small glowing bulb is one shared drawing; it is dark until the touch
    import re as _r
    a.defs = [_r.sub(r'^(<g id="g\d+">)(<circle cx="0" cy="0" r="9".*)</g>$', r'\1<g class="tw">\2</g></g>', d) for d in a.defs]
    tile = a.tile(40, 60, at(20, 20, petal(12, 4, '#2F6A59')) + at(20, 20, petal(9, 3, '#2F6A59'), r=50) + at(20, 20, petal(9, 3, '#2F6A59'), r=-50) + line('M20 20V34', '#2F6A59', 1))
    save('enchanted-christmas-001', a, bg(a, '#0E2A24', '#173A33', '#235247', tile=tile, o=.55), low(D, J(c[0][2:]), flat(c[1:i])), part('dim', rect(0, 0, 400, 820, '#061512')), low(D, part('star', at(186, 114, glow(a, 120, '#FFE9A8', .8))), tree, flat(c[i + 1:])),
         garland(a, -16, 4, 416, 4, 22, 52, lambda i: at(0, 0, a.sym(leaf(-34, 7, '#3F8A62', '#14452F')), r=(i % 7 - 3) * 19) + (circ(0, 9, 4.4, '#D8344A') if i % 4 == 0 else circ(0, 11, 3.4, '#F2C95A') if i % 4 == 2 else '')), part('petals', snow(a, 60, 400, 800, 5)))
def manor():
    a = take(U.manor); c = a.calls; paper = a.lin('#8E1526', '#B4223A', '#7A0E1E'); rib = a.lin('#8A5A12', '#F6DC8A', '#C98B22', a=0)
    pat = a.tile(56, 56, at(28, 28, ring(6, 2, line('M0 0V-13M0 -8L-4 -12M0 -8L4 -12', '#F6D3A0', 1.6))) + circ(0, 0, 2, '#F6D3A0') + circ(56, 56, 2, '#F6D3A0') + circ(0, 56, 2, '#F6D3A0') + circ(56, 0, 2, '#F6D3A0'))
    half = lambda x: rect(x, 0, 201, 820, paper) + rect(x, 0, 201, 820, pat, o=.55)
    big = path('M0 0C-34 -62 -128 -84 -138 -22C-144 34 -58 48 0 0ZM0 0C34 -62 128 -84 138 -22C144 34 58 48 0 0Z', a.lin('#FCE9A2', '#D9A63A', '#8A5A12')) + path('M-6 0C-46 -34 -98 -42 -104 -14C-104 16 -50 26 -6 0ZM6 0C46 -34 98 -42 104 -14C104 16 50 26 6 0Z', '#7A4C0E', o=.45) + path('M-8 6L-66 128L-40 116L-24 138L10 10ZM8 6L66 128L40 116L24 138L-10 10Z', a.lin('#E8BE58', '#8A5A12')) + ell(0, 2, 24, 27, a.rad('#FFF1B8', '#D9A63A', '#8A5A12', cx=.4, cy=.35, r=.8))
    save('manor-christmas-001', a, flat(c), part('pl', half(0), rect(188, 0, 13, 820, rib)), part('pr', half(199), rect(199, 0, 13, 820, rib)), part('rb', rect(0, 446, 400, 28, a.lin('#8A5A12', '#F6DC8A', '#C98B22'))), part('bow', at(200, 460, ell(0, 10, 120, 40, '#3A0410', o=.35) + big)))
def soiree():
    a = take(U.soiree); c = a.calls; cups, others, seen = '', [], 0
    for k, x in enumerate(c[2:], 2):
        if 0 < len(x) <= 6 and all('translate(' in y and '<use' in y for y in x) and seen < 6: cups += part('cup', *x, n=seen); seen += 1
        else: others.append((k, J(x)))
    b = at(200, 196, bauble(a, 74, ('#FFF6D0', '#E8B23A', '#7A4C0E')) + ring(12, 40, petal(24, 9, '#FCE9A2', o=.8)) + at(0, -112, bow(a, 74, ('#FCE9A2', '#A8701A'))) + line('M0 -126V-560', '#E8C063', 2))
    save('soiree-christmas-001', a, bg(a, '#06211B', '#0B2B24', '#14493C'), at(0, 0, drape(a, 0, -10, 400, D + 400, ('#0A2A22', '#1E6652', '#061C17'), 13, 0)), low(D, J(c[0][2:]), J(c[1])), low(D, cups, J(s for k, s in others if 'FFE9A8' in s and 'M-3 0C' in s)), *(low(D, s) for k, s in others if not ('M-3 0C' in s) and 'V' in s and 'leaf' not in s and 'M58 20' not in s and k != others[-2][0] and k != others[-3][0]), J(low(D, s) for k, s in others[-1:]),
         garland(a, -16, 6, 416, 6, 20, 52, lambda i: at(0, 0, a.sym(leaf(-34, 7, '#3F8A62', '#14452F')), r=(i % 7 - 3) * 19) + (circ(0, 8, 4, '#FCE9A2') if i % 4 == 0 else '')), part('bub', low(D, b)), part('petals', confetti(a, 60, 400, 640, ('#FCE9A2', '#E8C063', '#fff'))))
def gold():
    a = take(U.gold); c = a.calls
    save('midnight-gold-nye-001', a, bg(a, '#06090C', '#0A0F14', '#1E1A10'), low(D, J(c[0][1:])), low(D, J(c[1])), low(D, J(c[2])), J(part('fw', low(D, x[0]), n=i) for i, x in enumerate(c[3:7])), J(part('fw', at(x, y, ring(18, 0, line(f'M0 {-q*.3}V{-q}', '#FFDF8A', 1.4, o=.9) + circ(0, -q - 2, 1.6, '#fff'))), n=4 + i) for i, (x, y, q) in enumerate(((66, 330, 46), (336, 316, 52), (200, 300, 34)))), low(D, flat(c[7:-1])), part('petals', confetti(a, 80, 400, 800, ('#FCE9A2', '#E8C063', '#fff', '#C98B22'))))
def gala():
    a = take(U.gala); c = a.calls
    save('midnight-gala-nye-001', a, rect(0, 0, 400, 820, a.lin('#0B1230', '#12193F')), rect(0, 0, 400, D + 60, a.tile(50, 50, at(25, 25, ring(8, 5, petal(11, 3, '#D9B36A')))), o=.13), low(D, flat(c[:-4]) if 0 else flat(c)), rect(198.5, 230, 3, D - 224, a.lin(('#E8C063', 0, 0), ('#E8C063', .5, 1), ('#E8C063', 1, 1))), rect(0, D + 46, 400, 0.1, '#fff'), part('dim', rect(0, 0, 400, 820, '#050818')) if 0 else '')
def sidea():
    a = take(U.sidea); c = a.calls
    save('side-a-birthday-001', a, bg(a, '#F6B23A', '#F08A2E'), at(200, D + 250, J(at(0, 0, path('M0 0L-48 -720H48Z', ('#E4572E', '#1F8A83')[i % 2], o=.9), r=i * 30 + 15) for i in range(12))), at(200, D + 250, glow(a, 260, '#FFE9B0', .75)), ell(200, 170, 230, 190, a.rad(('#F6B23A', 0, 1), ('#F6B23A', .6, .95), ('#F6B23A', 1, 0))), J(part('sl', low(D, x), n=i) for i, x in enumerate(c[1])), low(D, flat(c[2:4])), J(part('note', low(D, x), n=i) for i, x in enumerate(c[4])))
def lanterns():
    a = take(U.lanterns); c = a.calls; k = next(i for i, x in enumerate(c) if len(x) > 40 and 'rotate(-5)' in J(x[:10]))
    lamp = lambda s: path('M-13 -18Q0 -26 13 -18L9.5 16Q0 20 -9.5 16Z', a.lin(*s)) + line('M-4 -21L-3 17M4 -21L3 17', '#8A5A3A', .7, o=.6)
    save('midnight-lanterns-birthday-001', a, flat(c[:k]), J(part('ln', x, n=min(40, i)) for i, x in enumerate(c[k])), flat(c[k + 1:]), part('mine', at(200, 640, part('lit', glow(a, 60, '#FFB04A', .8)) + lamp(('#8A6A5A', '#5E4450', '#3E2C40')) + part('lit', lamp(('#FFE9A8', '#FF9A3A', '#D8542A')) + ell(0, 15, 9, 2.6, '#FFF6C8')) + ell(0, 17, 9.5, 2.4, '#B9835A'), s=3.1)))
def moon():
    a = take(U.moon); c = a.calls; k = next(i for i, x in enumerate(c) if 'M-104 -34C-112' in J(x)); stars_ = c[2:k]
    save('moon-cradle-baby-001', a, rect(0, 0, 400, 820, a.lin(('#141D48', 0), ('#2E3C7C', .35), ('#6E74B4', .68), ('#B9A6D8', .86), ('#FFD9CF', 1))), stars(a, 120, 400, 560), part('halo', at(200, D + 196, glow(a, 250, '#FFF0C0', .9))), low(D, J(c[1])), J(part('st', J(x), n=i) for i, x in enumerate([[y.replace(' 0V', f' 0V{D}V') if 0 else y for y in s] for s in stars_])) if 0 else J(part('st', low(D, line(f'M{200+x} -{D}V{196+l-s}', '#FFE9B0', 1, o=.6), at(200 + x, 196 + l, star5(s * 1.5, '#FFE27A'))), n=i) for i, (x, l, s) in enumerate(((-150, -96, 9), (-118, -40, 7), (134, -84, 8), (160, -20, 10), (-166, 10, 6)))),
         part('crad', low(D, c[k][0]), o=True), low(D, J(c[k][1:]), flat(c[k + 1:])))
def aarti():
    a = take(U.aarti); c = a.calls
    save('diya-aarti-puja-001', a, bg(a, '#D9B67E', '#F2DDB4', '#D9B67E', tile=a.tile(80, 40, line('M0 0H80M0 20H80M20 0V20M60 20V40', '#C39C62', 1.2)), o=.6), low(D, flat(c[1:4])), part('halo', low(D, *c[4])), low(D, c[9][0]), J(part('bl', low(D, line(f'M{x} {26 if 150 < x < 250 else 44}V{l}', '#8A5A12', 2.4), c[5 + i][1]), n=i) for i, (x, l) in enumerate(((120, 74), (160, 50), (240, 50), (280, 74)))), low(D, flat(c[10:])), rect(0, 0, 400, 30, a.lin('#A87C42', '#D9B67E')), toran(a, 400, 26, 15, 14))
def threshold():
    a = take(U.threshold); c = a.calls; house = part('house', J(c[3]), J(c[4]), J(c[5]), J(c[6][:-2])); ink = J(c[3]) + c[4][0]
    save('green-threshold-housewarming-001', a, bg(a, '#EAF2EC', '#D3E6DC') + rect(0, 0, 400, 820, a.tile(20, 20, line('M0 0H20M0 0V20', '#A9CBBB', .7)), o=.9) + rect(0, 0, 400, 820, a.tile(100, 100, line('M0 0H100M0 0V100', '#8AB5A2', 1.1))), low(D, part('draw', c[2][0], c[2][1]), part('col', J(c[1])), part('ink', ink), part('house', J(c[3]), J(c[4]), J(c[5]), J(c[6]))), part('pen', low(D, J(c[7]))))
def chaabi():
    a = take(U.chaabi, (('toran', 'tor0'),)); c = a.calls; m = brass(a)
    door = lambda side: f'<g clip-path="{a.clip(rect(44 if side < 0 else 200, 44, 156, 440, "#fff"))}">' + J(c[0][4:]) + J(c[1]) + '</g>'
    lock, key = c[3][0], c[4][0]
    save('pehli-chaabi-housewarming-001', a, bg(a, '#E9C48A', '#E9C48A') + rect(0, 0, 400, 820, jaali(a, 34, '#C9945A', 1.3), o=.55), low(D, J(c[0][2:4]), rect(56, 58, 288, 422, a.lin('#FFF6D0', '#FFD27A')), at(200, 260, glow(a, 200, '#fff', .9)), rect(56, 392, 288, 90, a.lin('#D98A5A', '#B0603A')), at(200, 392, window(a, 96, 120, a.lin('#BFE3F0', '#FFE9B8'), '#8E5626', (2, 2))), at(200, 392, tree(a, 70)), at(98, 418, pot_plant(a, 110)), at(302, 418, lamp_samai(a, 128)), at(200, 452, rangoli(a, 104, ('#C2405A', '#fff', '#E8B23A', '#1F8482'), .3)), at(200, 446, kalash(a, 96)), garland(a, 56, 60, 344, 60, 16, 22, lambda i: at(0, 0, marigold(a, 8))), part('doorL', door(-1)), part('doorR', door(1)), part('lock', lock), part('key', key)), low(D, at(20, 0, toran(a, 360, 26, 15, 12))), toran(a, 400, 2, 15, 14), strings(a, [12, 30, 370, 388], 14, [300, 220, 220, 300]))
def pothi():
    a = take(U.pothi); c = a.calls; k = next(i for i, x in enumerate(c) if 'class="book"' in J(x))
    tie = part('bundle', at(200, 436 + D, rect(-116, -128, 232, 56, a.lin('#D8402E', '#8E1E22'), 9) + rect(-116, -128, 232, 56, a.tile(26, 26, at(13, 13, ring(6, 2, petal(6, 2, '#F6D36B')))), 9, o=.8) + rect(-122, -134, 244, 9, '#6E3416', 3) + rect(-122, -76, 244, 9, '#6E3416', 3) + J(rect(x, -138, 9, 74, '#F2B84A', 3) for x in (-62, 53)) + at(0, -100, bow(a, 60, ('#F6D36B', '#B8791F')))))
    save('pothi-path-puja-001', a, bg(a, '#4E130C', '#7A2214', '#6A1C10') + rect(0, 0, 400, 820, jaali(a, 40, '#C9562A', 1.2), o=.35), low(D, J(c[1])), part('halo', at(200, D + 210, glow(a, 170, '#FFF6D0', .9))), low(D, J(c[3]), J(c[k])), tie, low(D, J(c[k + 1])), toran(a, 400, 2, 15, 14), strings(a, [12, 32, 368, 388], 10, [420, 330, 330, 420]))
ALL = dict(enchanted=enchanted, manor=manor, soiree=soiree, gold=gold, gala=gala, sidea=sidea, lanterns=lanterns, moon=moon, aarti=aarti, threshold=threshold, chaabi=chaabi, pothi=pothi)
if __name__ == '__main__':
    import traceback
    for n in sys.argv[1:] or ALL:
        try: ALL[n]()
        except Exception as e: print('FAIL', n, type(e).__name__, e, traceback.extract_tb(e.__traceback__)[-1].lineno)
