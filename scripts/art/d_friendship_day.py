"""Friendship Day (friendship-day-001): a friendship band pinned to a jeans pocket; each of five threads is woven in by touch (a true five-strand plait)."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/friendship-day-001/assets/')
CS = (('#FF4F8B', '#B81E56', '#FFA3C2'), ('#FF9F1C', '#C06A00', '#FFD08A'), ('#FFE04A', '#C79E00', '#FFF4B0'), ('#1FC7B6', '#0B7F74', '#8FEDE2'), ('#8A6BFF', '#4B2FC0', '#C6B6FF'))
INK, DEN = '#221A4D', '#33549B'
def braid(a, rows, u=17, seg=None):   # five strands swap places row by row; strand i sits in column tri(2i+r); over and under alternate
    seg = seg or (lambda s, r, x: x); o = ''; X = lambda c: (c - 2) * u; w = u * 1.22
    tri = lambda p: p % 10 if p % 10 < 5 else 9 - p % 10
    for r in range(rows):
        L = []
        for i in range(5):
            c0, c1 = tri(2 * i + r), tri(2 * i + r + 1); d = c1 - c0; L.append(((d > 0) == (r % 2 == 0), i, c0, c1))
        for _, i, c0, c1 in sorted(L):
            x0, x1, y0, y1 = X(c0), X(c1), r * u, (r + 1) * u; m, dk, lt = CS[i]; bow = (u * .5 if c0 == 4 else -u * .5) if c0 == c1 else 0
            d = f'M{x0:.1f} {y0:.1f}Q{(x0+x1)/2+bow:.1f} {(y0+y1)/2:.1f} {x1:.1f} {y1:.1f}'
            o += seg(i, r, line(d, dk, round(w, 1)) + line(d, m, round(w * .8, 1)) + path(d, 'none', stroke=lt, sw=round(w * .16, 1), cap='round', dash=f'{u*.28:.1f} {u*.3:.1f}', so=.9))
    return o
def spool(a, i, s=1): m, dk, lt = CS[i]; return a.sym(ell(0, 25, 22, 5, '#0F1B40', o=.4) + ell(0, 21, 20, 6, '#B98450') + rect(-15, -16, 30, 36, a.lin(dk, m, lt, m, dk, a=0), 3) + ''.join(line(f'M-15 {y}Q0 {y+4} 15 {y-1}', dk, 1.1, o=.6) for y in range(-12, 19, 5)) + ell(0, -17, 20, 6.5, '#E8BD88') + ell(0, -17, 5, 2, '#7A4E28'))
def denim(a): return a.tile(6, 6, line('M-1 7L7-1M-1 1L1-1M5 7L7 5', '#6F8FD0', .8, o=.42) + line('M2 7L7 2', '#1C3368', .7, o=.4))
def stitch(d, c='#F2A03D'): return line(d, '#1B2F66', 3.4, o=.35, t='translate(0 1.4)') + line(d, c, 2.4, dash='7 5')
def polaroid(a, art, w=112, tape=0): f = a.clip(rect(-w * .42, -w * .52, w * .84, w * .78, '#000')); return rect(-w * .5 + 3, -w * .58 + 5, w, w * 1.16, '#0F1B40', 2, o=.35) + rect(-w * .5, -w * .58, w, w * 1.16, '#FFFFFF', 2) + f'<g clip-path="{f}">{art}</g>' + at(0, -w * .58, rect(-w * .2, -8, w * .4, 16, CS[tape][0], o=.88), r=-4)
def ph_beach(a): return rect(-60, -70, 120, 120, a.lin('#FF8FA8', '#FFC46B', '#FFE9A0')) + circ(8, -14, 15, '#FFF6D0') + rect(-60, -8, 120, 20, '#2FA9B8') + line('M-6-2H20M-12 4H28', '#FFF6D0', 2) + path('M-60 12Q0 4 60 14V60H-60Z', '#F2CF98') + ''.join(at(x, y, a.sym(ell(-3, 0, 2.4, 4.4, '#C99A5E') + ell(4, 5, 2.4, 4.4, '#C99A5E')), r=20) for x, y in ((-26, 18), (-10, 20), (6, 18), (22, 21)))
def ph_chai(a):   # four cutting chai glasses touching
    g_ = lambda c: path('M-9-24H9L7 6H-7Z', '#fff', o=.45) + path('M-8-17H8L6.600 5H-6.600Z', c) + line('M-8.500-20L-6.500 5', '#fff', 1.3, o=.9) + ell(0, -17, 8, 2, '#E8B27A')
    return rect(-60, -70, 120, 130, a.lin('#1FC7B6', '#0E8F88')) + ''.join(circ(x, y, 3, '#8FEDE2', o=.6) for x in range(-50, 60, 20) for y in range(-60, 0, 18)) + rect(-60, 12, 120, 60, '#F4E3C8') + ''.join(at(x, 14, g_('#C27A3E'), r=r) for x, r in ((-31, 7), (-10, 2), (11, -2), (32, -7))) + ''.join(line(f'M{x}-18q-5-7 0-13t0-12', '#fff', 1.8, o=.75) for x in (-29, -10, 11, 30))
def ph_scooter(a): return rect(-60, -70, 120, 130, a.lin('#C6B6FF', '#FFE3EE')) + path('M-60-4Q-30-34 0-14T60-20V60H-60Z', '#7FCBA0') + rect(-60, 14, 120, 50, '#565A78') + line('M-52 26H56', '#fff', 2.4, dash='10 8') + ''.join(circ(x, 14, 10, '#22253C') + circ(x, 14, 4, '#D8DCEC') for x in (-22, 25)) + path('M-36 8C-36-12-18-16-6-10L-2 4H10L18-22L24-24L28 6L14 12H-12Z', '#FF4F8B') + rect(-31, -18, 27, 6, '#3A2A2A', 3) + line('M19-26L12-33', '#22253C', 3) + circ(22, -18, 3.4, '#FFF4B0')
def smiley(r=13, c='#FFE04A'): return circ(0, 0, r, c, stroke=INK, sw=r * .14) + circ(-r * .34, -r * .2, r * .12, INK) + circ(r * .34, -r * .2, r * .12, INK) + line(f'M{-r*.45} {r*.2}Q0 {r*.72} {r*.45} {r*.2}', INK, r * .15)
def heart(s, c, **k): return path(f'M0 {s*.8}C{-s*1.5} {-s*.2} {-s*.8} {-s*1.1} 0 {-s*.35}C{s*.8} {-s*1.1} {s*1.5} {-s*.2} 0 {s*.8}Z', c, **k)
def doodles(a, pts, c): f = [lambda c: line('M-9 0Q-4.500-9 0 0T9 0T18 0', c, 3), lambda c: star5(10, c), lambda c: heart(9, 'none', stroke=c, sw=3), lambda c: line('M0-9V9M-8-4.500L8 4.500M8-4.500L-8 4.500', c, 3), lambda c: circ(0, 0, 7, 'none', stroke=c, sw=3), lambda c: line('M-8 6L0-8L8 6Z', c, 3)]; return ''.join(at(x, y, f[i % 6](c[i % len(c)]), r=(i * 37) % 60 - 30) for i, (x, y) in enumerate(pts))
def pin(a): m = a.lin('#FFFFFF', '#9AA3C0', '#F2F4FB'); return line('M-52 5H46', '#0F1B40', 4, o=.35, t='translate(1 4)') + line('M-50-7H40', '#D7DCEC', 3.6) + line('M-50 6H44', '#C2C9DF', 3.6) + circ(-52, -.5, 6.6, 'none', stroke='#D7DCEC', sw=3.4) + path('M36-13Q58-14 58 0Q58 12 36 11Z', m)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#3F66B4', DEN, '#24407F')), rect(0, 0, 400, 820, denim(a)), stitch('M12-4V824M20-4V824M380-4V824M388-4V824'))
    a.add(path('M52 252H348V600L200 676L52 600Z', '#182C5E', o=.35, t='translate(3 7)'), path('M52 252H348V600L200 676L52 600Z', a.lin('#4A72C2', '#34569F')), path('M52 252H348V600L200 676L52 600Z', denim(a)), rect(52, 252, 296, 30, '#1C3368', o=.16), stitch('M60 260H340V595L200 667L60 595Z'), stitch('M68 284H332M68 268V591L200 658L332 591V268'), stitch('M80 470Q140 420 200 470Q260 420 320 470'), *(circ(x, 262, 5.4, '#D98B45', stroke='#8A4E1C', sw=1.4) for x in (62, 338)))
    y0, n, u = 256, 19, 17
    tail = ''.join(line(f'M{(i-2)*u*.7} 0Q{(i-2)*12} 26 {(i-2)*13+3} {50+(i%2)*9}', CS[i][1], 7.5) + line(f'M{(i-2)*u*.7} 0Q{(i-2)*12} 26 {(i-2)*13+3} {50+(i%2)*9}', CS[i][0], 5.4) for i in range(5))
    a.add(g('fd-tail', at(200, y0 + n * u, tail + rect(-30, -8, 60, 17, INK, 8) + rect(-26, -5, 52, 5, '#5A4C9A', 3))))
    a.add(at(200, y0, braid(a, n, u, lambda i, r, x: g(f'fd-s s{i}', x, st=f'--d:{r*28}ms'))))
    for i in (0, 4, 1, 3, 2):
        x = 52 + i * 74; m, dk, lt = CS[i]; k = (i - 2); d = f'M{200+k*9} 252C{200+k*34} 330 {200+k*98-14} 380 {200+k*96} 460S{x+20} 560 {x} 628'
        a.add(g(f'fd-l l{i}', line(d, '#0F1B40', 7, o=.28, t='translate(2 5)') + line(d, dk, 7) + line(d, m, 5) + path(d, 'none', stroke=lt, sw=1.5, dash='4 5')), g(f'fd-t t{i}', circ(x, 642, 32, '#fff', fo=0), at(x, 642, spool(a, i)), tap=True))
    a.add(at(200, 250, pin(a)))
    a.add(g('fd-ch', at(200, 410, circ(2, 4, 25, '#0F1B40', o=.35) + smiley(25))))
    a.add(g('fd-p p0', at(78, 372, polaroid(a, ph_chai(a), 116, 0), r=-10)), g('fd-p p1', at(328, 430, polaroid(a, ph_beach(a), 116, 3), r=9)), g('fd-p p2', at(86, 566, polaroid(a, ph_scooter(a), 116, 2), r=7)))
    a.add(g('fd-d', doodles(a, ((316, 306), (300, 566), (340, 604), (276, 620), (44, 470), (336, 524), (30, 690), (366, 700)), ('#FFE04A', '#FFFFFF', '#FF8DB4', '#8FEDE2'))))
def run(a, l, u):   # a long plait of length l from one ten-row block
    n = max(1, round(l / u / 10)); b = a.sym(braid(a, 10, 10)); k = l / n / 100; return ''.join(at(0, i * l / n, b, s=k) for i in range(n))
def frame(a, W, H, bg='#F1ECFF'):
    u = 7.6 if W < 800 else 9; m = 24 if W < 800 else 34
    a.add(rect(0, 0, W, H, bg)); v, hz = run(a, H - 2 * m, u), run(a, W - 2 * m, u)
    a.add(at(m, m, v), at(W - m, m, v), at(W - m, m, hz, r=90), at(W - m, H - m, hz, r=90), *(at(x, y, circ(0, 0, 25 if W < 800 else 34, bg) + smiley(20 if W < 800 else 27, CS[i][0])) for i, (x, y) in enumerate(((m, m), (W - m, m), (W - m, H - m), (m, H - m)))))
def cover(a):
    frame(a, 400, 820); a.add(at(112, 124, polaroid(a, ph_chai(a), 84, 0), r=-9), at(204, 112, polaroid(a, ph_scooter(a), 84, 2), r=4), at(292, 128, polaroid(a, ph_beach(a), 84, 3), r=10))
    a.add(doodles(a, ((66, 196), (334, 214), (72, 716), (330, 704), (120, 758), (276, 756), (200, 746)), ('#FF4F8B', '#8A6BFF', '#0FA89A', '#F08A00')))
def wide(a):
    frame(a, 1440, 900)
    for x, y, ar, w, t, r in ((230, 270, ph_chai, 230, 0, -8), (226, 600, ph_scooter, 230, 2, 7), (1212, 280, ph_beach, 230, 3, 8), (1206, 610, ph_chai, 0, 1, -6)):
        if w: a.add(at(x, y, polaroid(a, ar(a), 116, t), s=w / 116, r=r))
    a.add(at(1206, 610, polaroid(a, rect(-60, -70, 120, 130, a.lin('#FFE04A', '#FF9F1C')) + at(0, -44, braid(a, 9, 11)), 116, 4), s=1.98, r=-7))
    a.add(doodles(a, ((420, 170), (400, 450), (430, 740), (1010, 160), (1040, 450), (1000, 750), (720, 800), (560, 790), (880, 796), (720, 110)), ('#FF4F8B', '#8A6BFF', '#0FA89A', '#F08A00')))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 820); cover(a); a.save(OUT + 'cover.svg')
a = Art(1440, 900); wide(a); a.save(OUT + 'wide.svg')
a = Art(220, 40); a.add(at(210, 20, run(a, 200, 6.6), r=90), at(110, 20, circ(0, 0, 19, '#F1ECFF') + smiley(16))); a.save(OUT + 'divider.svg')
a = Art(50, 85); b = a.sym(braid(a, 10, 8.5)); a.add(*(at(25, y, b) for y in (-85, 0, 85))); a.save(OUT + 'braid.svg')
a = Art(40, 40); a.add(at(20, 20, smiley(18))); a.save(OUT + 'smiley.svg')
for f in ('cover', 'wide'): s = open(OUT + f + '.svg').read(); open(OUT + f + '.svg', 'w').write(s.replace('<svg ', '<svg preserveAspectRatio="none" ', 1))
