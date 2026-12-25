"""Media launch (media-launch-001): a film slate on a dark set; pull the clapper down and the screen, the lamps and the name come on."""
import os, sys, math; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/media-launch-001/assets/')
BK, TL, OR, CR = '#0A1114', '#2EC4BF', '#FF8A3C', '#F4EFE6'
def stick(a, w, h, flip=1):   # striped clapper bar from (0,0) to the right; stripes lean the other way when flip=-1
    c = a.clip(rect(0, 0, w, h, '#fff', 3)); o = rect(0, 0, w, h, CR, 3); k = h * .9
    for i in range(-1, 10): x = i * 36; o += path(f'M{x} {h if flip>0 else 0}L{x+k} {0 if flip>0 else h}H{x+k+18}L{x+18} {h if flip>0 else 0}Z', [BK, BK, '#127E7C', BK, '#D9621B'][i % 5])
    return f'<g clip-path="{c}">{o}{rect(0, 0, w, 3, "#fff", o=.5)}{rect(0, h-3, w, 3, "#000", o=.35)}</g>'
def lamp(a, s=1):   # a studio lamp with barn doors, shining to the lower right, hung from (0,0)
    m = a.lin('#4a565b', '#1a2327'); b = line('M0 -40V0', '#38454a', 5) + path('M-20 8Q-20 -6 0 -6Q20 -6 20 8', 'none', stroke='#38454a', sw=4)
    body = rect(-34, -19, 44, 38, m, 7) + ''.join(rect(-28 + i*7, -13, 3, 26, '#0A1114', 1, o=.6) for i in range(4)) + rect(10, -22, 8, 44, '#5c6a70', 2) + path('M18 -22L36 -36V-30L18 -14ZM18 22L36 36V30L18 14Z', '#26333a') + ell(18, 0, 5, 19, '#28363b')
    return b + at(0, 10, body + g('mlLens', ell(19, 0, 5.5, 19, '#FFF3D6') + at(22, 0, glow(a, 70, '#FFD9A0', .9))), r=38)
def view(a, x, y, w, h, sun=1):   # the picture on the screen: ridges in teal under a burnt orange sky
    c = a.clip(rect(x, y, w, h, '#fff', 4)); o = rect(x, y, w, h, a.lin('#0E5C68', ('#3FA7A0', .32), ('#FFB46B', .66), ('#FF7A2E', 1)))
    o += at(x + w*.62, y + h*.46, glow(a, h*.62, '#FFE7B8', .9) + circ(0, 0, h*.13, '#FFF4DC'))
    for q, (yy, amp, col) in enumerate(((.62, .12, '#C9622F'), (.72, .15, '#8A3F2E'), (.84, .12, '#12454C'), (.95, .1, '#08262C'))):
        r = random.Random(q + 4); n = 9; pts = [(x + w*i/n, y + h*(yy - amp*r.random())) for i in range(n + 1)]
        o += path(f'M{x} {y+h}L' + 'L'.join('%.1f %.1f' % p for p in pts) + f'L{x+w} {y+h}Z', col)
    return f'<g clip-path="{c}">{o}</g>'
def camera(a):   # cinema camera, seen from the back left, dark; stands on (0,0)
    m = a.lin('#2c383d', '#0d1417'); o = ''.join(line(f'M0 -96L{x} 0', '#1b262a', 7) for x in (-46, 6, 50)) + rect(-15, -108, 30, 16, '#2c383d', 3)
    o += rect(-46, -168, 84, 60, m, 6) + circ(-24, -190, 24, m) + circ(18, -194, 28, m) + circ(-24, -190, 15, 'none', stroke='#46565c', sw=2) + circ(18, -194, 18, 'none', stroke='#46565c', sw=2) + circ(-24, -190, 4, '#46565c') + circ(18, -194, 4, '#46565c')
    o += path('M-46 -154L-78 -164V-114L-46 -124Z', '#1b262a') + rect(-84, -168, 7, 58, '#38454a', 2) + rect(38, -150, 20, 16, '#1b262a', 4) + rect(-34, -154, 26, 18, TL, 2, o=.85) + circ(26, -120, 3.4, '#FF4B3E') + line('M-46 -168H38', '#5c6a70', 1.4)
    return o
