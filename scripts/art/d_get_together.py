"""Get-together (get-together-001): a wet Saturday, a fogged window, a kettle. The guest holds to pour the chai; the fog clears and friends come up
the lane under their umbrellas."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/get-together-001/assets/')
GIN, GD, LEAF, FOR, PALE, INK = '#E07A2B', '#A94A14', '#3F8F62', '#14463A', '#DCEBE0', '#12332B'
def kettle(a, w=150):   # enamel kettle, ginger; stands on 0,0; spout to the right, tip at (.8w, -.58w)
    m = a.lin('#B24E14', '#F39A4A', '#F8B570', '#E07A2B', '#9C420F', a=0); d = '#7E330A'
    o = path(f'M{-w*.33} {-w*.58}C{-w*.36} {-w*1.12} {w*.36} {-w*1.12} {w*.33} {-w*.58}', 'none', stroke='#3A2A22', sw=8, cap='round') + rect(-w*.17, -w*1.035, w*.34, w*.075, '#6B4326', 6)
    o += path(f'M{w*.34} {-w*.2}C{w*.56} {-w*.2} {w*.58} {-w*.46} {w*.68} {-w*.62}L{w*.82} {-w*.56}C{w*.72} {-w*.36} {w*.66} {-w*.04} {w*.34} {-w*.04}Z', a.lin('#F39A4A', '#B24E14', a=60)) + line(f'M{w*.67} {-w*.625}L{w*.83} {-w*.555}', d, 4)
    o += path(f'M{-w*.32} {-w*.6}C{-w*.52} {-w*.46} {-w*.5} 0 {-w*.36} 0H{w*.36}C{w*.5} 0 {w*.52} {-w*.46} {w*.32} {-w*.6}Z', m) + ell(0, -w*.6, w*.32, w*.055, d) + path(f'M{-w*.29} {-w*.605}Q0 {-w*.8} {w*.29} {-w*.605}Q0 {-w*.55} {-w*.29} {-w*.605}Z', m) + circ(0, -w*.735, w*.045, '#3A2A22')
    fl = lambda x, y, s: at(x, y, ring(6, 0, petal(13, 5.6, '#FFF6E4')) + circ(0, 0, 3.6, '#F5C945') + at(16, 10, leaf(13, 4, '#DCEBE0', '#DCEBE0'), r=120) + at(-16, 10, leaf(13, 4, '#DCEBE0', '#DCEBE0'), r=-120), s=s)
    return o + fl(0, -w*.27, 1.35) + fl(-w*.3, -w*.22, .75) + fl(w*.3, -w*.22, .75) + path(f'M{-w*.4} {-w*.12}Q{-w*.45} {-w*.38} {-w*.3} {-w*.54}', 'none', stroke='#fff', sw=5, so=.5, cap='round') + line(f'M{-w*.38} -4H{w*.38}', d, 4)
def glass(a, h=140, fill=True):   # big cutting-chai glass on 0,0
    w = h*.37; b = w*.72; body = path(f'M{-w} {-h}L{-b} -4Q{-b} 0 {-b+4} 0H{b-4}Q{b} 0 {b} -4L{w} {-h}Z', '#fff'); c = a.clip(path(f'M{-w+3} {-h}L{-b+3} -9H{b-3}L{w-3} {-h}Z'))
    o = ell(0, 2, w*1.05, 7, '#0A1F1A', o=.3) + body.replace('fill="#fff"', 'fill="#fff" fill-opacity=".34"')
    o += f'<g clip-path="{c}">' + g('gt-fill' if fill else 'gt-x', rect(-w, -h*.86, w*2, h*.86, a.lin('#D9954F', '#B0662C', '#8E4A1C')) + ell(0, -h*.86, w*.95, 7, '#EDBB84') + ''.join(circ(x*w, -h*.86+y, r, '#F9DDB4') for x, y, r in ((-.5, 0, 3), (-.36, 2, 2), (.4, 1, 2.6), (.56, -1, 1.8), (.1, 3, 2)))) + '</g>'
    return o + ''.join(path(f'M{x*w} {-h*.9}L{x*b} {-h*.1}', 'none', stroke='#fff', sw=2.4, so=.38) for x in (-.72, -.42, -.12, .18, .48, .76)) + path(f'M{-w+4} {-h+4}L{-b+3} -10', 'none', stroke='#fff', sw=3, so=.75) + ell(0, -h, w, 7.5, 'none', stroke='#fff', sw=2.6) + rect(-b+2, -9, b*2-4, 8, '#fff', 3, o=.5)
def bhaji(a, n=1): return path('M-22 6C-32 -6 -18 -22 -6 -18C0 -30 20 -26 20 -14C32 -10 28 8 14 8C4 14 -14 14 -22 6Z', a.rad('#F6BE5A', '#D98424', '#A9560F', cx=.4, cy=.3, r=.8)) + line('M-14 -8q8 -8 14 0M2 -14q8 0 10 8M-8 4q8 -6 18 -2', '#8E4A10', 1.8, o=.75) + ''.join(circ(x, y, 1.6, '#FFE2A0', o=.8) for x, y in ((-10, -4), (6, -8), (12, 2), (-2, 6)))
def bplate(a): return ell(0, 4, 72, 12, '#0A1F1A', o=.28) + ell(0, 0, 70, 14, a.lin('#fff', '#C6D3CB')) + ell(0, -2, 54, 9, '#E7EFE9') + path('M-52 -3Q-20 -12 0 -6Q30 -14 54 -4Q20 6 -52 -3Z', '#F5E9D0') + at(-32, -10, bhaji(a), s=.86) + at(30, -10, bhaji(a), s=.9, r=20) + at(0, -8, bhaji(a), s=.9, r=-10) + at(-16, -25, bhaji(a), s=.82, r=30) + at(15, -27, bhaji(a), s=.8) + at(48, -4, path('M0 0Q-3 -9 4 -17Q8 -8 4 1Z', '#3F8F62') + line('M3 -16l3 -5', '#2E6B49', 2.4), r=50) + at(-54, -4, ell(0, 0, 9, 6, '#3E8E41') + ell(0, -1, 7, 4, '#6DB858'))
def umb(a, c, d, r=60, dots=False, coat=None):   # open umbrella, dome bottom at y=0; someone below it
    o = ''
    if coat: o += path(f'M{-r*.34} {r*1.24}L{-r*.26} {r*.16}Q0 {-r*.1} {r*.26} {r*.16}L{r*.34} {r*1.24}Z', coat) + rect(-r*.2, r*1.22, r*.14, r*.3, INK) + rect(r*.06, r*1.22, r*.14, r*.3, INK) + ell(-r*.15, r*1.54, r*.15, r*.08, INK) + ell(r*.13, r*1.54, r*.15, r*.08, INK) + line(f'M0 0V{r*.5}', '#4A3A30', 3)
    o += path(f'M{-r} 0A{r} {r*.86} 0 0 1 {r} 0' + ''.join(f'Q{r-(i+.5)*r*.4} {-r*.16} {r-(i+1)*r*.4} 0' for i in range(5)) + 'Z', c) + path(f'M0 {-r*.86}C{-r*.5} {-r*.7} {-r*.62} {-r*.3} {-r*.6} 0Q{-r*.4} {-r*.16} {-r*.2} 0Q{-r*.22} {-r*.5} 0 {-r*.86}Z', d, o=.55) + path(f'M0 {-r*.86}C{r*.5} {-r*.7} {r*.62} {-r*.3} {r*.6} 0Q{r*.4} {-r*.16} {r*.2} 0Q{r*.22} {-r*.5} 0 {-r*.86}Z', d, o=.55) + line(f'M0 {-r*.86}v{-r*.12}', '#4A3A30', 3)
    return o + (''.join(circ(x*r, y*r, r*.055, '#fff', o=.9) for x, y in ((-.75, -.3), (-.42, -.6), (0, -.5), (.4, -.62), (.74, -.3), (-.05, -.16), (.38, -.26), (-.4, -.24))) if dots else '')
def rain(a, n, w, y0, y1, c='#fff', o=.4): r = a.rng; return ''.join(line(f'M{r.uniform(0, w):.0f} {r.uniform(y0, y1):.0f}l-5 {r.randint(20, 38)}', c, 1.4, o=round(r.uniform(.4, 1)*o, 2)) for _ in range(n))
def outside(a, y=640, w=400):
    s = rect(0, 0, w, y, a.lin('#5E8F86', '#8FB9A6', ('#B9D4BC', .75))) + hills(w, 400, 120, '#6E9F8C', 2, 300) + hills(w, 450, 96, '#4F8872', 3, 300, 1) + path(f'M0 500Q{w*.3} 470 {w} 492V{y}H0Z', '#5FA069') + path(f'M114 511H128Q150 530 214 536T330 {y}H120Q196 590 168 562T114 511Z', '#B98A62')
    return s + at(48, 520, palm(a, 170)) + at(360, 506, tree(a, 130)) + at(120, 512, rect(-34, -40, 68, 40, '#F1E3C8') + path('M-46 -38L-26 -66H26L46 -38Z', '#B5492C') + ''.join(line(f'M{-40+i*11} -39L{-24+i*7} -65', '#8E3318', 1.4) for i in range(8)) + rect(-8, -26, 16, 26, '#2F6F5A') + rect(-28, -26, 13, 13, '#FFD98A') + rect(15, -26, 13, 13, '#FFD98A'))
def scene(a):
    a.add(outside(a)); pp = [(212, 494, .44, GIN, GD, '#2F6F8F', 0), (326, 512, .6, '#F5C945', '#C98A14', '#B5492C', 1), (172, 532, .72, '#C8344A', '#8E1C30', '#1F6B52', 0)]
    a.add(*(g(f'gt-u u{i}', at(x, y, umb(a, c, d, 60, t, k), s=s)) for i, (x, y, s, c, d, k, t) in enumerate(pp)))
    a.add(g('gt-rain', rain(a, 70, 420, -120, 640))); r = a.rng
    a.add(g('gt-fog', rect(0, 0, 400, 640, a.lin(('#CFE0D6', 0, .5), ('#DDE9E1', .5, .84), ('#E9F1EB', 1, .92)))))
    a.add(rect(0, 0, 400, 240, a.lin(('#123F35', 0, .86), ('#123F35', .55, .55), ('#123F35', 1, 0))))
    a.add(''.join(path(f'M{x} {y}q-2.6 5 0 7.6q2.6 -2.6 0 -7.6Z', '#fff', o=.7) + line(f'M{x} {y}v-{l}', '#fff', 1.6, o=.32) for x, y, l in ((r.randint(24, 376), r.randint(250, 600), r.randint(14, 80)) for _ in range(26))))
    fr = a.lin('#2E6B55', '#1C4E3E'); a.add(rect(0, 0, 14, 650, fr), rect(386, 0, 14, 650, fr), rect(0, 0, 400, 12, '#1C4E3E'), rect(14, 12, 3, 630, '#0E2E25', o=.4))
    a.add(rect(-4, 636, 408, 16, '#3C8268'), rect(0, 652, 400, 170, a.lin('#C68A55', '#80502C')), rect(0, 652, 400, 7, '#3A2010', o=.3), ''.join(line(f'M0 {y}Q200 {y+5} 400 {y-2}', '#6B3F20', 1, o=.4) for y in (690, 726, 780)), at(40, 640, rect(-24, -34, 48, 36, '#B5492C', 4) + rect(-27, -38, 54, 9, '#C95F3E', 3) + ''.join(at(0, -36, leaf(46, 9, LEAF, '#1F6B42'), r=q) for q in (-58, -30, 0, 30, 58)), s=.8))
    a.add(at(340, 696, bplate(a), s=.92), g('gt-stm', *(at(x, 660, line('M0 0q-8 -12 0 -24t0 -24', '#fff', 3.4, o=.6)) for x in (322, 346, 366))))
    a.add(at(92, 706, g('gt-sh', shadow(56, 8, .3))), g('gt-str', path('M248 470Q257 560 256 692', 'none', stroke='#C67A38', sw=7, cap='round') + path('M247 470Q255 560 254 692', 'none', stroke='#F0B878', sw=2, cap='round')))
    a.add(at(256, 712, glass(a, 126)), g('gt-steam', *(at(x, 580, line('M0 0q-13 -18 0 -36t0 -36t0 -36', '#fff', 5, o=.55)) for x in (238, 258, 278))))
    a.add(g('gt-ket', at(92, 706, kettle(a, 134))))
def cover(a):   # the verandah: umbrellas dripping dry, slippers, a tray that is already half empty
    a.add(rect(0, 0, 400, 480, a.lin('#7FB0A0', '#B9D4BC')), hills(400, 200, 100, '#5F9A82', 2, 200), hills(400, 236, 70, '#3F7F62', 3, 200, 1), rect(0, 232, 400, 90, '#5FA069'), at(350, 262, palm(a, 220)), at(66, 262, tree(a, 120)), rain(a, 80, 420, -20, 270, o=.55))
    a.add(path('M-10 -10H410V34Q200 60 -10 34Z', '#8E3318'), ''.join(path(f'M{-10+i*28} 34a14 13 0 0 0 28 0v-60h-28Z', ('#C95F3E', '#B5492C')[i % 2]) for i in range(15)), ''.join(path(f'M{4+i*28} 52q-2.6 5 0 8q2.6 -3 0 -8Z', '#fff', o=.85) for i in range(0, 15, 2)))
    a.add(*(rect(x, 34, 20, 258, a.lin('#2E6B55', '#4C9A7C', '#1C4E3E', a=0), 3) + rect(x-7, 34, 34, 16, '#1C4E3E', 3) + rect(x-7, 276, 34, 18, '#1C4E3E', 3) for x in (14, 366)))
    a.add(rect(0, 290, 400, 190, a.lin('#B5492C', '#9C3A20')), rect(0, 286, 400, 9, '#E3B48A'), ''.join(line(f'M{200+(x-200)*.7:.0f} 295L{x} 480', '#7E2A14', 1.2, o=.5) for x in range(-200, 700, 80)), line('M0 350H400', '#7E2A14', 1.2, o=.5))
    U = lambda c, d, t=False: umb(a, c, d, 84, t) + line('M0 -4V34q0 12 12 12t10 -10', '#4A3A30', 5)
    a.add(at(96, 322, U('#C8344A', '#8E1C30'), r=-24, s=1.0), at(306, 322, U('#F5C945', '#C98A14', True), r=22, s=.98), at(202, 316, U(GIN, GD), r=3, s=1.06))
    a.add(at(200, 414, ell(0, 8, 118, 18, '#3A120A', o=.35) + ell(0, 0, 116, 19, a.lin('#EFC98E', '#B98048')) + ell(0, -3, 104, 14, '#D9A766')), at(146, 408, glass(a, 58, False)), at(182, 414, glass(a, 58, False)), at(256, 408, bplate(a), s=.72))
    a.add(*(at(x, 420, ''.join(at(k*11, 0, ell(0, 0, 8, 17, c) + line('M-6 -3L0 -10L6 -3', '#fff', 3), r=k*6) for k in (-1, 1))) for x, c in ((46, '#2F6F8F'), (354, '#1F6B52'))))
    a.add(rect(0, 420, 400, 60, a.lin(('#E8F1E7', 0, 0), ('#E8F1E7', .92, 1))))
a = Art(400, 820, 6); scene(a); a.save(OUT+'scene.svg'); a = Art(400, 480, 6); cover(a); a.save(OUT+'cover.svg')
a = Art(240, 50); a.add(*(at(x, 36, umb(a, c, d, 24)) + at(x, 36, line('M0 -2V8q0 4 4 4', '#4A3A30', 2)) for x, c, d in ((66, '#C8344A', '#8E1C30'), (120, GIN, GD), (174, '#D9A514', '#A97A08')))); a.save(OUT+'divider.svg')
