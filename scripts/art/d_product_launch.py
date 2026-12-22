"""Product launch (product-launch-001): a black box with one slit of light; the lid lifts, the box opens and something new stands there."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/product-launch-001/assets/')
N = '#C8FF2E'
def orb(a, r):   # the new thing: a polished black orb with one seam of light, deliberately nobody's product
    return circ(0, 0, r, a.rad(('#5A6068', 0), ('#23262B', .4), ('#0B0C0E', .8), ('#1C2210', 1), cx=.36, cy=.26, r=.82)) + ell(-r * .34, -r * .52, r * .34, r * .17, a.lin(('#fff', 0, .85), ('#fff', 1, .08)), t='rotate(-28 %.1f %.1f)' % (-r * .34, -r * .52)) \
        + line(f'M{-r*.985} {r*.12}Q0 {r*.62} {r*.985} {r*.12}', N, r * .16, o=.28) + line(f'M{-r*.985} {r*.12}Q0 {r*.62} {r*.985} {r*.12}', N, r * .055) + line(f'M{-r*.93} {r*.36}A{r} {r} 0 0 0 {r*.93} {r*.36}', '#DFFF85', r * .03, o=.75) + line(f'M{r*.72} {-r*.68}A{r} {r} 0 0 1 {r*.99} {r*.05}', '#fff', r * .035, o=.55)
def pedestal(a, w, h):   # its top is at (0,0)
    b = a.lin(('#17191C', 0), ('#4B5058', .22), ('#24272B', .55), ('#0D0E10', .85), ('#2C3315', 1), a=0); ry = w * .13
    return path(f'M{-w/2} 0V{h}A{w/2} {ry} 0 0 0 {w/2} {h}V0Z', b) + ell(0, 0, w / 2, ry, '#3A3E44') + ell(0, 0, w * .4, ry * .74, N, o=.9) + ell(0, 0, w * .36, ry * .62, '#17191C') + line(f'M{-w/2} {h*.86}A{w/2} {ry} 0 0 0 {w/2} {h*.86}', N, 1.2, o=.6)
def tier(a, rx, y, h, cls):   # one round step of the platform
    ry = rx * .165; e = a.lin('#050506', '#2E3136', '#121315', '#050506', a=0)
    return path(f'M{200-rx} {y}V{y+h}A{rx} {ry} 0 0 0 {200+rx} {y+h}V{y}Z', e) + ell(200, y, rx, ry, a.lin('#0B0C0D', '#202327')) + line(f'M{200-rx} {y+h*.9}A{rx} {ry} 0 0 0 {200+rx} {y+h*.9}', '#3A3E44', 1) + g(cls, line(f'M{200-rx} {y+h*.9}A{rx} {ry} 0 0 0 {200+rx} {y+h*.9}', N, 6, o=.22) + line(f'M{200-rx} {y+h*.9}A{rx} {ry} 0 0 0 {200+rx} {y+h*.9}', N, 2))
def stand(a, h):   # a studio light on its stand, seen from the side
    m = '#2B2E33'; return line(f'M0 0V{-h}M0 {-h*.12}L-17 2M0 {-h*.12}L17 2', m, 3) + rect(-3, -h * .5, 6, 9, '#4B5058', 2) + at(0, -h, path('M-8 -9L24 -28V28L-8 9Z', a.lin('#33373D', '#17191C')) + rect(23, -29, 5, 58, '#5A6068', 1.5) + g('rimlit', rect(27, -28, 3.5, 56, '#F4FFD2', 1.5)), r=12)
def studio(a, w=400, h=820, y=596):
    a.add(rect(0, 0, w, h, a.lin(('#060607', 0), ('#17191C', y / h * .9), ('#08080A', y / h), ('#030304', 1))))
def scene():
    a = Art(400, 820); studio(a)
    a.add(*(rect(x, 0, 1, 592, '#fff', o=.035) for x in range(40, 400, 64)))
    a.add(g('ringlight', at(200, 420, circ(0, 0, 132, 'none', stroke=N, sw=16, o=.12) + circ(0, 0, 132, 'none', stroke=N, sw=5) + circ(0, 0, 132, 'none', stroke='#F6FFDB', sw=1.6))))
    a.add(at(34, 606, stand(a, 222)), at(366, 606, stand(a, 222), sx=-1))
    a.add(tier(a, 262, 672, 22, 'edge e3'), tier(a, 206, 634, 22, 'edge e2'), tier(a, 152, 598, 20, 'edge e1'))
    a.add(g('pool', f'<g transform="translate(200 604) scale(1 .2)">{glow(a, 170, N, .7)}</g>'))
    a.add(g('beam', path('M100 590L20 -20H380L300 590Z', a.lin((N, 0, 0), (N, .4, .14), ('#ECFFB0', .72, .55), (N, 1, 0))), path('M140 590L96 0H304L260 590Z', a.lin((N, 0, 0), ('#F6FFDB', .72, .45), (N, 1, 0)))))
    cp = a.clip(rect(0, 0, 400, 606, '#fff'))
    a.add(f'<g clip-path="{cp}">{g("prod", at(200, 498, pedestal(a, 118, 190)), at(200, 446, shadow(1, 1) + orb(a, 52)))}</g>')
    f1, f2 = a.lin('#2A2D32', '#141518', '#0C0D0F'), a.lin('#1D2023', '#101113', '#090A0B')
    a.add(g('door dl', rect(92, 432, 108.5, 174, f1), rect(92, 432, 3, 174, '#4B5058'), rect(199, 432, 1.6, 174, '#000'), g('inl', rect(92, 432, 108, 174, a.lin((N, 0, .05), (N, 1, .5), a=0)))))
    a.add(g('door dr', rect(200, 432, 108, 174, f2), rect(305.4, 432, 2.6, 174, '#33373D'), g('inl', rect(200, 432, 108, 174, a.lin((N, 0, .5), (N, 1, .05), a=0)))))
    a.add(g('slit', at(200, 432, f'<g transform="scale(1 .16)">{glow(a, 178, N, .95)}</g>') + rect(90, 428, 220, 6, N, 3) + rect(98, 429.6, 204, 2.6, '#FBFFE8', 1)))
    a.add(g('lid', path('M84 366L100 350H300L316 366Z', '#3A3E44') + rect(84, 366, 232, 64, a.lin('#30343A', '#17191C')) + rect(84, 366, 232, 1.6, '#6A7078') + rect(84, 427, 232, 3, N, o=.85) + path('M188 398L200 386L212 398M188 410L200 398L212 410', 'none', stroke=N, sw=2.6, cap='round', join='round')))
    a.save(OUT + 'scene.svg')
def cover():
    a = Art(400, 480); bg = '#0A0A0B'; a.add(rect(0, 0, 400, 480, a.lin(('#0A0A0B', 0), ('#1B1E21', .6), (bg, .95))))
    a.add(at(200, 232, glow(a, 220, N, .2) + circ(0, 0, 150, 'none', stroke=N, sw=20, o=.12) + circ(0, 0, 150, 'none', stroke=N, sw=6) + circ(0, 0, 150, 'none', stroke='#F6FFDB', sw=2)))
    a.add(path('M0 372H400V480H0Z', a.lin('#141619', bg)), tier(a, 176, 408, 18, 'x'), f'<g transform="translate(200 408) scale(1 .18)">{glow(a, 180, N, .6)}</g>', at(200, 296, pedestal(a, 172, 104)), at(200, 218, shadow(1, 1) + orb(a, 82)))
    a.add(rect(0, 420, 400, 60, a.lin((bg, 0, 0), (bg, .85, 1), (bg, 1)))); a.save(OUT + 'cover.svg')
scene(); cover()
a = Art(200, 20); a.add(rect(0, 9, 200, 2, '#3A3E44', 1), rect(62, 6, 76, 8, N, 4, o=.25), rect(70, 8, 60, 4, N, 2)); a.save(OUT + 'divider.svg')
