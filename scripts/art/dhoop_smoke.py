"""Dhoop (dhoop-puja-001): original artwork for an evening puja told through incense. A low wooden chowki draped in red
cloth with a gold border stands against a deep peacock-blue wall with a faint carved arch; on it, a brass lotus stand
holding three agarbattis, a clay dish with a dhoop cone, a small brass diya and a string of jasmine. Lit, the smoke rises
and gathers into a soft cloud where the puja's name appears (in code). Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/dhoop-puja-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. The incense tips are at (178, 300), (200, 290), (222, 300);
the dhoop cone's tip at (140, 404); the diya flame sits on (262, 410). The name sits in the cloud at about y 110..230."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'dhoop-puja-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

WALL, WALL_D, GOLD, GOLD_D, BRASS, BRASS_L, RED, RED_D, WOOD, WOOD_D, JAS, CLAY = '#123A4A', '#0A2430', '#D9A84A', '#9C7024', '#C9952E', '#F2D27E', '#B3202A', '#7E141C', '#6B3E22', '#4A2814', '#FFFDF4', '#A8583A'
TIPS = [(178, 300), (200, 290), (222, 300)]
BRASS_G = (f"<linearGradient id='br' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='{GOLD_D}'/><stop offset='.35' stop-color='{BRASS_L}'/>"
           f"<stop offset='.6' stop-color='{BRASS}'/><stop offset='1' stop-color='#6E4A12'/></linearGradient>")

def room():
    d = BRASS_G + (f"<radialGradient id='wl' cx='.5' cy='.45' r='.75'><stop offset='0' stop-color='#1B5266'/><stop offset='1' stop-color='{WALL_D}'/></radialGradient>"
                   f"<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{WOOD}'/><stop offset='1' stop-color='#2A170B'/></linearGradient>"
                   f"<linearGradient id='cl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#C8282F'/><stop offset='1' stop-color='{RED_D}'/></linearGradient>")
    o = ["<rect width='400' height='600' fill='url(#wl)'/>"]
    # a faint carved arch on the wall, and a border of small gold dots
    o.append(f"<path d='M70 430 V170 Q70 66 200 50 Q330 66 330 170 V430' fill='none' stroke='{GOLD}' stroke-width='2' opacity='.35'/>")
    o.append(f"<path d='M84 430 V176 Q84 82 200 66 Q316 82 316 176 V430' fill='none' stroke='{GOLD}' stroke-width='1' opacity='.25' stroke-dasharray='2 6' stroke-linecap='round'/>")
    for i in range(7):   # small lotus buds along the arch's top
        a = math.pi * (0.18 + 0.64 * i / 6); x, y = 200 - 130 * math.cos(a), 170 - 112 * math.sin(a)
        o.append(f"<path d='M{f(x)} {f(y - 6)} q5 6 0 12 q-5 -6 0 -12Z' fill='{GOLD}' opacity='.4'/>")
    # floor
    o.append("<rect x='0' y='500' width='400' height='100' fill='url(#fl)'/><path d='M0 500 H400' stroke='#8A5A34' stroke-width='2'/>")
    for x in range(-40, 440, 60): o.append(f"<path d='M{x} 600 L{x + 40} 500' stroke='#2A170B' stroke-width='1' opacity='.5'/>")
    # the chowki: legs, top, the red cloth with a gold border hanging in front
    o.append("<ellipse cx='200' cy='540' rx='150' ry='10' fill='#000000' opacity='.35'/>")
    for x in (78, 310): o.append(f"<path d='M{x} 450 H{x + 12} L{x + 10} 536 H{x + 2}Z' fill='{WOOD_D}'/><circle cx='{x + 6}' cy='526' r='6' fill='{WOOD}'/>")
    o.append(f"<rect x='60' y='424' width='280' height='14' rx='3' fill='{WOOD}'/><rect x='60' y='424' width='280' height='4' rx='2' fill='#8A5A34'/>")
    o.append(f"<path d='M70 430 H330 L336 486 Q300 476 266 488 Q232 476 200 490 Q168 476 134 488 Q100 476 64 486Z' fill='url(#cl)'/>")
    o.append(f"<path d='M66 478 Q100 468 134 480 Q168 468 200 482 Q232 468 266 480 Q300 468 334 478' stroke='{GOLD}' stroke-width='3' fill='none'/>")
    for x in range(78, 330, 14): o.append(f"<circle cx='{x}' cy='{f(440 + 2 * math.sin(x))}' r='1.6' fill='{GOLD}' opacity='.8'/>")
    # the clay dish with the dhoop cone (tip at 140, 404)
    o.append(f"<ellipse cx='140' cy='426' rx='26' ry='6' fill='{CLAY}'/><path d='M114 424 Q140 440 166 424' fill='#8A4428'/>")
    o.append(f"<path d='M131 424 L140 404 L149 424Z' fill='#5A3A2A'/><path d='M134 424 L140 410 L142 424Z' fill='#7A5240'/>")
    # the brass lotus stand holding three agarbattis
    o.append(f"<ellipse cx='200' cy='426' rx='30' ry='6' fill='url(#br)'/>")
    for a in (-62, 62, -36, 36, -12, 12):
        o.append(f"<path d='M0 0 C-8 -8 -7 -17 0 -24 C7 -17 8 -8 0 0Z' fill='url(#br)' stroke='#6E4A12' stroke-width='.6' transform='translate(200 424) rotate({a})'/>")
    o.append(f"<circle cx='200' cy='404' r='5' fill='{GOLD_D}'/>")
    for (tx, ty) in TIPS:   # the sticks, dark with a lighter unburnt tip
        o.append(f"<path d='M200 404 L{tx} {ty}' stroke='#3A2418' stroke-width='3' stroke-linecap='round'/><path d='M{f(200 + (tx - 200) * .55)} {f(404 + (ty - 404) * .55)} L{tx} {ty}' stroke='#7A4A30' stroke-width='3.4' stroke-linecap='round'/>")
    # the small brass diya (flame drawn separately, on 262, 410)
    o.append(f"<path d='M244 414 Q262 430 284 414 Q282 410 276 412 L262 404 L248 412 Q244 410 244 414Z' fill='url(#br)'/><path d='M262 404 L270 410' stroke='{BRASS_L}' stroke-width='1.4'/>")
    o.append(f"<path d='M258 426 h8 v4 h-8Z' fill='{GOLD_D}'/>")
    # a string of jasmine across the front of the chowki
    for i in range(23):
        t = i / 22; x = 70 + 260 * t; y = 446 + 14 * math.sin(t * math.pi)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='4.2' fill='{JAS}'/><circle cx='{f(x)}' cy='{f(y)}' r='1.4' fill='#F2E6B8'/>")
        if i % 4 == 2: o.append(f"<path d='M{f(x)} {f(y)} q-5 6 -2 12 q5 -4 2 -12Z' fill='#4E8A3A'/>")
    # a few loose marigold petals on the cloth
    rnd = random.Random(6)
    for _ in range(10):
        x, y = rnd.uniform(90, 320), rnd.uniform(456, 472)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='3' ry='1.8' fill='#F29A1D' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})'/>")
    return stage(''.join(o), d)

def glow():   # the lit tips, the dhoop ember and a warm glow
    d = ("<radialGradient id='gw' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFB347' stop-opacity='.45'/><stop offset='1' stop-color='#FFB347' stop-opacity='0'/></radialGradient>"
         "<radialGradient id='em' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFF1B0'/><stop offset='.45' stop-color='#FF7A1A'/><stop offset='1' stop-color='#FF7A1A' stop-opacity='0'/></radialGradient>")
    o = ["<ellipse cx='210' cy='410' rx='120' ry='60' fill='url(#gw)'/>"]
    for (x, y) in TIPS + [(140, 404)]: o.append(f"<circle cx='{x}' cy='{y}' r='7' fill='url(#em)'/><circle cx='{x}' cy='{y}' r='2' fill='#FFF6D0'/>")
    return stage(''.join(o), d)

def flame():
    d = "<radialGradient id='fg' cx='.5' cy='.6' r='.5'><stop offset='0' stop-color='#FFE9A8' stop-opacity='.7'/><stop offset='1' stop-color='#FFB547' stop-opacity='0'/></radialGradient>"
    return stage("<ellipse cx='262' cy='392' rx='30' ry='34' fill='url(#fg)'/>"
                 "<path d='M262 408 C252 400 255 388 262 372 C269 388 272 400 262 408Z' fill='#FF9A2E'/><path d='M262 406 C257 400 258 392 262 384 C266 392 267 400 262 406Z' fill='#FFF0B0'/>", d)

def wisp(k):   # one ribbon of smoke rising from tip k, curling as it goes
    rnd = random.Random(20 + k)
    x0, y0 = TIPS[k]
    pts = [(x0, y0)]
    y = y0; x = x0; ph = rnd.uniform(0, 6)
    while y > 70:
        y -= 5; x = x0 + (y0 - y) * .08 * (k - 1) + (8 + (y0 - y) * .12) * math.sin(ph + (y0 - y) / 34)
        pts.append((x, y))
    path = f"M{f(pts[0][0])} {f(pts[0][1])} " + ' '.join(f"L{f(a)} {f(b)}" for a, b in pts[1:])
    d = (f"<filter id='bl{k}' x='-50%' y='-10%' width='200%' height='120%'><feGaussianBlur stdDeviation='2.2'/></filter>"
         f"<linearGradient id='sg{k}' gradientUnits='userSpaceOnUse' x1='0' y1='{y0}' x2='0' y2='70'>"
         f"<stop offset='0' stop-color='#FFFFFF' stop-opacity='.85'/><stop offset='.6' stop-color='#E8F0F2' stop-opacity='.5'/><stop offset='1' stop-color='#E8F0F2' stop-opacity='0'/></linearGradient>")
    return stage(f"<path d='{path}' fill='none' stroke='url(#sg{k})' stroke-width='5' stroke-linecap='round' stroke-linejoin='round' filter='url(#bl{k})'/>"
                 f"<path d='{path}' fill='none' stroke='url(#sg{k})' stroke-width='1.4' stroke-linecap='round' stroke-linejoin='round'/>", d)

def cloud():   # the soft cloud the smoke gathers into, behind the name (y 90..250)
    rnd = random.Random(3)
    d = ("<filter id='cb' x='-20%' y='-30%' width='140%' height='160%'><feGaussianBlur stdDeviation='9'/></filter>"
         "<radialGradient id='cg' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#E8F0F2' stop-opacity='.42'/><stop offset='1' stop-color='#E8F0F2' stop-opacity='0'/></radialGradient>")
    o = ["<ellipse cx='200' cy='170' rx='170' ry='90' fill='url(#cg)'/>"]
    blobs = ''.join(f"<ellipse cx='{f(rnd.uniform(90, 310))}' cy='{f(rnd.uniform(120, 220))}' rx='{f(rnd.uniform(30, 60))}' ry='{f(rnd.uniform(14, 26))}' fill='#E8F0F2' opacity='.16'/>" for _ in range(10))
    o.append(f"<g filter='url(#cb)'>{blobs}</g>")
    for k in range(3):   # a few curls drawn finer
        cx, cy, r = 120 + k * 80, 150 + (k % 2) * 60, 26
        o.append(f"<path d='M{cx - r} {cy} a{r} {r * .7} 0 1 1 {r} {r * .5} a{r * .5} {r * .35} 0 1 1 -{r * .4} -{r * .3}' fill='none' stroke='#E8F0F2' stroke-width='1.2' opacity='.35'/>")
    return stage(''.join(o), d)

def band():   # page divider: a curl of smoke above a small lotus stand (240 x 34)
    o = [f"<path d='M8 22 C40 6 60 30 92 16 S140 6 120 20' fill='none' stroke='{GOLD_D}' stroke-width='1.4' stroke-linecap='round'/>",
         f"<path d='M232 22 C200 6 180 30 148 16 S100 6 120 20' fill='none' stroke='{GOLD_D}' stroke-width='1.4' stroke-linecap='round'/>",
         f"<path d='M120 30 q-8 -6 -2 -14 q6 8 2 14Z M120 30 q8 -6 2 -14 q-6 8 -2 14Z' fill='{GOLD}'/><circle cx='120' cy='31' r='2' fill='{GOLD_D}'/>"]
    return svg(240, 34, ''.join(o))

def emblem():   # the lit stand on its cloth with three ribbons of smoke, inside a peacock-blue arch (cover and closing), 240 x 300
    parts = [room(), glow(), flame()] + [wisp(k) for k in range(3)]
    defs = ''.join(p[p.index('<defs>') + 6:p.index('</defs>')] for p in parts)
    r = parts[0]; rb = r[r.index('</defs>') + 7:-6]
    things = rb[rb.index("<ellipse cx='140' cy='426'"):rb.index("<circle cx='70'")]   # the things on the chowki, not the room
    arch = (f"<path d='M70 470 V200 Q70 80 200 64 Q330 80 330 200 V470Z' fill='url(#wl)'/>"
            f"<path d='M70 470 V200 Q70 80 200 64 Q330 80 330 200 V470Z' fill='none' stroke='{GOLD}' stroke-width='4'/>"
            f"<path d='M82 470 V204 Q82 92 200 78 Q318 92 318 204 V470' fill='none' stroke='{GOLD}' stroke-width='1.2' stroke-dasharray='2 6' stroke-linecap='round' opacity='.6'/>"
            f"<rect x='60' y='424' width='280' height='14' rx='3' fill='{WOOD}'/><path d='M70 436 H330 L334 470 H66Z' fill='url(#cl)'/><path d='M66 462 H334' stroke='{GOLD}' stroke-width='3'/>")
    body = arch + things + ''.join(p[p.index('</defs>') + 7:-6] for p in parts[1:])
    return svg(240, 300, f"<svg x='-20' y='-32' width='280' height='420' viewBox='0 0 400 600'>{body}</svg>", defs)

save('room.svg', room()); save('glow.svg', glow()); save('flame.svg', flame())
for k in range(3): save(f'wisp{k + 1}.svg', wisp(k))
save('cloud.svg', cloud()); save('band.svg', band()); save('emblem.svg', emblem())
