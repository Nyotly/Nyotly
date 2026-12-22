"""Music recital (music-recital-001): a walnut desk, a grand sheet of music, a violin. The bow crosses the strings and the notes fly up to the staff like birds."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/music-recital-001/assets/')
INK, WAL, WAL2 = '#27304A', '#6B3A20', '#43210F'
def spline(k, n=10):
    q = [k[0]] + list(k) + [k[-1]]; out = []
    for i in range(1, len(q) - 2):
        for j in range(n): t = j / n; out.append(tuple(.5 * (2*q[i][m] + (q[i+1][m]-q[i-1][m])*t + (2*q[i-1][m]-5*q[i][m]+4*q[i+1][m]-q[i+2][m])*t*t + (3*q[i][m]-q[i-1][m]-3*q[i+1][m]+q[i+2][m])*t**3) for m in range(len(k[0]))))
    return out + [tuple(k[-1])]
def limb(pts, f, **k):   # a tapering limb through (x, y, width) points
    c = spline(pts); L = []; Q = []
    for i, (x, y, w) in enumerate(c):
        a, b = c[max(0, i-1)], c[min(len(c)-1, i+1)]; d = math.atan2(b[1]-a[1], b[0]-a[0]); s, o = math.sin(d) * w / 2, math.cos(d) * w / 2; L.append((x+s, y-o)); Q.append((x-s, y+o))
    return path('M' + 'L'.join(f'{x:.1f} {y:.1f}' for x, y in L + Q[::-1]) + 'Z', f, **k) + circ(c[0][0], c[0][1], c[0][2] / 2, f) + circ(c[-1][0], c[-1][1], c[-1][2] / 2, f)
def clef(g_, c=INK):   # treble clef; (0,0) is on the G line, g_ is the gap between two lines
    P = [(.12, .5, .1), (-.42, .25, .2), (-.36, -.5, .24), (.25, -.78, .3), (.88, -.2, .34), (.74, .62, .3), (.05, 1.02, .24), (-.8, .8, .3), (-1.24, 0, .38), (-1.0, -.95, .36), (-.3, -1.9, .32), (.3, -2.75, .32), (.52, -3.6, .26), (.28, -4.3, .12), (-.06, -4.1, .16), (-.28, -3.3, .2), (-.12, -2.1, .17), (.18, -.4, .17), (.48, 1.3, .17), (.5, 2.1, .18), (.12, 2.62, .16), (-.4, 2.45, .14)]
    return limb([(x * g_, y * g_, w * g_) for x, y, w in P], c) + circ(-.3 * g_, 2.12 * g_, .34 * g_, c)
def notebird(a, c=INK, wing='#7E93B5', kind=0, up=True):   # a note that is a small bird: the head of the note is its body, the flag is a feather. About 34 high, body at (0,0)
    st = line('M8.4 -3V-31', c, 2) if up else line('M-8.4 3V31', c, 2)
    fl = {0: '', 1: path('M8.4 -32C9 -23 20 -21 17.4 -8.5C16.6 -15.5 11 -18 8.4 -19Z', c), 2: line('M8.4 -30L36 -36', c, 5) + line('M36 -36V-9', c, 2)}[kind]
    body = at(0, 0, ell(0, 0, 10, 7.2, c), r=-20) + path('M-7 1.6L-18.5 6.6L-16.5 1L-19 -2.2L-8 -2.6Z', c) + path('M-1.6 1.6C-7 -1.2 -11 -9.6 -9.4 -14.4C-3 -13 4.6 -6.4 4.6 -.8C3 2 .4 2.4 -1.6 1.6Z', wing) + line('M-6.4 -9.8Q-2.4 -7 .6 -2', '#fff', .9, o=.7)
    beak = path('M9 -5.4L16.6 -3.8L9.4 -.8Z', '#D9803A') + circ(6.4, -4.2, 1.9, '#fff') + circ(6.9, -4.2, .95, '#141B2E')
    return st + fl + body + beak + (at(27.6, -5, body + beak) if kind == 2 else '')
def grain(a, x, y, w, h, n=16, vert=False, c='#2E1508'):
    r = a.rng; o = ''
    for i in range(n):
        q = y + h * (i + r.uniform(.1, .9)) / n; k = r.uniform(-9, 9); o += line(f'M{x} {q:.0f}C{x+w*.3:.0f} {q+k:.0f} {x+w*.6:.0f} {q-k:.0f} {x+w} {q+k*.4:.0f}', c, round(r.uniform(.6, 2.2), 1), o=round(r.uniform(.12, .36), 2))
    return o
HALF = [(0, -100), (30, -103, 51, -87, 48.5, -60), (47.5, -46, 42, -42, 47.5, -33), (34, -21, 33, 8, 50, 21), (45, 28, 59, 40, 59, 62), (59, 90, 34, 101, 0, 100)]
def outline(k=1):
    r = f'M0 {-100*k}' + ''.join('C%.1f %.1f %.1f %.1f %.1f %.1f' % tuple(v * k for v in s) for s in HALF[1:]); back = ''
    ends = [HALF[0]] + [s[4:] for s in HALF[1:]]
    for i in range(len(HALF) - 1, 0, -1): s = HALF[i]; e = ends[i-1]; back += 'C%.1f %.1f %.1f %.1f %.1f %.1f' % tuple(v * k for v in (-s[2], s[3], -s[0], s[1], -e[0], e[1]))
    return r + back + 'Z'
def violin(a, strings=True):   # seen from the front, scroll at the top; the middle of the body is (0,0), the scroll ends at about (0,-238)
    top = a.rad(('#F0AE5E', 0), ('#D07A32', .5), ('#93441A', .86), ('#6E2F12', 1), cx=.44, cy=.42, r=.66); eb = a.lin('#15110F', '#4A423D', '#1C1614', a=0); o = path(outline(1.03), '#4A1E0B') + path(outline(1), top) + path(outline(.945), 'none', stroke='#5A230C', sw=1.4)
    cl = a.clip(path(outline(.94))); o += f'<g clip-path="{cl}">' + ''.join(line(f'M{x} -104C{x+3} -40 {x-3} 40 {x+1} 104', '#7C3512', 1, o=.3) for x in range(-54, 58, 7)) + ell(-22, -58, 20, 32, '#FFE2AE', o=.28) + ell(-28, 58, 20, 28, '#FFE2AE', o=.22) + '</g>'
    f = path('M0 -24C-7 -24 -8 -14 -3.4 -8C1 -2 4.6 4 5.6 12C6.6 21 0 25 -4 21.6C-1 21 2 18 1.6 12C1 4 -3.4 0 -7 -7C-11 -15 -8 -27 0 -27C5 -27 5 -21.5 2 -21.5Z', '#220E05') + circ(2.6, -22.6, 3.1, '#220E05') + circ(-5.4, 20, 3.4, '#220E05') + line('M-6 1L5 -2', '#220E05', 1.4)
    o += at(28, 6, f, r=-7, sx=-1) + at(-28, 6, f, r=7)
    o += path('M-9 96L-12 34Q0 26 12 34L9 96Q0 101 -9 96Z', eb) + path('M-12 34Q0 26 12 34L11.6 40Q0 33 -11.6 40Z', '#E7DCC8', o=.75) + path('M-50 66C-56 84 -34 99 -8 95C-6 84 -14 80 -20 74C-28 62 -44 56 -50 66Z', a.lin('#4A423D', '#120E0C')) + line('M-46 70C-40 64 -30 70 -24 78', '#8A7F78', 1.2, o=.8)
    # neck, board, peg box, scroll
    o += path('M-9 -98H9L6.5 -176H-6.5Z', '#8A421A') + path('M-7 -174C-8 -196 -6 -206 -5 -214H5C6 -206 8 -196 7 -174Z', a.lin('#5E2B10', '#B9662C', '#5E2B10', a=0)) + path('M-3 -178V-206H3V-178Z', '#1E0D05') + circ(0, -223, 12, a.rad('#D98A45', '#7A3614')) + line('M1 -221A3.2 3.2 0 1 1 3.4 -226.5M-4.6 -217A8.2 8.2 0 1 1 7.4 -219', '#4A1E0B', 1.8)
    for x, y in ((-1, -182), (1, -188), (-1, -196), (1, -202)): o += rect(min(0, x * 20), y - 1.4, 20, 2.8, '#1C1614') + ell(x * 21, y, 4.6, 3.8, eb)
    o += path('M-11.5 -20Q0 -24 11.5 -20L7 -174H-7Z', eb) + path('M-7 -176H7V-172H-7Z', '#EFE6D2')
    if strings: o += path('M-15 14L-13 8Q0 -1 13 8L15 14H9Q8 10 4 10L3 14H-3L-4 10Q-8 10 -9 14Z', '#F1D3A0', stroke='#8A5A2A', sw=.7) + ''.join(line(f'M{x*4} -174L{x*7.4} {4+abs(x)*1.6}L{x*5.4} 34', c, .9) for x, c in ((-1.4, '#F6EBD6'), (-.5, '#F6EBD6'), (.5, '#E3E8F0'), (1.4, '#E3E8F0')))
    return o
def bow(a, l=380):   # lies along x, middle at (0,0); the tip is on the left, the frog on the right; hair below the stick
    return line(f'M{-l/2+8} 5H{l/2-22}', '#F7F1E4', 4) + line(f'M{-l/2+8} 6.6H{l/2-22}', '#CDBF9F', .8) + path(f'M{-l/2} -6C{-l/2+3} -11 {-l/2+12} -10 {-l/2+18} -7.6C{-l*.1} -2 {l*.2} -4 {l/2+4} -7V-2.6C{l*.2} 0 {-l*.1} 2 {-l/2+20} -3L{-l/2+12} 7H{-l/2+7}Z', a.lin('#B5622A', '#5E2810')) \
        + path(f'M{l/2-34} -3H{l/2-6}V8Q{l/2-20} 11 {l/2-34} 7Z', '#1C1614') + circ(l / 2 - 19, 2.6, 3, '#E8EEF6') + rect(l / 2 - 4, -8, 11, 7, '#D7DCE4', 2) + rect(l / 2 - 66, -5.6, 28, 5.6, '#C7CFDB', 1) + ''.join(line(f'M{l/2-64+i*3.4} -5.6V0', '#7C889C', .7) for i in range(8))
def wires(f, x0, x1, gap, c=INK, w=1.3, o=1): return ''.join(line('M' + 'L'.join(f'{x} {f(x)+(i-2)*gap:.1f}' for x in range(x0, x1 + 1, 10)), c, w, o=o) for i in range(5))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#7A4526', '#623318', '#4A2310')), *(rect(x, 0, 1.6, 820, '#2E1508', o=.55) for x in ()), grain(a, 0, 0, 400, 820, 44), rect(0, 640, 400, 2, '#2E1508', o=.5))
    sx, sy, sw, sh = 20, 34, 360, 640
    sheet = lambda dx, dy, f, r: at(200 + dx, 354 + dy, rect(-sw / 2, -sh / 2, sw, sh, f, 3), r=r)
    a.add(sheet(8, 12, '#1D0C04', -1.4).replace('/>', ' opacity=".4"/>'), sheet(0, 4, '#C6D2E0', 1.6), at(200, 354, path('M-180 -320H180V276L138 320H-180Z', a.lin('#F3F7FB', '#E3EAF2', '#D5DFEA')) + path('M138 320C142 300 140 286 136 274C150 280 166 280 180 276Z', a.lin('#FFFFFF', '#AEBED0', a=30)), r=-1.4))
    a.add(path('M20 34L250 30L60 660L20 664Z', '#FFFFFF', o=.32), path('M290 30L340 28L170 668L118 668Z', '#FFFFFF', o=.26))
    f = lambda x: 338 - 78 * (x / 400) + 17 * math.sin(x / 400 * 2 * math.pi + .4)
    a.add(wires(f, 36, 364, 12.5), line(f'M364 {f(364)-25:.1f}V{f(364)+25:.1f}', INK, 3.4), line(f'M358.5 {f(358)-25:.1f}V{f(358)+25:.1f}', INK, 1.2), at(62, f(62) + 12.5, clef(12.5)))
    h = lambda y0: (lambda x: y0 - x * .0245)
    for y0 in (452, 540, 628):
        a.add(wires(h(y0), 40, 362, 8.5, '#5C6C8A', .9, .75), at(54, y0 + 7.5, clef(8.5, '#5C6C8A')))
        for i in range(9):
            x = 88 + i * 31; p = (0, 2, 1, 3, 4, 2, 3, 1, 0)[(i + y0) % 9]; y = h(y0)(x) + 17 - p * 4.25 - 6; a.add(at(x, y, at(0, 0, ell(0, 0, 5, 3.7, '#5C6C8A'), r=-20) + line('M4.4 -1.5V-22', '#5C6C8A', 1.2) + (line('M4.4 -20.5L35.4 -21.6', '#5C6C8A', 3) if i % 3 == 1 and i < 8 else ''), 1))
    # violin on the sheet, its shadow, and the bow that crosses it
    V = lambda art: at(158, 578, art, s=1.13, r=39)
    a.add(at(168, 592, path(outline(1.05), '#1A2238', o=.34) + path('M-10 -98H10L8 -232H-8Z', '#1A2238', o=.3), s=1.13, r=39), V(violin(a)), V(g('mr-bow', at(105, -4, at(6, 12, rect(-188, -5, 384, 9, '#1A2238', 4, o=.28)) + bow(a)))))
    # nine notes; they wait inside the violin and fly up to the staff
    st = [(110, 0, 0), (148, 2, 1), (186, 1, 0), (222, 4, 2), (290, 3, 0), (332, 6, 1)]
    for i, (x, p, k) in enumerate(st):
        y = f(x) + 25 - p * 6.25; dx, dy = 158 + (i % 3) * 10 - x, 566 - y
        a.add(g('mr-x', g('mr-y', g('mr-s', at(x, y, circ(0, -12, 24, '#fff', fo=0) + a.sym(notebird(a, kind=k)))), st=f'--y:{dy:.0f}px'), st=f'--i:{i};--x:{dx:.0f}px'))
    a.add(at(54, 738, ell(3, 8, 34, 11, '#1D0C04', o=.45) + path('M-32 -6H32V4Q0 18 -32 4Z', '#8C5A12') + ell(0, -6, 32, 11, a.rad('#FFD98A', '#C98524', cx=.4, cy=.3, r=.8)) + ell(-8, -9, 12, 3.4, '#fff', o=.45)))
def tabla(a, w, h, metal, belly=0):   # one drum, stands on (0,0)
    b = belly * w; o = ell(4, 2, w * .52, 7, INK, o=.22) + path(f'M{-w*.5} {-h}C{-w*.5-b} {-h*.55} {-w*.36} 0 0 0C{w*.36} 0 {w*.5+b} {-h*.55} {w*.5} {-h}Z' if belly else f'M{-w*.5} {-h}C{-w*.62} {-h*.5} {-w*.56} {-h*.12} {-w*.46} -3Q0 6 {w*.46} -3C{w*.56} {-h*.12} {w*.62} {-h*.5} {w*.5} {-h}Z', metal)
    o += ''.join(line(f'M{-w*.5+w*i/8:.1f} {-h+w*.12:.1f}L{(-w*.5+w*(i+.5)/8)*.82:.1f} {-h*.2:.1f}L{-w*.5+w*(i+1)/8:.1f} {-h+w*.12:.1f}', '#F3E3C4', 1.3) for i in range(8)) + ell(0, -h, w * .53, w * .17, '#C99A62') + ell(0, -h - 1, w * .47, w * .145, '#F7EEDD')
    return o + ell(0 if not belly else -w * .06, -h - 1, w * .2, w * .062, '#1B1714')
def cover(a):
    a.add(rect(0, 0, 400, 480, a.lin('#B9CADC', '#D3DFEA', '#E9EFF5')), at(96, 96, glow(a, 170, '#FFFFFF', .8)), at(86, 70, cloud(120, '#fff', .55)), at(262, 42, cloud(90, '#fff', .4)), path('M0 372Q90 330 190 352T400 322V480H0Z', '#C4D2E0', o=.7), path('M0 404Q120 372 230 392T400 372V480H0Z', '#D7E1EB'))
    f = lambda x: 262 - 96 * (x / 400) + 26 * math.sin(x / 400 * 2 * math.pi + .2)
    a.add(at(322, 356, at(10, 8, path(outline(1.04), INK, o=.2)) + violin(a), s=1.1, r=7), wires(f, -10, 330, 17, INK, 1.7), at(44, f(44) + 17, clef(17)))
    for x, p, k in ((108, 1, 1), (164, 3, 0), (222, 4, 2)): a.add(at(x, f(x) + 34 - p * 8.5, a.sym(notebird(a, kind=k)), s=1.55))
    fl = lambda c: ell(0, 0, 11, 6.4, c) + path('M9 -4L19 -1L9 3Z', '#D9803A') + circ(6, -2, 1.6, '#fff') + path('M-8 0L-22 7L-20 -3Z', c) + path('M-4 -2C-14 -12 -14 -26 -8 -32C2 -24 8 -10 5 -1Z', '#7E93B5') + path('M2 -2C2 -14 8 -24 18 -26C20 -14 14 -4 6 0Z', '#A9BCD3')
    a.add(*(at(x, y, fl(INK), s=s, r=r) for x, y, s, r in ((62, 106, 1.15, -20), (132, 74, .8, -28), (214, 100, .95, -14), (262, 58, .65, -24))))
    a.add(at(74, 424, tabla(a, 82, 66, a.lin('#8FA1BC', '#F2F6FA', '#6E82A2', a=0), .16)), at(162, 428, tabla(a, 60, 74, a.lin('#4A2310', '#B9662C', '#4A2310', a=0))))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(250, 50); a.add(*(line(f'M6 {13+i*6.5}H244', '#8A9AB5', 1) for i in range(5)), at(28, 32.5, clef(6.5)), *(at(x, y, notebird(a, kind=k), s=.72) for x, y, k in ((80, 39, 0), (122, 32.5, 1), (164, 26, 0), (206, 19.5, 1)))); a.save(OUT + 'divider.svg')