def scene():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, a.lin('#060B0D', ('#0E191D', .45), ('#0A1215', .75), '#04080A')))
    a.add(rect(8, 104, 384, 300, '#1b262a', 8), rect(14, 110, 372, 288, a.lin('#17252a', '#101a1e'), 4), line('M14 397H386', '#38454a', 1))
    a.add(g('mlView', view(a, 14, 110, 372, 288)), rect(14, 110, 372, 288, a.tile(4, 4, rect(0, 0, 4, 1, '#000', o=.12)), 4))
    a.add(rect(0, 46, 400, 5, '#38454a'), rect(0, 66, 400, 4, '#26333a'), line('M0 68' + ''.join(f'L{i*20+10} {50 if i%2==0 else 68}' for i in range(20)), '#26333a', 2.4))
    a.add(path('M0 560H400V820H0Z', a.lin('#111d21', '#050a0c')), line('M0 560H400', '#2c383d', 1.4), g('mlFloor', ell(200, 690, 250, 90, a.rad((OR, 0, .42), (TL, .6, .16), (TL, 1, 0)))))
    a.add(g('mlBeam', path('M52 106L176 760H-60L30 118Z', a.lin(('#FFD9A0', 0, .42), ('#FFD9A0', .8, 0)))), g('mlBeam', path('M348 106L224 760H460L370 118Z', a.lin(('#8FF0EA', 0, .36), ('#8FF0EA', .8, 0)))))
    a.add(at(48, 92, lamp(a)), at(352, 92, lamp(a), sx=-1))
    # apple boxes and the slate
    wd = a.lin('#8A5A34', '#5B371C'); a.add(ell(200, 706, 178, 16, '#000', o=.5), rect(56, 662, 288, 42, wd, 3), rect(56, 662, 288, 4, '#C08A58', o=.8), rect(78, 640, 244, 24, wd, 3), rect(78, 640, 244, 3, '#C08A58', o=.8), rect(176, 676, 48, 13, '#2b180b', 6), *(line(f'M{x} {y}h{l}', '#3f2512', 1, o=.5) for x, y, l in ((66, 674, 80), (244, 684, 76), (70, 694, 90), (238, 696, 60), (90, 654, 60), (210, 650, 90))))
    a.add(rect(46, 342, 314, 304, '#000', 10, o=.4), rect(42, 334, 316, 306, a.lin('#253238', '#141c20'), 10), rect(42, 334, 316, 306, 'none', 10, stroke='#4a5a61', sw=1.4), rect(52, 368, 296, 196, '#0F171A', 5, stroke='#6d7e85', sw=1.2))
    F = 'font-family="Arial Narrow,Helvetica,Arial,sans-serif" font-weight="700"'
    for i, (t, n) in enumerate((('ROLL', '1'), ('SCENE', '1'), ('TAKE', '1'))):
        x = 52 + i * 100; a.add(rect(x, 572, 96, 58, '#0F171A', 5, stroke='#6d7e85', sw=1.2), f'<text x="{x+9}" y="587" {F} font-size="10" letter-spacing="1.4" fill="#9fb0b5">{t}</text>', line(f'M{x+44} 598L{x+50} 593V620', (OR, CR, TL)[i], 3.4))
    a.add(at(42, 322, stick(a, 316, 30, -1)), g('mlStick', rect(42, 288, 316, 60, '#fff', fo=0), at(42, 290, stick(a, 316, 30, 1)), svg_origin=True), circ(56, 321, 9, '#5c6a70'), circ(56, 321, 4, '#1a2327'))
    a.add(g('mlClap', *(line(f'M{x1} {y1}L{x2} {y2}', c, 4) for x1, y1, x2, y2, c in ((366, 312, 390, 300, OR), (368, 324, 394, 324, CR), (364, 338, 386, 350, TL), (332, 282, 340, 260, OR), (300, 282, 300, 258, CR), (268, 282, 260, 262, TL)))))
    a.add(at(352, 836, camera(a), s=.95), path('M-10 742C70 722 90 772 150 764S250 800 300 796', 'none', stroke='#020405', sw=7), path('M-10 740C70 720 90 770 150 762S250 798 300 794', 'none', stroke='#2c383d', sw=1.4))
    a.save(OUT + 'scene.svg')
