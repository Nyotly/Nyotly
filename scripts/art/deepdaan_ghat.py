"""Deepdaan (deepdaan-puja-001): original artwork for a puja invitation built on deepdaan, leaf-cup diyas floated on a
river at dusk. Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/deepdaan-puja-001/assets/.

Shared geometry (the opening's stage is 400 x 600): sky above, the far bank of ghats and temples on the horizon at
y 200..262, the river from y 250 to 600 seen from the near steps, which run across the foot of the stage from y 500.
A leaf boat (dona) is 60 x 40 with its wick at (30, 14)."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'deepdaan-puja-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))
MARI = "<radialGradient id='mg' cx='.45' cy='.4' r='.6'><stop offset='0' stop-color='#FFD45A'/><stop offset='.6' stop-color='#F39A1C'/><stop offset='1' stop-color='#D9670F'/></radialGradient>"

def scene():   # sky and river in one: indigo above, a saffron glow on the horizon, the river taking the glow
    rnd = random.Random(2)
    d = ("<linearGradient id='s' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0E1838'/><stop offset='.22' stop-color='#2A2E66'/>"
         "<stop offset='.34' stop-color='#8A4A6E'/><stop offset='.41' stop-color='#E88A4E'/><stop offset='.43' stop-color='#F6B35E'/>"
         "<stop offset='.44' stop-color='#9E5A4A'/><stop offset='.6' stop-color='#283A5C'/><stop offset='1' stop-color='#0A1428'/></linearGradient>"
         "<radialGradient id='sun' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFE2A0' stop-opacity='.9'/><stop offset='.4' stop-color='#F6A85A' stop-opacity='.45'/><stop offset='1' stop-color='#F6A85A' stop-opacity='0'/></radialGradient>"
         "<linearGradient id='path' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFC780' stop-opacity='.55'/><stop offset='1' stop-color='#FFC780' stop-opacity='0'/></linearGradient>")
    o = ["<rect width='400' height='600' fill='url(#s)'/>", "<ellipse cx='250' cy='252' rx='170' ry='70' fill='url(#sun)'/>"]
    o.append(''.join(f"<circle cx='{f(rnd.uniform(4, 396))}' cy='{f(rnd.uniform(4, 120))}' r='{f(rnd.choice([.6, .8, 1.1]))}' fill='#FFF6E0' opacity='{f(rnd.uniform(.3, .8))}'/>" for _ in range(30)))
    # the glow's path on the water, broken into ripples
    for i in range(46):
        y = 262 + i*7.4 + rnd.uniform(-1, 1); w = 14 + i*1.6 + rnd.uniform(-4, 6)
        o.append(f"<rect x='{f(250 - w/2 + rnd.uniform(-8, 8))}' y='{f(y)}' width='{f(w)}' height='{f(1.2 + i*.03)}' rx='1' fill='#FFC780' opacity='{f(max(.06, .6 - i*.012))}'/>")
    # ripple lines across the river
    for i in range(40):
        y = 266 + i*8.4; x = rnd.uniform(-20, 380); w = rnd.uniform(30, 90) * (1 + i/30)
        o.append(f"<path d='M{f(x)} {f(y)} q{f(w/2)} {f(-1.5)} {f(w)} 0' stroke='#8FA6C8' stroke-width='{f(.6 + i*.02)}' fill='none' opacity='{f(rnd.uniform(.12, .3))}'/>")
    return svg(400, 600, ''.join(o), d)

def bank():   # far bank on the horizon (400 x 70, placed at y 196): ghat steps, temples with spires, chhatris, small lamps
    rnd = random.Random(8)
    o = []
    col, col2 = '#3A2E52', '#2C2444'
    o.append(f"<path d='M0 70 V52 H400 V70Z' fill='{col2}'/>")
    for i in range(6):   # steps
        o.append(f"<rect x='0' y='{52 - i*3}' width='400' height='3' fill='{col if i % 2 else col2}'/>")
    x = -6
    while x < 400:
        kind = rnd.random(); w = rnd.randint(26, 52)
        if kind < .35:   # temple with a shikhara
            hh = rnd.randint(24, 38)
            o.append(f"<rect x='{x}' y='{34 - 6}' width='{w}' height='12' fill='{col}'/>")
            o.append(f"<path d='M{x + w*.2:.1f} {28} C{x + w*.25:.1f} {28 - hh*.6:.1f} {x + w*.42:.1f} {28 - hh:.1f} {x + w*.5:.1f} {28 - hh - 4:.1f} C{x + w*.58:.1f} {28 - hh:.1f} {x + w*.75:.1f} {28 - hh*.6:.1f} {x + w*.8:.1f} 28Z' fill='{col}'/>")
            o.append(f"<path d='M{x + w*.5:.1f} {28 - hh - 4:.1f} V{28 - hh - 10:.1f}' stroke='{col}' stroke-width='1'/><path d='M{x + w*.5:.1f} {28 - hh - 10:.1f} l5 2 l-5 2' fill='#E2643A'/>")
        elif kind < .65:   # chhatri
            o.append(f"<rect x='{x + 4}' y='30' width='{w - 8}' height='10' fill='{col}'/><path d='M{x + 2} 30 Q{x + w/2:.1f} {14} {x + w - 2} 30Z' fill='{col}'/>"
                     f"<rect x='{x + 6}' y='30' width='2' height='10' fill='#1C1830'/><rect x='{x + w - 8}' y='30' width='2' height='10' fill='#1C1830'/>")
        else:   # a tall house block with a few lit windows
            hh = rnd.randint(14, 26)
            o.append(f"<rect x='{x}' y='{40 - hh}' width='{w}' height='{hh}' fill='{col2}'/>")
            for yy in range(40 - hh + 4, 38, 7):
                for xx in range(x + 4, x + w - 4, 8):
                    if rnd.random() < .3: o.append(f"<rect x='{xx}' y='{yy}' width='3' height='4' fill='#FFC46A' opacity='.85'/>")
        x += w + rnd.randint(2, 8)
    # aarti lamps along the far steps, with their reflections
    for i in range(14):
        lx = 14 + i*28.5 + rnd.uniform(-4, 4)
        o.append(f"<circle cx='{f(lx)}' cy='47' r='4' fill='#FFC46A' opacity='.25'/><circle cx='{f(lx)}' cy='47' r='1.4' fill='#FFE7B0'/><rect x='{f(lx - .6)}' y='55' width='1.2' height='14' fill='#FFC46A' opacity='.35'/>")
    return svg(400, 70, ''.join(o))

def steps():   # the near steps across the foot of the stage (400 x 110, placed at y 490): sandstone, marigolds, a lota
    d = ("<linearGradient id='st' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8A5E46'/><stop offset='1' stop-color='#4E3426'/></linearGradient>"
         "<linearGradient id='br' x1='0' x2='1'><stop offset='0' stop-color='#7A4A18'/><stop offset='.4' stop-color='#F2C56A'/><stop offset='.6' stop-color='#C98A2E'/><stop offset='1' stop-color='#6E4214'/></linearGradient>" + MARI)
    o = []
    for i, (y, h, c) in enumerate(((20, 22, '#7E5440'), (42, 26, '#6A4434'), (68, 42, '#563628'))):
        o.append(f"<rect x='0' y='{y}' width='400' height='{h}' fill='{c}'/><rect x='0' y='{y}' width='400' height='2.4' fill='#B08466' opacity='.8'/>")
        o.append(''.join(f"<path d='M{x} {y + 3} V{y + h}' stroke='#3E2A1E' stroke-width='.8' opacity='.5'/>" for x in range(30 + i*17, 400, 64)))
    o.append("<path d='M0 20 Q100 14 200 20 T400 20 V24 H0Z' fill='#9BB2CF' opacity='.18'/>")   # water lapping the top step
    # brass lota and a little heap of marigolds on the steps
    o.append("<ellipse cx='334' cy='58' rx='20' ry='4' fill='#2E1E14' opacity='.45'/><path d='M318 38 C312 50 318 58 334 58 C350 58 356 50 350 38 C346 34 342 32 340 28 H328 C326 32 322 34 318 38Z' fill='url(#br)'/>"
             "<ellipse cx='334' cy='28' rx='9' ry='2.4' fill='#F2C56A'/>")
    for (x, y) in ((70, 62), (82, 58), (92, 64), (78, 68), (60, 66), (104, 66)):
        r = 6.2
        o.append(''.join(f"<circle cx='{f(x + math.cos(a)*r*.55)}' cy='{f(y + math.sin(a)*r*.55)}' r='{f(r*.5)}' fill='url(#mg)'/>" for a in [k*math.pi/4 for k in range(8)]) + f"<circle cx='{x}' cy='{y}' r='{f(r*.3)}' fill='#C9560C'/>")
    return svg(400, 110, ''.join(o), d)

def boat():   # a dona, a cup folded from a sal leaf, with marigolds and a small clay diya (60 x 40); the wick at (30, 14)
    d = ("<linearGradient id='lf' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8AAE52'/><stop offset='1' stop-color='#4A6E2A'/></linearGradient>"
         "<linearGradient id='cl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#C9663A'/><stop offset='1' stop-color='#8E3A1E'/></linearGradient>" + MARI)
    o = ["<ellipse cx='30' cy='35' rx='27' ry='4' fill='#0A1428' opacity='.35'/>",
         "<path d='M4 22 Q30 16 56 22 L50 34 Q30 40 10 34Z' fill='url(#lf)'/>",
         "<path d='M4 22 Q30 28 56 22' stroke='#B9D47A' stroke-width='1' fill='none'/><path d='M10 34 Q30 30 50 34' stroke='#2E4A18' stroke-width='.8' fill='none' opacity='.7'/>",
         "<path d='M14 24 L18 33 M24 26 L25 36 M36 26 L35 36 M46 24 L42 33' stroke='#2E4A18' stroke-width='.6' opacity='.6'/>"]
    for (x, y, r) in ((13, 21, 5), (47, 21, 5), (20, 19, 4.4), (40, 19, 4.4)):
        o.append(''.join(f"<circle cx='{f(x + math.cos(a)*r*.55)}' cy='{f(y + math.sin(a)*r*.55)}' r='{f(r*.5)}' fill='url(#mg)'/>" for a in [k*math.pi/4 for k in range(8)]) + f"<circle cx='{x}' cy='{y}' r='{f(r*.3)}' fill='#C9560C'/>")
    o.append("<path d='M22 18 Q30 25 38 18 Q30 21 22 18Z' fill='url(#cl)'/><path d='M22 18 Q30 21 38 18' stroke='#E08A5A' stroke-width='.8' fill='none'/><path d='M30 18 V15' stroke='#3A2010' stroke-width='1'/>")
    return svg(60, 40, ''.join(o), d)

def flame():   # the diya's flame and glow (40 x 40); its base sits at (20, 26), placed over a boat's wick
    d = ("<radialGradient id='g' cx='.5' cy='.6' r='.5'><stop offset='0' stop-color='#FFD27A' stop-opacity='.75'/><stop offset='1' stop-color='#FFD27A' stop-opacity='0'/></radialGradient>"
         "<radialGradient id='fl' cx='.5' cy='.75' r='.6'><stop offset='0' stop-color='#FFFBE0'/><stop offset='.45' stop-color='#FFC046'/><stop offset='1' stop-color='#FF6A1A'/></radialGradient>")
    return svg(40, 40, "<circle cx='20' cy='22' r='18' fill='url(#g)'/><path d='M20 8 C24 14 24 21 20 26 C16 21 16 14 20 8Z' fill='url(#fl)'/>", d)

def lit_boat():   # boat with its flame, for the cover, the RSVP seal and the closing (60 x 52)
    b = boat(); fl = flame()
    def body(s): return s[s.index('</defs>') + 7:-6], s[s.index('<defs>') + 6:s.index('</defs>')]
    bb, bd = body(b); fb, fd = body(fl)
    return svg(60, 52, f"<g transform='translate(0 12)'>{bb}</g><g transform='translate(10 0)'>{fb}</g>", bd + fd)

def band():   # page divider: a line of water with five small lit diyas floating on it (240 x 30)
    o = ["<path d='M0 24 Q30 21 60 24 T120 24 T180 24 T240 24' stroke='#E2B35A' stroke-width='1.2' fill='none' opacity='.8'/>"]
    for i, x in enumerate((28, 76, 120, 164, 212)):
        s = 1 if i == 2 else .78
        o.append(f"<g transform='translate({x} 22) scale({s})'><path d='M-12 -2 Q0 -5 12 -2 L9 4 Q0 7 -9 4Z' fill='#6E8E3A'/>"
                 f"<path d='M-5 -3 Q0 1 5 -3Z' fill='#B4572A'/><circle cx='0' cy='-8' r='7' fill='#FFC46A' opacity='.25'/><path d='M0 -13 C2 -10 2 -6 0 -4 C-2 -6 -2 -10 0 -13Z' fill='#FFC046'/></g>")
    return svg(240, 30, ''.join(o))

save('scene.svg', scene()); save('bank.svg', bank()); save('steps.svg', steps()); save('boat.svg', boat())
save('flame.svg', flame()); save('boat-lit.svg', lit_boat()); save('band.svg', band())
