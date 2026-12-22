"""Dinner party (dinner-party-001): the host's long table seen from the head chair; the guest lights five odd candles one by one."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/dinner-party-001/assets/')
AP, BU, SA, RA, CR = ('#FFC79A', '#F28F56', '#C75F34'), ('#FFF0BE', '#F3CF70', '#B98B32'), ('#C6E0C2', '#79A98C', '#3B6B57'), ('#F58D8A', '#CE4658', '#8A2338'), ('#FFFBEF', '#F6E3C5', '#C9A880')
def side(a, c): return a.lin((c[2], 0), (c[1], .22), (c[0], .4), (c[1], .66), (c[2], 1), a=0)
def taper(a, h, c, kind, holder, i=0, lit=None):   # candle in a turned holder, foot on (0,0); h = candle height
    f, m = side(a, c), side(a, holder); o = ell(0, 1, 30, 6, '#06201c', o=.45) + path('M-27 0Q-27-8-9-11V-14Q-16-18-9-22Q-15-29-7-35Q-13-40-8-45H8Q13-40 7-35Q15-29 9-22Q16-18 9-14V-11Q27-8 27 0Z', m) + ell(0, -45, 15, 4, m) + line('M-20-4Q-10-8 0-8', '#fff', 1.6, o=.5); y = -45
    if kind == 'twist': o += rect(-7, y - h, 14, h, f, 4) + ''.join(path(f'M-7.500 {y-k*14-4:.0f}Q0 {y-k*14-3:.0f} 7.500 {y-k*14-15:.0f}V{y-k*14-10:.0f}Q0 {y-k*14+2:.0f}-7.500 {y-k*14+1:.0f}Z', c[2], o=.5) for k in range(int(h / 14)))
    elif kind == 'wave':
        n = int(h / 24); u = h / n; L = ''.join(f'q{-6 if k%2 else 6} {-u/2:.1f} 0 {-u:.1f}' for k in range(n)); Rr = ''.join(f'q{6 if (n-1-k)%2==0 else -6} {u/2:.1f} 0 {u:.1f}' for k in range(n)); o += path(f'M-7 {y}{L}h14{Rr}Z', f)
    elif kind == 'balls': n = round(h / 19); u = h / n; o += ''.join(ell(0, y - u * (k + .5), 11.5, u * .56, f) + ell(-3.5, y - u * (k + .66), 3, 2.4, '#fff', o=.4) for k in range(n))
    else: o += path(f'M-7.500 {y}L-5.500 {y-h}H5.500L7.500 {y}Z', f)
    t = y - h - (1 if kind != 'balls' else -1); o = o.replace('.500', '.5') + line(f'M0 {t+2}V{t-6}', '#2a1a14', 1.8)
    fl = at(0, t - 4, glow(a, 105, '#FFB45E', .62) + flame(32))
    return o + (g('dpF', fl) if lit is None else fl if lit else '')
def apricot(a, r=13): return circ(0, 0, r, a.rad('#FFD08A', '#F58F45', '#C9502C', cx=.35, cy=.3, r=.85)) + line(f'M{r*.1} {-r*.92}Q{r*.75} {-r*.2} {r*.2} {r*.9}', '#B9472A', r * .09, o=.6) + ell(-r * .4, -r * .42, r * .16, r * .24, '#fff', o=.4) + line(f'M{r*.08} {-r*.9}l{r*.12} {-r*.34}', '#5b3a22', r * .14)
def bough(a, n=5, l=16): return ''.join(at(i * 12 - n * 6, abs(i - n / 2) * 1.5, leaf(l, 5.4, '#7FAE7C', '#2E6450'), r=(66 if i % 2 else -66) + (i - n / 2) * 6) for i in range(n + 1)) + line(f'M{-n*6-4} 5Q0-3 {n*6+4} 5', '#2E6450', 1.6)
def plate(a, s, side_, rim):   # plate, soup bowl, napkin, glass seen from the head of the table
    dots = ''.join(ell(*[v * w for v, w in zip(pt(1, k * 24), (45, 16.5))], 2.6, 1.4, rim) for k in range(15))
    o = ell(0, 5, 58, 21, '#5b2b1c', o=.3) + ell(0, 0, 54, 20, '#FFFBEF') + ell(0, 0, 54, 20, 'none', stroke=rim, sw=2.2) + dots + ell(0, 1, 34, 12, a.lin('#EADBC4', '#FFFBEF')) + ell(0, -5, 28, 10, rim) + ell(0, -7, 25, 8, a.lin('#0F3A33', '#1D574B'))
    o += at(side_ * -2, -8, bough(a, 2, 9))
    return o + at(side_ * 50, -24, ell(0, 23, 15, 5, '#5b2b1c', o=.3) + path('M-13-14Q-16 22-9 23H9Q16 22 13-14Z', '#E8FFF6', o=.3) + path('M-13.500 2Q-14 21-8 22H8Q14 21 13.500 2Z'.replace('.500', '.5'), rim, o=.75) + ell(0, -14, 13, 4, 'none', stroke='#F3FFF9', sw=1.6) + line('M-9-6Q-11 8-8 16', '#fff', 1.8, o=.6))
def chair(a, s, x): return at(x, 0, path('M-24 60V-20Q-24-58 0-58Q24-58 24-20V60', stroke='#C9744A', sw=7, cap='round') + path('M-12 60V-16Q-12-40 0-40Q12-40 12-16V60', stroke='#A8573A', sw=4.5) , s=s)
def wall(a, W, H):
    a.add(rect(0, 0, W, H, a.lin('#0A2622', '#103A33', '#17493F')))
a = Art(); wall(a, 400, 820); FY = 402
P = '#1D5147'; a.add(''.join(path(f'M{x} 30H{x+w}V376H{x}Z', stroke=P, sw=2) + path(f'M{x+7} 37H{x+w-7}V369H{x+7}Z', stroke=P, sw=1) for x, w in ((-60, 116), (344, 116))), rect(70, 26, 260, 208, 'none', stroke=P, sw=2) + rect(77, 33, 246, 194, 'none', stroke=P, sw=1))
win = 'M132 404V324A68 68 0 0 1 268 324V404Z'
a.add(path('M124 404V324A76 76 0 0 1 276 324V404Z', '#C9744A'), path(win, a.lin('#1B3F63', '#456E8C', '#E9A27C')), f'<g clip-path="{a.clip(path(win, "#000"))}">' + stars(a, 16, 400, 300, cls='dpS') + circ(232, 304, 12, '#FFF1D2') + path('M120 404V362Q136 346 152 358Q166 336 184 352Q204 338 222 354Q246 338 280 362V404Z', '#12352F') + ''.join(at(x, 404, palm(a, h, ('#0E2D28', '#0A2420'))) for x, h in ((158, 84), (242, 70))) + '</g>', line('M200 257V404M132 342H268', '#C9744A', 4), rect(116, 400, 168, 8, '#E39264', 3), rect(0, 408, 400, 412, a.lin('#4A2B20', '#2A1611')))
a.add(''.join(line(f'M{200+x*.32} 408L{200+x*2.4} 820', '#2A1611', 2, o=.6) for x in range(-300, 301, 50)))
hw = lambda y: 62 + (y - FY) * .5; sc = lambda y: .3 + (y - FY) / 418 * .86
for y in (428, 474, 538, 640):
    for s in (-1, 1): a.add(chair(a, sc(y) * 1.12, 0).join(('<g transform="translate(%.1f %.1f)">' % (200 + s * (hw(y) + 22 * sc(y)), y), '</g>')))
top, bot = hw(FY + 14), hw(834)
a.add(path(f'M{200-top} {FY+14}H{200+top}L{200+bot} 834H{200-bot}Z', a.lin('#E8B083', '#FBDDB8', '#FFE9CC')))
for i in range(-5, 5):
    if i % 2: a.add(path(f'M{200+i*top/5:.1f} {FY+14}H{200+(i+1)*top/5:.1f}L{200+(i+1)*bot/5:.1f} 834H{200+i*bot/5:.1f}Z', a.lin('#D97F50', '#F09A66')))
for s in (-1, 1): a.add(path(f'M{200+s*top} {FY+14}L{200+s*bot} 834L{200+s*(bot+30)} 850L{200+s*(top+6)} {FY+26}Z', '#B9603C'))
for y, r in ((436, '#3B7F69'), (480, '#CE4658'), (548, '#3B7F69'), (652, '#CE4658')):
    for s in (-1, 1): a.add(at(200 + s * hw(y) * .69, y, plate(a, 1, -s, r), s=sc(y) * .92))
for x, y, k in ((200, 446, .5), (206, 492, .62), (196, 556, .85), (204, 632, 1.1), (196, 716, 1.35)): a.add(at(x, y, bough(a, 6, 19) + at(-20, 0, apricot(a, 10)) + at(16, 3, apricot(a, 11)) + at(-2, 4, apricot(a, 9)), s=k))
a.add(*(g(f'dpD d{i}', rect(0, 0, 400, 820, '#031512', o=.17)) for i in range(5)))
C = ((200, 432, .46, 116, CR, 'plain', RA), (172, 470, .56, 104, RA, 'wave', BU), (236, 512, .68, 112, BU, 'twist', SA), (140, 580, .84, 116, SA, 'balls', AP), (262, 654, 1, 128, AP, 'twist', RA))
for i, (x, y, s, h, c, k, ho) in enumerate(C): a.add(g(f'dpC c{i}', at(x, y, circ(0, -h * .6 - 20, 30 / s, '#fff', fo=0) + taper(a, h, c, k, ho, i), s=s), tap=True))
a.add(g('dpWarm', at(200, 540, glow(a, 330, '#FFB45E', .3)))); a.save(OUT + 'scene.svg')
a = Art(400, 480); a.add(rect(0, 0, 400, 480, a.lin('#0A2622', '#17493F')), at(200, 180, glow(a, 300, '#F28F56', .22)))      # the candles, close up
a.add(rect(0, 392, 400, 90, a.lin('#F7BE92', '#F09A66')), ''.join(path(f'M{x} 480L{200+(x-200)*.78:.0f} 392h24L{x+34} 480Z', '#FFE3C2') for x in range(-60, 460, 68)))
for x, y, s, h, c, k, ho in ((46, 412, 1.15, 132, BU, 'twist', RA), (122, 404, 1.15, 196, SA, 'balls', AP), (206, 408, 1.2, 156, RA, 'wave', BU), (286, 404, 1.15, 210, AP, 'twist', SA), (360, 412, 1.15, 118, CR, 'plain', RA)): a.add(at(x, y, taper(a, h, c, k, ho, lit=True), s=s))
for x in (84, 246, 330): a.add(at(x, 424, bough(a, 6, 22) + at(-16, -4, apricot(a, 15)) + at(14, 0, apricot(a, 17))))
a.save(OUT + 'cover.svg')
a = Art(240, 40); a.add(line('M6 24Q60 12 96 24M144 24Q180 12 234 24', '#79A98C', 1.8), *(at(x, 21, leaf(15, 5, '#79A98C', '#3B6B57'), r=d) for x, d in ((34, -60), (52, 50), (72, -60), (168, 60), (188, -50), (206, 60))), at(112, 22, apricot(a, 11)), at(131, 25, apricot(a, 9))); a.save(OUT + 'divider.svg')
