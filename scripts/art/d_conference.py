"""Corporate conference (conference-001): the dots of a keynote LED wall gather into a globe as the hall fills with light."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from kit import *
OUT = os.path.join(os.path.dirname(__file__), '../../public/engine/templates/conference-001/assets/')
BL, PALE = '#2F6BFF', '#9CC0FF'
def proj(lat, lon, tilt=22):   # unit sphere seen from the front, tipped towards us
    la, lo, t = (math.radians(v) for v in (lat, lon, tilt)); x = math.cos(la) * math.sin(lo); y = math.sin(la); z = math.cos(la) * math.cos(lo)
    return x, -(y * math.cos(t) - z * math.sin(t)) , y * math.sin(t) + z * math.cos(t)
def sphere(step=10):
    out = []
    for lat in range(-80, 81, step):
        n = max(4, round(360 / step * math.cos(math.radians(lat))))
        for i in range(n):
            x, y, z = proj(lat, i * 360 / n + (lat / step % 2) * 180 / n)
            if z > .08: out.append((x, y, z))
    return out
def tone(x, y, z):   # lit from the upper left
    l = max(0, -.5 * x - .5 * y + .7 * z); return ('#24489E', '#2F6BFF', '#6FA2FF', '#C4DAFF', '#FFFFFF')[min(4, int(l * 4.9))]
HUBS = [(28, -38), (12, 6), (44, 22), (-14, 40), (-22, -18), (52, -20), (2, -58), (20, 58)]
LINKS = [(0, 1), (1, 2), (1, 3), (1, 4), (0, 5), (4, 6), (2, 7), (0, 6), (5, 2)]
def links(r, w=1.4):
    P = [proj(*h) for h in HUBS]; o = ''
    for i, j in LINKS:
        (a1, b1, _), (a2, b2, _) = P[i], P[j]; mx, my = (a1 + a2) / 2 * 1.32, (b1 + b2) / 2 * 1.32 - .1
        o += line(f'M{a1*r:.1f} {b1*r:.1f}Q{mx*r:.1f} {my*r:.1f} {a2*r:.1f} {b2*r:.1f}', '#5BE0FF', w, o=.85)
    return o + ''.join(circ(x * r, y * r, w * 4.4, '#5BE0FF', o=.25) + circ(x * r, y * r, w * 1.9, '#fff') for x, y, _ in P)
def head(w, c, rim, hair=0):   # one listener from behind
    b = path(f'M{-w*.62} {w*1.2}Q{-w*.6} {w*.36} {-w*.16} {w*.26}V0H{w*.16}V{w*.26}Q{w*.6} {w*.36} {w*.62} {w*1.2}Z', c) + ell(0, -w * .12, w * .27, w * .35, c)
    if hair == 1: b += ell(0, -w * .02, w * .33, w * .4, c) + rect(-w * .33, 0, w * .66, w * .4, c, w * .12)
    if hair == 2: b += circ(0, -w * .5, w * .15, c)
    return b + g('rim', line(f'M{-w*.27} {-w*.16}A{w*.27} {w*.35} 0 0 1 {w*.27} {-w*.16}' if hair != 1 else f'M{-w*.33} 0A{w*.33} {w*.42} 0 0 1 {w*.33} 0', rim, w * .035) + line(f'M{-w*.58} {w*.72}Q{-w*.52} {w*.36} {-w*.2} {w*.29}M{w*.58} {w*.72}Q{w*.52} {w*.36} {w*.2} {w*.29}', rim, w * .03, o=.7))
def chair(a): return path('M-15 -30Q-15 -36 -9 -36H9Q15 -36 15 -30V-8H-15Z', a.lin('#E9F0FF', '#9FB6E6')) + rect(-19, -20, 7, 15, '#C9D8F8', 3) + rect(12, -20, 7, 15, '#8FA8DC', 3) + rect(-15, -11, 30, 7, '#DCE7FF', 2) + line('M-12 -4L-14 5M12 -4L14 5', '#8FA8DC', 2)
def lectern(a): return path('M-15 0L-11 -52H11L15 0Z', a.lin('#F4F8FF', '#8AA6DE', a=0)) + path('M-20 -52L-16 -62H16L20 -52Z', '#DDE8FF') + rect(-20, -53, 40, 4, BL) + line('M4 -61Q6 -74 -3 -79', '#C9D8F8', 1.6) + ell(-4, -80, 3.6, 2.6, '#fff') + rect(-17, -2, 34, 4, '#5D78B8')
def scene():
    a = Art(400, 820, 11); a.add(rect(0, 0, 400, 820, a.lin('#040A1F', '#08163A', '#040A1C')))
    a.add(line('M0 22H400M0 42H400', '#1B2F66', 2.2), line('M0 42' + ''.join(f'L{x*20+10} {22 if x%2==0 else 42}' for x in range(20)), '#1B2F66', 1.4))
    for i, x in enumerate((60, 130, 270, 340)): a.add(at(x, 42, rect(-2, 0, 4, 7, '#2A4386') + path('M-8 7H8L10 23H-10Z', '#16275A') + ell(0, 23, 10, 3, '#33509C')), g(f'spot sp{i}', at(x, 65, at(0, 0, spotlight(a, 470, 74, '#8DB6FF', .34), r=(200 - x) * -.09))))
    # LED wall
    a.add(rect(20, 222, 360, 292, '#0B1C4B', 4), rect(26, 228, 348, 280, a.lin('#050E2B', '#0A1C52'), 2), rect(26, 228, 348, 280, a.tile(8.7, 8.75, circ(4.3, 4.3, .8, '#31509E', o=.5))))
    a.add(g('halo', at(200, 368, glow(a, 190, BL, .8))))
    S = sorted(sphere(), key=lambda p: (round(p[1] * 7), p[0])); n = len(S); cols = 17; rows = math.ceil(n / cols); R0 = 122
    a.add(g('globe', circ(200, 368, R0 + 1, a.rad(('#1A44B8', 0), ('#0B2270', .75), ('#081A55', 1), cx=.36, cy=.3, r=.8))))
    for i, (x, y, z) in enumerate(S):
        c, r_ = i % cols, i // cols; gx, gy = 40 + c * 20, 242 + r_ * (252 / (rows - 1)); px, py = 200 + x * R0, 368 + y * R0
        a.add(f'<circle class="dt" style="--x:{gx-px:.0f}px;--y:{gy-py:.0f}px;--d:{(abs(c-8)*16+r_*14)}ms" cx="{px:.1f}" cy="{py:.1f}" r="{1.4+1.9*z:.1f}" fill="{tone(x,y,z)}"/>')
    a.add(g('net', at(200, 368, links(R0))))
    # stage
    a.add(path('M0 514H400V574H0Z', a.lin('#122A68', '#0A1A46')), path('M44 520H356L392 560H8Z', a.lin('#1C3D94', '#12296A')), g('floor', at(200, 536, f'<g transform="scale(1 .16)">{glow(a, 190, "#7FB0FF", .95)}</g>')))
    a.add(rect(0, 560, 400, 22, '#0A1840'), rect(0, 560, 400, 3, BL), g('edge', rect(0, 558, 400, 6, '#7FD4FF')))
    a.add(*(at(x, 545, shadow(20, 3) + chair(a), s=.86) for x in (62, 104)), at(83, 549, ell(0, -10, 11, 3, '#fff') + line('M0 -9V2M-6 3H6', '#9FB6E6', 1.6) + rect(-3, -17, 5, 7, '#7FD4FF', 1)), at(326, 547, shadow(22, 3.4) + lectern(a)))
    a.add(rect(0, 582, 400, 238, a.lin('#071230', '#02050F')))
    for y, w, k, c in ((622, 42, 11, '#0C1C49'), (668, 56, 9, '#081537'), (728, 78, 7, '#040C24')):
        for i in range(k): a.add(at((i + .5) * 400 / k + ((k % 4) - 2) * 7 + a.rng.uniform(-4, 4), y + a.rng.uniform(-3, 3), head(w, c, '#6FA2FF', a.rng.choice((0, 0, 1, 2, 0, 1)))))
    a.save(OUT + 'scene.svg')
def big(a, cx, cy, r, step=6):
    a.add(circ(cx, cy, r * 1.5, a.rad((BL, 0, .55), (BL, .66, .3), (BL, 1, 0))), circ(cx, cy, r, a.rad(('#1A44B8', 0), ('#0B2270', .7), ('#07174B', 1), cx=.38, cy=.26, r=.85)))
    a.add(*(circ(cx + x * r, cy + y * r, r * (.004 + .0085 * z), tone(x, y, z)) for x, y, z in sphere(step)), at(cx, cy, links(r, r / 150)))
def cross(x, y, c='#4C72D6'): return line(f'M{x-5} {y}H{x+5}M{x} {y-5}V{y+5}', c, 1)
def cover():
    a = Art(400, 820); a.add(rect(0, 0, 400, 820, '#061234'), *(rect(x, 0, .8, 820, '#17306F') for x in (24, 112, 200, 288, 376)), *(cross(x, y) for x in (24, 112, 200, 288, 376) for y in (56, 540)))
    big(a, 236, 846, 268); a.save(OUT + 'cover.svg')
    a = Art(1440, 900); a.add(rect(0, 0, 1440, 900, '#061234'), *(rect(60 + 165 * i, 0, 1, 900, '#17306F') for i in range(9)), *(cross(60 + 165 * i, y) for i in range(9) for y in (80, 820)))
    big(a, 330, 500, 350); a.save(OUT + 'wide.svg')
scene(); cover()
a = Art(120, 24); a.add(*(circ(8 + i * 13, 12, r, c) for i, (r, c) in enumerate(((5, '#0B3BE8'), (4.4, '#0B3BE8'), (3.8, '#0B3BE8'), (3.2, '#0B3BE8'), (2.6, '#061234'), (2, '#061234'), (1.5, '#061234'))))); a.save(OUT + 'divider.svg')
