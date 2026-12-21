"""Dehleez (dehleez-housewarming-001): original artwork for a housewarming invitation built on the front door of a new
home on the day of the party: a teak door under a marigold toran, a rangoli at the threshold, a blank brass nameplate,
and the guests' shoes piling up outside, pair by pair. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/dehleez-housewarming-001/assets/.

Every layer is drawn at full stage size (400 x 600). The door opens on its left hinge at x 124 (31% of the stage); the
door panel is x 124..276, y 144..470. The nameplate's blank brass face is x 306..386, y 246..300 (the code writes the
names on it). The shoes stand on the floor below y 490."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'dehleez-housewarming-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''):
    return svg(400, 600, body, defs)
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))
def poly(pts, fill, extra=''):
    return f"<path d='M{' L'.join(f'{f(x)} {f(y)}' for x, y in pts)}Z' fill='{fill}' {extra}/>"

TEAK = "<linearGradient id='tk' x1='0' x2='1'><stop offset='0' stop-color='#6E4224'/><stop offset='.5' stop-color='#94603A'/><stop offset='1' stop-color='#6A3F22'/></linearGradient>"
BRASS = "<linearGradient id='br' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#F3D27A'/><stop offset='.5' stop-color='#D4A43A'/><stop offset='1' stop-color='#A97A22'/></linearGradient>"

def marigold(x, y, r, c='#F29A1D', c2='#F7B733'):
    o = f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='{c}'/>"
    for i in range(8):
        a = i * math.pi / 4 + .2
        o += f"<circle cx='{f(x + r * .55 * math.cos(a))}' cy='{f(y + r * .55 * math.sin(a))}' r='{f(r * .42)}' fill='{c2}' opacity='.85'/>"
    return o

def leaf(x, y, ang, L=20):
    return f"<g transform='translate({f(x)} {f(y)}) rotate({f(ang)})'><path d='M0 0 Q{f(L * .3)} {f(L * .45)} 0 {f(L)} Q{f(-L * .3)} {f(L * .45)} 0 0Z' fill='#3F7A3A'/></g>"

def interior():   # the warm room seen when the door opens: a lamp-lit wall, a framed picture, a garland
    d = "<radialGradient id='in' cx='.5' cy='.35' r='.8'><stop offset='0' stop-color='#FFE3A8'/><stop offset='.6' stop-color='#F2B86A'/><stop offset='1' stop-color='#C9803E'/></radialGradient>"
    return stage("<rect x='124' y='144' width='152' height='326' fill='url(#in)'/><rect x='170' y='206' width='60' height='46' rx='3' fill='#FFF4DC' stroke='#B07A3A' stroke-width='4'/>"
                 "<path d='M178 244 l14 -16 l10 10 l8 -6 l12 12z' fill='#E0A06A'/><path d='M124 420 H276 V470 H124Z' fill='#B97A44' opacity='.5'/>"
                 "<circle cx='250' cy='300' r='26' fill='#FFF1C6' opacity='.7'/><rect x='246' y='320' width='8' height='60' fill='#8A5A30'/>", d)

def scene(speckles=True):   # speckles=False leaves out the floor's terrazzo dots (the small tile crops them away)
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#D6E8E1'/><stop offset='1' stop-color='#BFD8CF'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#EEE6DA'/><stop offset='1' stop-color='#E2D7C7'/></linearGradient>"
         + TEAK + BRASS)
    rnd = random.Random(21)
    o = ["<rect width='400' height='600' fill='url(#wl)'/>"]
    # a faint jaali pattern on the wall
    for y in range(20, 470, 36):
        for x in range(10 + (y // 36 % 2) * 18, 400, 36):
            o.append(f"<path d='M{x} {y - 7} L{x + 7} {y} L{x} {y + 7} L{x - 7} {y}Z' fill='none' stroke='#A9CBBF' stroke-width='1' opacity='.55'/>")
    # floor: terrazzo with speckles
    o.append("<rect x='0' y='470' width='400' height='130' fill='url(#fl)'/><path d='M0 470 H400' stroke='#C9BBA6' stroke-width='2'/>")
    for _ in range(140 if speckles else 0):
        x, y = rnd.uniform(0, 400), rnd.uniform(474, 600)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.uniform(.8, 2))}' fill='{rnd.choice(['#B8A890', '#9E8E78', '#C98F6A', '#8FAFA4'])}' opacity='.7'/>")
    # the wall lamp on the left
    o.append("<rect x='52' y='206' width='16' height='6' rx='2' fill='url(#br)'/><path d='M44 212 H76 L70 246 H50Z' fill='#FFF2D2'/><path d='M44 212 H76' stroke='#D4A43A' stroke-width='3'/>")
    # the door frame, the threshold step and the doormat
    o.append("<path d='M106 126 H294 V474 H282 V138 H118 V474 H106Z' fill='url(#tk)'/><path d='M118 138 H282' stroke='#3A2214' stroke-width='6'/>")   # the frame only: the opening shows the interior layer
    o.append("<path d='M100 470 H300 L306 488 H94Z' fill='#A89880'/><path d='M100 470 H300' stroke='#D9CDBA' stroke-width='2'/>")
    o.append("<path d='M146 494 H254 L266 528 H134Z' fill='#7A3A2A'/><path d='M152 500 H248 L257 522 H143Z' fill='none' stroke='#E0A23A' stroke-width='2' stroke-dasharray='5 4'/>")
    # the rangoli in front of the step
    cx, cy = 200, 560
    for k, (rx, ry, c) in enumerate([(70, 26, '#E2453A'), (56, 20, '#F7B733'), (42, 15, '#2E8A6E'), (28, 10, '#FFFFFF'), (14, 5, '#C2185B')]):
        o.append(f"<ellipse cx='{cx}' cy='{cy}' rx='{rx}' ry='{ry}' fill='{c}'/>")
    for i in range(12):
        a = i / 12 * 2 * math.pi
        o.append(f"<ellipse cx='{f(cx + 82 * math.cos(a))}' cy='{f(cy + 30 * math.sin(a))}' rx='6' ry='3' fill='{['#F7B733', '#E2453A', '#2E8A6E'][i % 3]}'/>")
    # the blank brass nameplate on the wall
    o.append("<rect x='300' y='240' width='92' height='66' rx='6' fill='#6E4224'/><rect x='306' y='246' width='80' height='54' rx='4' fill='url(#br)'/>"
             "<rect x='310' y='250' width='72' height='46' rx='3' fill='none' stroke='#A97A22' stroke-width='1.2'/><circle cx='312' cy='252' r='1.6' fill='#7A5418'/><circle cx='380' cy='252' r='1.6' fill='#7A5418'/>"
             "<circle cx='312' cy='294' r='1.6' fill='#7A5418'/><circle cx='380' cy='294' r='1.6' fill='#7A5418'/>")
    # the two diyas on the step, unlit
    for x in (118, 282):
        o.append(f"<path d='M{x - 12} 468 Q{x} 482 {x + 12} 468Z' fill='#B5562E'/><path d='M{x - 12} 468 H{x + 12}' stroke='#8A3A1E' stroke-width='1.6'/>")
    return stage(''.join(o), d)

def toran():   # the marigold toran across the top of the frame, drawn over the door
    o = []
    o.append("<path d='M100 126 H300' stroke='#B0563A' stroke-width='2.4'/>")
    for i in range(15):
        x = 104 + i * 13.7
        o.append(marigold(x, 128, 6.2))
        if i % 2 == 0: o.append(leaf(x, 132, 0, 26))
        else: o.append(f"<circle cx='{f(x)}' cy='{f(146)}' r='4' fill='#F29A1D'/><circle cx='{f(x)}' cy='{f(156)}' r='3.6' fill='#C2185B'/>")
    return stage(''.join(o))

def door():   # the teak door with carved panels and a brass handle, hinged on its left edge at x 124
    d = TEAK + BRASS
    o = ["<rect x='124' y='144' width='152' height='326' fill='url(#tk)'/>"]
    for (x, y, w, h) in [(138, 160, 56, 110), (206, 160, 56, 110), (138, 290, 56, 160), (206, 290, 56, 160)]:
        o.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='4' fill='none' stroke='#5A3418' stroke-width='3'/><rect x='{x + 6}' y='{y + 6}' width='{w - 12}' height='{h - 12}' rx='3' fill='none' stroke='#B07A4A' stroke-width='1.2' opacity='.7'/>")
        cx_, cy_ = x + w / 2, y + h / 2
        o.append(f"<path d='M{cx_} {cy_ - 12} Q{cx_ + 10} {cy_} {cx_} {cy_ + 12} Q{cx_ - 10} {cy_} {cx_} {cy_ - 12}Z' fill='#B07A4A' opacity='.6'/>")
    o.append("<rect x='254' y='300' width='8' height='44' rx='4' fill='url(#br)'/><circle cx='258' cy='358' r='5' fill='url(#br)'/>")
    o.append("<path d='M200 150 v6 M196 153 h8' stroke='#D4A43A' stroke-width='2'/>")
    return stage(''.join(o), d)

def spill():   # warm light spilling out of the open door onto the step and the floor
    d = "<linearGradient id='sp' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFD98A' stop-opacity='.55'/><stop offset='1' stop-color='#FFD98A' stop-opacity='0'/></linearGradient>"
    return stage("<path d='M176 470 H276 L340 600 H120Z' fill='url(#sp)'/>", d)

def flames():   # the two diyas lit
    d = "<radialGradient id='fg' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFD98A' stop-opacity='.8'/><stop offset='1' stop-color='#FFD98A' stop-opacity='0'/></radialGradient>"
    o = []
    for x in (118, 282):
        o.append(f"<circle cx='{x}' cy='458' r='22' fill='url(#fg)'/><path d='M{x} 446 Q{x + 6} 458 {x} 466 Q{x - 6} 458 {x} 446Z' fill='#FFB13B'/><path d='M{x} 452 Q{x + 3} 460 {x} 465 Q{x - 3} 460 {x} 452Z' fill='#FFF3C4'/>")
    return stage(''.join(o), d)

SHOES = [  # (x, y, kind, colour, angle) — where each pair ends up on the floor
    (64, 522, 'kolhapuri', '#A0642E', -8), (348, 524, 'sneaker', '#FFFFFF', 6), (92, 566, 'heel', '#C2185B', 4),
    (312, 568, 'juti', '#D4A43A', -6), (276, 594, 'kid', '#4FA8F0', 10), (356, 588, 'sneaker', '#2E8A6E', -10)]

def shoe(kind, c):   # one shoe drawn at the origin, about 40 long, toe to the right
    if kind == 'kolhapuri':
        return (f"<path d='M-20 2 Q-22 -6 -14 -7 H14 Q22 -6 20 2 Q0 6 -20 2Z' fill='{c}'/><path d='M-4 -7 Q0 -16 6 -7' stroke='#7A4A1E' stroke-width='3' fill='none'/>"
                "<path d='M-12 -6 Q2 -12 12 -6' stroke='#C98A4A' stroke-width='2.4' fill='none'/>")
    if kind == 'sneaker':
        return (f"<path d='M-20 2 V-8 Q-18 -14 -8 -14 L2 -12 Q14 -8 20 -4 Q24 0 20 3 H-20Z' fill='{c}' stroke='#9AA3AA' stroke-width='1'/><path d='M-20 1 H21' stroke='#E2453A' stroke-width='3'/>"
                "<path d='M-6 -12 l3 5 M-1 -11 l3 5 M4 -10 l3 5' stroke='#7A8590' stroke-width='1.2'/>")
    if kind == 'heel':
        return (f"<path d='M-18 -16 Q-12 -6 0 -4 Q12 -2 20 0 Q22 3 18 3 H-2 Q-12 2 -16 -6 L-17 3 H-20 L-19 -14Z' fill='{c}'/><ellipse cx='12' cy='-4' rx='5' ry='2' fill='#FFFFFF' opacity='.4'/>")
    if kind == 'juti':
        return (f"<path d='M-20 2 Q-21 -8 -12 -8 Q6 -10 16 -4 Q24 -2 24 -6 Q24 0 18 3 H-20Z' fill='{c}'/><path d='M-8 -7 h12' stroke='#C2185B' stroke-width='2'/><circle cx='-2' cy='-4' r='1.4' fill='#C2185B'/><circle cx='6' cy='-4' r='1.4' fill='#C2185B'/>")
    if kind == 'kid':
        return (f"<path d='M-13 2 Q-14 -6 -6 -7 H8 Q15 -6 13 2 Z' fill='{c}'/><path d='M-6 -7 Q0 -13 6 -7' stroke='#F7B733' stroke-width='3' fill='none'/><circle cx='0' cy='-10' r='2.4' fill='#F7B733'/>")
    return ''

def pair(i):
    x, y, kind, c, ang = SHOES[i]
    s = shoe(kind, c)
    return stage(f"<ellipse cx='{x}' cy='{y + 4}' rx='30' ry='5' fill='#6E5A44' opacity='.22'/>"
                 f"<g transform='translate({x - 10} {y - 6}) rotate({ang})'>{s}</g><g transform='translate({x + 10} {y}) rotate({ang + 6})'>{s}</g>")

def band():   # page divider: a little toran of marigolds and mango leaves (240 x 30)
    o = ["<path d='M4 6 H236' stroke='#B0563A' stroke-width='1.6'/>"]
    for i in range(17):
        x = 8 + i * 14
        o.append(marigold(x, 7, 4.6) + (leaf(x, 9, 0, 18) if i % 2 == 0 else f"<circle cx='{x}' cy='19' r='3' fill='#C2185B'/>"))
    return svg(240, 30, ''.join(o))

def door_tile():   # a square tile of the doorway with its toran and nameplate, for the cover and the closing (220 x 240)
    sc = scene(False); dr = door()
    tr = toran(); inner = sc[sc.index('</defs>') + 7:-6] + dr[dr.index('</defs>') + 7:-6] + tr[tr.index('</defs>') + 7:-6]
    defs = sc[sc.index('<defs>') + 6:sc.index('</defs>')]
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='220' height='240' viewBox='0 0 220 240'><defs>{defs}</defs><svg x='-36.9' y='-67.7' width='246' height='369' viewBox='0 0 400 600'>{inner}</svg></svg>"

save('interior.svg', interior()); save('scene.svg', scene()); save('door.svg', door()); save('toran.svg', toran()); save('spill.svg', spill()); save('flames.svg', flames())
for i in range(len(SHOES)): save(f'shoes{i + 1}.svg', pair(i))
save('band.svg', band()); save('door-tile.svg', door_tile())