def finder(w, h, name):   # through the viewfinder: soft lights at the edges, marks in the corners, a calm middle
    a = Art(w, h, 9); r = a.rng; u = min(w, h) / 400; u = 1 if w < h else 1.35; a.add(rect(0, 0, w, h, BK))
    a.add(ell(0, h * .04, w * .62, h * .3, a.rad((TL, 0, .5), (TL, 1, 0))), ell(w, h * .98, w * .7, h * .32, a.rad((OR, 0, .6), (OR, 1, 0))), ell(w, h * .1, w * .4, h * .2, a.rad((OR, 0, .3), (OR, 1, 0))), ell(0, h, w * .5, h * .22, a.rad((TL, 0, .4), (TL, 1, 0))))
    n = 30 if w < h else 62; k = 0
    while k < n:
        x, y = r.uniform(0, w), r.uniform(0, h)
        if (abs(x/w - .5) < .4 and .16 < y/h < .8) if w < h else (abs(x/w - .5) < .27): continue
        q = r.uniform(12, 34) * u; c = r.choice((TL, OR, '#FFD9A0')); a.add(circ(x, y, q, c, o=round(r.uniform(.12, .34), 2)), circ(x, y, q, 'none', stroke=c, sw=1.2, so=.5)); k += 1
    m, t, b, l = 22 * u, 66 * u, h - (30 * u if w > h else 34), 34 * u
    for x, y, sx, sy in ((m, t, 1, 1), (w-m, t, -1, 1), (m, b, 1, -1), (w-m, b, -1, -1)): a.add(line(f'M{x} {y+sy*l}V{y}H{x+sx*l}', CR, 2.6 * u))
    a.add(circ(m + 18*u, t + 20*u, 6*u, '#FF4B3E'), rect(w - m - 46*u, t + 13*u, 28*u, 14*u, 'none', 3*u, stroke=CR, sw=1.6*u), rect(w - m - 18*u, t + 17*u, 3*u, 6*u, CR), *(rect(w - m - 43*u + i*7.6*u, t + 16*u, 6*u, 8*u, TL) for i in range(3)))
    a.add(*(line(f'M{w-m-8*u} {h*.36 + i*h*.028}h{(12 if i%5==0 else 7)*u}', CR, 1.4*u, o=.7) for i in range(11)), path(f'M{w-m-24*u} {h*.5}l9 -5v10Z', OR))
    a.add(*(rect(m + 14*u + i*6*u, b - (12 + v)*u, 3.6*u, v*u, OR if v > 22 else TL) for i, v in enumerate((8, 15, 22, 13, 27, 18, 10, 24, 16, 7, 12))))
    a.save(OUT + name, )
    p = OUT + name; s = open(p).read().replace('<svg ', '<svg preserveAspectRatio="none" ', 1); open(p, 'w').write(s)
scene()   # cover.svg and wide.svg are drawn by upgrade_batch2.py media()
a = Art(240, 30); a.add(at(20, 4, stick(a, 200, 10, 1)), at(20, 15, stick(a, 200, 10, -1)), circ(27, 14, 4, OR)); a.save(OUT + 'divider.svg')
