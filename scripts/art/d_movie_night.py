"""Movie night (movie-night-001): a bedsheet, a projector and a courtyard. One tap: the lamp comes on, the leader counts 3, 2, 1, and the title
appears on the sheet while the popcorn jumps. The film on the sheet is our own: a boat, a lantern and a large moon."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/movie-night-001/assets/')
NIGHT, TEAL, MID, WARM, AMB, RED = '#071E24', '#0D3B42', '#1B5E64', '#FFF3DA', '#FFC45A', '#D9402F'
def corn(a, k=0): return a.sym(''.join(circ(x, y, r, c) for x, y, r, c in (((-4, 1, 5.4, '#F6D88E'), (4, 2, 5, '#FFE9B8'), (0, -4, 5.8, '#FFF6DE'), (-6, -4, 3.8, '#FFF6DE'), (6, -3, 3.6, '#FFFBEF')) if k else ((-5, 0, 5, '#FFF6DE'), (4, -3, 6, '#FFFBEF'), (2, 4, 4.6, '#F6D88E'), (-2, -5, 4, '#FFE9B8')))) + circ(0, 1, 1.8, '#D99A2E'))
def tub(a, h=104):   # stands on 0,0
    t, b = h*.44, h*.32; o = ell(0, 1, b*1.15, 5, '#000', o=.4); r = a.rng
    o += ''.join(at(math.cos(math.radians(q))*t*k*.9, -h - math.sin(math.radians(q))*t*.62*k, corn(a, (q//9) % 2), r=r.randint(0, 180), s=1.25) for k in (1, .62, .25) for q in range(0, 181, 18 if k == 1 else 30))
    o += path(f'M{-t} {-h}H{t}L{b} 0H{-b}Z', '#FFF6E4') + ''.join(path(f'M{-t+t*2*i/9:.1f} {-h}h{t*2/9:.1f}L{-b+b*2*(i+1)/9:.1f} 0h{-b*2/9:.1f}Z', RED) for i in range(1, 9, 2)) + path(f'M{-t} {-h}H{t}L{b} 0H{-b}Z', a.lin(('#000', 0, .02), ('#000', .6, .06), ('#000', 1, .34), a=0)) + ''.join(circ(-t+t*2*(i+.5)/9, -h, t/9, '#FFF6E4' if i % 2 == 0 else RED) for i in range(9))
    return o + ''.join(at(x*t, -h-3, corn(a, i % 2), s=1.25, r=i*50) for i, x in enumerate((-.8, -.52, -.2, .1, .4, .72)))
def film(a, w, h, cx, moon=60):   # the picture on the sheet: standing on the lower edge of a w x h box at 0,0 (top left)
    y = h*.7; o = circ(cx, y-moon*.35, moon*1.9, a.rad(('#FFE3A0', 0, .8), ('#FFE3A0', 1, 0))) + circ(cx, y-moon*.35, moon, '#FFD98A') + circ(cx-moon*.3, y-moon*.6, moon*.16, '#F2BE62', o=.6) + circ(cx+moon*.34, y-moon*.2, moon*.1, '#F2BE62', o=.6) + path(f'M0 {y}Q{w*.12} {y-h*.16} {w*.26} {y-h*.05}T{w*.5} {y-h*.03}T{w*.78} {y-h*.12}T{w} {y-h*.02}V{y+4}H0Z', '#4C9A98') + rect(0, y, w, h-y, a.lin('#2F7F80', '#17565A'))
    o += ''.join(rect(cx-moon*k*.5+q, y+6+i*7, moon*k, 2.4, '#FFD98A', 1.2, o=.8) for i, (k, q) in enumerate(((1.5, 0), (1.1, 6), (.8, -5), (.5, 4))))
    s = moon/60; return o + at(cx - moon*.95, y+20*s, path('M-34 -8Q0 4 38 -12Q30 10 14 12H-14Q-28 8 -34 -8Z', '#0B3238') + line('M4 -2V-44', '#0B3238', 2.6) + path('M7 -42Q30 -26 28 -8L7 -6Z', WARM) + line('M-26 -8V-24H-20', '#0B3238', 2) + circ(-20, -17, 14, a.rad(('#FFC45A', 0, .9), ('#FFC45A', 1, 0))) + circ(-20, -17, 4, '#FFF3C4'), s=s)
def reel(r=30): return circ(0, 0, r, '#C9D0D0', stroke='#7F8E90', sw=2) + ring(5, r*.58, circ(0, 0, r*.24, '#15363B')) + circ(0, 0, r*.14, '#15363B') + circ(0, 0, r*.86, 'none', stroke='#EEF3F2', sw=1.4)
def projector(a):   # from behind, on a stool; stands on 0,0; the light leaves at 0,-176
    o = ell(0, 2, 62, 8, '#000', o=.45) + ''.join(path(f'M{x} -62L{x*1.25} 0h{8 if x < 0 else -8}L{x+(7 if x < 0 else -7)} -62Z', '#6B3B20') for x in (-44, 44)) + rect(-52, -34, 104, 6, '#5A2F18') + rect(-60, -72, 120, 12, a.lin('#B9703C', '#7A4424'), 3)
    o += at(-44, -158, g('mv-reel', reel(30))) + at(44, -158, g('mv-reel', reel(30))) + line('M-20 -128L-34 -148M20 -128L34 -148', '#9AA8A8', 6) + rect(-15, -164, 30, 42, a.lin('#5A6E70', '#C9D0D0', '#46585A', a=0), 3) + rect(-18, -168, 36, 8, '#33474A', 3)
    return o + rect(-48, -130, 96, 58, a.lin('#D9563F', '#A32C1E'), 9) + rect(-48, -130, 96, 8, '#fff', 5, o=.25) + ''.join(rect(-34+i*9, -112, 5, 24, '#6E1A10', 2) for i in range(4)) + circ(22, -106, 9, '#F4EBD8') + line('M22 -106L27 -111', '#33211C', 2.4) + circ(8, -84, 4, '#F4EBD8') + g('mv-led', circ(24, -84, 4, '#7CFFB0')) + rect(-54, -124, 8, 44, '#8E2418', 3) + rect(46, -124, 8, 44, '#8E2418', 3)
def person(k, c, h='#04161B'):   # seen from behind, sitting; 0,0 is the floor
    o = path('M-34 0C-36 -40 -26 -54 -9 -58H9C26 -54 36 -40 34 0Z', c) + rect(-7, -68, 14, 14, h) + circ(0, -82, 18, h)
    if k == 'bun': o += circ(4, -104, 9, h)
    if k == 'long': o += path('M-19 -84C-22 -108 22 -108 19 -84L24 -44Q0 -34 -24 -44Z', h)
    if k == 'cap': o += path('M-19 -86C-20 -106 20 -106 19 -86Z', RED)
    if k == 'plait': o += line('M0 -72V-26', h, 8) + circ(0, -24, 4, RED)
    return o
def sheet(x1, y1, x2, y2, f, **k): m = (x1+x2)/2; return path(f'M{x1} {y1}Q{m} {y1+14} {x2} {y1}Q{x2-7} {(y1+y2)/2} {x2+2} {y2}Q{x2-(x2-x1)*.12} {y2+9} {x2-(x2-x1)*.26} {y2-1}T{m} {y2}T{x1+(x2-x1)*.26} {y2-1}T{x1-2} {y2}Q{x1+7} {(y1+y2)/2} {x1} {y1}Z', f, **k)
def folds(a, x1, y1, x2, y2, o=.1): return ''.join(path(f'M{x} {y1+4}Q{x+6} {(y1+y2)/2} {x-3} {y2}H{x+13}Q{x+22} {(y1+y2)/2} {x+12} {y1+4}Z', '#0D3B42', o=o) for x in range(int(x1)+34, int(x2)-20, 62))
def pegs(x1, x2, y, n, sag): return ''.join(at(x1+(x2-x1)*i/(n-1), y+sag*4*(i/(n-1))*(1-i/(n-1)), rect(-3.4, -9, 6.8, 20, (RED, AMB, '#4CB5AE')[i % 3], 2) + line('M-3 -1H3', '#000', 1, o=.4)) for i in range(n))
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin(NIGHT, '#0B3038', ('#134C53', .7))), stars(a, 70, 400, 230))
    # the house round the courtyard
    w = a.lin('#124249', '#0D3339'); a.add(rect(-10, 206, 60, 420, w), rect(350, 190, 60, 436, w), rect(-10, 200, 66, 10, MID), rect(344, 184, 66, 10, MID), rect(40, 300, 320, 326, '#0E383F'), rect(0, 560, 400, 8, '#0A2C32'))
    a.add(*(at(x, y, path(pointed(26, 58), '#FFC45A' if l else '#07242A', o=.9 if l else 1) + rect(-16, 0, 32, 5, MID)) for x, y, l in ((18, 300, 1), (382, 288, 0), (18, 420, 0), (382, 412, 1), (18, 540, 1), (382, 540, 0))))
    a.add(rect(0, 590, 400, 230, a.lin('#154A50', '#0A2A30')), ''.join(line(f'M{200+(x-200)*.6:.0f} 590L{x} 820', '#0A2C32', 1.6) for x in range(-240, 700, 80)), line('M0 622H400M0 672H400M0 746H400', '#0A2C32', 1.6))
    a.add(line('M-6 222Q200 236 406 218', '#C9B58E', 2)); X1, Y1, X2, Y2 = 40, 226, 360, 500
    c = a.clip(sheet(X1, Y1, X2, Y2, '#fff'))
    a.add(sheet(X1+6, Y1+8, X2+8, Y2+10, '#000', o=.25), sheet(X1, Y1, X2, Y2, a.lin('#8FB0AF', '#6C9496')), folds(a, X1, Y1, X2, Y2, .14))
    a.add(g('mv-glow', ell(200, 366, 290, 230, a.rad(('#FFE9B8', 0, .5), ('#FFE9B8', .6, .14), ('#FFE9B8', 1, 0)))))
    num = lambda d: path(d, 'none', stroke='#17363B', sw=17, cap='round', join='round')
    ld = rect(30, 220, 340, 300, '#F4E6C6') + circ(200, 362, 104, 'none', stroke='#17363B', sw=3) + circ(200, 362, 90, 'none', stroke='#17363B', sw=3) + line('M30 362H370M200 220V520', '#17363B', 2)
    a.add(f'<g clip-path="{c}">', g('mv-lead', ld, g('mv-sweep', circ(200, 362, 250, '#fff', fo=0), path('M200 362L200 112A250 250 0 0 1 450 362Z', '#17363B', o=.16)), g('mv-n mv-n3', num('M172 324Q180 304 202 304Q230 304 230 330Q230 356 198 358Q234 360 234 390Q234 420 200 420Q174 420 168 398')), g('mv-n mv-n2', num('M170 334Q172 304 201 304Q231 304 231 334Q231 354 170 418H234')), g('mv-n mv-n1', num('M178 326L204 304V420M178 420H230'))),
          g('mv-film', rect(30, 220, 340, 300, a.lin('#FFF6E0', ('#FFE9C2', .7))), at(30, 300, film(a, 340, 214, 170, 44))), '</g>', folds(a, X1, Y1, X2, Y2, .06), pegs(X1+8, X2-8, 227, 7, 5))
    a.add(g('mv-bulbs', bulbs(a, -10, 214, 40, 224, 6, 3), bulbs(a, 360, 224, 410, 208, 6, 3)))
    # mats and the audience
    a.add(path('M20 634H380L404 700H-4Z', '#A33A2C') + ''.join(path(f'M{20+i*51.4:.0f} 634h20l{(i-3.5)*2.6:.0f} 66h-24Z', '#C9924A' if i % 2 else '#1B5E64') for i in range(7)))
    cs = ('#12424A', '#17525A', '#123F47', '#17525A'); a.add(*(at(x, 668, g('mv-p', person(k, c)), s=s) for x, k, c, s in ((52, 'long', cs[0], .82), (108, 'cap', cs[1], .64), (292, 'bun', cs[2], .84), (348, 'plait', cs[3], .7))))
    a.add(g('mv-rim', *(at(x, 668, line('M-17 -86C-16 -104 16 -104 17 -86', AMB, 2.4, o=.8) + line('M-33 -30Q-28 -52 -10 -58M33 -30Q28 -52 10 -58', AMB, 2, o=.55), s=s) for x, s in ((52, .82), (108, .64), (292, .84), (348, .7)))))
    a.add(g('mv-beam', path('M190 548L36 232H364L210 548Z', a.lin(('#FFF3C4', 0, .1), ('#FFF3C4', 1, .55)))), at(200, 718, projector(a)))
    a.add(at(56, 800, tub(a, 104)), *(g(f'mv-pop k{i}', at(56+(i-3)*9, 690, corn(a, i % 2), s=1.3)) for i in range(7)))
    a.add(at(348, 790, ell(0, 0, 40, 6, '#000', o=.35) + ''.join(at(x, 0, path('M-13 -44L-9 0H9L13 -44Z', a.lin('#F7C35A', '#E08A1E')) + ell(0, -44, 13, 3.4, '#FFE9A8') + line('M4 -46L12 -68', RED, 3)) for x in (-18, 16))))
def cover(a, w, h, wide=False):
    a.add(rect(0, 0, w, h, a.lin(NIGHT, '#0B3038')), stars(a, 40, w, 90)); x1, x2, y2 = (-14, w+14, 660) if not wide else (40, w-40, 740); top = 34 if not wide else 56
    c = a.clip(sheet(x1, top, x2, y2, '#fff')); a.add(line(f'M-10 {top-6}Q{w/2} {top+12} {w+10} {top-6}', '#C9B58E', 2.4), f'<g clip-path="{c}">', rect(0, 0, w, y2+20, a.lin('#FFF8E8', ('#FFEFD0', .6))), at(0, y2-250, film(a, w, 262, 262, 58)) if not wide else at(0, y2-420, film(a, w, 440, 380, 112)), '</g>', folds(a, x1, top, x2, y2, .045), pegs(x1+24, x2-24, top-2, 6 if not wide else 14, 6))
    F = h; r = a.rng; a.add(rect(0, h-120, w, 120, a.lin((NIGHT, 0, 0), ('#0B2C33', .8, 1))))
    ks = ('long', 'cap', 'bun', 'plait'); xs = (44, 128, 214) if not wide else (70, 200, 330, 470, 610, 760, 900, 1040, 1180)
    a.add(*(at(x, F+6, person(ks[i % 4], ('#15484F', '#1B5A60')[i % 2]) + line('M-17 -86C-16 -104 16 -104 17 -86', AMB, 2.4, o=.7) + line('M-33 -30Q-28 -52 -10 -58M33 -30Q28 -52 10 -58', AMB, 2, o=.45), s=(1.0 if i % 4 != 1 else .8) * (1 if not wide else 1.25)) for i, x in enumerate(xs)))
    a.add(at(330 if not wide else 1330, h+6, tub(a, 128 if not wide else 190)), *(at(x, y, corn(a, i % 2), s=1.3, r=i*40) for i, (x, y) in enumerate(((290, 618), (322, 596), (360, 612), (384, 578)) if not wide else ((1260, 640), (1310, 600), (1372, 622), (1400, 570), (1290, 560)))))
a = Art(400, 820, 8); scene(a); a.save(OUT+'scene.svg'); a = Art(400, 820, 8); cover(a, 400, 820); a.save(OUT+'cover.svg'); a = Art(1440, 900, 8); cover(a, 1440, 900, True); a.save(OUT+'wide.svg')
a = Art(240, 40); a.add(line('M10 12Q120 26 230 12', '#C9B58E', 2), pegs(30, 210, 14, 7, 4)); a.save(OUT+'divider.svg')
