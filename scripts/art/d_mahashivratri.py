"""Mahashivratri (mahashivratri-001): a Shivling under a bilva tree with Kailash behind. The guest holds and the brass abhishek pot pours;
then bilva leaves settle, the thin moon stands over Kailash and the lamps are lit for the night vigil."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/mahashivratri-001/assets/')
def kailash(a, W, y, h):   # the domed, banded north face of Kailash with its long central gully
    k = h / 200; f = a.lin('#F4FBFC', '#A9C4CC', '#4C707B')
    o = path(f'M{W/2-210*k} {y}L{W/2-150*k} {y-62*k}L{W/2-112*k} {y-84*k}L{W/2-84*k} {y-142*k}L{W/2-46*k} {y-180*k}Q{W/2-6*k} {y-212*k} {W/2+34*k} {y-184*k}L{W/2+76*k} {y-136*k}L{W/2+104*k} {y-78*k}L{W/2+146*k} {y-56*k}L{W/2+214*k} {y}Z', f)
    o += path(f'M{W/2+4*k} {y-196*k}L{W/2+34*k} {y-184*k}L{W/2+76*k} {y-136*k}L{W/2+104*k} {y-78*k}L{W/2+146*k} {y-56*k}L{W/2+214*k} {y}H{W/2+40*k}L{W/2+22*k} {y-70*k}L{W/2+10*k} {y-130*k}Z', '#2F5562', o=.42)
    for i in range(8):   # snow lying on rock bands
        yy = y - (40 + i * 18) * k; w = (118 - i * 11) * k; o += path(f'M{W/2-w} {yy}l{w*.3} -4l{w*.34} 5l{w*.3} -4l{w*.4} 6l{w*.36} -5l{w*.3} 4l-{w*.3} 4l-{w*.4} -4l-{w*.4} 5l-{w*.5} -5Z', '#3A606C', o=.5)
    o += path(f'M{W/2+2*k} {y-190*k}q6 {30*k} 0 {56*k}t4 {60*k}l-7 -2q-6 -{34*k} -2 -{58*k}t-1 -{54*k}Z', '#24454F', o=.75)
    return o
def range_(y, pts, c): return path(f'M0 {y+260}V{y}' + ''.join(f'L{x} {y-h}' for x, h in pts) + f'L400 {y}V{y+260}Z', c)
def bilva(a, l=26, c=('#5FA15A', '#2C6A44')):   # the three-part bilva leaf, stalk at (0,0)
    return a.sym(line(f'M0 0V{-l*.42}', '#8DB37A', 1.4) + ''.join(at(0, -l * .4, leaf(l * q, l * .25, *c), r=d) for d, q in ((-58, .62), (58, .62), (0, .78))))
def branch(a):   # bilva bough reaching in from the right, holding the pot
    b = a.lin('#7C8C84', '#4C5B55', '#26332F'); o = ''.join(at(x, y, bilva(a, 30, ('#2F6B4A', '#174030')), r=d) for x, y, d in ((104, 222, 260), (128, 226, 160), (158, 212, 20), (184, 224, 200), (212, 214, 350), (246, 214, 20), (270, 230, 170), (300, 214, 10), (300, 228, 200), (334, 216, 340), (340, 236, 190), (366, 212, 20), (388, 226, 60), (384, 262, 250), (384, 322, 260), (384, 376, 240))) + path('M420 470C384 420 386 330 392 262C382 238 340 236 296 236C252 235 226 224 192 228C166 230 140 220 114 224L112 218C142 208 168 216 194 215C230 212 256 219 300 218C344 220 372 218 420 196Z', b)
    o += path('M330 224C318 206 306 200 288 196L290 193C312 194 328 204 342 222Z', b) + path('M240 224C228 238 216 244 200 250L203 244C214 238 222 232 228 222Z', b)
    r = a.rng
    for x, y, n in ((118, 220, 4), (146, 215, 3), (170, 219, 2), (232, 219, 3), (262, 224, 3), (288, 196, 4), (318, 222, 4), (350, 224, 4), (378, 214, 4), (396, 250, 3), (398, 300, 3), (396, 350, 3), (400, 400, 3)):
        for i in range(n): o += at(x + r.uniform(-8, 8), y + r.uniform(-4, 4), bilva(a, r.choice((25, 29, 33)), r.choice((('#5FA15A', '#2C6A44'), ('#3F8354', '#1E5238')))), r=r.uniform(90, 270) if i % 2 else r.uniform(-60, 60))
    return o + at(318, 262, line('M0 -34V-14', '#51605A', 2) + circ(0, 0, 15, a.rad('#B9C98A', '#5E7F4C', cx=.35, cy=.3, r=.8))) + at(366, 272, line('M0 -40V-12', '#51605A', 2) + circ(0, 0, 12, a.rad('#B9C98A', '#5E7F4C', cx=.35, cy=.3, r=.8)))
def ghata(a):   # brass abhishek pot (milk is not kept in copper), chain from (0,0), spout tip at (0,102)
    m = a.lin('#6B4A0E', '#FBE39A', '#C99B38', '#5A3F0A', a=0)
    o = ''.join(line(f'M0 0L{x} 38', '#E3C06A', 2, dash='3 2.4') for x in (-27, 27)) + circ(0, 0, 4, 'none', stroke='#E3C06A', sw=2)
    o += path('M-29 34H29L25 42C54 52 40 88 7 92L4 102H-4L-7 92C-40 88 -54 52 -25 42Z', m) + ell(0, 35, 29, 5.5, '#4A3408') + ell(0, 34.4, 25, 3.6, '#DCEBEA', o=.85) + line('M-38 62Q0 74 38 62', '#FFF0BE', 1.6, o=.8) + line('M-37 67Q0 79 37 67', '#6B4A0E', 1.2, o=.8)
    return o + ''.join(circ(x, 70.5 - x * x * .005, 1.7, '#FFF0BE') for x in range(-30, 31, 10)) + path('M-30 50Q-36 62 -27 76', stroke='#FFF6D8', sw=2.4, cap='round', o=.6)
LING = 'M-46 0V-92C-46 -136 -26 -156 0 -156C26 -156 46 -136 46 -92V0Q0 14 -46 0Z'
def shivling(a, milk=True, wet=True):   # stands on (0,0) = middle of the ground line; total height about 240
    s = a.lin('#18272C', '#5B7178', '#2C3E44', '#0E1A1E', a=0); d = a.lin('#23343A', '#7A9097', '#3B4F56', '#14232A', a=0); o = shadow(140, 16, .5)
    o += path('M-92 0C-88 -14 -64 -22 -58 -34H58C64 -22 88 -14 92 0Z', d) + ell(0, 0, 92, 9, '#14232A') + rect(-64, -42, 128, 12, d, 6)
    o += path('M-112 -62C-112 -40 -60 -38 0 -38C60 -38 100 -40 110 -56L164 -60Q170 -68 164 -76L108 -74Z', d) + path('M-112 -64C-112 -82 -62 -92 0 -92C56 -92 98 -86 110 -76L164 -77Q168 -69 160 -66L108 -62C92 -50 50 -46 0 -46C-62 -46 -112 -48 -112 -64Z', a.lin('#93A8AE', '#4A5F66')) + ell(0, -69, 92, 17, '#22343A') + ell(0, -68, 86, 14, '#D9E8EA', o=.32 if wet else .12) + path('M80 -72L160 -73Q162 -70 158 -69L84 -64Z', '#DCEBEE', o=.45 if wet else .15)
    o += at(0, -68, path(LING, s) + path('M-33 -8V-90C-33 -122 -22 -140 -8 -146C-22 -132 -24 -112 -24 -90V-8Z', '#CFE0E4', o=.38) + path('M40 -6V-92C40 -112 36 -128 28 -138C34 -122 34 -106 34 -90V-6Z', '#8FB1BA', o=.3))
    if milk:
        cp = a.clip(f'<path d="{LING}" transform="translate(0 -68)"/>'); o += f'<g clip-path="{cp}">' + g('milk', path('M-52 -240H52V-120C50 -84 44 -84 40 -112C36 -124 32 -122 30 -106C27 -70 19 -70 16 -104C13 -120 9 -120 6 -98C3 -66 -7 -66 -10 -100C-13 -118 -18 -118 -21 -102C-25 -78 -33 -78 -36 -108C-39 -122 -44 -118 -46 -104L-52 -96Z', a.lin('#FFFFFF', ('#FFFFFF', .5), '#E3F0F1'), o=.93)) + '</g>'
    o += at(0, -68, g('tilak', ''.join(path(f'M-37 {y}Q0 {y+15} 37 {y}L36.6 {y+6}Q0 {y+21} -36.6 {y+6}Z', '#E9EEEC') for y in (-108, -96, -84)) + circ(0, -86, 7.5, '#C8352B') + circ(0, -86, 7.5, 'none', stroke='#F7D7A8', sw=1)))
    return o
def aak(a, r=9): return a.sym(ring(5, 0, petal(r, r * .46, '#EFE6F4', stroke='#A78CB8', sw=.6)) + ring(5, 0, petal(r * .5, r * .24, '#B79AC8'), 36) + circ(0, 0, r * .18, '#fff'))
def dhatura(a, l=40): return at(0, 0, line(f'M0 0Q{l*.1} {-l*.3} 0 {-l*.5}', '#4C7A52', 2.4) + path(f'M{-l*.07} {-l*.4}L{-l*.1} {-l*.7}Q{-l*.3} {-l*.95} {-l*.42} {-l*1.02}Q{-l*.14} {-l*.98} 0 {-l*1.12}Q{l*.14} {-l*.98} {l*.42} {-l*1.02}Q{l*.3} {-l*.95} {l*.1} {-l*.7}L{l*.07} {-l*.4}Z', a.lin('#FFFFFF', '#CFC2E2')) + path(f'M{-l*.1} {-l*.3}L{l*.1} {-l*.3}L{l*.07} {-l*.52}H{-l*.07}Z', '#5E8E58'))
def rudraksha(a, pts): return ''.join(circ(x, y, 4.6, a.rad('#B5673A', '#5A2A14', cx=.35, cy=.3, r=.8)) for x, y in pts)
def moon(r): return path(f'M0 {-r}A{r} {r} 0 0 1 0 {r}A{r*1.25} {r*1.25} 0 0 0 0 {-r}Z', '#F7FBF4')
def moon_up(a, r): return glow(a, r * 4, '#CFE7EC', .55) + at(0, 0, moon(r), r=112)
def drops(a, n, x0, x1, y0, y1): return ''.join(ell(a.rng.uniform(x0, x1), a.rng.uniform(y0, y1), 1.6, 2.4, '#fff', o=.8) for _ in range(n))
def scene():
    a = Art(400, 820); r = a.rng; gy = 640
    a.add(rect(0, 0, 400, 820, a.lin('#04141B', ('#0A2C37', .3), ('#1D5663', .56), ('#2E6F78', .7))), stars(a, 80, 400, 330, '#EAF6F7'))
    a.add(at(112, 306, g('chand', moon_up(a, 30))), range_(520, ((40, 34), (90, 12), (130, 40), (290, 18), (340, 58), (380, 30)), '#1A4A57'), at(-64, 0, kailash(a, 400, 560, 208)), g('snow', at(-64, 0, at(200, 440, ell(0, 0, 130, 110, a.rad(('#E8FBFF', 0, .55), ('#E8FBFF', 1, 0)))))))
    a.add(range_(566, ((36, 26), (80, 6), (150, 30), (210, 4), (262, 34), (330, 10), (372, 30)), '#123A46'), rect(0, 562, 400, 90, a.lin('#2A6E7B', '#0D323D')), ''.join(line(f'M{x} {y}h{w}', '#BFE0E4', 1.2, o=.35) for x, y, w in [(r.uniform(0, 360), r.uniform(570, 632), r.uniform(18, 60)) for _ in range(22)]))
    a.add(path(f'M0 {gy}Q60 {gy-14} 130 {gy-8}H300Q360 {gy-12} 400 {gy-2}V820H0Z', a.lin('#33505A', '#152D36', '#081A21')), ''.join(line(f'M{x} {y}h{w}', '#0A2029', 1.4, o=.5) for x, y, w in ((0, 676, 400), (0, 722, 400), (0, 772, 400))), ''.join(line(f'M{x} {y}v{h}', '#0A2029', 1.4, o=.4) for x, y, h in ((70, 676, 46), (190, 676, 46), (320, 676, 46), (20, 722, 50), (130, 722, 50), (262, 722, 50), (372, 722, 50))))
    a.add(g('lit', at(200, 520, glow(a, 210, '#FFD9A0', .45))))
    a.add(at(200, 672, shivling(a)))
    a.add(g('kal', at(200, 448, ''.join(at(x, y, bilva(a, l), r=d) for x, y, l, d in ((-18, 12, 32, 200), (16, 10, 34, 158), (0, 6, 38, 182))) + at(0, 2, aak(a, 13)) + at(-13, 6, aak(a, 10)) + at(14, 6, aak(a, 10)))))
    a.add(g('dhar', rect(196.6, 359, 6.8, 92, a.lin('#FFFFFF', '#E3F0F1', a=0), 3)), g('splash', drops(a, 18, 176, 224, 432, 456)))
    a.add(at(0, 24, branch(a)), at(200, 256, ghata(a)))
    a.add(rudraksha(a, [(200 + 118 * math.cos(t), 716 + 15 * math.sin(t)) for t in [math.radians(20 + i * 7.4) for i in range(20)]]), circ(200, 735, 7, '#C8352B'))
    for i, (x, y, l, d) in enumerate(((128, 690, 34, 60), (270, 694, 34, -50), (152, 704, 28, 120), (246, 706, 28, 230))): a.add(g(f'fall b{i}', at(x, y, bilva(a, l), r=d)))
    a.add(at(98, 742, dhatura(a, 46), r=-52), at(104, 744, dhatura(a, 40), r=-20), *(at(x, y, aak(a, 10)) for x, y in ((296, 700), (310, 706), (286, 709), (116, 742))))
    for x in (46, 336): a.add(at(x, 712, diya(a, 48)))
    a.save(OUT + 'scene.svg')
def cover():   # the vigil: words in the night sky, Kailash and the lit Shivling below
    a = Art(400, 820); r = a.rng
    a.add(rect(0, 0, 400, 820, a.lin('#061920', ('#0A2731', .5), ('#17505C', .74), ('#2E6F78', .86))), stars(a, 46, 400, 600, '#9FBFC6'), at(334, 566, moon_up(a, 20)))
    a.add(range_(690, ((40, 40), (90, 14), (130, 40), (290, 18), (340, 66), (380, 30)), '#1A4A57'), kailash(a, 400, 720, 190), range_(712, ((36, 22), (80, 6), (150, 26), (210, 4), (262, 28), (330, 10), (372, 24)), '#123A46'))
    a.add(rect(0, 724, 400, 96, a.lin('#33505A', '#0A1F27')), at(200, 720, glow(a, 170, '#FFD9A0', .55)), at(200, 792, shivling(a, False), s=.66), at(200, 646, at(-10, 7, bilva(a, 22), r=205) + at(10, 7, bilva(a, 22), r=155) + at(0, 2, aak(a, 9))))
    for i, x in enumerate((30, 82, 318, 370)): a.add(at(x, 790 - (i in (1, 2)) * 16, diya(a, 34 - (i in (1, 2)) * 6)))
    a.add(rect(0, 770, 400, 50, a.lin(('#0A1F27', 0, 0), ('#0A1F27', .8, 1), ('#0A1F27', 1))))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(240, 40); a.add(rudraksha(a, [(20 + i * 9.6, 20) for i in range(8)] + [(220 - i * 9.6, 20) for i in range(8)]), at(120, 37, bilva(a, 36, ('#7FC07A', '#3F8354')))); a.save(OUT + 'divider.svg')
