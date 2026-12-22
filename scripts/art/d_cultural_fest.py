"""Cultural fest (cultural-fest-001): a block-printed folk poster that puts itself together: mask, dance hands, dhol, palette, mike."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/cultural-fest-001/assets/')
I, Y, M, G, P, O, W, T = '#23256B', '#FFC93C', '#B3202E', '#157A5A', '#F0467E', '#F47A20', '#FFF8E4', '#18A3A8'   # indigo, turmeric, madder, leaf, pink, orange, white, teal
def pr(d, f, sw=3, off=2.2): return path(d, f, t=f'translate({off} {off})') + path(d, 'none', stroke=I, sw=sw, join='round', cap='round')   # the colour block sits a little off the ink, as in hand printing
def disc(x, y, r, f, sw=2.6): return circ(x + 1.6, y + 1.6, r, f) + circ(x, y, r, 'none', stroke=I, sw=sw)
def buti(r, a_, b, n=8): return ring(n, r * .3, petal(r * .72, r * .3, a_, stroke=I, sw=r * .06)) + circ(0, 0, r * .3, b, stroke=I, sw=r * .06) + ring(8, r * .15, circ(0, 0, r * .05, I))
def mask():   # a painted folk-theatre mask with a crown of leaves; about 230 wide, 250 high, centre (0,0)
    o = ''.join(at(*pt(66, -90 + an), pr('M0 6C-19 -8 -19 -48 0 -72C19 -48 19 -8 0 6Z', c) + line('M0 -8V-46M0 -20l-7 -8M0 -20l7 -8M0 -33l-6 -7M0 -33l6 -7', I if c in (Y, P, W, O, T) else W, 1.8), r=an) for an, c in ((-78, G), (78, G), (-52, P), (52, P), (-26, T), (26, T), (0, M)))
    o += pr('M-80 -28C-74 -86 74 -86 80 -28L66 -18C52 -58 -52 -58 -66 -18Z', M) + ''.join(disc(x, y, 6, Y, 2) for x, y in ((-62, -40), (-40, -58), (-14, -67), (14, -67), (40, -58), (62, -40)))
    o += ''.join(disc(s * 80, 18, 19, Y) + disc(s * 80, 18, 9, P, 2) + pr(f'M{s*80} 40l-6 20h12z', G, 2.4) for s in (-1, 1))
    o += pr('M-68 -20C-56 -56 56 -56 68 -20C76 30 40 92 0 100C-40 92 -76 30 -68 -20Z', O, 3.4)
    o += line('M-58 -8Q-36 -30 -12 -10M58 -8Q36 -30 12 -10', I, 6) + ''.join(path(f'M{s*56} 12Q{s*34} -12 {s*11} 12Q{s*34} 28 {s*56} 12Z', W, stroke=I, sw=3) + circ(s * 33, 10, 9.5, I) + circ(s * 30, 7, 3, W) for s in (-1, 1))
    o += line('M-5 10Q-9 34 -13 38Q-7 47 0 43Q7 47 13 38Q9 34 5 10', I, 3) + path('M-22 66Q-10 56 0 62Q10 56 22 66Q0 84 -22 66Z', M, stroke=I, sw=3) + line('M-22 66Q0 70 22 66', I, 2)
    o += ''.join(line(f'M{s*5} 53Q{s*24} 46 {s*38} 54Q{s*50} 58 {s*48} 44', I, 6) + at(s * 44, 36, ring(6, 5, circ(0, 0, 2.4, W)) + circ(0, 0, 2.6, M)) for s in (-1, 1))
    return o + at(0, -30, ring(8, 8, circ(0, 0, 2.6, W)) + circ(0, 0, 4.4, P)) + ''.join(circ(x, 86 - abs(x) * .35, 2.2, W) for x in (-16, -8, 0, 8, 16))
def hand(sleeve=P):   # the open lotus hand of Indian dance, fingertips and palm red with alta; wrist at (0,0)
    f = [(-20, -58, -66, -92, -50, -116), (-10, -66, -34, -112, -14, -138), (2, -68, 2, -118, 18, -142), (14, -64, 36, -106, 52, -124), (22, -52, 58, -70, 76, -72)]; o = ''
    dd = [f'M{x0} {y0}Q{x1*.9:.0f} {y1*.92:.0f} {x2} {y2}' for x0, y0, x1, y1, x2, y2 in f]
    o += ''.join(line(d, I, 20) for d in dd) + path('M-15 4L-17 -20C-34 -34 -34 -66 -14 -74C2 -80 26 -76 32 -58C38 -40 22 -28 17 -20L15 4Z', '#D98A55', stroke=I, sw=5, join='round') + ''.join(line(d, '#D98A55', 14.4) for d in dd)
    o += ''.join(line(f'M{x2} {y2}L{x2-(x2-x1)*.2:.1f} {y2-(y2-y1)*.32:.1f}', M, 14.4) for x0, y0, x1, y1, x2, y2 in f) + circ(3, -47, 13, M) + ring(10, 18.5, circ(0, 0, 1.9, M)) .replace('<g ', '<g ', 1).join(('<g transform="translate(3 -47)">', '</g>'))
    o += ''.join(rect(-19, y, 38, 6, c, 3, stroke=I, sw=2) for y, c in ((-14, Y), (-6, G), (2, Y))) + pr('M-20 10H20L34 62Q0 74 -34 62Z', sleeve) + line('M-29 48Q0 58 29 48', Y, 4) + ''.join(circ(x, 32, 3, W) for x in (-12, 0, 12))
    return o
def dholak(w=190):
    o = pr('M-92 -44Q0 -66 92 -44V44Q0 66 -92 44Z', M, 3.6) + ''.join(line(f'M{-92+i*184/7:.0f} {-46-12*(1-abs(i-3.5)/3.5):.0f}L{-92+(i+.5)*184/7:.0f} {48+12*(1-abs(i-3)/3.5):.0f}L{-92+(i+1)*184/7:.0f} {-46-12*(1-abs(i-2.5)/3.5):.0f}', Y, 3.6) for i in range(7))
    o += path('M-92 -9Q0 -14 92 -9V11Q0 16 -92 11Z', I) + ''.join(at(-76 + i * 25.4, 1, buti(9, (P, Y, W)[i % 3], O, 6)) for i in range(7))
    return f'<g transform="scale({w/190:.3f})">' + o + ''.join(ell(s * 92 + 2, 2, 19, 47, W) + ell(s * 92, 0, 19, 47, 'none', stroke=I, sw=3.6) + ell(s * 92, 0, 13, 36, 'none', stroke=G, sw=3) for s in (-1, 1)) + ell(-92, 0, 7, 17, I) + '</g>'
def palette():
    return pr('M-62 6C-66 -34 -22 -56 22 -48C62 -42 74 -8 56 14C44 28 26 12 16 24C8 38 18 52 -8 54C-42 56 -60 34 -62 6Z', W, 3.4) + ''.join(disc(x, y, r, c, 2.4) for x, y, r, c in ((-38, -8, 11, M), (-14, -28, 11, Y), (16, -30, 11, T), (40, -10, 11, P), (-36, 22, 10, G))) + at(-4, 30, circ(0, 0, 7, I)) + at(20, 16, rect(-4.5, -108, 9, 78, O, 4, stroke=I, sw=2.6) + rect(-6, -34, 12, 14, '#CFD5E6', 1, stroke=I, sw=2.4) + path('M-7 -20H7C10 -8 4 0 0 10C-4 0 -10 -8 -7 -20Z', M, stroke=I, sw=2.6), r=38)
def mike():
    return pr('M-11 -4H11L7 104Q0 110 -7 104Z', T, 3.2) + rect(-15, -12, 30, 12, Y, 3, stroke=I, sw=3) + disc(0, -42, 31, P, 3.4) + line('M-28 -54Q0 -44 28 -54M-31 -40Q0 -30 31 -40M-26 -26Q0 -16 26 -26M-14 -70Q-22 -42 -12 -14M14 -70Q22 -42 12 -14M0 -73V-12', I, 2) + rect(-5, 18, 10, 18, W, 4, stroke=I, sw=2.2)
def ghungroo(n=11, w=270, sag=34):
    q = [(-w/2 + w * i / (n - 1), 4 * sag * (i / (n - 1)) * (1 - i / (n - 1))) for i in range(n)]
    return line(f'M{-w/2} 0Q0 {sag*2} {w/2} 0', M, 6) + ''.join(at(x, y + 9, disc(0, 0, 10.5, Y, 2.6) + line('M-7 3H7M0 3V9', I, 2.4) + circ(0, -10, 2.6, I)) for x, y in q)
def sunring(r=150):   # the printed wheel behind the mask
    return circ(3, 3, r, M) + circ(0, 0, r, 'none', stroke=I, sw=4) + ring(28, r * .84, petal(round(r * .15), round(r * .06), Y)) + circ(0, 0, r * .8, I) + ring(20, r * .57, petal(r * .21, r * .07, T)) + ring(20, r * .7, circ(0, 0, 3, W), a0=9) + circ(0, 0, r * .55, Y)
def leafy(c=G): return pr('M0 0C-30 -16 -30 -58 0 -86C30 -58 30 -16 0 0Z', c) + line('M0 0V-66M0 -18l-13 -13M0 -18l13 -13M0 -36l-11 -11M0 -36l11 -11', W, 2.4)
def paisley(c=M, d=Y): return pr('M-2 26C-28 22 -26 -14 0 -20C14 -24 24 -34 14 -44C34 -36 34 -4 22 12C14 24 8 28 -2 26Z', c, 2.6, 1.6) + at(2, 4, buti(11, d, P, 6))
def border_tile(): return rect(0, 0, 22, 44, I) + at(11, 11, buti(9, Y, M, 6)) + path('M11 24L19 33L11 42L3 33Z', P) + circ(11, 33, 3, W) + line('M1.5 0V44M20.5 0V44', Y, 1.4)
def ground(a, w, h, c='#FFC93C'): return rect(0, 0, w, h, c) + rect(0, 0, w, h, a.tile(56, 56, at(14, 14, ring(6, 2.2, petal(6, 2.2, O))) + at(42, 42, path('M0 -4L4 0L0 4L-4 0Z', O))), o=.5)
def once(a):   # draw-once versions of the repeated pieces, to keep the files small
    global hand, sunring, leafy, dholak, palette, ghungroo
    f0 = [f if not hasattr(f, 'raw') else f.raw for f in (hand, sunring, leafy, dholak, palette, ghungroo)]
    def mk(f):
        n = lambda *x: a.sym(f(*x)); n.raw = f; return n
    hand, sunring, leafy, dholak, palette, ghungroo = map(mk, f0)
def scene():
    a = Art(400, 820); once(a); a.add(ground(a, 400, 820), g('cf-rays', at(200, 392, ring(20, 0, path('M0 0L-46 -560H46Z', '#FFB01F')))))
    side = a.sym(''.join(at(0, 44 * i, a.sym(border_tile())) for i in range(19)))
    a.add(at(13, -8, side), at(365, -8, side), rect(35, 0, 3, 820, M), rect(362, 0, 3, 820, M))
    a.add(g('cf-ghost', circ(200, 392, 128, 'none', stroke=I, sw=2.4, dash='3 10', cap='round', o=.55)))
    lay = lambda n, x, y, art: a.add(at(x, y, g(f'cf-p cf-{n}', art)))
    for i, (x, y, r, c) in enumerate(((64, 640, -62, G), (336, 640, 62, G), (74, 672, -96, T), (326, 672, 96, T))): lay(f'l{i}', x + (50 if x < 200 else -50), y, at(0, 0, leafy(c), r=r, s=.95))
    lay('sun', 200, 392, sunring(128)); lay('hl', 104, 586, at(0, 0, hand(P), r=-16, s=.86)); lay('hr', 296, 586, at(0, 0, hand(G), r=16, s=.86, sx=-1))
    lay('mask', 200, 396, mask()); lay('pal', 76, 306, at(0, 0, palette(), s=.62, r=-14)); lay('mike', 330, 292, at(0, 0, mike(), s=.62, r=20)); lay('dhol', 200, 628, dholak(186)); lay('bell', 200, 684, ghungroo(11, 230, 14))
    for i, (x, y, r, c, d) in enumerate(((60, 408, 17, P, W), (340, 408, 17, P, W), (200, 772, 20, M, W), (112, 776, 14, G, W), (288, 776, 14, G, W))): lay(f'f{i}', x, y, at(0, 0, buti(r, c, d)))
    a.save(OUT + 'scene.svg')
def frame(w, h, name, wide=False):
    a = Art(w, h); once(a); a.add(ground(a, w, h)); n = h // 44 + 1; side = a.sym(''.join(at(0, 44 * i, a.sym(border_tile())) for i in range(n))); m = w // 44 + 1
    a.add(at(0, 0, side), at(w - 22, 0, side)); top = a.sym(''.join(at(44 * i + 44, 0, a.sym(border_tile()), r=90) for i in range(m))); a.add(at(0, 0, top), at(0, h - 22, top), rect(24, 24, w - 48, h - 48, 'none', stroke=M, sw=3))
    if wide:
        for s, X in ((1, 232), (-1, 1208)): a.add(at(X, 330, sunring(168)), *(at(X + dx, 330 + dy, leafy(c), r=r, s=1.2) for dx, dy, r, c in ((-130, -130, -45, G), (130, -130, 45, G))))
        a.add(at(232, 330, mask(), s=1.18), at(120, 640, hand(P), s=1.25, r=-14), at(350, 640, hand(G), s=1.25, r=14, sx=-1), at(234, 736, dholak(250)), at(232, 818, ghungroo(13, 330, 20)))
        a.add(at(1208, 322, palette(), s=2), at(1096, 600, hand(T), s=1.25, r=-10), at(1316, 566, mike(), s=1.5, r=14), at(1208, 736, dholak(230)), at(1208, 814, ghungroo(13, 330, 20)))
        a.add(*(at(x, y, buti(r, c, d)) for x, y, r, c, d in ((66, 66, 30, P, W), (1374, 66, 30, P, W), (400, 90, 24, M, W), (1040, 90, 24, M, W), (560, 826, 26, P, W), (720, 836, 32, M, W), (880, 826, 26, P, W), (640, 846, 14, G, W), (800, 846, 14, G, W), (470, 846, 14, T, W), (970, 846, 14, T, W))))
    else:
        c = a.clip(rect(22, 22, w - 44, h - 44, '#000'))
        a.add(f'<g clip-path="{c}">', at(200, 112, sunring(104)), at(200, 118, mask(), s=.74), at(84, 170, hand(P), s=.66, r=-10), at(316, 170, hand(G), s=.66, r=10, sx=-1), '</g>')
        a.add(at(200, 738, dholak(150)), at(92, 744, palette(), s=.8), at(312, 716, mike(), s=.66, r=16), *(at(x, y, buti(r, c_, W)) for x, y, r, c_ in ((50, 236, 13, M), (350, 236, 13, M))))
    s = a.svg().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(OUT + name, 'w').write(s); print(name, len(s) // 1024, 'KB')
scene(); frame(400, 820, 'cover.svg'); frame(1440, 900, 'wide.svg', True)
a = Art(260, 44); a.add(line('M6 22H84M176 22H254', I, 2.4, dash='1 7'), at(130, 22, buti(21, M, Y)), at(100, 24, paisley(P, Y), s=.42, r=-20), at(160, 24, paisley(P, Y), s=.42, r=20, sx=-1)); a.save(OUT + 'divider.svg')
