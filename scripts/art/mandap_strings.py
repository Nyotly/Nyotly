"""Mandap (mandap-wedding-001): original artwork for a wedding invitation built on the mandap, the wedding canopy, being
dressed for the evening: strings of marigolds drop from its frieze one by one and its brass lanterns light.
Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/mandap-wedding-001/assets/.

Every layer is drawn at full stage size (400 x 600). The canopy's frieze ends at y 150 (25% of the stage), which is
where every marigold string hangs from; the strings are at x 76 + 31 i (i = 0..8). The lanterns hang from the canopy's
corners at x 26 and 374. The couple's two seats stand on the platform at y 430..472."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'mandap-wedding-001', 'assets')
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

GOLD = "<linearGradient id='gd' x1='0' x2='1'><stop offset='0' stop-color='#9C7424'/><stop offset='.45' stop-color='#E9C46A'/><stop offset='.6' stop-color='#F7DE95'/><stop offset='1' stop-color='#A97E2A'/></linearGradient>"
IVORY = "<linearGradient id='iv' x1='0' x2='1'><stop offset='0' stop-color='#D9C7A4'/><stop offset='.4' stop-color='#FBF1DC'/><stop offset='1' stop-color='#CDB892'/></linearGradient>"
STRINGS = [(76 + 31 * i, L) for i, L in enumerate((176, 156, 136, 120, 110, 120, 136, 156, 176))]
TOP = 150

def marigold(x, y, r, c='#F29A1D', c2='#F7B733'):
    o = f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='{c}'/>"
    for i in range(8):
        a = i * math.pi / 4 + .2
        o += f"<circle cx='{f(x + r * .55 * math.cos(a))}' cy='{f(y + r * .55 * math.sin(a))}' r='{f(r * .42)}' fill='{c2}' opacity='.85'/>"
    return o + f"<circle cx='{f(x - r * .3)}' cy='{f(y - r * .3)}' r='{f(r * .22)}' fill='#FFE7A8' opacity='.8'/>"

def pillar(x, w, y0, y1, gid='iv'):   # a carved pillar: base, shaft with gold bands and a capital
    cx = x + w / 2
    o = [f"<rect x='{f(x - w * .25)}' y='{f(y1 - 26)}' width='{f(w * 1.5)}' height='26' rx='3' fill='url(#{gid})'/>",
         f"<rect x='{f(x - w * .15)}' y='{f(y1 - 34)}' width='{f(w * 1.3)}' height='9' rx='2' fill='url(#gd)'/>",
         f"<rect x='{f(x)}' y='{f(y0 + 24)}' width='{f(w)}' height='{f(y1 - y0 - 58)}' fill='url(#{gid})'/>"]
    for t in (.22, .5, .78):
        y = y0 + 24 + (y1 - y0 - 58) * t
        o.append(f"<rect x='{f(x - 1)}' y='{f(y - 4)}' width='{f(w + 2)}' height='8' rx='2' fill='url(#gd)'/><circle cx='{f(cx)}' cy='{f(y)}' r='{f(w * .16)}' fill='#B3122E'/>")
    o.append(f"<path d='M{f(x - w * .3)} {f(y0 + 24)} Q{f(cx)} {f(y0 + 4)} {f(x + w * 1.3)} {f(y0 + 24)}Z' fill='url(#gd)'/><rect x='{f(x - w * .35)}' y='{f(y0)}' width='{f(w * 1.7)}' height='8' rx='2' fill='url(#gd)'/>")
    return ''.join(o)

def scene():
    d = ("<linearGradient id='sk' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0F1438'/><stop offset='.6' stop-color='#25296A'/><stop offset='1' stop-color='#3A3480'/></linearGradient>"
         "<linearGradient id='dr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F6D3B2'/><stop offset='1' stop-color='#E8B48E'/></linearGradient>"
         "<linearGradient id='lw' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#1E3A34'/><stop offset='1' stop-color='#10221E'/></linearGradient>"
         "<linearGradient id='pl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8E1530'/><stop offset='1' stop-color='#5E0C20'/></linearGradient>"
         + GOLD + IVORY + "<linearGradient id='iv2' x1='0' x2='1'><stop offset='0' stop-color='#A8977A'/><stop offset='.5' stop-color='#D8CBB0'/><stop offset='1' stop-color='#9E8D70'/></linearGradient>")
    rnd = random.Random(8)
    o = ["<rect width='400' height='600' fill='url(#sk)'/>"]
    for _ in range(60):   # fairy lights in the trees far behind and a few stars
        x, y = rnd.uniform(0, 400), rnd.uniform(10, 300)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.choice([.8, 1, 1.4]))}' fill='#FFE6A8' opacity='{f(rnd.uniform(.25, .8))}'/>")
    o.append("<path d='M0 330 Q60 290 120 316 Q180 280 240 312 Q300 284 360 308 Q384 300 400 306 V470 H0Z' fill='#16213A'/>")   # trees
    o.append("<rect x='0' y='440' width='400' height='160' fill='url(#lw)'/>")
    # back of the mandap: a peach drape between the back pillars, gathered in swags
    o.append("<rect x='104' y='168' width='192' height='270' fill='url(#dr)'/>")
    for i in range(6):
        x = 104 + i * 32
        o.append(f"<path d='M{x} 168 Q{x + 16} 196 {x + 32} 168' fill='#F9E1C6' stroke='#E3A97F' stroke-width='1'/><path d='M{x + 16} 190 V438' stroke='#E3A97F' stroke-width='1' opacity='.55'/>")
    o.append(pillar(100, 12, 160, 440, 'iv2') + pillar(288, 12, 160, 440, 'iv2'))
    # the platform and the couple's two seats with red cushions and a heap of petals between them
    o.append("<path d='M26 470 H374 L386 512 H14Z' fill='url(#pl)'/><path d='M26 470 H374' stroke='url(#gd)' stroke-width='4'/>")
    for i in range(14):
        x = 40 + i * 24
        o.append(f"<path d='M{x} 492 q6 -8 12 0 q-6 8 -12 0z' fill='#E9C46A' opacity='.85'/>")
    for x in (132, 212):
        o.append(f"<rect x='{x}' y='436' width='56' height='34' rx='4' fill='url(#gd)'/><rect x='{x + 4}' y='428' width='48' height='14' rx='7' fill='#B3122E'/><rect x='{x + 10}' y='446' width='36' height='3' fill='#8A5A12'/>")
    for _ in range(26):
        x, y = rnd.uniform(178, 222), rnd.uniform(456, 470)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='4' ry='2.4' fill='{rnd.choice(['#C2185B', '#F29A1D', '#F7B733'])}' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})'/>")
    # the front pillars
    o.append(pillar(40, 24, 150, 478) + pillar(336, 24, 150, 478))
    # the canopy: a domed roof with a kalash finial, a frieze with a scalloped edge
    o.append("<path d='M30 112 Q200 22 370 112Z' fill='url(#gd)'/><path d='M50 108 Q200 38 350 108' stroke='#7A5A18' stroke-width='1.4' fill='none' opacity='.6'/>")
    for i in range(7):
        t = (i + 1) / 8
        bx = 30 * (1 - t) ** 2 + 400 * t * (1 - t) + 370 * t ** 2; by = 112 * (1 - t) ** 2 + 44 * t * (1 - t) + 112 * t ** 2   # a point on the dome's curve
        o.append(f"<path d='M{f(bx)} {f(by + 3)} V112' stroke='#7A5A18' stroke-width='1.2' opacity='.5'/>")
    o.append("<path d='M190 52 Q200 28 210 52Z' fill='url(#gd)'/><circle cx='200' cy='24' r='9' fill='url(#gd)'/><path d='M196 14 Q200 4 204 14Z' fill='#3F7A3A'/>")
    o.append("<rect x='10' y='110' width='380' height='32' fill='#8E1530'/><rect x='10' y='110' width='380' height='5' fill='url(#gd)'/><rect x='10' y='137' width='380' height='5' fill='url(#gd)'/>")
    for i in range(19):
        x = 20 + i * 20
        o.append(f"<circle cx='{x}' cy='126' r='5' fill='none' stroke='#E9C46A' stroke-width='1.4'/><circle cx='{x}' cy='126' r='1.8' fill='#E9C46A'/>")
    for i in range(38):
        x = 10 + i * 10
        o.append(f"<path d='M{x} 142 Q{x + 5} 154 {x + 10} 142Z' fill='url(#gd)'/>")
    # the lanterns' chains and their unlit brass bodies
    for x in (26, 374):
        o.append(f"<path d='M{x} 142 V166' stroke='#C9A04A' stroke-width='1.4'/><path d='M{x - 12} 170 H{x + 12} L{x + 9} 202 H{x - 9}Z' fill='#5A4A2A'/>"
                 f"<path d='M{x - 14} 166 H{x + 14} L{x + 10} 172 H{x - 10}Z M{x - 11} 202 H{x + 11} L{x} 214Z' fill='url(#gd)'/>")
    return stage(''.join(o), d)

def string(i):   # one marigold string, hanging from the frieze at y 150
    x, L = STRINGS[i]
    rnd = random.Random(100 + i)
    o = [f"<path d='M{x} {TOP} V{TOP + L}' stroke='#7A5A18' stroke-width='1' opacity='.7'/>"]
    y = TOP + 6
    k = 0
    while y < TOP + L - 8:
        if k % 4 == 3:
            o.append(f"<path d='M{x} {f(y - 2)} q6 2 7 8 q-6 0 -7 -8z M{x} {f(y - 2)} q-6 2 -7 8 q6 0 7 -8z' fill='#3F7A3A'/>")
            y += 9
        else:
            dark = k % 3 == 1
            o.append(marigold(x, y, 5.6, '#E2762A' if dark else '#F29A1D', '#F3A03A' if dark else '#F7B733'))
            y += 10.5
        k += 1
    o.append(f"<circle cx='{x}' cy='{f(TOP + L - 2)}' r='6.4' fill='#C2185B'/><circle cx='{x}' cy='{f(TOP + L - 2)}' r='3.4' fill='#E0457B'/><path d='M{x} {f(TOP + L + 4)} l-3 8 h6z' fill='#E9C46A'/>")
    return stage(''.join(o))

def glow():   # the lanterns lit, and warm light over the mandap
    d = ("<radialGradient id='lg' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFD98A' stop-opacity='.8'/><stop offset='1' stop-color='#FFD98A' stop-opacity='0'/></radialGradient>"
         "<radialGradient id='mg' cx='.5' cy='.62' r='.6'><stop offset='0' stop-color='#FFC56E' stop-opacity='.32'/><stop offset='1' stop-color='#FFC56E' stop-opacity='0'/></radialGradient>")
    o = ["<rect width='400' height='600' fill='url(#mg)'/>"]
    for x in (26, 374):
        o.append(f"<circle cx='{x}' cy='186' r='44' fill='url(#lg)'/><path d='M{x - 12} 170 H{x + 12} L{x + 9} 202 H{x - 9}Z' fill='#FFD27A'/>"
                 f"<path d='M{x} 172 V200 M{x - 6} 172 L{x - 5} 200 M{x + 6} 172 L{x + 5} 200' stroke='#C9902A' stroke-width='1' opacity='.6'/>")
    return stage(''.join(o), d)

def band():   # page divider: a short marigold string swag with a rose at its centre (240 x 30)
    o = ["<path d='M4 6 Q120 34 236 6' stroke='#7A5A18' stroke-width='1' fill='none'/>"]
    for i in range(15):
        t = i / 14; x = (1 - t) ** 2 * 4 + 2 * (1 - t) * t * 120 + t ** 2 * 236; y = (1 - t) ** 2 * 6 + 2 * (1 - t) * t * 34 + t ** 2 * 6
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='6.4' fill='#C2185B'/><circle cx='{f(x)}' cy='{f(y)}' r='3.2' fill='#E0457B'/>" if i == 7 else marigold(x, y, 4.6))
    return svg(240, 30, ''.join(o))

def mandap_icon():   # a small dressed mandap for the cover and the closing (200 x 220)
    d = GOLD + IVORY
    o = ["<path d='M20 62 Q100 10 180 62Z' fill='url(#gd)'/><circle cx='100' cy='18' r='6' fill='url(#gd)'/>",
         "<rect x='14' y='60' width='172' height='16' fill='#8E1530'/><rect x='14' y='60' width='172' height='3' fill='url(#gd)'/><rect x='14' y='73' width='172' height='3' fill='url(#gd)'/>"]
    for i in range(7):
        x = 46 + i * 18; L = (60, 50, 42, 36, 42, 50, 60)[i]
        o.append(f"<path d='M{x} 76 V{76 + L}' stroke='#7A5A18' stroke-width='.8'/>")
        y = 82
        while y < 76 + L:
            o.append(marigold(x, y, 3.4)); y += 7
        o.append(f"<circle cx='{x}' cy='{76 + L}' r='3.8' fill='#C2185B'/>")
    o.append(f"<rect x='22' y='76' width='14' height='124' fill='url(#iv)'/><rect x='164' y='76' width='14' height='124' fill='url(#iv)'/>"
             "<rect x='16' y='196' width='26' height='12' rx='2' fill='url(#gd)'/><rect x='158' y='196' width='26' height='12' rx='2' fill='url(#gd)'/>"
             "<path d='M10 208 H190' stroke='url(#gd)' stroke-width='4'/>")
    for y in (110, 150):
        o.append(f"<rect x='21' y='{y}' width='16' height='5' fill='url(#gd)'/><rect x='163' y='{y}' width='16' height='5' fill='url(#gd)'/>")
    return svg(200, 220, ''.join(o), d)

save('scene.svg', scene()); save('glow.svg', glow())
for i in range(9): save(f'string{i + 1}.svg', string(i))
save('band.svg', band()); save('mandap.svg', mandap_icon())
