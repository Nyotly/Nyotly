"""Surprise birthday (surprise-birthday-001): a dark living room with a door ajar and blinking eyes; one tap on the wall switch and the lights, balloons and hidden friends jump up."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/surprise-birthday-001/assets/'); os.makedirs(OUT, exist_ok=True)
PINK, YEL, TEAL, ORG, VIO, CREAM = '#FF4F8B', '#FFC62E', '#14B8A6', '#FF7A2F', '#7B4DFF', '#FFF6E5'
FR = [('#8A5A3C', '#1d1420', PINK, 'bun'), ('#C98F62', '#2a1712', TEAL, 'short'), ('#6E4630', '#17110f', '#2F6BFF', 'curl'), ('#B57A4E', '#241416', VIO, 'long'), ('#9A6642', '#d9d3cf', ORG, 'grey')]
def hat(h, c, c2, r=0): w = h * .72; return at(0, 0, path(f'M{-w/2} 0Q0 {h*.16} {w/2} 0L0 {-h}Z', c) + ''.join(circ(x * w, -y * h, h * .06, c2) for x, y in ((-.2, .1), (.12, .16), (-.04, .36), (.26, .02), (.05, .62))) + circ(0, -h, h * .13, c2), r=r)
def head(i, happy=True):   # a friend's head and hat, chin on (0,0), about 60 wide
    s, hr, c, k = FR[i]; o = ''
    if k == 'long': o += path('M-31-34C-34-72 34-72 31-34L34 6Q18 14 0 8Q-18 14-34 6Z', hr)
    if k == 'bun': o += circ(25, -62, 13, hr)
    if k == 'curl': o += ''.join(circ(*[v + (0, -34)[j] for j, v in enumerate(pt(27, t))], 11, hr) for t in range(-190, 11, 25))
    o += rect(-9, -8, 18, 20, s) + path('M-9 2Q0 9 9 2V8H-9Z', '#000', o=.14) + circ(-26, -28, 5, s) + circ(26, -28, 5, s) + path('M-26-34C-26-62 26-62 26-34C26-10 13 0 0 0C-13 0-26-10-26-34Z', s)
    o += {'bun': path('M-27-34C-29-66 29-66 27-34Q14-50-4-50Q-18-48-27-34Z', hr), 'short': path('M-27-32C-32-66 30-70 28-32Q22-44 14-47Q-6-42-20-47Q-25-42-27-32Z', hr), 'curl': path('M-26-36Q-20-52 0-50Q20-52 26-36C28-66-28-66-26-36Z', hr), 'long': path('M-28-28C-30-68 30-68 28-28Q24-46 6-52Q-10-40-28-28Z', hr), 'grey': path('M-27-30C-31-60-16-62-14-54Q0-60 14-54C16-62 31-60 27-30Q23-42 16-46H-16Q-23-42-27-30Z', hr)}[k]
    o += line('M-17-29Q-11.5-36-6-29M6-29Q11.5-36 17-29', '#1d1217', 2.8) + path('M-12-19Q0-15 12-19Q10-4 0-4Q-10-4-12-19Z', '#5a1022') + path('M-11-18.6Q0-15 11-18.6L10-14.6Q0-11.6-10-14.6Z', '#fff') + circ(-18, -19, 4.4, '#FF6B6B', o=.35) + circ(18, -19, 4.4, '#FF6B6B', o=.35)
    if k == 'grey': o += line('M-19-32a8 8 0 1 0 16 0a8 8 0 1 0-16 0M3-32a8 8 0 1 0 16 0a8 8 0 1 0-16 0M-3-33H3', '#3a2a2a', 1.8)
    return o + at({'bun': -9, 'short': 6, 'curl': 0, 'long': 4, 'grey': -4}[k], -54, hat(38, *{'bun': (YEL, PINK), 'short': (PINK, CREAM), 'curl': (TEAL, YEL), 'long': (ORG, CREAM), 'grey': (VIO, YEL)}[k]), r={'bun': -12, 'short': 10, 'curl': -4, 'long': 8, 'grey': -8}[k])
def friend(i, arms=(1, 1), ln=120):   # waist up with raised arms, chin on (0,0)
    s, _, c, _ = FR[i]; o = ''
    for d, up in zip((-1, 1), arms):
        ex, ey, hx, hy = (d * 47, -8, d * 52, -58) if up else (d * 44, 40, d * 30, 78)
        o += line(f'M{d*26} 24L{ex} {ey}', c, 17) + line(f'M{ex} {ey}L{hx} {hy}', s, 11) + circ(hx, hy - 4, 8.5, s) + (''.join(line(f'M{hx} {hy-6}L{hx+k*4.6} {hy-19+abs(k)*1.5}', s, 4.2) for k in (-2, -1, 0, 1)) + line(f'M{hx} {hy-2}l{-d*11} -5', s, 4.4) if up else '')
    return o + path(f'M-34 34Q-34 9-10 7Q0 15 10 7Q34 9 34 34V{ln}H-34Z', c) + (''.join(rect(-34, 40 + j * 22, 68, 8, '#fff', o=.5) for j in range((ln - 40) // 20)) if i in (1, 4) else ''.join(circ(-22 + (j % 4) * 15, 34 + j // 4 * 18, 3, '#fff', o=.6) for j in range(16)) if i in (0, 2) else '') + head(i)
def eyes(s=1): return at(0, 0, ell(-10, 0, 8, 9.5, '#fff') + ell(10, 0, 8, 9.5, '#fff') + circ(-8, 1, 4.2, '#12101f') + circ(12, 1, 4.2, '#12101f') + circ(-9.6, -1.4, 1.4, '#fff') + circ(10.4, -1.4, 1.4, '#fff'), s=s)
def sofa(a, c=('#FF5D73', '#D62F55', '#A81C42')):   # front view, 300 wide, standing on (0,0)
    return ell(0, 2, 160, 10, '#000', o=.22) + ''.join(rect(x, -14, 10, 16, '#7A4720', 3) for x in (-128, 118)) + rect(-134, -128, 268, 110, a.lin(c[0], c[1]), 22) + line('M0-122V-62', c[2], 2, o=.5) + rect(-124, -66, 123, 34, a.lin('#FF7C8E', c[0]), 12) + rect(1, -66, 123, 34, a.lin('#FF7C8E', c[0]), 12) + rect(-130, -36, 260, 26, a.lin(c[1], c[2]), 9) + ''.join(rect(x, -92, 34, 82, a.lin(c[0], c[2]), 15) for x in (-156, 122)) + at(-86, -78, rect(-22, -22, 44, 44, YEL, 9) + ''.join(circ(x, y, 3.4, ORG) for x in (-10, 0, 10) for y in (-10, 0, 10)), r=-10) + at(84, -78, rect(-21, -21, 42, 42, TEAL, 9) + line('M-21-7H21M-21 7H21', CREAM, 4), r=9)
def foil(a, c1, c2): return a.lin('#fff', c1, c2, a=55)
def switch(a, on=False):   # an Indian switch plate with a rocker, centred on (0,0)
    return rect(-25, -33, 54, 70, '#000', 9, o=.22) + rect(-28, -37, 56, 72, a.lin('#FFFFFF', '#E4DED6'), 9) + rect(-15, -25, 30, 48, '#C9C2B8', 5)
def room(a, W=400, H=820, fl=640):
    st = W / 10; a.add(rect(0, 0, W, fl, a.lin('#FFD84D', '#FFB92E')), ''.join(rect(i * st, 0, st / 2, fl, '#FFE272', o=.6) for i in range(10)), rect(0, fl, W, H - fl, a.lin('#2BC0B0', '#0E9083')), rect(0, fl - 14, W, 14, CREAM), rect(0, fl, W, 6, '#0B6F66', o=.5))
def scene(a):
    room(a)
    a.add(at(322, 640, rect(-45, -300, 104, 300, CREAM) + rect(-37, -292, 88, 292, '#FFF9D8') + g('supdoor', path('M-37-292L25-276V8L-37 0Z', a.lin('#7B4DFF', '#5A2FD6', a=0)) + path('M-28-262L15-251V-158L-28-164ZM-28-138L15-134V-26L-28-30Z', '#8E66FF') + circ(14, -140, 5, YEL))))
    a.add(g('supdrop', bunting(a, 400, 236, 20, 11, (PINK, CREAM, TEAL, VIO, ORG))))
    a.add(at(70, 392, rect(-38, -42, 76, 84, CREAM, 4) + rect(-31, -35, 62, 70, '#FF8FB4') + circ(0, 5, 20, YEL) + path('M-31 12Q-12-4 0 14T31 10V35H-31Z', TEAL)))
    for i, (x, y, r_, c, sw) in enumerate(((44, 330, 30, ('#FF8FB4', PINK), 110), (96, 296, 26, ('#7BE3D6', TEAL), 130), (356, 322, 30, ('#B49BFF', VIO), 120), (306, 288, 25, ('#FFB07A', ORG), 130))): a.add(g(f'supball sb{i}', at(x, y, balloon(a, r_, c, sw))))
    for i, x, y in ((1, 118, 508), (3, 268, 506), (2, 194, 482)): a.add(g(f'supfr sf{i}', at(x, y, friend(i, (1, 1)), s=1.0)))
    a.add(at(192, 672, sofa(a)))
    a.add(ell(196, 730, 176, 32, '#FF7FA8'), ell(196, 730, 152, 26, CREAM, o=.55))
    a.add(g('supfr sf0', at(42, 660, friend(0, (1, 1), 62), s=.96)), g('supfr sf4', at(362, 662, friend(4, (1, 1), 62), s=.96)))
    a.add(at(26, 750, shadow(60, 8, .3)), at(376, 754, shadow(62, 8, .3)), at(20, 748, gift(a, 92, (TEAL, '#0B7F74'), YEL)), at(378, 752, gift(a, 100, (VIO, '#4F27C4'), '#FFD9E6')))
    a.add(at(200, 742, rect(-46, -14, 92, 14, '#7A4720', 4) + rect(-32, 0, 7, 16, '#5b3416') + rect(25, 0, 7, 16, '#5b3416') + at(0, -14, cake(a, 74, ('#FFE1EC', PINK, '#fff'), 1, CREAM)) + ''.join(at(x, -46, candle(a, 17, (c, '#fff'))) for x, c in ((-18, VIO), (0, TEAL), (18, ORG)))))
    # night: a cool sheet over the room, the slit of light at the door, eyes in the dark
    a.add(g('supnight', rect(-10, 0, 420, 820, '#120E2E', o=.93), rect(0, 0, 400, 820, a.rad(('#2B2470', 0, .55), ('#120E2E', 1, 0), cx=.78, cy=.6, r=.6)), path('M345 364L364 369V648L345 640Z', '#FFE7A0'), path('M345 640L364 648L300 820H110Z', a.lin(('#FFE08A', 0, .5), ('#FFE08A', 1, 0))), at(354, 500, glow(a, 120, '#FFD56B', .4))))
    a.add(g('supeyes', at(118, 545, eyes(.95)), at(196, 538, eyes(1.1)), at(270, 546, eyes(.9)), at(46, 654, eyes(.95))))
    a.add(g('supswitch', at(200, 330, switch(a))), g('suprock', at(200, 330, rect(-13, -23, 26, 44, a.lin('#CFC8BE', '#FFFFFF'), 4))), g('suprockon', at(200, 330, rect(-13, -23, 26, 44, a.lin('#FFFFFF', '#CFC8BE'), 4))), g('supled', at(200, 330, circ(0, 12, 14, a.rad(('#FF3B3B', 0, .6), ('#FF3B3B', 1, 0))) + circ(0, 12, 3.4, '#FF4A3D'))))
def cover(a, w=400, h=480):
    room(a, w, h, 470); a.add(bunting(a, 400, 30, 22, 9, (PINK, CREAM, TEAL, VIO, ORG)), confetti(a, 60, 400, 250, (PINK, CREAM, TEAL, VIO, ORG)))
    for x, y, r_, c in ((40, 128, 36, ('#FF8FB4', PINK)), (362, 120, 38, ('#B49BFF', VIO)), (100, 92, 26, ('#7BE3D6', TEAL)), (300, 88, 27, ('#FFB07A', ORG))): a.add(at(x, y, balloon(a, r_, c, 170)))
    for i, x, y, s in ((1, 118, 262, 1.12), (3, 284, 264, 1.12), (2, 200, 236, 1.12)): a.add(at(x, y, friend(i, ln=230), s=s))
    for i, x, y, s in ((0, 68, 368, 1.06), (4, 332, 370, 1.06)): a.add(at(x, y, friend(i, ln=140), s=s))
    a.add(at(200, 462, cake(a, 150, ('#FFE1EC', PINK, '#fff'), 2, CREAM)), *(at(200 + x, 462 + cake_top(150) - 2, candle(a, 30, (c, '#fff'))) for x, c in ((-36, VIO), (-12, TEAL), (12, ORG), (36, PINK))))
a = Art(); scene(a); a.save(OUT + 'scene.svg')
a = Art(400, 480, 5); cover(a); a.save(OUT + 'cover.svg')
a = Art(200, 56); a.add(rect(20, 4, 160, 48, '#2A1A5E', 24), at(66, 28, eyes(1)), at(134, 28, eyes(1))) ; a.save(OUT + 'divider.svg')
