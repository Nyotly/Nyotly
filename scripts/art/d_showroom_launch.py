"""Showroom Launch (showroom-launch-001): a dark showroom, one spotlight, a car under crimson silk; the guest draws the silk away."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/showroom-launch-001/assets/')
BODY = 'M-156 -22L-160 -42Q-161 -60 -153 -67Q-140 -73 -122 -74C-92 -80 -70 -103 -24 -104C14 -105 42 -92 70 -71C104 -68 138 -60 152 -46Q160 -38 158 -26Q157 -17 148 -16H131A33 33 0 0 0 65 -16L-65 -13A33 33 0 0 0 -131 -16H-150Q-156 -17 -156 -22Z'
def wheel(a, r=27):
    al = a.lin('#FBF8F6', '#9A949A'); o = circ(0, 0, r, '#0B090A') + circ(0, 0, r * .82, '#2A2427') + circ(0, 0, r * .8, 'none', stroke='#D9D3D3', sw=1.8)
    o += ''.join(at(0, 0, path(f'M{-r*.05} {-r*.12}L{-r*.17} {-r*.76}H{-r*.06}L{0} {-r*.2}L{r*.06} {-r*.76}H{r*.17}L{r*.05} {-r*.12}Z', al), r=i * 60) for i in range(6))
    return a.sym(o + circ(0, 0, r * .16, al) + circ(0, 0, r * .07, '#A3142B'))
def car(a):   # an invented fastback, side view, nose to the right; 320 long, stands on y=0
    o = path(BODY, a.lin('#FFFDFB', ('#DDD6D5', .38), ('#A79FA2', .62), ('#5B5458', 1))) + path('M-154 -30Q-60 -24 0 -26T157 -30L157 -24Q157 -17 148 -16H131A33 33 0 0 0 65 -16L-65 -13A33 33 0 0 0 -131 -16H-150Q-156 -17 -154 -30Z', '#2A2427', o=.55)
    o += path('M-92 -75C-72 -92 -52 -98 -24 -98.500C8 -99 32 -88 56 -71.500Q-20 -70 -92 -75Z', a.lin('#4A5566', '#12151C')) + path('M-60 -90C-44 -96 -30 -97 -14 -97L-34 -73L-74 -74Z', '#fff', o=.16) + path('M-14 -98.500L-8 -98.500L-4 -72H-11Z', '#1B1719')
    o += line('M-158 -52C-110 -58 60 -60 150 -47', '#fff', 1.6, o=.9) + line('M-60 -34C0 -30 40 -32 62 -36', '#fff', 1.2, o=.5) + line('M-11 -72C-12 -50 -10 -34 -8 -15M56 -71C62 -56 58 -34 54 -17M-86 -74C-78 -60 -70 -44 -66 -34', '#4B4448', 1, o=.75) + rect(-36, -56, 15, 2.6, '#6E666A', 1.3) + rect(28, -56, 15, 2.6, '#6E666A', 1.3)
    o += path('M58 -72Q66 -80 74 -76L72 -69Z', '#8F878A') + path('M118 -56L150 -47Q152 -42 146 -42Q128 -46 118 -56Z', '#EFF6FF', stroke='#6E666A', sw=.7) + path('M-160 -56Q-146 -60 -130 -60L-134 -56Q-148 -55 -160 -51Z', '#D21F3C')
    o += path('M65 -16A33 33 0 0 1 131 -16L128 -12H68Z', '#0B090A') + path('M-131 -16A33 33 0 0 1 -65 -16L-68 -12H-128Z', '#0B090A') + at(98, -27, wheel(a)) + at(-98, -27, wheel(a))
    return o
def silk(a):   # the same car under silk
    top = [(-172, -8), (-168, -48), (-160, -72), (-126, -84), (-84, -100), (-28, -116), (30, -108), (78, -84), (130, -74), (162, -54), (172, -8)]
    d = 'M-184 2C-176 -10 -174 -26 -170 -48C-166 -72 -150 -80 -126 -84C-94 -90 -70 -114 -26 -115C20 -116 46 -100 78 -84C112 -80 146 -72 160 -56C170 -40 172 -16 186 2Q172 9 158 2T128 3T96 2T62 4T28 2T-6 4T-40 2T-74 4T-106 2T-138 4T-162 2T-184 2Z'
    o = path(d, a.lin('#F0455C', ('#C31B36', .4), ('#8E1027', .8), ('#5E0A1B', 1)))
    r = a.rng
    for i in range(26):   # folds: from the ridge of the car to the hem, light beside dark
        x = -160 + i * 12.8; k = max(-1, min(1, x / 170)); yt = -112 + 46 * abs(k + .05) ** 1.7 + r.uniform(0, 10); xb = x * 1.09 + r.uniform(-4, 4); w = r.uniform(3, 6.5)
        o += path(f'M{x} {yt}Q{x+k*4} {-40} {xb-w} 1Q{xb} 5 {xb+w} 1Q{x+k*4+2} {-40} {x} {yt}Z', '#4A0715' if i % 2 else '#FF8896', o=.42 if i % 2 else .3)
    o += path('M-150 -76C-96 -84 -72 -108 -26 -110C18 -111 44 -96 76 -80C108 -76 138 -70 154 -56C120 -68 98 -70 74 -73C40 -92 16 -103 -26 -102C-66 -101 -96 -78 -150 -76Z', '#FFB3BC', o=.55) + line('M-180 1Q-172 -20 -166 -50M182 1Q172 -16 164 -48', '#FF8896', 1.2, o=.6)
    return o
def mirror(art, y, o=.3): return f'<g transform="translate(0 {R(y)}) scale(1 -.62)" opacity="{o}">{art}</g>'
def ringlight(a, cx, cy, rx, ry): return g('ringoff', ell(cx, cy, rx, ry, 'none', stroke='#4A3F43', sw=9)) + g('ring', at(cx, cy, f'<g transform="scale(1 {ry/rx:.3f})">{glow(a, rx*1.5, "#FFE3D3", .5)}</g>'), ell(cx, cy, rx, ry, 'none', stroke='#FFD9C6', sw=16, o=.3), ell(cx, cy, rx, ry, 'none', stroke='#FFF9F4', sw=6)) + ''.join(line(f'M{cx+s*rx*.72} {cy-ry*.7}L{cx+s*rx*.5} {cy-420}', '#3A3034', 1.2) for s in (-1, 1))
def niche(a, x, y, w, h):   # a wall niche with a wheel on show
    return rect(x, y, w, h, a.lin('#0E0A0C', '#1D1518'), 3) + g('nlit', rect(x, y, w, h, a.lin('#FFD9C0', '#C98A74', '#6B3B38'), 3)) + at(x + w / 2, y + h * .54, wheel(a, min(w, h) * .36)) + rect(x + w * .1, y + h - 7, w * .8, 3, '#8F7A74') + rect(x, y, w, h, 'none', 3, stroke='#4A3A3E', sw=1.6)
def room(a, W, H, fl):
    a.add(rect(0, 0, W, fl, a.lin('#0C090B', '#1C1417', '#2C1D21')), rect(0, 0, W, fl, a.tile(20, 40, rect(0, 0, 2, 40, '#000', o=.5) + rect(2, 0, 1, 40, '#7A5A5E', o=.22))), rect(0, fl - 5, W, 5, '#5E2A33'))
    a.add(rect(0, fl, W, H - fl, a.lin('#2A1B1F', '#120C0E', '#0B0809')))
def rope(a, x1, x2, y): m = a.lin('#7A5A4A', '#FFE9DC', '#8E6A56', a=0); return ''.join(at(x, y, shadow(20, 4, .6) + ell(0, -2, 17, 4.5, '#C9A08C') + rect(-3, -84, 6, 82, m) + circ(0, -88, 6.5, m)) for x in (x1, x2)) + line(f'M{x1} {y-78}Q{(x1+x2)/2} {y-34} {x2} {y-78}', '#7C0E22', 8) + line(f'M{x1} {y-80}Q{(x1+x2)/2} {y-36} {x2} {y-80}', '#E0405A', 2, o=.8)
def scene():
    a = Art(400, 820); F, G = 520, 612
    room(a, 400, 820, F); a.add(ringlight(a, 200, 268, 132, 26))
    for x in (18, 324): a.add(niche(a, x, 330, 58, 72), niche(a, x, 414, 58, 72))
    a.add(rect(92, 326, 216, 164, a.lin('#150F11', '#251A1D'), 3), g('screen', rect(92, 326, 216, 164, a.lin('#8E1429', '#D93650', '#F28E79', a=60), 3), path('M92 460Q160 400 210 430T308 372V490H92Z', '#FFD9C0', o=.3), path('M92 480Q150 440 220 456T308 420V490H92Z', '#5E0A1B', o=.5)), rect(92, 326, 216, 164, 'none', 3, stroke='#4A3A3E', sw=1.6))
    # turntable
    a.add(ell(200, G + 8, 186, 34, '#080506'), ell(200, G + 2, 184, 32, a.lin('#4A373B', '#1E1518')), ell(200, G + 2, 172, 28, a.lin('#34262A', '#5A4548')), g('rim', ell(200, G + 5, 185, 33, 'none', stroke='#FF6A7E', sw=2.6)))
    a.add(g('spot', path(f'M186 -10L10 {G+6}A190 34 0 0 0 390 {G+6}L214 -10Z', a.lin(('#FFF3EA', 0, .3), ('#FFF3EA', 1, .1))), ell(200, G + 4, 176, 28, '#FFE9DC', o=.2)))
    a.add(g('carm', at(200, G, mirror(car(a), 0, .26) + shadow(150, 9, .6))), g('car', at(200, G, car(a))), g('beam', at(346, G - 47, glow(a, 46, '#F3F8FF', .95) + ell(4, 0, 9, 4, '#fff')), at(42, G - 54, glow(a, 26, '#FF3B55', .8))))
    a.add(g('silk', at(200, G, mirror(silk(a), 4, .2) + silk(a))))
    a.add(rect(0, G + 34, 400, 180, a.lin(('#0B0809', 0, 0), ('#0B0809', 1, .75))), at(0, 0, rope(a, 22, 92, 706)), at(0, 0, rope(a, 308, 378, 706)))
    a.add(g('beams', *(f'<path d="M{x-5} -10L{x2-46} {G}H{x2+46}L{x+5} -10Z" fill="{a.lin(("#FFE3D3", 0, .34), ("#FFE3D3", 1, 0))}"/>' for x, x2 in ((70, 130), (330, 270)))))
    a.save(OUT + 'scene.svg')
def heap(a, w):   # the silk, let go, on the floor
    r = a.rng; o = shadow(w * .55, w * .07, .5) + path(f'M{-w*.52} 0C{-w*.5} {-w*.12} {-w*.36} {-w*.1} {-w*.3} {-w*.2}C{-w*.22} {-w*.34} {-w*.06} {-w*.2} {w*.02} {-w*.28}C{w*.14} {-w*.4} {w*.22} {-w*.16} {w*.32} {-w*.16}C{w*.44} {-w*.15} {w*.46} {-w*.05} {w*.54} 0Q{w*.3} {w*.06} 0 {w*.03}T{-w*.52} 0Z', a.lin('#F0455C', '#A3142B', '#5E0A1B'))
    for i in range(15): x = -.44 + i * .063; o += path(f'M{x*w*.8} {-w*(.2-.3*abs(x)**1.4)}Q{x*w*1.3+w*.04} {-w*.06} {x*w*1.05-w*.03} {w*.012}Q{x*w*1.05} {w*.03} {x*w*1.05+w*.02} {w*.012}Q{x*w*1.3+w*.07} {-w*.08} {x*w*.8} {-w*(.2-.3*abs(x)**1.4)}Z', '#4A0715' if i % 2 else '#FF9DAA', o=.45)
    return o
def cover(name, W, H, F, G, cx, s):
    a = Art(W, H); room(a, W, H, F)
    if W > 500:
        a.add(ringlight(a, cx, 230, 330, 62)); [a.add(niche(a, cx - 390 + i * 660, 392, 120, 170)) for i in (0, 1)]
        a.add(rect(cx - 230, 352, 460, 250, a.lin('#8E1429', '#D93650', '#F28E79', a=60), 4), path(f'M{cx-230} 540Q{cx-60} 440 {cx+60} 490T{cx+230} 400V602H{cx-230}Z', '#FFD9C0', o=.25))
        a.add(rect(700, 0, 740, H, a.lin(('#151012', 0, 0), ('#151012', .25, .92), ('#151012', 1, 1), a=0)))
    a.add(ell(cx, G + 10, 188 * s, 34 * s, '#080506'), ell(cx, G + 3, 186 * s, 31 * s, a.lin('#5A4548', '#241A1D')), ell(cx, G + 7, 187 * s, 33 * s, 'none', stroke='#FF6A7E', sw=2.6 * s))
    a.add(at(cx, G - 60 * s, glow(a, 230 * s, '#FFB9A0', .34)), at(cx, G, mirror(car(a), 0, .24) + shadow(150, 9, .6) + car(a), s=s), at(cx + 146 * s, G - 47 * s, glow(a, 40 * s, '#F3F8FF', .95) + ell(4, 0, 9 * s, 4 * s, '#fff')))
    a.add(at(cx - 112 * s if W < 500 else cx - 200, G + (62 if W < 500 else 128), heap(a, 230 if W < 500 else 420)))
    a.save(OUT + name)
scene(); cover('cover.svg', 400, 820, 640, 706, 200, 1.08); cover('wide.svg', 1440, 900, 610, 716, 390, 1.95)
a = Art(240, 40); a.add(line('M8 30H232', '#7C0E22', 1.4), at(120, 30, car(a), s=.27)); a.save(OUT + 'divider.svg')
