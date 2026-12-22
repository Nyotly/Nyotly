"""Workshop & seminar (education-workshop-001): a cobalt cutting mat; four scattered tools slide into their drawn places."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/education-workshop-001/assets/')
W1, PALE, INK = '#FFFFFF', '#BFD0FF', '#0B1B66'
def mat(a, w, h, s=29):
    t = a.tile(s, s, line(f'M0 0H{s}M0 0V{s}', '#fff', 1, o=.13)); t2 = a.tile(s*4, s*4, line(f'M0 0H{s*4}M0 0V{s*4}', '#fff', 1.6, o=.16))
    return rect(0, 0, w, h, a.lin('#2A55EE', '#1A3AC9', '#142C9F', a=62)) + rect(0, 0, w, h, t) + rect(0, 0, w, h, t2)
def ruler(a, w=58, l=214):
    o = rect(-w/2+5, -l/2+8, w, l, '#081350', 5, o=.35) + rect(-w/2, -l/2, w, l, a.lin('#FFDA5C', '#FFC02B', a=0), 5) + rect(-w/2, -l/2, w*.36, l, '#fff', 5, o=.25)
    n = int((l-14)/5)
    for i in range(n+1):
        y = -l/2+7+i*5; o += line(f'M{-w/2} {R(y)}h{17 if i%10==0 else 12 if i%5==0 else 7}', INK, 1.3 if i%5==0 else .9)
        if i % 10 == 0 and 0 < i < n: o += f'<text x="{-w/2+21}" y="{R(y+4)}" font-family="Lexend,Arial,sans-serif" font-size="11" font-weight="600" fill="{INK}">{i//10}</text>'
    return o + circ(w*.28, l/2-13, 5, '#1D3FD2')
def pencil_h(a, l=214, w=30):   # lying flat, point to the right
    x = -l/2; o = rect(x+5, -w/2+7, l-34, w, '#081350', 4, o=.35)
    o += rect(x, -w/2, 20, w, a.lin('#FFB3C6', '#F0809C'), 6) + rect(x+16, -w/2, 16, w, a.lin('#F4F7FF', '#9FB0D8')) + line(f'M{x+21} {-w/2}v{w}M{x+27} {-w/2}v{w}', '#7E90BE', 1.2)
    o += rect(x+32, -w/2, l-74, w*.34, '#FF8A66') + rect(x+32, -w/6, l-74, w*.34, '#F9502F') + rect(x+32, w/6, l-74, w*.34, '#CF3416')
    return o + path(f'M{l/2-42} {-w/2}L{l/2} 0L{l/2-42} {w/2}{f'q-5 {-w/6:g} 0 {-w/3:g}'*3}Z', '#FFE0B8') + path(f'M{l/2-13} {-w*.155}L{l/2} 0L{l/2-13} {w*.155}Z', INK)
def square(a, w=100, h=160):   # set square, right angle bottom left
    m = '#7DF0CF'; d = lambda k: f'M{-w/2+k} {-h/2+k*2.7}L{w/2-k*1.62} {h/2-k}H{-w/2+k}Z'
    o = path(d(0), '#081350', o=.3, t='translate(5 8)') + f'<path d="{d(0)}{d(20)}" fill="{m}" fill-rule="evenodd" opacity=".93"/>' + path(d(0), stroke='#fff', sw=1.6, join='round')
    return o + ''.join(line(f'M{-w/2} {h/2-8-i*7}h{9 if i%5==0 else 5.5}', INK, 1.1) for i in range(19)) + ''.join(line(f'M{-w/2+10+i*7} {h/2}v{-9 if i%5==0 else -5.5}', INK, 1.1) for i in range(11))
def bulb(a):   # the idea seen through the lens
    return circ(0, -6, 44, a.rad(('#FFF3B0', 0), ('#FFD94A', .55, .9), ('#FFD94A', 1, 0))) + path('M-9 22C-9 12-23 5-23-12A23 23 0 0 1 23-12C23 5 9 12 9 22Z', '#FFE15A', stroke=INK, sw=2.6, join='round') + line('M-8 20V-2L0-10L8-2V20M-9 28H9M-7 34H7', INK, 2.6) + ''.join(line('M0-42V-49', '#FF5A36', 3.4, t=f'translate(0 -10) rotate({d})') for d in (-90, -54, -18, 18, 54, 90))
def lens(a, inner, r=76, cx=-28, cy=-28):
    gl = a.clip(circ(0, 0, r-8, '#000')); st = a.lin('#FFFFFF', '#9DB0DC', '#F3F6FF', a=50); o = ''
    o += at(cx, cy, at(9, 14, circ(0, 0, r, '#081350', o=.3)) + at(0, 0, rect(r-2, -9, 20, 18, st) + rect(r+14, -14, 68, 28, a.lin('#2B2F55', '#10132F'), 14) + rect(r+22, -8, 50, 5, '#fff', 2.5, o=.28), r=45) + circ(0, 0, r-4, '#E9F0FF') + f'<g clip-path="{gl}">{inner}</g>')
    return o + at(cx, cy, circ(0, 0, r-4, 'none', stroke=st, sw=9) + circ(0, 0, r+.6, 'none', stroke='#6E82B8', sw=1) + line(f'M{-r*.62} {-r*.3}A{r*.7} {r*.7} 0 0 1 {-r*.16} {-r*.67}', '#fff', 6, o=.85))
def card(c, art, s=104): return rect(-s/2+4, -s/2+6, s, s, '#081350', 4, o=.32) + rect(-s/2, -s/2, s, s, c, 4) + path(f'M{s/2-20} {-s/2}L{s/2} {-s/2+20}h-20Z', '#0B1B66', o=.16) + art
TALK = path('M-34-26H18a7 7 0 0 1 7 7V-2a7 7 0 0 1-7 7H-14L-25 16V5H-34a7 7 0 0 1-7-7V-19a7 7 0 0 1 7-7Z', '#1D3FD2') + line('M-28-15H12M-28-6H-2', '#fff', 4) + path('M36 10H0a6 6 0 0 0-6 6V26a6 6 0 0 0 6 6H22L31 41V32H36a6 6 0 0 0 6-6V16a6 6 0 0 0-6-6Z', '#FF5A36') + ''.join(circ(x, 21, 2.8, '#fff') for x in (8, 18, 28))
STEPS = path('M-38 34V18H-16V2H6V-14H28V34Z', '#1D3FD2') + line('M17-14V-40', INK, 3) + path('M18-40L38-32L18-24Z', '#FF5A36') + line('M-36 6L-20-10M-20-10h-9M-20-10v9', '#fff', 4)
def bits(a):   # the small row: (x, art)
    clip = lambda c: line('M-8 10V-9a6 6 0 0 1 12 0V9a4 4 0 0 1-8 0V-5', c, 2.8)
    pin = lambda c, d: ell(3, 4, 11, 10, '#081350', o=.35) + circ(0, 0, 11, d) + circ(-1, -2, 7, c) + circ(-3, -4, 2, '#fff', o=.8)
    return ((49, pin('#FF7A5C', '#D63A1B')), (92, clip('#fff')), (122, clip('#7DF0CF')), (166, pin('#FFDC66', '#E8A40C')), (222, rect(-26+3, -13+5, 52, 26, '#081350', 5, o=.35) + rect(-26, -13, 52, 26, '#fff', 5) + rect(-8, -13, 34, 26, '#1D8FE8', 5) + rect(-8, -13, 6, 26, '#1D8FE8')), (278, clip('#FFC02B')), (308, clip('#FF8A66')), (351, pin('#8CF5D8', '#1FA985')))
def scene(a):
    a.add(mat(a, 400, 820), circ(330, 90, 260, a.rad(('#6E93FF', 0, .55), ('#6E93FF', 1, 0))))
    S = [(32, 246, 104, 220), (264-116, 246, 104, 104), (264, 246, 104, 104), (148, 362, 220, 220), (32, 478, 104, 162), (148, 594, 220, 46), (32, 652, 336, 40)]
    a.add(g('ws-slots', *(rect(x, y, w, h, '#fff', 6, fo=.05, stroke=PALE, sw=1.4, dash='5 5', so=.75) for x, y, w, h in S)))
    a.add(g('ws-lines', *(rect(x-4, y-4, w+8, h+8, 'none', 9, stroke='#fff', sw=1.6, o=.9) for x, y, w, h in S[:6]), *(line(f'M{x} {y}m-13 0h26m-13-13v26', '#FFC02B', 2) for x, y in ((20, 234), (380, 234), (20, 704), (380, 704)))))
    for i, (x, art) in enumerate(bits(a)): a.add(g(f'ws-b b{i}', at(x, 672, art)))
    a.add(g('ws-c c0', at(200, 298, card('#FFFFFF', TALK))), g('ws-c c1', at(316, 298, card('#FFC9D8', STEPS))))
    a.add(g('ws-t t0', at(84, 356, rect(-30, -108, 60, 216, '#fff', fo=0) + ruler(a)), tap=True), g('ws-t t1', at(84, 559, square(a)), tap=True))
    a.add(g('ws-t t2', at(258, 617, rect(-107, -24, 214, 48, '#fff', fo=0) + pencil_h(a)), tap=True))
    gl = a.tile(26, 26, line('M0 0H26M0 0V26', '#7C98EE', 1.6, o=.5))
    a.add(g('ws-t t3', at(258, 472, lens(a, circ(0, 0, 68, gl) + g('ws-idea', at(0, 4, bulb(a), s=1.15)))), tap=True))
def table(a, r=46):   # a workshop table from above, in full colour
    o = ''.join(at(*pt(r*1.42, d), rect(-13, -10, 26, 20, '#FF6A45', 7) + rect(-13, -11, 26, 7, '#C93818', 3.5), r=d+90) for d in range(0, 360, 60))
    o += circ(3, 5, r, '#0B1B66', o=.22) + circ(0, 0, r, a.lin('#FFF6E6', '#F1DCB8', a=50)) + circ(0, 0, r-3, 'none', stroke='#fff', sw=1.4)
    for k, d in enumerate(range(0, 360, 60)): o += at(*pt(r*.66, d), rect(-8, -6, 16, 12, ('#1D3FD2', '#fff', '#FFC02B')[k % 3], 1.5) + line('M0-6V6', '#0B1B66', .8, o=.5), r=d+90)
    return o + rect(-13, -12, 11, 11, '#FFD23F') + rect(1, -10, 11, 11, '#FF9DBB') + rect(-9, 2, 11, 11, '#7DF0CF') + circ(10, 9, 5.4, '#fff', stroke='#B98A52', sw=1) + circ(10, 9, 3.6, '#A8622B')
def plan(r=46):    # the same table as a blueprint
    return circ(0, 0, r, 'none', stroke='#DCE6FF', sw=2) + ''.join(at(*pt(r*1.42, d), rect(-13, -10, 26, 20, 'none', 7, stroke='#DCE6FF', sw=2), r=d+90) for d in range(0, 360, 60)) + line('M-5 0H5M0-5V5', '#DCE6FF', 1.4)
def cover(a):
    a.add(mat(a, 400, 480), circ(320, 60, 260, a.rad(('#6E93FF', 0, .55), ('#6E93FF', 1, 0))))
    p = a.sym(plan()); a.add(line('M22 22H252M306 22H378V458H22V22', '#DCE6FF', 4) + line('M252 22a54 54 0 0 1 54 54V22', '#DCE6FF', 1.6) + rect(96, 34, 104, 14, 'none', 2, stroke='#DCE6FF', sw=2) + line('M106 41H190', '#FFC02B', 3))
    a.add(at(114, 132, p), at(286, 158, p), at(286, 370, p), at(114, 370, p), line("M52 176V326M46 184L52 176L58 184M46 318L52 326L58 318", '#FFC02B', 1.8))
    a.add(at(222, 268, lens(a, rect(-140, -140, 280, 280, '#EEF3FF') + rect(-140, -140, 280, 280, a.tile(34, 34, line('M0 0H34M0 0V34', '#9DB4F5', 1.4, o=.55))) + at(0, 0, table(a), s=1.42), r=118, cx=-20, cy=-24)))
    a.add(at(74, 428, pencil_h(a, 150, 22), r=-24), at(350, 60, bits(a)[0][1]))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(line('M4 20H88M152 20H236M4 12V28M236 12V28' + ''.join(f'M{x} 20v5' for x in (*range(16, 88, 12), *range(164, 236, 12))), '#1D3FD2', 1.6), at(120, 20, rect(-13, -13, 26, 26, 'none', 3, stroke='#1D3FD2', sw=2) + line('M-20 0H20M0-20V20', '#E23F1C', 1.6)))
a.save(OUT + 'divider.svg')
