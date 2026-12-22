"""Reading Day (reading-day-001): a window seat full of books; pull the bookmark ribbon and letters fly up to a tree whose leaves are pages."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/reading-day-001/assets/')
SP = ('#D8452F', '#1F6B52', '#F0B23A', '#2F6E9E', '#7FB069', '#E98A5B', '#17402F', '#EFE9D6', '#8C4B7A')
def page_leaf(a, c, e): return a.sym(path('M0 0C-13 -7 -12 -24 0 -33C12 -24 13 -7 0 0Z', c, stroke=e, sw=1) + path('M0 0C13 -7 12 -24 0 -33Z', e, o=.16) + line('M0 4V-29', e, 1.1) + line('M-6.5 -11H-2M-7.5 -15.5H-2M-6 -20H-2M2 -11H6.5M2 -15.5H7.5M2 -20H6', e, .9, o=.75))
def leaves(a): return [page_leaf(a, *c) for c in (('#FFFFFF', '#3C7D5C'), ('#CDE9A8', '#3E7F3A'), ('#8CCB7A', '#1F6B3A'), ('#FFF2B8', '#8A7A1E'), ('#5FB07A', '#11553A'))]
def grow(rng, x, y, ang, l, d, wood, tips):   # a branching tree; collects where leaves go
    x2, y2 = x + math.cos(math.radians(ang)) * l, y + math.sin(math.radians(ang)) * l; bx = (x + x2) / 2 + math.sin(math.radians(ang)) * l * .1
    wood.append(line(f'M{x:.1f} {y:.1f}Q{bx:.1f} {(y+y2)/2:.1f} {x2:.1f} {y2:.1f}', '#6E4A2C', round(1.5 + d ** 1.75, 1)))
    if d <= 2: tips.append((x2, y2, ang)); tips.append(((x + x2) / 2, (y + y2) / 2, ang + rng.choice((-58, 58))))
    if d: 
        for s in ((-1, 1) if d < 4 else (-1.15, 0, 1.15)): grow(rng, x2, y2, ang + s * rng.uniform(21, 33), l * rng.uniform(.72, .84), d - 1, wood, tips)
def spines(a, x, y, w, h, SP=SP):   # a shelf of books standing on y
    r = a.rng; o = ''; e = x + w
    while x < e - 7:
        bw = min(r.choice((10, 13, 16, 20)), e - x); bh = h * r.uniform(.68, .98); c = r.choice(SP); d = '#17402F' if c in ('#EFE9D6', '#F0B23A') else '#fff'
        o += rect(x, y - bh, bw - 1, bh, c, 1.5) + rect(x, y - bh, 2.5, bh, '#fff', 1, o=.25) + rect(x + 3, y - bh * .86, bw - 7, 2, d, o=.8) + rect(x + 3, y - bh * .78, bw - 7, 2, d, o=.8) + (rect(x + 3, y - bh * .4, bw - 7, bh * .22, d, 1, o=.35) if bw > 14 else ''); x += bw
    return o
def cat(c='#E0913F', d='#B5682A'):   # curled asleep, about 74 wide, on (0,0)
    return ell(0, 1, 40, 5, '#17402F', o=.2) + path('M-36 -2C-42 -26 -18 -38 6 -34C32 -32 42 -14 36 -2Q0 5 -36 -2Z', c) + ''.join(line(f'M{x} {-33+abs(x-4)*.25}q3 8 0 14', d, 3) for x in (-8, 4, 16)) + path('M-38 -12L-37 -32L-27 -24H-19L-10 -32L-8 -12Q-23 3 -38 -12Z', c) + line('M-31 -13q3 3 6 0M-20 -13q3 3 6 0', '#5A3010', 1.6) + path('M-24.500 -9h4l-2 2.500z', '#8C3A2A') + line('M36 -4C24 6 -2 4 -14 -1', d, 6)
def letters(sz=25):
    L = (('അ', 'ml'), ('A', 'en'), ('अ', 'hi'), ('മ', 'ml'), ('b', 'en'), ('क', 'hi'), ('R', 'en'), ('ക', 'ml'), ('e', 'en')); F = dict(ml="'Noto Serif Malayalam','Noto Sans Malayalam',serif", hi="'Tiro Devanagari Hindi','Noto Serif Devanagari','Noto Sans Devanagari',serif", en="'Young Serif',Georgia,serif")
    return [f'<text y="{sz*.34:.1f}" font-size="{sz}" font-weight="600" text-anchor="middle" font-family="{F[l]}" fill="{("#C63A22", "#17402F", "#1F5E8C")[i%3]}" stroke="#fff" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{t}</text>' for i, (t, l) in enumerate(L)]
def ribbon(l): return path(f'M-17 {-l}H17V0L0 -17L-17 0Z', '#fff') + path(f'M-14 {-l}H14V-6L0 -20L-14 -6Z', '#E04A32') + path(f'M-14 {-l}H-6V-14L-14 -6Z', '#B5341F') + line(f'M10 {-l}V-13', '#fff', 1.4, dash='4 4', o=.8)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#D7EDC9', '#C1E2BE')), rect(0, 0, 400, 820, a.tile(44, 44, at(22, 30, leaf(16, 4, '#A9D3A4', '#A9D3A4'), r=24) + at(0, 8, leaf(16, 4, '#A9D3A4', '#A9D3A4'), r=-24)), o=.55))
    for x in (0, 336): a.add(rect(x, 286, 64, 8, '#B97A3E', 2), rect(x, 294, 64, 4, '#17402F', o=.18), spines(a, x + 3, 286, 58, 62), rect(x, 392, 64, 8, '#B97A3E', 2), rect(x, 400, 64, 4, '#17402F', o=.18), spines(a, x + 3, 392, 58, 74), rect(x, 498, 64, 8, '#B97A3E', 2), rect(x, 506, 64, 4, '#17402F', o=.18), spines(a, x + 3, 498, 58, 72))
    arch = lambda w, h: f'M{-w} 0V{-h+w*.86:.1f}C{-w} {-h+w*.25:.1f} {-w*.55:.1f} {-h} 0 {-h}C{w*.55:.1f} {-h} {w} {-h+w*.25:.1f} {w} {-h+w*.86:.1f}V0Z'
    cp = a.clip(at(200, 552, path(arch(126, 322), '#000')).replace('<g transform="translate(200 552)">', '').replace('</g>', '').replace('<path', '<path transform="translate(200 552)"'))
    a.add(at(200, 556, path(arch(142, 340), '#17402F', o=.16)), at(200, 552, path(arch(140, 336), a.lin('#FFFFFF', '#E3EFE0'))))
    a.add(f'<g clip-path="{cp}">', rect(60, 220, 280, 340, a.lin('#9ED8F0', '#DDF3F4', '#F4FBE0')), at(120, 292, cloud(80)), at(290, 330, cloud(64)), at(200, 400, glow(a, 170, '#FFF6C4', .8)), at(0, 0, hills(400, 500, 40, '#9CCB86', 3, 80)), at(0, 0, hills(400, 528, 34, '#6FB168', 2, 60)))
    for x, s in ((92, .62), (308, .7)): a.add(at(x, 538, palm(a, 150, ('#4E9A5A', '#2F7D4E')), s=s))
    wood, tips = [], []; grow(random.Random(5), 200, 556, -90, 78, 5, wood, tips); a.add(*wood); lv = leaves(a); tips = [t for t in tips if 70 < t[0] < 330 and 240 < t[1] < 480]; a.rng.shuffle(tips); a.tips = tips
    a.add(*(at(x, y, g(f'lf q{i%9}', at(0, 0, lv[(i * 3) % 5], r=ang + 90 + a.rng.uniform(-25, 25)), svg_origin=False)) for i, (x, y, ang) in enumerate(tips[:125])), '</g>')
    a.add(at(200, 552, line('M0 0V-322', '#fff', 0)), line('M74 330H78M322 330H326', '#fff', 4), rect(48, 548, 304, 14, a.lin('#FFFFFF', '#CFE0CC'), 4))
    a.add(rect(0, 562, 400, 260, a.lin('#D79A5C', '#B97A3E')), rect(0, 562, 400, 9, '#EDBD85'), rect(0, 596, 400, 230, '#A86A33'))   # seat, then the shelf under it
    for x in (14, 208): a.add(rect(x, 608, 178, 96, '#5E3718', 3), spines(a, x + 6, 704, 166, 88, SP[1:5] + SP[6:]), rect(x, 608, 178, 10, '#2F1A0A', o=.3), rect(x, 716, 178, 84, '#5E3718', 3), spines(a, x + 6, 800, 166, 72, SP[1:5] + SP[6:]))
    a.add(rect(0, 556, 400, 34, a.lin('#2E8A68', '#1F6B52'), 12), rect(8, 560, 384, 5, '#fff', 3, o=.25), ''.join(circ(x, 573, 2.4, '#CDE9A8') for x in range(24, 400, 32)))
    a.add(at(52, 556, rect(-34, -48, 68, 50, a.lin('#F7C65A', '#E9A42F'), 14) + ''.join(line(f'M{x} -44V-2', '#fff', 3, o=.6) for x in (-18, 0, 18)), r=-9), at(342, 560, cat()))
    a.add(at(200, 0, g('rib', at(0, 682, ribbon(162)))), g('glow', at(200, 560, glow(a, 120, '#FFF3B0', 1))), at(200, 584, shadow(92, 8, .35, '#0C2A1E')), at(200, 578, book_open(a, 176, '#FFFFFF', '#17402F')))
    spots = ((140, 300), (248, 286), (194, 262), (112, 360), (286, 356), (162, 372), (236, 342), (282, 402), (116, 408))
    a.add(*(g(f'lt t{i}', at(*spots[i], t)) for i, t in enumerate(letters())))
def cover(a):   # the tree stands in the open book, in full leaf, with a swing
    a.add(rect(0, 0, 400, 480, a.lin('#8FD0EC', '#D3F0F2', '#F1F8EE')), at(64, 86, cloud(100)), at(342, 128, cloud(84)), at(200, 210, glow(a, 230, '#FFF6C4', .85)), hills(400, 392, 60, '#A8D494', 3, 100), hills(400, 420, 44, '#7DBB72', 2, 80, 1), rect(0, 418, 400, 64, '#5FA765'))
    wood, tips = [], []; grow(random.Random(5), 200, 424, -90, 104, 5, wood, tips); a.add(*wood); lv = leaves(a); a.rng.shuffle(tips)
    a.add(*(at(x, y, lv[(i * 3) % 5], r=ang + 90 + a.rng.uniform(-28, 28), s=1.34) for i, (x, y, ang) in enumerate(tips) if 12 < x < 388 and y > 24))
    for t, (x, y) in zip(letters(34), ((118, 134), (250, 96), (184, 70), (74, 206), (334, 190), (164, 176), (266, 170), (312, 268), (218, 222))): a.add(at(x, y, t))
    a.add(*(at(x, y, lv[i % 5], r=r) for i, (x, y, r) in enumerate(((44, 440, 80), (330, 398, -70), (366, 446, 60)))), at(200, 452, shadow(140, 12, .3, '#0C2A1E')), at(200, 446, book_open(a, 250, '#FFFFFF', '#D8452F')), at(318, 452, cat(), s=.9))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); lv = leaves(a); a.add(line('M0 24Q60 12 120 24T240 22', '#6E4A2C', 2.6), *(at(x, y, lv[i % 5], r=r, s=.72) for i, (x, y, r) in enumerate(((24, 20, 30), (44, 18, 140), (66, 18, 20), (96, 21, 150), (120, 24, 35), (146, 26, 150), (172, 27, 25), (200, 25, 145), (226, 23, 50))))); a.save(OUT + 'divider.svg')
