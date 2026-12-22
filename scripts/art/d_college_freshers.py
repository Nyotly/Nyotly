"""College freshers (college-freshers-001): swipe a new ID card through the campus turnstile; red turns green and the gate opens on the party."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/college-freshers-001/assets/')
AC, BK, RD, GY = '#C8FF00', '#0A0C0A', '#FF3B3B', '#1B1F1B'
F = dict(S='01111 10000 10000 01110 00001 00001 11110', W='10001 10001 10001 10101 10101 11011 10001', I='111 010 010 010 010 010 111', P='11110 10001 10001 11110 10000 10000 10000', E='11111 10000 10000 11110 10000 10000 11111', Y='10001 10001 01010 00100 00100 00100 00100', O='01110 10001 10001 10001 10001 10001 01110', U='10001 10001 10001 10001 10001 10001 01110', R='11110 10001 10001 11110 10100 10010 10001', N='10001 11001 10101 10101 10011 10001 10001')
F['C'] = '01110 10001 10000 10000 10000 10001 01110'; F['M'] = '10001 11011 10101 10101 10001 10001 10001'; F['>'] = '11000 01100 00110 00011 00110 01100 11000'; F[' '] = '00 00 00 00 00 00 00'
def led(t, s, c):   # words made of round lamps; centred on 0,0
    w = sum(len(F[k].split()[0])+1 for k in t)-1; x = -w/2; o = ''
    for k in t:
        rows = F[k].split(); o += ''.join(circ((x+i+.5)*s, (j-3)*s, s*.42, c) for j, r in enumerate(rows) for i, v in enumerate(r) if v == '1'); x += len(rows[0])+1
    return o
SM = '0011111100 0111111110 1111111111 1101111011 1101111011 1111111111 1011111101 1100000011 0111111110 0011111100'
def smiley(s, f=AC, e=BK): return ''.join(rect((i-5)*s, (j-5)*s, s+.3, s+.3, f if v == '1' else e) for j, r in enumerate(SM.split()) for i, v in enumerate(r) if v == '1' or (2 <= j <= 7 and 0 < i < 9))
def barcode(w, h, c=BK):
    r = random.Random(3); x = 0; o = ''
    while x < w-4: b = r.choice((1.4, 2.2, 3.6)); o += rect(x, 0, b, h, c); x += b+r.choice((1.4, 2.4))
    return o
def idcard(a, w=112):   # hangs from 0,0 (the clip), 1.45 times as tall as wide
    k = w/112; h = 158
    holo = a.lin('#C8FF00', '#5BFFB0', '#7AE7FF', '#C8FF00', a=35)
    return at(0, 0, rect(-7, -20, 14, 22, a.lin('#8C968C', '#F2F6F2', '#7C867C', a=0), 3) + circ(0, -21, 6, 'none', stroke='#D5DCD5', sw=3) + rect(-56, 0, 112, h, '#F6F9F2', 11) + path('M-56 11A11 11 0 0 1 -45 0H45A11 11 0 0 1 56 11V32H-56Z', AC) + rect(-14, 6, 28, 7, BK, 3.5)
      + ''.join(rect(-46+i*11, 18, 7, 7, BK) for i in range(9) if i not in (4,)) + rect(-37, 40, 74, 62, BK, 5) + at(0, 71, smiley(5)) + rect(-37, 40, 74, 62, 'none', 5, stroke=BK, sw=2) + rect(-42, 109, 62, 7, BK, 1) + rect(-42, 120, 40, 5, '#8A948A', 1) + rect(26, 107, 18, 18, holo, 3) + at(-42, 132, barcode(86, 17)), s=k)
def strap(d, w=17): return line(d, '#000', w+3).replace('stroke-linecap="round"', '') + line(d, AC, w).replace('stroke-linecap="round"', '') + path(d, stroke=BK, sw=w*.36, dash='14 9')
def bars(a, x0, x1, y, hs, bw=11, gap=5, cls='cr-bar'):   # segmented music bars standing on y
    o = ''; n = int((x1-x0+gap)/(bw+gap)); r = random.Random(int(x0)+9)
    for i in range(n):
        h = hs*(.35+.65*abs(math.sin(i*1.3+x0))); s = int(h/7); o += g(cls, *(rect(x0+i*(bw+gap), y-(j+1)*7, bw, 5, AC if j < s-3 else '#5BFFB0' if j < s-1 else '#FFFFFF') for j in range(s)), st=f'--i:{i%7}')
    return o
def tunnel(a, cx, cy, w, h, n=8):   # frames of light running away from us
    o = ''
    for i in range(n): k = .8**i; o += rect(cx-w/2*k, cy-h/2*k, w*k, h*k, 'none', stroke=AC, sw=round(5*k, 1), o=round(.95-.085*i, 2))
    return o + ''.join(line(f'M{cx+sx*w/2} {cy+sy*h/2}L{cx+sx*w/2*.8**n:.1f} {cy+sy*h/2*.8**n:.1f}', AC, 1.4, o=.5) for sx in (-1, 1) for sy in (-1, 1)) + at(cx, cy, circ(0, 0, w*.42, a.rad(('#F6FFD0', 0, .95), (AC, .3, .5), (AC, 1, 0))))
def beams(a, cx, cy, l, angs): return ''.join(at(cx, cy, path(f'M-2 0L{-l*.045:.0f} {l}H{l*.045:.0f}L2 0Z', a.lin((AC, 0, .6), (AC, 1, 0))), r=q) for q in angs)
def scene(a):
    a.add(rect(0, 0, 400, 820, a.lin('#0A0C0A', '#141814', '#0A0C0A')), rect(0, 0, 400, 640, a.tile(80, 50, rect(1, 1, 78, 48, '#151915', 2))))
    L, R_, T, B = 62, 338, 262, 590; cp = a.clip(rect(L, T, R_-L, B-T, '#000'))
    a.add(rect(L, T, R_-L, B-T, '#050705'), f'<g clip-path="{cp}">' + g('cr-in', tunnel(a, 200, 418, R_-L-10, B-T+10)) + bars(a, 74, 160, 590, 150) + bars(a, 244, 330, 590, 150) + g('cr-ball', at(200, 262, line('M0 0V34', '#8C968C', 2) + circ(0, 60, 27, '#E9F6C0') + f'<g clip-path="{a.clip(circ(0, 60, 27, "#000"))}">' + ''.join(rect(-28+i*8, 33+j*8, 7, 7, (AC, '#5BFFB0', '#fff', '#3A4A10', '#8FB800')[(i*3+j*2+i*j) % 5]) for i in range(8) for j in range(8)) + '</g>')) + '</g>')
    # the two gate wings
    hz = a.tile(30, 30, rect(0, 0, 30, 30, '#181C18') + path('M0 30L30 0H15L0 15ZM30 30V15L15 30Z', '#262C26'))
    for s, x in ((-1, L), (1, 200)):
        bx = x; e = 200 if s < 0 else 200
        a.add(f'<g clip-path="{cp}">' + g('cr-g gl' if s < 0 else 'cr-g gr', rect(bx, T, 138, B-T, a.lin('#3A423A', '#20261F', a=0 if s < 0 else 180)), rect(bx+10, T+12, 118, 52, hz, 3), rect(bx+10, B-138, 118, 126, hz, 3), rect(bx+(128 if s < 0 else 0), T, 10, B-T, '#3E463E'), g('cr-red', at(bx+69, 388, circ(0, 0, 74, a.rad((RD, 0, .4), (RD, 1, 0))) + line('M-22 -22L22 22M22 -22L-22 22', RD, 11))), rect(bx+(134 if s < 0 else 0), T, 4, B-T, RD)) + '</g>')
    # frame, lamps, sign
    fr = a.lin('#4A544A', '#20251F', a=90); a.add(rect(L-26, T-8, 26, B-T+40, fr, 3), rect(R_, T-8, 26, B-T+40, fr, 3), rect(L-26, T-50, R_-L+52, 50, a.lin('#343C34', '#161A16'), 6), rect(L-14, T-42, R_-L+28, 34, '#040504', 4))
    a.add(g('cr-red', at(200, T-25, led('SWIPE IN', 4, RD))), g('cr-grn', at(200, T-25, led('COME IN', 4, AC))))
    for x in (L-13, R_+13): a.add(g('cr-red', rect(x-3, T+20, 6, B-T-20, RD, 3), at(x, 420, ell(0, 0, 30, 190, a.rad((RD, 0, .28), (RD, 1, 0))))), g('cr-grn', rect(x-3, T+20, 6, B-T-20, AC, 3), at(x, 420, ell(0, 0, 60, 230, a.rad((AC, 0, .4), (AC, 1, 0))))))
    # floor
    a.add(rect(0, 622, 400, 200, a.lin('#1B201B', '#0A0C0A')), *(line(f'M{200+(x-200)*.7:.0f} 622L{x} 820', '#2A312A', 1.6) for x in range(-260, 700, 80)), g('cr-grn', path('M66 622H334L420 820H-20Z', a.lin((AC, 0, .42), (AC, 1, 0)))))
    # reader: a rail with a slot; the card runs behind its front lip
    a.add(rect(-10, 598, 420, 26, '#2A302A', 3), rect(-10, 598, 420, 5, '#4A544A'), rect(-10, 611, 420, 10, '#030403'))
    a.add(g('cr-card', g('cr-idle', at(76, 480, strap('M0 -20C-6 -74 -46 -92 -90 -66S-190 -8 -330 -50') + at(5, 5, rect(-56, 0, 112, 152, '#000', 11, o=.4)) + idcard(a)))))
    a.add(rect(-10, 618, 420, 78, a.lin('#4A544A', '#2A302A', '#191D19'), 4), rect(-10, 618, 420, 4, '#7C887C'), rect(20, 640, 360, 12, '#050705', 6), g('cr-strip', rect(22, 642, 356, 8, AC, 4)), *(path(f'M{x} 666l12 8l-12 8', stroke='#8C988C', sw=4, cap='round', join='round') for x in (150, 175, 200, 225, 250)))
    a.add(*(circ(x, 674, 5, '#0C0F0C', stroke='#5A645A', sw=1.4) for x in (34, 366)), rect(-10, 694, 420, 9, '#000', o=.5))
def cover(a):
    a.add(rect(0, 0, 400, 480, BK), at(200, 200, circ(0, 0, 330, a.rad(('#4E6400', 0, .95), ('#1C2600', .55, .8), (BK, 1, 0)))), tunnel(a, 200, 205, 470, 520, 9), beams(a, 30, -10, 520, (-12, -30)), beams(a, 370, -10, 520, (12, 30)), bars(a, 6, 118, 480, 190, 13, 5, 'b'), bars(a, 286, 398, 480, 190, 13, 5, 'b'), rect(0, 390, 400, 90, a.lin((BK, 0, 0), (BK, .9, 1), (BK, 1, 1))))
    a.add(strap('M176 -10L199 92', 20), strap('M226 -10L201 92', 20), rect(189, 82, 22, 18, '#20251F', 4), at(208, 128, rect(-86, 0, 172, 246, '#000', 16, o=.5), r=-4), at(200, 122, idcard(a, 176), r=-4))
    star = path('M0 -26L6 -6L26 0L6 6L0 26L-6 6L-26 0L-6 -6Z', AC); a.add(at(68, 150, star), at(338, 208, star, s=.7), at(328, 74, star, s=.45), at(92, 276, star, s=.5))
a = Art(400, 820); scene(a); a.save(OUT + 'scene.svg'); a = Art(400, 480); cover(a); a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(*(rect(x, 20-h/2, 5, h, AC, 1) for x, h in zip((*range(4, 92, 9), *range(152, 240, 9)), (6, 12, 22, 30, 16, 26, 34, 18, 10, 14)*2)), at(120, 20, smiley(3.2))); a.save(OUT + 'divider.svg')
