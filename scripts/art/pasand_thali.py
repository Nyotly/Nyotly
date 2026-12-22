"""Pasand (pasand-baby-001): original artwork for an Annaprashan (a baby's first rice) and the custom that follows it:
a silver thali is set before the baby with a few things on it (a book, a pen, coins, a gold bangle, a pot of soil, a
little damru), and whatever the baby reaches for first is said to show what the child will love. Seen from above on a
pastel woven mat. Drawn from scratch for NYOTLY. Writes SVGs to public/engine/templates/pasand-baby-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. The thali is centred (200, 262), r 152; the bowl of kheer in
the middle is r 42; the six things sit at radius 98 round it (angles below). The names plaque is x 70..330, y 450..560
(text in code). Item pivots are printed for the CSS."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'pasand-baby-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

MINT, MINT_D, CORAL, CORAL_D, BUTTER, SAFF, INK, CREAM, GOLD, GOLD_D = '#CFEBDD', '#9FD0B8', '#F27B6B', '#C9503F', '#FFE29A', '#F29A1D', '#2E2A3A', '#FFF9EE', '#E7B54A', '#A97A22'
CX, CY, R = 200, 262, 152
ANG = [-90, -30, 30, 90, 150, 210]
POS = [(CX + 98 * math.cos(math.radians(a)), CY + 98 * math.sin(math.radians(a))) for a in ANG]
SILVER = ("<radialGradient id='sv' cx='.4' cy='.35' r='.75'><stop offset='0' stop-color='#FFFFFF'/><stop offset='.55' stop-color='#E3E6EB'/><stop offset='1' stop-color='#B9BFC8'/></radialGradient>"
          "<linearGradient id='svr' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#F7F8FA'/><stop offset='.5' stop-color='#C3C8D0'/><stop offset='1' stop-color='#EEF0F3'/></linearGradient>")

def base():
    d = SILVER + (f"<pattern id='wv' width='16' height='16' patternUnits='userSpaceOnUse'><rect width='16' height='16' fill='{MINT}'/>"
                  f"<path d='M0 4 H16 M0 12 H16' stroke='#BFE2D0' stroke-width='3'/><path d='M4 0 V16 M12 0 V16' stroke='#DDF2E8' stroke-width='1.4'/></pattern>")
    o = ["<rect width='400' height='600' fill='url(#wv)'/>"]
    # a woven border in coral and butter
    for inset, c, w in [(10, CORAL, 6), (20, BUTTER, 3), (26, CORAL, 1.5)]:
        o.append(f"<rect x='{inset}' y='{inset}' width='{400 - 2 * inset}' height='{600 - 2 * inset}' rx='8' fill='none' stroke='{c}' stroke-width='{w}'/>")
    for x in range(30, 380, 20): o.append(f"<path d='M{x} 10 l5 6 l5 -6' fill='{BUTTER}'/><path d='M{x} 590 l5 -6 l5 6' fill='{BUTTER}'/>")
    # a few marigold petals and rice grains on the mat
    rnd = random.Random(2)
    for _ in range(40):
        x, y = rnd.uniform(40, 360), rnd.uniform(40, 560)
        if math.hypot(x - CX, y - CY) > R + 12 and not (60 < x < 340 and 440 < y < 570):
            o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='{rnd.choice([1.6, 3.2])}' ry='{rnd.choice([.8, 2])}' fill='{rnd.choice([CREAM, SAFF, CORAL])}' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})'/>")
    # the silver thali
    o.append(f"<circle cx='{CX + 5}' cy='{CY + 8}' r='{R}' fill='#5E8E78' opacity='.35'/>")
    o.append(f"<circle cx='{CX}' cy='{CY}' r='{R}' fill='url(#svr)'/><circle cx='{CX}' cy='{CY}' r='{R - 12}' fill='url(#sv)'/>")
    for i in range(36):   # embossed beads round the rim
        a = i / 36 * 2 * math.pi
        o.append(f"<circle cx='{f(CX + (R - 6) * math.cos(a))}' cy='{f(CY + (R - 6) * math.sin(a))}' r='2.4' fill='#FFFFFF' stroke='#AEB4BD' stroke-width='.6'/>")
    o.append(f"<circle cx='{CX}' cy='{CY}' r='{R - 12}' fill='none' stroke='#A9AFB8' stroke-width='1'/>")
    for k in range(8):   # engraved petals on the thali
        a = k / 8 * 2 * math.pi
        x, y = CX + 62 * math.cos(a), CY + 62 * math.sin(a)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='9' ry='20' fill='none' stroke='#C6CBD3' stroke-width='1' transform='rotate({f(math.degrees(a) + 90)} {f(x)} {f(y)})'/>")
    # the bowl of kheer in the middle, with a silver spoon
    o.append(f"<circle cx='{CX + 3}' cy='{CY + 4}' r='44' fill='#8A9098' opacity='.35'/><circle cx='{CX}' cy='{CY}' r='42' fill='url(#svr)'/>")
    o.append(f"<circle cx='{CX}' cy='{CY}' r='34' fill='#FFF2D8'/>")
    for _ in range(24):
        a = rnd.uniform(0, 2 * math.pi); rr = 30 * math.sqrt(rnd.random())
        x, y = CX + rr * math.cos(a), CY + rr * math.sin(a)
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='2.6' ry='1.3' fill='#FFFDF6' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})'/>")
    for (x, y, c) in [(190, 252, '#7BB661'), (210, 268, '#7BB661'), (204, 248, '#C98A3A'), (194, 272, '#C98A3A'), (215, 256, SAFF)]:
        o.append(f"<ellipse cx='{x}' cy='{y}' rx='3.2' ry='1.6' fill='{c}' transform='rotate(30 {x} {y})'/>")
    o.append(f"<path d='M{CX + 14} {CY + 6} L{CX + 46} {CY + 30}' stroke='#B9BFC8' stroke-width='5' stroke-linecap='round'/><ellipse cx='{CX + 10}' cy='{CY + 3}' rx='9' ry='6' fill='url(#svr)' transform='rotate(37 {CX + 10} {CY + 3})'/>")
    return stage(''.join(o), d)

def book(x, y):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate(-12)'>"
            f"<rect x='-24' y='-18' width='50' height='38' rx='3' fill='#3E4A5C' opacity='.3' transform='translate(3 4)'/>"
            f"<rect x='-24' y='-18' width='50' height='38' rx='3' fill='{CORAL_D}'/><rect x='-22' y='-16' width='44' height='34' rx='2' fill='{CORAL}'/>"
            f"<rect x='22' y='-16' width='4' height='34' fill='#FFF6E6'/><path d='M23 -14 V16 M24.5 -14 V16' stroke='#E0D2B8' stroke-width='.5'/>"
            f"<rect x='-16' y='-7' width='30' height='9' rx='1' fill='{GOLD}'/><path d='M-12 -2.5 H10' stroke='{GOLD_D}' stroke-width='1.2'/>"
            f"<path d='M-20 -16 V18' stroke='{CORAL_D}' stroke-width='2'/></g>")

def pen(x, y):
    return (f"<g transform='translate({f(x)} {f(y)}) rotate(-38)'>"
            f"<rect x='-30' y='-4' width='60' height='9' rx='4.5' fill='#3E4A5C' opacity='.28' transform='translate(2 4)'/>"
            f"<path d='M-30 -4 H16 L30 0.5 L16 5 H-30 Q-34 5 -34 0.5 Q-34 -4 -30 -4Z' fill='#2F6B5A'/>"
            f"<path d='M16 -4 L30 0.5 L16 5Z' fill='{GOLD}'/><path d='M18 0.5 H28' stroke='{GOLD_D}' stroke-width='.8'/>"
            f"<rect x='-2' y='-4' width='4' height='9' fill='{GOLD}'/><path d='M-24 -5.5 H-4' stroke='{GOLD}' stroke-width='2' stroke-linecap='round'/>"
            f"<path d='M-30 -2 H14' stroke='#5FA38C' stroke-width='1.2' stroke-linecap='round'/></g>")

def coins(x, y):
    o = [f"<g transform='translate({f(x)} {f(y)})'>"]
    for (dx, dy, c, e) in [(-10, 6, '#D8DCE2', '#9EA5AF'), (8, 8, GOLD, GOLD_D), (-2, -6, GOLD, GOLD_D)]:
        o.append(f"<circle cx='{dx + 2}' cy='{dy + 3}' r='15' fill='#3E4A5C' opacity='.25'/><circle cx='{dx}' cy='{dy}' r='15' fill='{c}'/>"
                 f"<circle cx='{dx}' cy='{dy}' r='11' fill='none' stroke='{e}' stroke-width='1.2'/><circle cx='{dx}' cy='{dy}' r='4' fill='none' stroke='{e}' stroke-width='1.4'/>"
                 f"<ellipse cx='{dx - 5}' cy='{dy - 6}' rx='5' ry='2.4' fill='#FFFFFF' opacity='.5' transform='rotate(-30 {dx - 5} {dy - 6})'/>")
    return ''.join(o) + "</g>"

def bangle(x, y):
    o = [f"<g transform='translate({f(x)} {f(y)})'><circle r='24' fill='none' stroke='#3E4A5C' stroke-width='9' opacity='.22' transform='translate(2 4)'/>"
         f"<circle r='24' fill='none' stroke='{GOLD}' stroke-width='9'/><circle r='24' fill='none' stroke='#F6D27A' stroke-width='2.4' stroke-dasharray='2 5'/>"
         f"<circle r='28.5' fill='none' stroke='{GOLD_D}' stroke-width='1'/><circle r='19.5' fill='none' stroke='{GOLD_D}' stroke-width='1'/>"]
    for i in range(8):
        a = i / 8 * 2 * math.pi
        o.append(f"<circle cx='{f(24 * math.cos(a))}' cy='{f(24 * math.sin(a))}' r='2.6' fill='{CORAL}'/>")
    return ''.join(o) + "</g>"

def soil(x, y):   # a little terracotta pot of earth seen from above
    return (f"<g transform='translate({f(x)} {f(y)})'><circle cx='2' cy='4' r='26' fill='#3E4A5C' opacity='.25'/>"
            f"<circle r='26' fill='#B8603A'/><circle r='22' fill='#D07A4A'/><circle r='17' fill='#6E4128'/>"
            f"<circle cx='-5' cy='-4' r='3' fill='#8A5634'/><circle cx='6' cy='3' r='2.4' fill='#8A5634'/><circle cx='-2' cy='7' r='2' fill='#5A321E'/>"
            f"<path d='M2 -2 q4 -9 10 -10 q-1 7 -10 10Z' fill='#5FA34A'/><path d='M2 -2 q-6 -7 -12 -6 q3 6 12 6Z' fill='#7BB661'/>"
            f"<circle r='24' fill='none' stroke='#F6C9A6' stroke-width='1' stroke-dasharray='2 4'/></g>")

def damru(x, y):   # a little hand drum with its beads
    return (f"<g transform='translate({f(x)} {f(y)}) rotate(20)'>"
            f"<path d='M-26 -16 L0 0 L-26 16Z M26 -16 L0 0 L26 16Z' fill='#3E4A5C' opacity='.25' transform='translate(2 4)'/>"
            f"<path d='M-26 -16 Q-30 0 -26 16 L-3 2 Q0 0 -3 -2Z' fill='{SAFF}'/><path d='M26 -16 Q30 0 26 16 L3 2 Q0 0 3 -2Z' fill='{SAFF}'/>"
            f"<path d='M-26 -16 Q-30 0 -26 16' stroke='#FFF6E6' stroke-width='3' fill='none'/><path d='M26 -16 Q30 0 26 16' stroke='#FFF6E6' stroke-width='3' fill='none'/>"
            f"<path d='M-20 -12 L18 11 M-20 12 L18 -11' stroke='{CORAL_D}' stroke-width='1' opacity='.7'/>"
            f"<rect x='-4' y='-4' width='8' height='8' rx='1.5' fill='{CORAL}'/>"
            f"<path d='M0 0 Q10 22 22 26' stroke='{CORAL_D}' stroke-width='1.4' fill='none'/><circle cx='22' cy='26' r='3.4' fill='{GOLD}'/>"
            f"<path d='M0 0 Q-10 -22 -22 -26' stroke='{CORAL_D}' stroke-width='1.4' fill='none'/><circle cx='-22' cy='-26' r='3.4' fill='{GOLD}'/></g>")

ITEMS = [('book', book), ('pen', pen), ('coins', coins), ('bangle', bangle), ('soil', soil), ('damru', damru)]

def item(k): x, y = POS[k]; return stage(f"<g transform='translate({f(x)} {f(y)}) scale(1.22) translate({f(-x)} {f(-y)})'>{ITEMS[k][1](x, y)}</g>")

def plaque():   # the names plaque on the mat (x 70..330, y 450..560), lettered in code
    o = [f"<rect x='74' y='456' width='260' height='110' rx='14' fill='#5E8E78' opacity='.3'/>",
         f"<rect x='70' y='450' width='260' height='110' rx='14' fill='{CREAM}'/><rect x='77' y='457' width='246' height='96' rx='10' fill='none' stroke='{CORAL}' stroke-width='1.6' stroke-dasharray='5 4'/>"]
    for (x, y) in [(70, 505), (330, 505)]:
        o.append(f"<circle cx='{x}' cy='{y}' r='10' fill='{BUTTER}'/><circle cx='{x}' cy='{y}' r='5' fill='{CORAL}'/>")
    return stage(''.join(o))

def band():   # page divider: the six little things in a row (240 x 34)
    o = []
    for i, (n, fn) in enumerate(ITEMS):
        x = 22 + i * 39
        o.append(f"<g transform='translate({x} 17) scale(.42) translate({-x} -17)'>{fn(x, 17)}</g>")
    return svg(240, 34, ''.join(o))

def emblem():   # the thali with everything on it (cover and closing), 240 x 240
    b = base()
    defs = b[b.index('<defs>') + 6:b.index('</defs>')]
    body = b[b.index('</defs>') + 7:-6]
    body = body[body.index(f"<circle cx='{CX + 5}'"):]
    body += ''.join(item(k)[item(k).index('</defs>') + 7:-6] for k in range(6))
    return svg(240, 240, f"<svg x='0' y='0' width='240' height='240' viewBox='44 106 318 318'>{body}</svg>", defs)

save('base.svg', base())
for k, (n, fn) in enumerate(ITEMS):
    save(f'{n}.svg', item(k)); print('  pivot', n, round(POS[k][0] / 4, 2), '%', round(POS[k][1] / 6, 2), '%')
save('plaque.svg', plaque()); save('band.svg', band()); save('emblem.svg', emblem())
