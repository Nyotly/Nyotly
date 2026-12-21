"""Thapa (thapa-haldi-wedding-001): original artwork for a Haldi invitation built on the haldi thapa, handprints of
turmeric paste pressed on the wall of the wedding home. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/thapa-haldi-wedding-001/assets/.

Shared geometry (the opening's stage is 400 x 600): a lime-washed wall with a marigold-and-mango-leaf toran across the
top and a brass urli of haldi on a low ledge at the foot (urli 200 x 90 centred at x 200, top at y 474). Five
handprints (each 90 x 110) are pressed on the wall around the name panel, which is centred at (200, 300)."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'thapa-haldi-wedding-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))
MARI = "<radialGradient id='mg' cx='.45' cy='.4' r='.6'><stop offset='0' stop-color='#FFD45A'/><stop offset='.6' stop-color='#F39A1C'/><stop offset='1' stop-color='#D9670F'/></radialGradient>"
def marigold(x, y, r):
    return (''.join(f"<circle cx='{f(x + math.cos(a)*r*.55)}' cy='{f(y + math.sin(a)*r*.55)}' r='{f(r*.5)}' fill='url(#mg)'/>" for a in [i*math.pi/4 for i in range(8)])
            + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r*.3)}' fill='#C9560C'/>")
def leaf(x, y, s, ang, col='#4E7F2E'):
    return f"<path d='M0 0 C{f(s*.35)} {f(-s*.3)} {f(s*.8)} {f(-s*.22)} {s} 0 C{f(s*.8)} {f(s*.22)} {f(s*.35)} {f(s*.3)} 0 0z' fill='{col}' transform='translate({f(x)} {f(y)}) rotate({ang})'/>"

def wall():   # lime wash: warm cream, uneven, a faint dado line, a low ledge at the foot
    rnd = random.Random(4)
    d = ("<linearGradient id='w' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F7EEDB'/><stop offset='1' stop-color='#EFE0C2'/></linearGradient>"
         "<linearGradient id='ld' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#C98E5A'/><stop offset='1' stop-color='#8E5A34'/></linearGradient>"
         "<radialGradient id='lt' cx='.5' cy='.42' r='.6'><stop offset='0' stop-color='#FFF8E8' stop-opacity='.7'/><stop offset='1' stop-color='#FFF8E8' stop-opacity='0'/></radialGradient>")
    o = ["<rect width='400' height='600' fill='url(#w)'/>"]
    for _ in range(70):   # the mottling of lime wash
        o.append(f"<ellipse cx='{f(rnd.uniform(0, 400))}' cy='{f(rnd.uniform(0, 540))}' rx='{f(rnd.uniform(14, 60))}' ry='{f(rnd.uniform(8, 30))}' fill='{rnd.choice(['#E8D6B2', '#FBF4E4', '#EAD9B8'])}' opacity='{f(rnd.uniform(.12, .35))}'/>")
    for _ in range(14):   # hairline cracks
        x, y = rnd.uniform(10, 390), rnd.uniform(40, 500); pts = [(x, y)]
        for _ in range(4): x += rnd.uniform(-10, 10); y += rnd.uniform(4, 14); pts.append((x, y))
        o.append(f"<path d='M{' L'.join(f'{f(a)} {f(b)}' for a, b in pts)}' stroke='#CDB894' stroke-width='.6' fill='none' opacity='.5'/>")
    o.append("<rect width='400' height='600' fill='url(#lt)'/>")
    o.append("<rect y='524' width='400' height='4' fill='#D9B77E' opacity='.7'/>")   # dado line
    o.append("<rect y='540' width='400' height='60' fill='url(#ld)'/><rect y='540' width='400' height='3' fill='#E0B07A'/>")   # ledge
    o.append(''.join(f"<rect x='{x}' y='546' width='1' height='54' fill='#6E4224' opacity='.35'/>" for x in range(60, 400, 90)))
    return svg(400, 600, ''.join(o), d)

def toran():   # marigold strings and mango leaves across the top (400 x 90)
    o = []
    for i in range(9):   # hanging strings
        x = 22 + i*44.5; n = 4 + (i % 2)
        o.append(f"<path d='M{f(x)} 10 V{10 + n*12}' stroke='#7A5A1A' stroke-width='.8'/>")
        for k in range(n): o.append(marigold(x, 18 + k*12, 6.4 if k < n - 1 else 7.4))
    for i in range(22):   # mango leaves along the cord
        x = i*19 + 4
        o.append(leaf(x, 9, 22, 70 + (i % 3)*10))
    o.append("<path d='M0 8 Q200 14 400 8' stroke='#8E2A1A' stroke-width='3' fill='none'/>")
    return svg(400, 90, ''.join(o), MARI)

def urli():   # a brass urli full of haldi paste with a few marigold heads floating on it (200 x 90)
    d = ("<linearGradient id='br' x1='0' x2='1'><stop offset='0' stop-color='#6E4214'/><stop offset='.25' stop-color='#C9922E'/><stop offset='.45' stop-color='#F6DA8A'/>"
         "<stop offset='.6' stop-color='#C9922E'/><stop offset='1' stop-color='#5E3810'/></linearGradient>"
         "<radialGradient id='hp' cx='.45' cy='.4' r='.7'><stop offset='0' stop-color='#FFD23A'/><stop offset='.7' stop-color='#F0A812'/><stop offset='1' stop-color='#C9780A'/></radialGradient>" + MARI)
    o = ["<ellipse cx='100' cy='84' rx='84' ry='6' fill='#3A2210' opacity='.35'/>",
         "<path d='M10 30 C14 70 50 84 100 84 C150 84 186 70 190 30Z' fill='url(#br)'/>",
         "<ellipse cx='100' cy='30' rx='90' ry='14' fill='#B9862E'/><ellipse cx='100' cy='30' rx='82' ry='11' fill='url(#hp)'/>",
         "<path d='M36 30 q20 -4 40 0 M110 28 q24 -5 44 1' stroke='#FFE48A' stroke-width='1.4' fill='none' opacity='.7'/>",
         "<path d='M18 46 C40 60 160 60 182 46' stroke='#F6DA8A' stroke-width='1.2' fill='none' opacity='.6'/>"]
    o.append(marigold(62, 28, 7) + marigold(140, 30, 6.4) + leaf(150, 26, 16, -20) + leaf(52, 30, 14, 200))
    o.append("<path d='M70 36 c6 -6 12 -6 18 0' stroke='#9E6A0E' stroke-width='1' fill='none' opacity='.5'/>")   # a finger's sweep in the paste
    return svg(200, 90, ''.join(o), d)

def hand(seed=1, right=True):   # a turmeric handprint (90 x 110): palm and five fingers, uneven like a real press
    rnd = random.Random(seed)
    d = "<radialGradient id='hd' cx='.5' cy='.6' r='.6'><stop offset='0' stop-color='#F6B40C'/><stop offset='.8' stop-color='#E99A06'/><stop offset='1' stop-color='#D88604' stop-opacity='.9'/></radialGradient>"
    o = []
    # palm, a little uneven, with the paste spread soft at its edge
    o.append("<path d='M20 62 C16 86 26 106 46 108 C66 110 76 94 74 72 C73 62 68 56 47 55 C33 55 22 56 20 62Z' fill='url(#hd)' stroke='#F2A60A' stroke-opacity='.45' stroke-width='2.4'/>")
    # fingers: tapered, joined into the palm (base x, base y, length, angle); the thumb low on the side
    fingers = [(26, 64, 32, -16), (37, 60, 42, -6), (49, 59, 46, 2), (61, 61, 40, 10), (69, 88, 30, 40)]
    for bx, by, ln, ang in fingers:
        ln += rnd.uniform(-2, 2); w0, w1 = 6.2, 4.6
        path = (f"M{f(bx - w0)} {by} C{f(bx - w0)} {f(by - ln*.5)} {f(bx - w1)} {f(by - ln + w1)} {bx} {f(by - ln)} "
                f"C{f(bx + w1)} {f(by - ln + w1)} {f(bx + w0)} {f(by - ln*.5)} {f(bx + w0)} {by}Z")
        o.append(f"<path d='{path}' fill='url(#hd)' stroke='#F2A60A' stroke-opacity='.45' stroke-width='2' transform='rotate({ang} {bx} {by})'/>")
        o.append(f"<path d='M{f(bx - 3.6)} {f(by - ln*.45)} h7.2' stroke='#F7EEDB' stroke-width='1' opacity='.5' transform='rotate({ang} {bx} {by})'/>")   # a knuckle line
    for _ in range(22):   # the paste's grain: lighter and darker flecks, a few gaps
        x, y = rnd.uniform(26, 68), rnd.uniform(30, 102)
        o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.uniform(.6, 2))}' fill='{rnd.choice(['#FFD65A', '#C9780A', '#F7EEDB'])}' opacity='{f(rnd.uniform(.25, .6))}'/>")
    o.append("<path d='M32 80 C40 76 56 76 64 82 M34 90 C44 86 54 88 60 94' stroke='#F7EEDB' stroke-width='1.2' fill='none' opacity='.45'/>")   # palm creases
    body = ''.join(o)
    if not right: body = f"<g transform='translate(90 0) scale(-1 1)'>{body}</g>"
    return svg(90, 110, body, d)

def swastik():   # kumkum swastik with four dots (60 x 60)
    return svg(60, 60, "<path d='M30 8 V52 M8 30 H52 M30 8 H48 M52 30 V48 M30 52 H12 M8 30 V12' stroke='#C2261E' stroke-width='5' stroke-linecap='round' fill='none'/>"
               "<circle cx='19' cy='19' r='3' fill='#C2261E'/><circle cx='41' cy='19' r='3' fill='#C2261E'/><circle cx='19' cy='41' r='3' fill='#C2261E'/><circle cx='41' cy='41' r='3' fill='#C2261E'/>")

def band():   # page divider: two small handprints and a marigold between thin haldi lines (240 x 34)
    h1 = hand(3, True); h2 = hand(5, False)
    def body(s): return s[s.index('</defs>') + 7:-6], s[s.index('<defs>') + 6:s.index('</defs>')]
    b1, d1 = body(h1); b2, _ = body(h2)
    return svg(240, 34, "<path d='M0 17 H92 M148 17 H240' stroke='#E99A06' stroke-width='1.4' opacity='.8'/>"
               f"<g transform='translate(94 2) scale(.27)'>{b1}</g><g transform='translate(122 2) scale(.27)'>{b2}</g>" + marigold(120, 26, 4.2), d1 + MARI)

def motif():   # cover, RSVP seal and closing: two handprints side by side with a swastik above and marigolds (160 x 150)
    h1 = hand(1, True); h2 = hand(2, False); s = swastik()
    def body(x): return x[x.index('</defs>') + 7:-6], x[x.index('<defs>') + 6:x.index('</defs>')]
    b1, d1 = body(h1); b2, _ = body(h2); bs = s[s.index('</defs>') + 7:-6]
    return svg(160, 150, f"<g transform='translate(-2 34) scale(.95)'>{b2}</g><g transform='translate(76 34) scale(.95)'>{b1}</g>"
               f"<g transform='translate(66 0) scale(.47)'>{bs}</g>" + marigold(14, 16, 7) + marigold(146, 16, 7) + leaf(22, 18, 16, 10) + leaf(138, 18, 16, 170), d1 + MARI)

save('wall.svg', wall()); save('toran.svg', toran()); save('urli.svg', urli())
for i, (sd, r) in enumerate(((11, True), (12, False), (13, True), (14, False), (15, True))):
    save(f'hand{i + 1}.svg', hand(sd, r))
save('swastik.svg', swastik()); save('band.svg', band()); save('motif.svg', motif())
