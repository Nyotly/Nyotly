"""Joota (joota-wedding-001): original artwork for a wedding told through joota chupai, the game in which the bride's
sisters steal the groom's shoes while he sits in the mandap and hand them back only for a ransom. Seen from above: a
maroon carpet with a gold medallion at the edge of the mandap (a white sheet with a marigold border at the top), a pair
of embroidered gold-and-red mojaris left neatly in the middle, petals about. A pink chiffon dupatta with a gold border
sweeps across, the shoes are gone, and a ransom note is left in their place (its words go on in code). Drawn from
scratch for NYOTLY. Writes SVGs to public/engine/templates/joota-wedding-001/assets/.

Every stage layer is 400 x 600 and drawn in its final place. The shoes are centred on (200, 330); the note is x 85..315,
y 245..415, turned -4 degrees about (200, 330)."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'joota-wedding-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''): return svg(400, 600, body, defs)
def save(name, s): open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

MAROON, MAROON_D, GOLD, GOLD_D, GOLD_L, PINK, PINK_D, PINK_L, CREAM, MARI, LEAF = '#7A1630', '#4E0C1E', '#D9A84A', '#9C7024', '#F2D27E', '#E0457B', '#B02A5C', '#F7A8C4', '#FFF6E8', '#F29A1D', '#3E7A34'

def marigold(x, y, r, c=MARI):
    return ''.join(f"<circle cx='{f(x + r * .55 * math.cos(i * math.pi / 4))}' cy='{f(y + r * .55 * math.sin(i * math.pi / 4))}' r='{f(r * .5)}' fill='{c}'/>" for i in range(8)) + f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(r * .4)}' fill='#D9700E'/>"

def carpet():
    d = (f"<radialGradient id='cp' cx='.5' cy='.55' r='.75'><stop offset='0' stop-color='#93203C'/><stop offset='1' stop-color='{MAROON_D}'/></radialGradient>"
         f"<pattern id='bt' width='28' height='28' patternUnits='userSpaceOnUse'><path d='M14 8 l4 6 l-4 6 l-4 -6Z' fill='{GOLD}' opacity='.22'/><circle cx='0' cy='0' r='1.6' fill='{GOLD}' opacity='.3'/><circle cx='28' cy='28' r='1.6' fill='{GOLD}' opacity='.3'/></pattern>")
    o = ["<rect width='400' height='600' fill='url(#cp)'/><rect width='400' height='600' fill='url(#bt)'/>"]
    # the carpet's border
    o.append(f"<rect x='16' y='16' width='368' height='568' fill='none' stroke='{GOLD}' stroke-width='3' opacity='.75'/><rect x='26' y='26' width='348' height='548' fill='none' stroke='{GOLD}' stroke-width='1' opacity='.6'/>")
    # the medallion under the shoes
    for r_, c, w in [(118, GOLD, 2.4), (108, GOLD, 1), (90, GOLD_L, .8)]:
        o.append(f"<ellipse cx='200' cy='340' rx='{r_}' ry='{r_ * .82}' fill='none' stroke='{c}' stroke-width='{w}' opacity='.6'/>")
    for k in range(16):
        a = k / 16 * 2 * math.pi; x, y = 200 + 113 * math.cos(a), 340 + 113 * .82 * math.sin(a)
        o.append(f"<path d='M{f(x)} {f(y - 5)} l4 5 l-4 5 l-4 -5Z' fill='{GOLD}' opacity='.7'/>")
    # the edge of the mandap at the top: a white sheet with a marigold border
    o.append(f"<path d='M0 0 H400 V96 Q300 110 200 100 Q100 110 0 96Z' fill='{CREAM}'/>")
    o.append(f"<path d='M0 92 Q100 106 200 96 Q300 106 400 92' stroke='{GOLD}' stroke-width='3' fill='none'/>")
    for i in range(21):
        t = i / 20; x = t * 400; y = 98 + 6 * math.sin(t * math.pi * 2) + 4
        o.append(marigold(x, y, 7, MARI if i % 2 else '#F6B73C'))
        if i % 3 == 1: o.append(f"<path d='M{f(x)} {f(y + 4)} q-4 8 0 14 q4 -6 0 -14Z' fill='{LEAF}'/>")
    # petals on the carpet
    rnd = random.Random(5)
    for _ in range(26):
        x, y = rnd.uniform(36, 364), rnd.uniform(130, 570)
        if abs(x - 200) < 80 and abs(y - 330) < 70: continue
        o.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='4' ry='2.4' fill='{rnd.choice([PINK_L, MARI, '#FFFFFF', PINK])}' opacity='.9' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})'/>")
    return stage(''.join(o), d)

def mojari(x, y, rot, left, sc=1.25):   # one mojari from above, toe pointing up before rotation: curled tip, gold zari, red velvet
    m = -1 if left else 1
    sole = f"M0 -62 C{14 * m} -56 {22 * m} -30 {22 * m} -4 C{22 * m} 26 {18 * m} 52 0 58 C{-18 * m} 52 {-22 * m} 26 {-22 * m} -4 C{-22 * m} -30 {-12 * m} -54 0 -62Z"
    upper = f"M0 -60 C{12 * m} -54 {19 * m} -30 {19 * m} -8 L{19 * m} 6 Q0 14 {-19 * m} 6 L{-19 * m} -8 C{-19 * m} -30 {-10 * m} -52 0 -60Z"
    o = [f"<g transform='translate({f(x)} {f(y)}) rotate({f(rot)}) scale({sc})'>",
         f"<path d='{sole}' fill='#2A0610' opacity='.4' transform='translate(4 6)'/>",
         f"<path d='{sole}' fill='{GOLD_D}'/><path d='{sole}' fill='none' stroke='{GOLD_L}' stroke-width='1.2'/>",
         f"<path d='M{-14 * m} 8 Q0 2 {14 * m} 8 Q{16 * m} 40 0 48 Q{-16 * m} 40 {-14 * m} 8Z' fill='#E8D2A0'/>",   # the inside (lining)
         f"<path d='{upper}' fill='#A8142E'/>",
         f"<path d='M0 -54 C{8 * m} -48 {13 * m} -32 {13 * m} -14' stroke='{GOLD}' stroke-width='1.6' fill='none'/>",
         f"<path d='M0 -54 C{-8 * m} -48 {-13 * m} -32 {-13 * m} -14' stroke='{GOLD}' stroke-width='1.6' fill='none'/>"]
    for k in range(5):   # zari buttis
        yy = -44 + k * 10; xx = 0
        o.append(f"<circle cx='{xx}' cy='{yy}' r='2.6' fill='{GOLD_L}'/><circle cx='{xx}' cy='{yy}' r='1' fill='{PINK}'/>")
    for (xx, yy) in [(7, -28), (-7, -28), (10, -12), (-10, -12)]:
        o.append(f"<circle cx='{xx * m}' cy='{yy}' r='1.8' fill='{GOLD_L}'/>")
    o.append(f"<path d='M{-19 * m} 6 Q0 14 {19 * m} 6' stroke='{GOLD_L}' stroke-width='2.2' fill='none'/>")
    # the curled toe (a little gold spiral at the tip)
    o.append(f"<path d='M0 -62 C{-2 * m} -70 {6 * m} -76 {9 * m} -70 C{11 * m} -66 {6 * m} -63 {4 * m} -66' stroke='{GOLD}' stroke-width='2.6' fill='none' stroke-linecap='round'/>")
    o.append("</g>")
    return ''.join(o)

def shoes():
    return stage(mojari(170, 336, -8, True) + mojari(232, 330, 8, False))

def dupatta():   # a band of pink chiffon with gold gota borders and tassels, swept across the stage
    d = (f"<linearGradient id='ch' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{PINK_L}'/><stop offset='.5' stop-color='{PINK}'/><stop offset='1' stop-color='{PINK_L}'/></linearGradient>")
    d += ("<linearGradient id='dfade' gradientUnits='userSpaceOnUse' x1='-80' y1='0' x2='480' y2='0'><stop offset='0' stop-color='#fff' stop-opacity='0'/>"
          "<stop offset='.16' stop-color='#fff' stop-opacity='1'/><stop offset='.84' stop-color='#fff' stop-opacity='1'/><stop offset='1' stop-color='#fff' stop-opacity='0'/></linearGradient>"
          "<mask id='dm' maskUnits='userSpaceOnUse' x='-120' y='100' width='640' height='480'><rect x='-120' y='100' width='640' height='480' fill='url(#dfade)'/></mask>")
    o = ["<g transform='rotate(-10 200 330) translate(200 0) scale(.7 1) translate(-200 0)'><g mask='url(#dm)'>"]
    o.append("<path d='M-80 196 Q60 176 200 200 Q340 222 480 196 V470 Q340 494 200 466 Q60 444 -80 470Z' fill='url(#ch)' opacity='.92'/>")
    for k in range(6):   # soft folds
        y = 226 + k * 42
        o.append(f"<path d='M-80 {y} Q60 {y - 16} 200 {y + 4} Q340 {y + 24} 480 {y}' stroke='#FFFFFF' stroke-width='6' fill='none' opacity='.16'/>")
    for (y, s) in [(196, 1), (470, -1)]:   # gota borders and tassels
        o.append(f"<path d='M-80 {y} Q60 {y - 20 * s} 200 {y + 4 * s} Q340 {y + 26 * s} 480 {y}' stroke='{GOLD}' stroke-width='10' fill='none'/>")
        o.append(f"<path d='M-80 {y} Q60 {y - 20 * s} 200 {y + 4 * s} Q340 {y + 26 * s} 480 {y}' stroke='{GOLD_L}' stroke-width='2' fill='none' stroke-dasharray='3 5'/>")
    for k in range(10):
        x = -40 + k * 52; y = 470 + 14 * math.sin(k)
        o.append(f"<path d='M{x} {f(y + 4)} V{f(y + 22)}' stroke='{GOLD}' stroke-width='1.6'/><circle cx='{x}' cy='{f(y + 25)}' r='4' fill='{PINK_D}'/>")
    for k in range(14):   # little gold buttis on the chiffon
        x = -50 + k * 40; y = 260 + (k % 3) * 70
        o.append(f"<circle cx='{x}' cy='{y}' r='2.4' fill='{GOLD_L}' opacity='.85'/>")
    o.append("</g></g>")
    return stage(''.join(o), d)

def note():   # the ransom note left where the shoes were (x 85..315, y 245..415), turned -4 degrees, with pink tape
    o = ["<g transform='rotate(-4 200 330)'>",
         "<rect x='89' y='251' width='230' height='170' rx='4' fill='#2A0610' opacity='.35'/>"]
    pts = []
    for i in range(24): pts.append(f"{f(85 + i * 10)},{f(245 + (1.5 if i % 2 else 0))}")
    for i in range(18): pts.append(f"{f(315 + (1.5 if i % 2 else 0))},{f(245 + i * 10)}")
    for i in range(24): pts.append(f"{f(315 - i * 10)},{f(415 - (1.5 if i % 2 else 0))}")
    for i in range(18): pts.append(f"{f(85 - (1.5 if i % 2 else 0))},{f(415 - i * 10)}")
    o.append(f"<polygon points='{' '.join(pts)}' fill='{CREAM}'/>")
    for y in range(276, 410, 16): o.append(f"<path d='M100 {y} H300' stroke='#E8C9D2' stroke-width='.8'/>")
    o.append(f"<rect x='170' y='234' width='60' height='22' fill='{PINK_L}' opacity='.85' transform='rotate(3 200 245)'/><path d='M174 238 l52 4' stroke='#FFFFFF' stroke-width='1' opacity='.5'/>")
    o.append("</g>")
    return stage(''.join(o))

def band():   # page divider: a little pair of mojaris between two pink bows (240 x 36)
    bow = lambda x: f"<path d='M{x} 18 q-12 -10 -14 0 q2 10 14 0 q12 -10 14 0 q-2 10 -14 0Z' fill='{PINK}'/><circle cx='{x}' cy='18' r='2.4' fill='{GOLD}'/>"
    pair = f"<g transform='translate(120 18) scale(.24) translate(-200 -330)'>{mojari(176, 334, -8, True)}{mojari(226, 330, 8, False)}</g>"
    return svg(240, 36, f"<path d='M20 18 H96 M144 18 H220' stroke='{GOLD_D}' stroke-width='1' stroke-dasharray='2 4'/>" + bow(40) + bow(200) + pair)

def emblem():   # the shoes on the medallion, a corner of the dupatta creeping in (cover and closing), 240 x 260
    c = carpet(); dp = dupatta()
    defs = c[c.index('<defs>') + 6:c.index('</defs>')] + dp[dp.index('<defs>') + 6:dp.index('</defs>')]
    medal = (f"<ellipse cx='200' cy='334' rx='132' ry='112' fill='url(#cp)'/><ellipse cx='200' cy='334' rx='132' ry='112' fill='url(#bt)'/>"
             f"<ellipse cx='200' cy='334' rx='132' ry='112' fill='none' stroke='{GOLD}' stroke-width='4'/><ellipse cx='200' cy='334' rx='122' ry='103' fill='none' stroke='{GOLD_L}' stroke-width='1' stroke-dasharray='2 5'/>")
    body = medal + mojari(170, 336, -8, True) + mojari(232, 330, 8, False)
    return svg(240, 260, f"<svg x='-12' y='-90' width='264' height='396' viewBox='0 0 400 600'>{body}</svg>", defs)

save('carpet.svg', carpet()); save('shoes.svg', shoes()); save('dupatta.svg', dupatta()); save('note.svg', note())
save('band.svg', band()); save('emblem.svg', emblem())
