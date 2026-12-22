"""Seminar (seminar-001): one tap on the lectern microphone; sound rings spread and five topics settle on them."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/seminar-001/assets/')
B, BD, BL, INK, PALE = '#7E1F38', '#4B0E20', '#A9405A', '#2B2527', '#F5F2F0'
def sound(r, n, c, w=2, amp=7, seed=1):   # a ring made of a sound wave
    d = ''
    for i in range(n):
        t = i / n * 2 * math.pi; k = amp * (.28 + .72 * abs(math.sin(t * 3 + seed) * math.cos(t * 7 + seed * 2.1) + .35 * math.sin(t * 11 + seed)))
        (x1, y1), (x2, y2) = pt(r - k, i * 360 / n), pt(r + k, i * 360 / n); d += f'M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}'
    return line(d, c, w)
def topic(k, c, w=2.6):   # five line signs: reading, discussion, evidence, idea, world
    p = {'read': 'M0 -7V11M0 -7Q-6 -12 -15 -10V8Q-6 6 0 11Q6 6 15 8V-10Q6 -12 0 -7Z', 'talk': 'M-15 -11H6V3H-6L-11 8V3H-15ZM10 -4H15V10H12V15L6 10H-2V8', 'data': 'M-14 -13V13H15M-7 8V1M0 8V-6M7 8V-2M14 8V-11',
         'idea': 'M-5 7Q-5 3 -8 0Q-12 -6 -8 -11Q0 -18 8 -11Q12 -6 8 0Q5 3 5 7ZM-4 11H4M-2 15H2', 'world': 'M-14 0A14 14 0 1 1 14 0A14 14 0 1 1 -14 0M-14 0H14M0 -14Q-9 0 0 14M0 -14Q9 0 0 14'}[k]
    return line(p, c, w)
def disc(k, r, f, c, edge=None): return circ(1.5, 4, r, '#2B1018', o=.18) + circ(0, 0, r, f, **(dict(stroke=edge, sw=2) if edge else {})) + at(0, 0, topic(k, c), s=r / 26)
def micro(a, s=1):   # head at (0,0), gooseneck down
    foam = a.rad('#6B6467', '#2B2527', cx=.34, cy=.28, r=.85); m = a.lin('#7D7578', '#E9E4E3', '#6A6265', a=0)
    dots = ''.join(circ(x, y, .9, '#8F8689', o=.6) for y in range(-15, 16, 5) for x in range(-15, 16, 5) if x * x + y * y < 250)
    return at(0, 0, line('M0 30C2 62 -16 62 -14 96', '#3A3336', 6) + line('M-1 30C1 62 -17 62 -15 96', '#9A9194', 1.6) + rect(-8.5, 12, 17, 26, m, 4) + rect(-8.5, 19, 17, 3, B) + ell(0, 0, 18, 21, foam) + dots, s=s)
def lectern(a):   # top edge centre at (0,0), stands on y = 196
    wood = a.lin('#5E1428', '#8C2742', '#6E1A30', '#4B0E20', a=0); fr = a.lin('#8C2742', '#5E1428')
    return (ell(0, 196, 86, 12, '#241A1C', o=.3) + path('M-56 184H56L66 197H-66Z', BD) + path('M-50 22H50L44 186H-44Z', wood) + ''.join(line(f'M{x} 26L{x*.88:.1f} 182', '#3C0A19', 1.6, o=.55) + line(f'M{x+1.8} 26L{(x+1.8)*.88:.1f} 182', '#B4566F', .8, o=.5) for x in (-34, -17, 0, 17, 34))
        + path('M-74 2L-66 24H66L74 2Z', fr) + path('M-78 -8H78L74 4H-74Z', '#C9C0BF') + path('M-78 -8H78L77 -4H-77Z', '#F2EDEB') + path('M-46 -9L-40 -17H-2L0 -9Z', '#fff') + path('M46 -9L40 -17H2L0 -9Z', '#E7E0DE') + line('M-34 -13H-10M10 -13H34', '#B9AEAD', 1.4))
def chair(a):   # low armchair, front view, stands on (0,0)
    f = a.lin('#8C2742', '#5E1428'); return ell(0, 0, 52, 7, '#241A1C', o=.25) + line('M-32 -14L-36 0M32 -14L36 0', INK, 4) + path('M-36 -30V-78Q-34 -92 0 -92Q34 -92 36 -78V-30Z', f) + path('M-46 -14V-50Q-46 -58 -37 -58Q-30 -58 -30 -50V-36H30V-50Q30 -58 37 -58Q46 -58 46 -50V-14Z', a.lin('#A03350', '#6E1A30')) + path('M-30 -38Q0 -44 30 -38V-27H-30Z', '#B4506A')
def table(a):   # round side table with water and a few stems
    v = path('M-20 -66Q-27 -84 -19 -92V-100H-9V-92Q-1 -84 -8 -66Z', a.lin('#8E8689', '#D9D3D2', '#7D7578', a=0)); st = ''.join(line(f'M-14 -98Q{-14+x*.3} {-118} {-14+x} {y}', '#6B7466', 2) + at(-14 + x, y, leaf(17, 5, '#8A9484', '#606B5C'), r=x * 2.2) + at(-14 + x * .5, y + 14, leaf(13, 4, '#A3AC9D', '#6F7A6A'), r=-x * 3 - 30) for x, y in ((-20, -132), (-4, -144), (14, -134)))
    return ell(0, 0, 38, 6, '#241A1C', o=.25) + rect(-2.5, -62, 5, 62, INK) + ell(0, -1, 20, 4, INK) + ell(0, -60, 38, 7, '#948A8B') + ell(0, -63, 38, 7, PALE) + st + v + path('M8 -88H26L24 -64H10Z', '#FFFFFF', o=.75, stroke='#A79D9E', sw=1.2) + path('M9 -78H25L24 -64H10Z', '#C9D6DA', o=.9)
def seats(a, y, n, w, c, off=0):   # backs of the audience chairs
    s = a.sym(path(f'M{-w*.42} 90V{w*.26}Q{-w*.42} 0 0 0Q{w*.42} 0 {w*.42} {w*.26}V90Z', a.lin(c[0], c[1])) + line(f'M{-w*.36} {w*.27}Q{-w*.36} {w*.06} 0 {w*.06}Q{w*.36} {w*.06} {w*.36} {w*.27}', c[2], 1.6))
    return ''.join(at(off + i * w, y, s) for i in range(n))
RADII = (80, 146, 212); TOP = (('data', -166, 1), ('idea', -127, 2), ('read', -90, 1), ('talk', -53, 2), ('world', -14, 1))
def scene():
    a = Art(400, 820); W = 25
    pleat = a.lin('#C9C3C3', ('#E8E4E3', .32), ('#DAD5D4', .62), '#B9B2B3', a=0)
    a.add(rect(0, 0, 400, 640, a.tile(W, 640, rect(0, 0, W, 640, pleat))), rect(0, 0, 400, 640, a.lin(('#EDEAE9', 0, .86), ('#EDEAE9', .3, .55), ('#A79FA0', 1, .25))))
    a.add(g('pool', at(200, 470, glow(a, 300, '#FFFFFF', .95))))
    a.add(rect(0, 626, 400, 90, a.lin('#8E8486', '#6F6668')), rect(0, 626, 400, 2, '#B9B0B1'), rect(0, 712, 400, 12, '#3A2F32'), rect(0, 712, 400, 2, '#C9C0BF'), rect(0, 724, 400, 96, a.lin('#2B2124', '#191214')))
    a.add(g('beam', ell(200, 690, 150, 20, '#F7EDEA', o=.5)))
    mx, my = 200, 478
    for i, (r, n, w) in enumerate(((RADII[0], 84, 2), (RADII[1], 140, 2.2), (RADII[2], 190, 2.4))): a.add(g(f'rg r{i}', at(mx, my, circ(0, 0, r, 'none', stroke=B, sw=.8, o=.35) + sound(r, n, (B, '#94304A', '#A34C63')[i], w, (6, 8, 10)[i], i + 1)), svg_origin=True))
    for j, (k, d, ri) in enumerate(TOP): x, y = pt(RADII[ri], d); a.add(g(f'tp t{j}', at(mx + x, my + y, disc(k, 25, B if j % 2 == 0 else PALE, PALE if j % 2 == 0 else B, None if j % 2 == 0 else B))))
    a.add(at(66, 700, table(a)), at(338, 704, chair(a)), at(mx, my, micro(a)), at(200, 576, lectern(a), s=.68))
    a.add(g('dotm', circ(mx, my + 27, 3, '#E8586F')))
    a.add(seats(a, 716, 7, 74, ('#5E1428', '#2B0A14', '#8C2742'), -22), seats(a, 756, 6, 92, ('#4B0E20', '#1D060D', '#7E1F38'), -30))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.rad(('#93294A', 0), ('#7E1F38', .5), ('#5F1429', 1), cx=.5, cy=.72, r=.85)))
    mx, my = 200, 318
    for r, n, w, c in ((92, 90, 2.4, '#F0DADF'), (160, 150, 2.6, '#DDA9B6'), (232, 210, 2.8, '#C07A8C'), (308, 270, 3, '#A34C63')): a.add(at(mx, my, sound(r, n, c, w, 7 + r * .02, r * .01)))
    for k, d, r, q in (('data', -170, 160, 29), ('idea', -128, 232, 31), ('read', -90, 160, 31), ('talk', -52, 232, 31), ('world', -10, 160, 29)): x, y = pt(r, d); a.add(at(mx + x, my + y, disc(k, q, PALE if k != 'read' else '#2B2527', B if k != 'read' else PALE)))
    a.add(at(mx, my, micro(a, 2)), rect(0, 474, 400, 6, '#2B2527'))
    a.save(OUT + 'cover.svg')
def divider():
    a = Art(240, 40); d = ''
    for i in range(49):
        k = 2 + 13 * math.exp(-((i - 24) / 9) ** 2) * (.45 + .55 * abs(math.sin(i * 1.35))); d += f'M{24+i*4} {20-k:.1f}V{20+k:.1f}'
    a.add(line(d, B, 1.8)); a.save(OUT + 'divider.svg')
scene(); cover(); divider()
