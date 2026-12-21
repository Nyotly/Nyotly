"""Havan (havan-puja-001): original artwork for a puja invitation built on the havan, the sacred fire. A lime-washed
courtyard at first light, a stepped copper havan kund with mango-wood sticks, a brass kalash with mango leaves and a
coconut, a thali of samagri and a ghee pot, a toran of mango leaves and marigolds. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/havan-puja-001/assets/.

Every layer is drawn at full stage size (400 x 600) so the code can stack them. The kund's rim is at y 400 from x 116
to 284; the flames stand on x 200, y 392 (65.3% of the stage height); the kund's front face is its own layer so the
flames rise from inside it."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'havan-puja-001', 'assets')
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

COPPER = "<linearGradient id='cu' x1='0' x2='1'><stop offset='0' stop-color='#7A3A18'/><stop offset='.35' stop-color='#C9773E'/><stop offset='.55' stop-color='#E89A5C'/><stop offset='1' stop-color='#8A4420'/></linearGradient>"
BRASS = "<linearGradient id='br' x1='0' x2='1'><stop offset='0' stop-color='#8A6418'/><stop offset='.4' stop-color='#E4B94A'/><stop offset='.6' stop-color='#F6D77A'/><stop offset='1' stop-color='#9C7420'/></linearGradient>"

def mango_leaf(x, y, ang, L=26, col='#3F7A3A'):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate({f(ang)})'><path d='M0 0 Q{f(L * .28)} {f(L * .45)} 0 {f(L)} Q{f(-L * .28)} {f(L * .45)} 0 0Z' fill='{col}'/>"
            f"<path d='M0 2 V{f(L - 2)}' stroke='#2C5A2A' stroke-width='1'/></g>")

def marigold(x, y, r, c='#F29A1D'):
    o = f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r)}' fill='{c}'/>"
    for i in range(8):
        a = i * math.pi / 4
        o += f"<circle cx='{f(x + r * .55 * math.cos(a))}' cy='{f(y + r * .55 * math.sin(a))}' r='{f(r * .45)}' fill='#F7B733' opacity='.8'/>"
    return o + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .3)}' fill='#C65A12'/>"

def scene():   # the courtyard, the kund's back and its sticks, the kalash, the thali, the ghee pot and the toran
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3A1A12'/><stop offset='.55' stop-color='#5E2A18'/><stop offset='1' stop-color='#6E3620'/></linearGradient>"
         "<linearGradient id='fl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#4A2414'/><stop offset='1' stop-color='#2E150C'/></linearGradient>"
         "<radialGradient id='ar' cx='.5' cy='1' r='.9'><stop offset='0' stop-color='#7A3A20'/><stop offset='1' stop-color='#3A1A12' stop-opacity='0'/></radialGradient>"
         + COPPER + BRASS)
    o = ["<rect width='400' height='600' fill='url(#wl)'/>"]
    # a carved arch in the wall behind the kund, very dim, and a niche at each side
    o.append("<path d='M84 420 V220 Q84 120 200 104 Q316 120 316 220 V420Z' fill='url(#ar)' opacity='.9'/>"
             "<path d='M84 420 V220 Q84 120 200 104 Q316 120 316 220 V420' stroke='#8A4A2A' stroke-width='3' fill='none' opacity='.6'/>"
             "<path d='M98 420 V224 Q98 134 200 120 Q302 134 302 224 V420' stroke='#6E3620' stroke-width='1.6' fill='none' opacity='.6'/>")
    for x in (34, 336):
        o.append(f"<path d='M{x} 300 V250 Q{x} 232 {x + 15} 228 Q{x + 30} 232 {x + 30} 250 V300Z' fill='#2A120C' opacity='.7'/>")
    # the floor: dark stone, a rangoli of white dots around the kund
    o.append("<rect x='0' y='420' width='400' height='180' fill='url(#fl)'/><path d='M0 420 H400' stroke='#7A3A20' stroke-width='2' opacity='.7'/>")
    rnd = random.Random(4)
    for i in range(40):
        a = i / 40 * 2 * math.pi
        o.append(f"<circle cx='{f(200 + 170 * math.cos(a))}' cy='{f(486 + 54 * math.sin(a))}' r='2.2' fill='#F6E8D0' opacity='.75'/>")
    for i in range(24):
        a = i / 24 * 2 * math.pi
        o.append(f"<circle cx='{f(200 + 150 * math.cos(a))}' cy='{f(486 + 46 * math.sin(a))}' r='3.2' fill='#E8762B' opacity='.8'/>")
    for _ in range(18):
        x, y = rnd.uniform(20, 380), rnd.uniform(520, 590)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='4' ry='2.4' fill='{rnd.choice(['#F29A1D', '#F7B733', '#E2453A'])}' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})' opacity='.85'/>")
    # the kund's back wall and its inside, and the mango-wood sticks stacked in it
    o.append("<ellipse cx='200' cy='478' rx='112' ry='10' fill='#1A0A06' opacity='.5'/>")
    o.append(poly([(116, 400), (284, 400), (270, 388), (130, 388)], '#3A1A0C'))
    for i, (x0, y0, x1, y1) in enumerate([(132, 398, 262, 376), (140, 378, 272, 398), (150, 392, 250, 368), (160, 370, 246, 392), (176, 396, 230, 362)]):
        o.append(f"<path d='M{x0} {y0} L{x1} {y1}' stroke='{['#6E4424', '#7E5230', '#5E3A1E'][i % 3]}' stroke-width='9' stroke-linecap='round'/>"
                 f"<circle cx='{x1}' cy='{y1}' r='4.5' fill='#C8955A'/><circle cx='{x1}' cy='{y1}' r='2' fill='#8A5A30'/>")
    # the kalash on the left with mango leaves and a coconut, on a little heap of rice
    o.append("<ellipse cx='66' cy='474' rx='42' ry='8' fill='#F3E6CC' opacity='.85'/>")
    o.append("<path d='M44 470 Q32 440 46 420 Q54 410 54 398 H78 Q78 410 86 420 Q100 440 88 470Z' fill='url(#br)'/>"
             "<rect x='50' y='392' width='32' height='8' rx='3' fill='url(#br)'/><path d='M42 440 H90' stroke='#C0392B' stroke-width='3'/>"
             "<path d='M50 448 l8 6 l8 -6 l8 6 l8 -6' stroke='#C0392B' stroke-width='1.6' fill='none'/>")
    for i, ang in enumerate((-70, -40, -12, 14, 42, 72)):
        o.append(mango_leaf(66, 390, ang + 180, 30, '#3F7A3A' if i % 2 else '#4E8C44'))
    o.append("<ellipse cx='66' cy='374' rx='17' ry='19' fill='#8A5A30'/><path d='M60 360 Q66 352 72 360' stroke='#6E4424' stroke-width='3' fill='none'/>"
             "<path d='M50 380 Q66 386 82 380' stroke='#C0392B' stroke-width='2.4' fill='none'/>")
    # the thali on the right with samagri, flowers and the ghee pot with its spoon
    o.append("<ellipse cx='334' cy='470' rx='52' ry='13' fill='url(#br)'/><ellipse cx='334' cy='467' rx='44' ry='9' fill='#C99A3A'/>")
    o.append("<ellipse cx='312' cy='464' rx='14' ry='6' fill='#6E4424'/><ellipse cx='312' cy='462' rx='11' ry='4' fill='#8A5A30'/>")
    o.append(marigold(338, 462, 6) + marigold(350, 466, 5, '#E2453A') + marigold(326, 468, 4.5))
    o.append("<path d='M352 462 Q350 440 358 430 H374 Q382 440 380 462Z' fill='url(#br)'/><ellipse cx='366' cy='430' rx='9' ry='3' fill='#F6D77A'/>"
             "<path d='M366 430 L344 396' stroke='#C8955A' stroke-width='3' stroke-linecap='round'/><ellipse cx='342' cy='393' rx='5' ry='3' fill='#E4B94A'/>")
    # the toran across the top: a cord with mango leaves and marigolds
    o.append("<path d='M0 34 Q200 60 400 34' stroke='#C0392B' stroke-width='2.4' fill='none'/>")
    for i in range(21):
        t = i / 20; x = 400 * t; y = (1 - t) ** 2 * 34 + 2 * (1 - t) * t * 60 + t ** 2 * 34
        if i % 2:
            o.append(marigold(x, y + 6, 6.5))
        else:
            o.append(mango_leaf(x, y, rnd.uniform(-10, 10), 30, '#3F7A3A' if i % 4 else '#4E8C44'))
    return stage(''.join(o), d)

def kund_front():   # the stepped copper front of the kund, drawn over the flames' feet
    d = COPPER
    o = [poly([(116, 400), (284, 400), (278, 418), (122, 418)], 'url(#cu)'), poly([(122, 418), (278, 418), (272, 438), (128, 438)], 'url(#cu)'),
         poly([(128, 438), (272, 438), (264, 470), (136, 470)], 'url(#cu)'),
         "<path d='M116 400 H284 M122 418 H278 M128 438 H272' stroke='#F2B27A' stroke-width='1.4' opacity='.8'/>",
         "<path d='M150 452 h100' stroke='#6E3014' stroke-width='1' opacity='.6'/><circle cx='200' cy='454' r='6' fill='none' stroke='#6E3014' stroke-width='1.4' opacity='.7'/>"]
    return stage(''.join(o), d)

def flame(name, h, w, c0, c1, c2):   # one flame shape standing on (200, 392), h tall and w wide, with a gradient from base to tip
    d = (f"<linearGradient id='g{name}' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='{c0}'/><stop offset='.55' stop-color='{c1}'/><stop offset='1' stop-color='{c2}' stop-opacity='.85'/></linearGradient>")
    by = 392; ty = by - h; x = 200
    p = (f"M{f(x - w / 2)} {by} C{f(x - w * .62)} {f(by - h * .35)} {f(x - w * .2)} {f(by - h * .55)} {f(x - w * .16)} {f(by - h * .72)} "
         f"C{f(x - w * .12)} {f(by - h * .86)} {f(x - w * .04)} {f(ty + h * .06)} {x} {f(ty)} C{f(x + w * .1)} {f(ty + h * .12)} {f(x + w * .2)} {f(by - h * .7)} {f(x + w * .14)} {f(by - h * .5)} "
         f"C{f(x + w * .36)} {f(by - h * .62)} {f(x + w * .2)} {f(by - h * .82)} {f(x + w * .3)} {f(by - h * .9)} C{f(x + w * .62)} {f(by - h * .55)} {f(x + w * .6)} {f(by - h * .2)} {f(x + w / 2)} {by}Z")
    extra = ''
    if name == 'b':   # the outer flame gets two side tongues so the fire is not symmetrical
        for dx, hh, ww in ((-46, .55, .42), (50, .62, .38)):
            cx_, h2, w2 = x + dx, h * hh, w * ww
            extra += (f"<path d='M{f(cx_ - w2 / 2)} {by} C{f(cx_ - w2 * .6)} {f(by - h2 * .5)} {f(cx_ - w2 * .1)} {f(by - h2 * .7)} {f(cx_ + dx * .08)} {f(by - h2)} "
                      f"C{f(cx_ + w2 * .3)} {f(by - h2 * .7)} {f(cx_ + w2 * .6)} {f(by - h2 * .4)} {f(cx_ + w2 / 2)} {by}Z' fill='url(#g{name})'/>")
    return stage(extra + f"<path d='{p}' fill='url(#g{name})'/>", d)

def glow():   # the firelight that warms the courtyard
    d = ("<radialGradient id='gl' cx='.5' cy='.62' r='.62'><stop offset='0' stop-color='#FFC25A' stop-opacity='.62'/><stop offset='.45' stop-color='#F08A2A' stop-opacity='.28'/>"
         "<stop offset='1' stop-color='#F08A2A' stop-opacity='0'/></radialGradient>")
    return stage("<rect width='400' height='600' fill='url(#gl)'/>", d)

def smoke():   # two soft curls of smoke above the fire
    d = "<linearGradient id='sm' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#F6E8D0' stop-opacity='.35'/><stop offset='1' stop-color='#F6E8D0' stop-opacity='0'/></linearGradient>"
    return stage("<path d='M196 230 C170 200 214 170 192 136 C176 112 206 84 196 54' stroke='url(#sm)' stroke-width='14' fill='none' stroke-linecap='round'/>"
                 "<path d='M210 236 C236 204 196 182 220 150 C238 124 212 100 226 70' stroke='url(#sm)' stroke-width='10' fill='none' stroke-linecap='round'/>", d)

def band():   # page divider: a toran strip, mango leaves and marigolds on a red cord (240 x 30)
    o = ["<path d='M0 6 Q120 16 240 6' stroke='#C0392B' stroke-width='1.6' fill='none'/>"]
    for i in range(11):
        t = i / 10; x = 240 * t; y = (1 - t) ** 2 * 6 + 2 * (1 - t) * t * 16 + t ** 2 * 6
        o.append(marigold(x, y + 5, 4.6) if i % 2 else mango_leaf(x, y, 0, 18))
    return svg(240, 30, ''.join(o))

def kund_icon():   # the kund with its fire for the cover and the closing (200 x 200)
    d = COPPER + ("<linearGradient id='fi' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#E2453A'/><stop offset='.5' stop-color='#F29A1D'/><stop offset='1' stop-color='#FFE08A'/></linearGradient>"
                  "<radialGradient id='kg' cx='.5' cy='.6' r='.5'><stop offset='0' stop-color='#FFC25A' stop-opacity='.55'/><stop offset='1' stop-color='#FFC25A' stop-opacity='0'/></radialGradient>")
    fl = ("M100 140 C70 118 84 92 88 76 C92 62 96 40 100 20 C106 40 118 58 112 78 C124 70 120 54 126 46 C140 74 138 114 100 140Z")
    o = ["<circle cx='100' cy='110' r='92' fill='url(#kg)'/>", f"<path d='{fl}' fill='url(#fi)'/>",
         "<path d='M100 140 C86 126 92 108 98 96 C102 108 112 118 100 140Z' fill='#FFF2B0'/>",
         poly([(38, 140), (162, 140), (156, 156), (44, 156)], 'url(#cu)'), poly([(44, 156), (156, 156), (150, 172), (50, 172)], 'url(#cu)'),
         poly([(50, 172), (150, 172), (144, 194), (56, 194)], 'url(#cu)'), "<path d='M38 140 H162 M44 156 H156 M50 172 H150' stroke='#F2B27A' stroke-width='1.4'/>"]
    return svg(200, 200, ''.join(o), d)

save('scene.svg', scene()); save('kund-front.svg', kund_front())
save('flame-back.svg', flame('b', 210, 150, '#B8261E', '#E2453A', '#F29A1D'))
save('flame-mid.svg', flame('m', 160, 112, '#E8762B', '#F29A1D', '#FFD45E'))
save('flame-core.svg', flame('c', 96, 62, '#FFC25A', '#FFE08A', '#FFF6D6'))
save('glow.svg', glow()); save('smoke.svg', smoke()); save('band.svg', band()); save('kund.svg', kund_icon())
