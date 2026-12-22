"""Teen birthday (teen-birthday-001): a bedroom wall at night; one tap and the chat fills with bubbles while the LED strip lights the wall."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/teen-birthday-001/assets/')
K, LIME, LIL, PINK, ORG = '#15101F', '#CDFF3A', '#B79BFF', '#FF6FB5', '#FF8A3D'
FONT = "font-family=\"'Bricolage Grotesque','DM Sans',system-ui,-apple-system,'Segoe UI',Roboto,Arial,sans-serif\""
def txt(x, y, s, size, c, w=700, anchor='start'): return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{c}">{s}</text>'
def stick(d, art, w=7): return path(d, '#1a0f33', stroke='#1a0f33', sw=w, join='round', o=.28, t='translate(2 4)') + path(d, '#fff', stroke='#fff', sw=w, join='round') + art   # die-cut sticker
def C(r): return f'M{-r} 0A{r} {r} 0 1 1 {r} 0A{r} {r} 0 1 1 {-r} 0Z'
def heart(s): return f'M0 {s*.9}C{-s*1.3} {s*.1} {-s*.95} {-s*.85} {-s*.45} {-s*.8}Q{-s*.1} {-s*.78} 0 {-s*.42}Q{s*.1} {-s*.78} {s*.45} {-s*.8}C{s*.95} {-s*.85} {s*1.3} {s*.1} 0 {s*.9}Z'
def smiley(r=24, c=LIME): return stick(C(r), circ(0, 0, r, c) + ''.join(ell(x*r*.34, -r*.22, r*.1, r*.2, K) for x in (-1, 1)) + line(f'M{-r*.52} {r*.2}Q0 {r*.8} {r*.52} {r*.2}', K, r*.12))
def bolt(s=1, c=ORG): d = 'M6 -30L-18 5H-2L-8 30L18 -8H2Z'; return at(0, 0, stick(d, path(d, c)), s=s)
def daisy(a, r=24, c='#fff', m=ORG): d = C(r*.8); return ''.join(at(*pt(r*.62, i*60), circ(0, 0, r*.4, '#1a0f33', o=.18)) for i in range(6)) + ''.join(at(*pt(r*.6, i*60), circ(0, 0, r*.38, c)) for i in range(6)) + circ(0, 0, r*.36, m) + ''.join(circ(x*r*.12, -r*.06, r*.05, K) for x in (-1, 1)) + line(f'M{-r*.13} {r*.08}q{r*.13} {r*.13} {r*.26} 0', K, r*.05)
def hrt(a, s=20):
    ck = a.tile(12, 12, rect(0, 0, 12, 12, '#fff') + rect(0, 0, 6, 6, K) + rect(6, 6, 6, 6, K)); return stick(heart(s), path(heart(s), ck, stroke=K, sw=2))
def star(s=22, c=PINK): d = star5(s, c); p = d.split('"')[1]; return stick(p, path(p, c, stroke=c, sw=3, join='round'), 9)
def cassette(a): return stick('M-32 -21H32V21H-32Z', rect(-32, -21, 64, 42, '#6B3FE0', 5) + rect(-26, -16, 52, 22, '#FFF4C9', 3) + line('M-20 -11H20', ORG, 2.4) + rect(-19, -7, 38, 11, K, 5.5) + ''.join(circ(x*12, -1.5, 3.8, '#fff') + circ(x*12, -1.5, 1.6, K) for x in (-1, 1)) + path('M-17 21L-13 11H13L17 21Z', K))
def polaroid(art, tape=LIME): return rect(-31, -36, 62, 76, '#1a0f33', 3, o=.25, t='translate(3 5)') + rect(-31, -36, 62, 76, '#fff', 3) + rect(-26, -31, 52, 50, '#2B1C4D') + art + at(0, -37, rect(-15, -5, 30, 10, tape, o=.92), r=-5)
def disco(a, r=20):
    cl = a.clip(circ(0, 0, r, '#fff')); cs = ('#EDE4FF', '#B79BFF', '#fff', '#8E6BF2', '#FFB3DA', '#D9C9FF'); o = circ(0, 0, r, '#7A5AD6'); n = 0
    for j in range(-3, 4):
        for i in range(-4, 5):
            n += 1; y = r*math.sin(j*.38); w = r*math.cos(j*.38); x = w*math.sin(i*.36); o += rect(x-r*.13*math.cos(i*.36), y-r*.14, r*.26*math.cos(i*.36)+.2, r*.28, cs[(n*7+j*3) % 6])
    return line(f'M0 {-r}V{-r-14}', '#D9C9FF', 1.4) + f'<g clip-path="{cl}">{o}</g>'
def headphones(a, s=1): return at(0, 0, line('M-34 22C-40 -46 40 -46 34 22', '#0b0713', 12) + line('M-34 18C-38 -42 38 -42 34 18', LIL, 6) + ''.join(at(x*34, 30, rect(-10, -20, 20, 42, K, 9) + rect(-10 if x < 0 else 3, -16, 7, 34, LIME, 3.5)) for x in (-1, 1)), s=s)
def boba(a): return ell(0, 0, 24, 4, '#0b0713', o=.4) + line('M4 -84L10 -108', PINK, 6) + path('M-22 -76L-16 0H16L22 -76Z', a.lin('#FFE0EF', '#FFB3DA', a=0)) + path('M-20.5 -58L-16 0H16L20.5 -58Z', a.lin('#E9C6A6', '#C98F63')) + ''.join(circ(x, y, 4, '#3A1D12') for x, y in ((-10, -6), (0, -5), (9, -7), (-5, -14), (5, -15), (12, -17), (-12, -17), (0, -24))) + line('M-14 -66L-10 -12', '#fff', 3, o=.55) + rect(-25, -82, 50, 8, '#fff', 4) + at(1, -44, circ(0, 0, 10, '#fff') + ''.join(circ(x*3.6, -2, 1.5, K) for x in (-1, 1)) + line('M-4 2.4q4 4 8 0', K, 1.5))
def pad(a): return ell(0, 1, 42, 5, '#0b0713', o=.4) + path('M-26 -34H26C42 -34 48 -4 38 -1C30 1 26 -14 18 -14H-18C-26 -14 -30 1 -38 -1C-48 -4 -42 -34 -26 -34Z', a.lin('#F6F0FF', '#C9B4FF')) + line('M-22 -29V-19M-27 -24H-17', K, 4) + ''.join(circ(22+x, -24+y, 2.8, c) for x, y, c in ((0, -5, LIME), (5, 0, PINK), (0, 5, '#6B3FE0'), (-5, 0, ORG))) + ''.join(circ(x, -18, 4.4, K) for x in (-9, 9))
def books(): return rect(-40, -14, 80, 14, PINK, 2) + rect(-34, -10, 68, 6, '#fff') + rect(-36, -26, 74, 12, LIME, 2) + rect(-30, -22, 62, 4, K) + rect(-32, -40, 66, 14, '#6B3FE0', 2) + rect(-24, -35, 24, 4, '#fff')
def plant(a): return path('M-15 -26H15L11 0H-11Z', '#fff') + ''.join(circ(x, -14, 2, K) for x in (-6, 0, 6)) + path('M-11 -26C-14 -58 14 -58 11 -26Z', a.lin('#7BD66A', '#3B9A56', a=0)) + line('M-4 -28V-44M4 -28V-44', '#DFFFC9', 1.4, dash='1 5') + line('M9 -38C22 -38 20 -50 20 -54', '#52B45E', 7) + at(0, -51, daisy(a, 7, PINK, LIME))
def cakeart(s=1): return at(0, 0, rect(-21, -6, 42, 20, PINK, 4) + path('M-21 -4Q-21 -11 -15 -11H15Q21 -11 21 -4V2q-3.5 6 -7 0q-3.5 -4 -7 1q-3.5 6 -7 0q-3.5 -5 -7 0q-3.5 5 -7 0q-3.5 -4 -7 -1Z', '#fff') + rect(-25, 14, 50, 4, '#fff', 2) + ''.join(rect(x-1.6, -22, 3.2, 11, LIME) + path(f'M{x} -31q5 6 0 9q-5 -3 0 -9Z', ORG) for x in (-11, 0, 11)), s=s)
def bub(x, y, w, h, c, art, right=False, r=13):
    if right: d = f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}L{x+w+5} {y+h+4}L{x+w-r-8} {y+h}H{x+r}Q{x} {y+h} {x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'
    else: d = f'M{x+r} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x+r+8}L{x-5} {y+h+4}L{x} {y+h-r}V{y+r}Q{x} {y} {x+r} {y}Z'
    return path(d, c) + art
def phone(a, live=True):   # 190 x 372, top-left at (0,0)
    G = (lambda i, *x: g(f'tn-b tn-b{i}', *x)) if live else (lambda i, *x: ''.join(x))
    o = rect(-4, -4, 198, 380, '#0b0713', 30) + rect(-4, -4, 198, 380, 'none', 30, stroke='#5B4A7E', sw=1.6) + rect(5, 5, 180, 362, '#F6F1FF', 22)
    o += path('M5 27Q5 5 27 5H163Q185 5 185 27V56H5Z', '#6B3FE0') + rect(70, 11, 50, 13, '#0b0713', 6.5) + at(30, 40, circ(0, 0, 10, LIME) + ''.join(circ(x*3.4, -2, 1.3, K) for x in (-1, 1)) + line('M-4 2.6q4 4 8 0', K, 1.5)) + rect(47, 33, 62, 6, '#fff', 3) + rect(47, 43, 38, 4, '#C9B4FF', 2) + ''.join(circ(168, 34+5*i, 1.7, '#fff') for i in range(3))
    o += bub(18, 68, 96, 28, '#fff', txt(29, 87, 'guess what', 14, K)) + at(116, 96, circ(0, 0, 8, '#fff', stroke='#E3D7FF', sw=1.5) + path(heart(4.2), PINK))
    o += G(0, bub(116, 106, 56, 28, '#6B3FE0', txt(144, 125, 'what', 14, '#fff', anchor='middle'), True))
    o += G(1, bub(18, 144, 118, 46, LIME, txt(29, 163, 'cake. music.', 14, K) + txt(29, 181, 'you.', 14, K)))
    o += G(2, bub(94, 202, 78, 28, '#6B3FE0', txt(133, 221, 'omg yes', 14, '#fff', anchor='middle'), True))
    o += G(3, bub(18, 240, 84, 74, '#2B1C4D', at(60, 283, cakeart(1.15))) + at(104, 312, circ(0, 0, 10, '#fff', stroke='#E3D7FF', sw=1.5) + path(heart(5.4), PINK)))
    return o + rect(14, 328, 162, 28, '#fff', 14, stroke='#DCCFFB', sw=1.4) + at(29, 342, circ(0, 0, 7, LIME) + ''.join(circ(x*2.4, -1.4, 1, K) for x in (-1, 1)) + line('M-3 1.8q3 3 6 0', K, 1.1)) + rect(43, 339, 60, 5, '#DCCFFB', 2.5) + circ(162, 342, 10, '#6B3FE0') + path('M158 337L168 342L158 347L160 342Z', '#fff')
def led(d, c, cls): return g(cls, *(path(d, stroke=k, sw=w, join='round', o=o) for k, w, o in ((c, 46, .12), (c, 28, .2), (c, 15, .4), ('#fff', 5, 1), (c, 7, .45))))
def wallstick(a):
    return ''.join((at(66, 292, smiley(25), r=-10), at(338, 300, hrt(a, 25), r=10), at(64, 388, polaroid(at(0, -4, disco(a, 17))), r=-7), at(338, 392, polaroid(at(0, -4, circ(0, -4, 17, ORG) + path('M-26 23V9Q-13 -3 0 7Q13 -3 26 7V23Z', '#6B3FE0') + path('M-26 23V14Q0 4 26 15V23Z', LIME)), PINK), r=8), at(60, 484, bolt(.95), r=8), at(342, 482, daisy(a, 25), r=8), at(66, 560, star(22), r=-12), at(338, 556, cassette(a), s=.86, r=9)))
def scene():
    a = Art(400, 820)
    a.add(rect(0, 0, 400, 820, a.lin('#1B1230', '#2A1B4A', '#1B1230')))
    a.add(g('tn-wall', rect(0, 0, 400, 820, a.lin(('#C4ACFF', 0), ('#A98AFB', .45), ('#8A66F0', 1))), rect(0, 0, 400, 690, a.rad(('#F1E8FF', 0, .85), ('#D9C6FF', .6, .35), ('#D9C6FF', 1, 0), cy=.62, r=.5))))
    a.add(line('M24 640V250Q24 226 48 226H352Q376 226 376 250V640', '#0b0713', 9), line('M24 640V250Q24 226 48 226H352Q376 226 376 250V640', '#4A3B6B', 5), wallstick(a), at(200, 214, ''))
    a.add(g('tn-dark', rect(0, 0, 400, 640, '#150D26', o=.72)))
    a.add(led('M24 640V250Q24 226 48 226H352Q376 226 376 250V640', a.lin((LIME, .1), ('#E9B6D8', .5), (PINK, .9), a=0), 'tn-led'))
    a.add(rect(0, 640, 400, 180, a.lin('#241735', '#120B1E')), rect(0, 636, 400, 11, '#3A2857'), g('tn-desk', rect(0, 634, 400, 5, a.lin((LIME, 0), (LIL, .5), (PINK, 1), a=0))))
    a.add(''.join(rect(x, 668, 176, 200, 'none', 8, stroke='#3A2857', sw=2.4) for x in (16, 208)), rect(84, 684, 40, 8, LIL, 4), rect(276, 684, 40, 8, LIL, 4))
    a.add(g('tn-glow', at(200, 440, glow(a, 230, '#CDB8FF', .6))), ell(200, 641, 112, 8, '#0b0713', o=.5), path('M140 640L156 606H244L260 640Z', '#3A2857'), g('tn-phone', at(106, 262, phone(a))))
    a.add(at(54, 638, books(), s=.8), at(52, 607, pad(a), s=.72), at(352, 638, boba(a), s=.78), at(36, 712, smiley(17), r=-14), at(160, 716, star(14, ORG), r=10), at(246, 712, hrt(a, 15), r=-8), at(362, 716, bolt(.62, LIME), r=12), at(104, 752, daisy(a, 15), r=-9), at(322, 756, star(13), r=9))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); d = 'M-10 60H92Q116 60 116 84V88Q116 112 140 112H262Q286 112 286 88V70Q286 46 310 46H410'
    a.add(rect(0, 0, 400, 480, a.lin('#B79BFF', '#9A78F6')), rect(0, 0, 400, 480, a.rad(('#F6F0FF', 0, .9), ('#D9C6FF', 1, 0), r=.55)))
    a.add(line(d, LIME, 44, o=.14), line(d, LIME, 26, o=.25), line(d, LIME, 13, o=.5), line(d, '#fff', 6), line(d, LIME, 8, o=.45))
    a.add(at(44, 150, smiley(30), r=-12), at(356, 122, bolt(1.1), r=10), at(362, 214, hrt(a, 26), r=12), at(40, 282, daisy(a, 27), r=-8), at(48, 362, polaroid(at(0, -4, disco(a, 17))), s=1.05, r=-9), at(354, 372, headphones(a, .95), r=10), at(348, 300, star(20), r=14), at(66, 100, star(13, ORG), r=-14), at(262, 78, daisy(a, 15, PINK, LIME)))
    a.add(at(112, 92, phone(a, False), r=4, s=.98), )
    a.add(at(0, 0, bub(28, 190, 118, 52, K, txt(87, 225, 'yesss', 29, LIME, 800, 'middle'), r=20)), at(0, 0, bub(268, 244, 100, 86, '#fff', at(318, 290, cakeart(1.5)), True, r=22)))
    a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(200, 44); a.add(bub(44, 4, 66, 30, '#6B3FE0', ''.join(circ(x, 19, 4, LIME) for x in (64, 77, 90)), r=14), bub(118, 8, 38, 28, LIME, at(137, 22, path(heart(8), K)), True, r=13)); a.save(OUT + 'divider.svg')
