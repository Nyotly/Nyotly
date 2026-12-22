"""Live music (live-music-001): a small cafe gig. The volume dial of a rust-coloured valve amp goes from 0 to 11."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/live-music-001/assets/')
RUST, INK, CREAM = '#B5451F', '#3B1D12', '#FBF1E0'
def bricks(a, w=400, h=820, c=('#F3E3C9', '#EFDCBE', '#F7EAD4', '#EBD5B4')):   # a brick wall under many coats of cream paint
    b = lambda x, y, ww, k: rect(x, y, ww, 19, c[k], 2.5) + line(f'M{x+2} {y+18.4}H{x+ww-2}', '#D8BE97', 1.3) + line(f'M{x+3} {y+1}H{x+ww-4}', '#FFF8EA', 1.1)
    rows = ''
    for j in range(4):
        for i in range(-1, 3): rows += b(i*50 + (25 if j % 2 else 0) + 1.5, j*22 + 1.5, 47, (i*3 + j*2 + (i*j) % 3) % 4)
    return rect(0, 0, w, h, '#E4CDA8') + rect(0, 0, w, h, a.tile(100, 88, rows))
def acoustic(a, h=300):   # an acoustic guitar, bottom of the body on (0,0), neck up
    B = 'M0 0C-46 0 -66 -22 -66 -56C-66 -86 -46 -94 -46 -114C-46 -128 -56 -134 -56 -154C-56 -180 -34 -194 -8 -194H8C34 -194 56 -180 56 -154C56 -134 46 -128 46 -114C46 -94 66 -86 66 -56C66 -22 46 0 0 0Z'
    o = at(4, 3, path(B, '#5A2410')) + path(B, a.rad(('#F7C27A', 0), ('#E39A48', .55), ('#A9521D', 1), cx=.45, cy=.55, r=.62)) + path(B, stroke='#5A2410', sw=3) + path(B, stroke='#F9E2B8', sw=1.1, t='scale(.95 .97) translate(0 -3)')
    o += path('M10 -140C28 -138 44 -122 40 -98C28 -88 18 -96 16 -104Z', '#6E2412') + circ(0, -118, 23, '#6E2412') + circ(0, -118, 20.5, '#F3D9A4') + circ(0, -118, 18, a.rad('#1E0D07', '#3F1D0F'))
    o += path('M-26 -46Q-28 -38 -20 -38H20Q28 -38 26 -46Q14 -52 0 -52Q-14 -52 -26 -46Z', '#4A1D0E') + rect(-13, -47, 26, 2.4, '#FBF1E0', 1)
    o += path('M-8.5 -330L-10 -130H10L8.5 -330Z', a.lin('#3A190D', '#6B3218', '#34160B', a=0)) + ''.join(line(f'M-9 {-140-y:.1f}H9', '#E9CFA0', 1) for y in (0, 14, 28, 42.5, 58, 74, 91, 109, 128, 148, 169)) + ''.join(circ(0, y, 1.8, '#FBF1E0') for y in (-161, -190, -239, -279))
    o += path('M-9 -328L-14 -372Q-7 -368 0 -374Q7 -368 14 -372L9 -328Z', '#7A3517') + ''.join(rect(x, y, 7, 5, '#EADFC8', 2) for x in (-20, 13) for y in (-364, -352, -340))
    return o + ''.join(line(f'M{-5+i*2} -330L{-8+i*3.2:.1f} -46', '#FFF4DC', .7, o=.9) for i in range(6))
def retromic(a, w=52):   # a round-shouldered stage microphone
    m = a.lin('#F9F3E6', '#B9AB97', '#EFE6D5', '#8C7E6C', a=0)
    return rect(-w*.5, -w*.72, w, w*1.4, m, w*.42) + ''.join(rect(-w*.34 + i*w*.155, -w*.56, w*.075, w*.62, '#4A3528', 2) for i in range(5)) + rect(-w*.56, w*.12, w*1.12, w*.13, '#EDE3D1', 4) + ''.join(rect(-w*.34 + i*w*.155, w*.31, w*.075, w*.2, '#4A3528', 2) for i in range(5)) + rect(-w*.5, -w*.72, w, w*1.4, 'none', w*.42, stroke='#7A6A58', sw=1.2)
def mug(a, w=40, c=('#5E7A5A', '#3F5A40')):   # enamel mug on (0,0)
    return ell(0, 1, w*.55, 3, '#2A120A', o=.35) + path(f'M{w*.42} {-w*.62}C{w*.85} {-w*.7} {w*.85} {-w*.16} {w*.4} {-w*.2}', stroke=c[1], sw=w*.1) + rect(-w*.45, -w*.8, w*.9, w*.8, a.lin(c[0], '#7D9A76', c[1], a=0), 4) + ell(0, -w*.8, w*.45, w*.1, '#FBF1E0') + ell(0, -w*.79, w*.39, w*.075, '#8A4A24')
def steam(w=1): return line('M-7 0q-8 -12 0 -24t0 -24', '#FFFFFF', 4*w, o=.8) + line('M7 -4q-8 -12 0 -24t0 -22', '#FFFFFF', 3.4*w, o=.6)
def festoon(a, x1, y1, x2, y2, sag, n, lit=True):
    o = line(f'M{x1} {y1}Q{(x1+x2)/2} {(y1+y2)/2+sag*2} {x2} {y2}', INK, 2)
    for i in range(n):
        t = (i+.5)/n; x = x1+(x2-x1)*t; y = (1-t)**2*y1+2*t*(1-t)*((y1+y2)/2+sag*2)+t*t*y2
        o += at(x, y, rect(-3.5, -1, 7, 9, INK, 1.5) + path('M-4 8C-12 16 -9 28 0 28C9 28 12 16 4 8Z', '#FBE6BC', stroke='#B98A4A', sw=.8) + g('lm-b', circ(0, 18, 30, a.rad(('#FFC860', 0, .75), ('#FFC860', 1, 0))), path('M-4 8C-12 16 -9 28 0 28C9 28 12 16 4 8Z', '#FFE08A'), line('M-3 20l2 -6 2 6 2 -6', '#C75B12', 1.2)) if lit else '')
    return o
# ── scene ──
a = Art(400, 820); a.add(bricks(a), rect(0, 0, 400, 820, a.lin(('#8A3A1A', 0, .0), ('#8A3A1A', .5, .06), ('#5A2410', 1, .34))))
a.add(g('lm-glow', at(200, 440, circ(0, 0, 330, a.rad(('#FFB454', 0, .85), ('#FFB454', .5, .35), ('#FFB454', 1, 0))))))
a.add(festoon(a, -10, 226, 410, 226, 14, 7))
a.add(rect(0, 676, 400, 150, a.lin('#8C4A28', '#4F2413')), *(line(f'M{x} 676L{(x-200)*1.7+200:.0f} 820', '#3F1B0E', 1.6, o=.7) for x in range(-40, 460, 38)), rect(0, 668, 400, 9, '#5A2A17'))
a.add(ell(200, 716, 206, 34, '#7A2417'), ell(200, 716, 196, 30, 'none', stroke='#EBC98F', sw=2.4), ell(200, 716, 178, 26, 'none', stroke='#D9793C', sw=5), ell(200, 716, 158, 21, 'none', stroke='#EBC98F', sw=1.4, dash='6 5'))
a.add(at(330, 690, acoustic(a), r=4.5, s=1.1))
a.add(line('M52 690V330', '#2B1710', 5), line('M52 690l-34 14M52 690l34 14M52 690v18', '#2B1710', 5), line('M50 690V340', '#8A6A55', 1.2), rect(45, 470, 14, 18, '#2B1710', 4), line('M52 352L70 330', '#2B1710', 5), at(76, 304, retromic(a, 54), r=8))
W = g('lm-waves', *(g('lm-w', path(f'M{200-r*.94:.0f} {600-r*.34:.0f}A{r} {r} 0 0 0 {200-r*.94:.0f} {600+r*.34:.0f}M{200+r*.94:.0f} {600-r*.34:.0f}A{r} {r} 0 0 1 {200+r*.94:.0f} {600+r*.34:.0f}', stroke=RUST, sw=6-i, cap='round'), st=f'--i:{i}') for i, r in enumerate((156, 172, 188))))
a.add(ell(200, 706, 150, 12, '#1E0B05', o=.5))
weave = a.tile(8, 8, rect(0, 0, 8, 8, '#E2BF85') + path('M0 0H4V4H0ZM4 4H8V8H4Z', '#C99A58') + line('M0 4H8M4 0V8', '#A9743A', .7))
amp = rect(62, 388, 276, 314, a.lin('#D7602F', RUST, '#7E2C12'), 20) + rect(66, 391, 268, 306, 'none', 18, stroke='#F0905C', sw=1.6, o=.7) + ''.join(circ(200+q*123, y, 4.5, a.rad('#FBE6BC', '#8C6A3A')) for q in (-1, 1) for y in (404, 688))
amp += rect(82, 402, 236, 124, a.lin('#FFF7E8', '#EBD7B4'), 8) + rect(82, 402, 236, 124, 'none', 8, stroke='#8E3315', sw=2)
amp += rect(84, 538, 232, 146, weave, 8) + rect(84, 538, 232, 146, a.rad(('#5A2410', 0, 0), ('#5A2410', 1, .45), r=.75), 8) + ''.join(circ(x, 611, 60, a.rad(('#3B1D12', 0, .5), ('#3B1D12', .32, .16), ('#3B1D12', .9, .3), ('#3B1D12', 1, .05))) for x in (146, 254)) + rect(84, 538, 232, 146, 'none', 8, stroke='#FBE6BC', sw=2.6)
amp += g('lm-hum', *(circ(x, 611, 58, a.rad(('#FF9A3C', 0, .85), ('#FF7A2C', .6, .3), ('#FF7A2C', 1, 0))) for x in (146, 254)))
amp += rect(168, 380, 64, 9, INK, 4)
D = (200, 466)
amp += ''.join(line('M%.1f %.1fL%.1f %.1f' % (D[0]+pt(41, 120+i*300/22)[0], D[1]+pt(41, 120+i*300/22)[1], D[0]+pt(45 if i % 2 else 47, 120+i*300/22)[0], D[1]+pt(45 if i % 2 else 47, 120+i*300/22)[1]), INK, 1 if i % 2 else 2) for i in range(23))
amp += ''.join('<text x="%.1f" y="%.1f" font-family="Karla,Arial,sans-serif" font-weight="800" font-size="%s" text-anchor="middle" fill="%s">%d</text>' % (D[0]+pt(56, 120+i*300/11)[0], D[1]+pt(56, 120+i*300/11)[1]*.98+4, 14 if i == 11 else 11, '#C3272B' if i == 11 else INK, i) for i in range(12))
amp += circ(108, 434, 9, '#8C6A3A') + circ(108, 434, 7, '#7A1E12') + g('lm-pilot', circ(108, 434, 22, a.rad(('#FF5A2C', 0, .8), ('#FF5A2C', 1, 0))), circ(108, 434, 7, a.rad('#FFF1C4', '#FF5A2C')))
amp += circ(108, 488, 10, a.lin('#EFE6D5', '#8C7E6C')) + circ(108, 488, 5, '#1E0D07') + circ(292, 434, 9, a.lin('#EFE6D5', '#8C7E6C')) + line('M292 434L296 420', '#6B5A48', 5) + circ(292, 488, 13, '#4A1D0E') + circ(292, 488, 8, '#7A3517') + line('M292 488L285 480', '#FBE6BC', 2)
amp += circ(D[0]+2, D[1]+4, 37, '#5A2410', o=.35) + g('lm-dial', circ(0, 0, 37, a.rad('#6B3218', '#2B110A', r=.6)), ring(28, 34, line('M0 0V-3.4', '#A9693F', 1.8)), circ(0, 0, 25, a.lin('#F7EAD4', '#B99C74')), circ(0, 0, 21, a.lin('#D9BF94', '#FFF7E8')), line('M-9.5 16.5L-17.5 30.3', '#FF7A2C', 4.5)).replace('<g class="lm-dial">', f'<g transform="translate({D[0]} {D[1]})"><g class="lm-dial">', 1) + '</g>'
a.add(W, g('lm-amp', amp, at(284, 388, g('lm-steam', at(0, -30, steam())) + mug(a, 38))))
a.save(OUT + 'scene.svg')
# ── cover: the room with the lights on, rain at the window ──
a = Art(400, 480, 3); a.add(bricks(a, h=480), at(230, 220, circ(0, 0, 260, a.rad(('#FFB454', 0, .7), ('#FFB454', .6, .22), ('#FFB454', 1, 0)))))
q = a.rng; win = a._d(lambda i: f'<clipPath id="{i}"><rect x="22" y="98" width="116" height="206" rx="4"/></clipPath>')
a.add(rect(14, 90, 132, 222, '#6B3218', 6), f'<g clip-path="{win}">' + rect(22, 98, 116, 206, a.lin('#28505A', '#5A8088', '#C98A5A')) + at(38, 304, palm(a, 130, c=('#1F4A44', '#12322F'))) + at(120, 310, palm(a, 90, c=('#1F4A44', '#12322F'))) + ''.join(line(f'M{x:.0f} {y:.0f}l-4 {l:.0f}', '#D9EEF0', 1.1, o=.65) for x, y, l in ((q.uniform(24, 142), q.uniform(98, 290), q.uniform(9, 18)) for _ in range(46))) + '</g>', rect(77, 98, 6, 206, '#6B3218'), rect(22, 196, 116, 6, '#6B3218'), rect(8, 308, 144, 11, '#8A4524', 2), at(40, 308, mug(a, 26, ('#C9603A', '#8E3315'))), at(116, 308, path('M-13 0L-16 -20H16L13 0Z', '#EBD7B4') + ''.join(at(0, -18, leaf(34 - abs(r)*.12, 6, '#6B8A4A', '#40602F'), r=r) for r in (-64, -36, -10, 18, 44, 70))))
a.add(festoon(a, -10, 26, 410, 40, 22, 8))
a.add(rect(0, 398, 400, 82, a.lin('#8C4A28', '#5A2814')), rect(0, 392, 400, 8, '#5A2A17'), ell(262, 420, 150, 22, '#7A2417'), ell(262, 420, 140, 18, 'none', stroke='#EBC98F', sw=2), ell(262, 420, 124, 14, 'none', stroke='#D9793C', sw=4))
a.add(line('M224 304L206 420M298 304L316 420M250 304L246 424M274 304L278 424', '#4A1D0E', 7), line('M214 372H308', '#4A1D0E', 5), ell(261, 302, 56, 11, '#4A1D0E'), ell(261, 298, 56, 11, a.lin('#C98A4A', '#8A4A20')))
a.add(at(262, 298, acoustic(a), r=-9, s=.78), line('M352 424V176', '#2B1710', 5), line('M352 424l-26 10M352 424l26 10', '#2B1710', 5), line('M352 190L330 166', '#2B1710', 5), at(322, 142, retromic(a, 46), r=-12))
a.save(OUT + 'cover.svg')
a = Art(260, 46); a.add(line('M8 23H96M164 23H252', RUST, 2), *(line(f'M{130+pt(17, 120+i*30)[0]:.1f} {23+pt(17, 120+i*30)[1]:.1f}L{130+pt(21, 120+i*30)[0]:.1f} {23+pt(21, 120+i*30)[1]:.1f}', INK, 1.6) for i in range(11)), circ(130, 23, 13, INK), circ(130, 23, 9, '#EBD7B4'), line('M133 16L137 11', RUST, 3))
a.save(OUT + 'divider.svg')
