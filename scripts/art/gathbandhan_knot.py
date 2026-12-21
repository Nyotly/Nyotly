"""Gathbandhan (gathbandhan-wedding-001): original artwork for a wedding invitation. At the pheras the end of the bride's
chunri is tied to the groom's patka, with a coin, a betel nut, rice and durva in the knot. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/gathbandhan-wedding-001/assets/."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'gathbandhan-wedding-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

GOLD = ("<linearGradient id='gd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFE9A8'/><stop offset='.45' stop-color='#E2B04A'/>"
        "<stop offset='.55' stop-color='#C9922E'/><stop offset='1' stop-color='#8A5A14'/></linearGradient>")

def gota(y0, y1, w, flip=False):
    """a gold gota band between y0 and y1, with a scalloped inner edge"""
    b = [f"<rect x='0' y='{y0}' width='{w}' height='{y1 - y0}' fill='url(#gd)'/>"]
    edge = y1 if not flip else y0
    for x in range(0, w, 14):
        cy = edge + (5 if not flip else -5)
        b.append(f"<path d='M{x} {edge} Q{x + 7} {cy + (4 if not flip else -4)} {x + 14} {edge}' fill='url(#gd)'/>")
    for x in range(6, w, 14):
        b.append(f"<circle cx='{x}' cy='{(y0 + y1) / 2:.1f}' r='1.6' fill='#FFF6D8' opacity='.8'/>")
    return ''.join(b)

def fringe(x):     # a gold border across the end of a cloth, with little tassel knots
    b = [f"<rect x='{x}' y='0' width='18' height='150' fill='url(#gd)'/>"]
    for y in range(8, 150, 14):
        b.append(f"<circle cx='{x + 9}' cy='{y}' r='3.2' fill='#FFE9A8' stroke='#8A5A14' stroke-width='.8'/>")
    return ''.join(b)

def chunri():     # the bride's chunri: red bandhani with gold gota on both edges (700x150); the right end is the one that gets tied
    random.seed(2); W, H = 700, 150
    d = (GOLD + "<linearGradient id='rd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#9E0B22'/><stop offset='.35' stop-color='#D4172F'/>"
         "<stop offset='.6' stop-color='#C0112A'/><stop offset='1' stop-color='#7A0818'/></linearGradient>")
    b = [f"<rect width='{W}' height='{H}' fill='url(#rd)'/>"]
    for y in range(34, 118, 16):                                   # bandhani: clusters of tiny dots
        for x in range(10 + (y // 16 % 2) * 12, W, 24):
            c = '#FFF3C4' if (x // 24 + y // 16) % 3 else '#FFD34D'
            for dx, dy in ((0, 0), (3, 0), (1.5, 2.6), (1.5, -2.6)):
                b.append(f"<circle cx='{f(x + dx)}' cy='{f(y + dy)}' r='1.1' fill='{c}' opacity='.9'/>")
    for x in range(0, W, 46):                                      # soft folds
        b.append(f"<path d='M{x} 20 C{x + 10} 60 {x - 6} 100 {x + 8} 132' fill='none' stroke='#5E0610' stroke-width='5' opacity='.13'/>")
    b.append(gota(0, 20, W)); b.append(gota(130, 150, W, flip=True))
    b.append(fringe(W - 18))
    return svg(W, H, ''.join(b), d)

def patka():      # the groom's patka: cream-gold silk with maroon paisley butis and a zari border (700x150)
    random.seed(3); W, H = 700, 150
    d = (GOLD + "<linearGradient id='cr' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#E9CF94'/><stop offset='.35' stop-color='#FFF3D6'/>"
         "<stop offset='.6' stop-color='#F6E2B0'/><stop offset='1' stop-color='#C9A867'/></linearGradient>")
    b = [f"<rect width='{W}' height='{H}' fill='url(#cr)'/>"]
    for i, x in enumerate(range(24, W, 56)):                        # paisley butis
        y = 58 if i % 2 else 92
        b.append(f"<path d='M{x} {y + 10} C{x - 12} {y + 8} {x - 10} {y - 10} {x + 2} {y - 10} C{x + 12} {y - 10} {x + 14} {y + 2} {x + 6} {y + 6} C{x + 2} {y + 9} {x - 2} {y + 4} {x + 2} {y + 2}' fill='none' stroke='#8E1B2E' stroke-width='2'/>")
        b.append(f"<circle cx='{x + 26}' cy='{y - 16 if i % 2 else y + 16}' r='2.2' fill='#C79A3E'/>")
    for x in range(0, W, 52):
        b.append(f"<path d='M{x} 22 C{x + 12} 60 {x - 4} 100 {x + 10} 130' fill='none' stroke='#8A6A30' stroke-width='5' opacity='.12'/>")
    b.append(gota(0, 18, W)); b.append(gota(132, 150, W, flip=True))
    b.append("<rect y='18' width='700' height='3' fill='#8E1B2E' opacity='.7'/><rect y='129' width='700' height='3' fill='#8E1B2E' opacity='.7'/>")
    b.append(fringe(0))
    return svg(W, H, ''.join(b), d)

def knot():       # the knot itself: red and cream cloth twisted together, two tails, a coin and a betel nut tucked in, rice and durva (240x220)
    d = (GOLD +
         "<linearGradient id='kr' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#E2283E'/><stop offset='.55' stop-color='#B10F26'/><stop offset='1' stop-color='#6E0616'/></linearGradient>"
         "<linearGradient id='kc' x1='1' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFF4DA'/><stop offset='.5' stop-color='#EFD59C'/><stop offset='1' stop-color='#B8924E'/></linearGradient>"
         "<radialGradient id='coin' cx='.4' cy='.35' r='.7'><stop offset='0' stop-color='#FFF1B8'/><stop offset='.5' stop-color='#E2B04A'/><stop offset='1' stop-color='#8A5A14'/></radialGradient>"
         "<radialGradient id='nut' cx='.4' cy='.35' r='.7'><stop offset='0' stop-color='#C98A52'/><stop offset='1' stop-color='#5A2E12'/></radialGradient>")
    b = ["<ellipse cx='120' cy='206' rx='70' ry='8' fill='#000' opacity='.18'/>",
         # tails hanging down: red to the left, cream to the right, each ending in a gold tassel
         "<path d='M104 112 C92 140 84 166 76 196 L100 200 C104 170 112 142 118 118 Z' fill='url(#kr)'/>",
         "<path d='M136 112 C150 140 160 166 170 194 L146 200 C140 170 130 142 122 118 Z' fill='url(#kc)'/>",
         "<path d='M76 196 L100 200' stroke='url(#gd)' stroke-width='6'/><path d='M146 200 L170 194' stroke='url(#gd)' stroke-width='6'/>"]
    for x0, x1 in ((78, 98), (148, 168)):
        for i in range(6):
            x = x0 + i * (x1 - x0) / 5
            b.append(f"<path d='M{f(x)} 200 l{f(1 + i * .3)} 12' stroke='#C9922E' stroke-width='1.6' stroke-linecap='round'/>")
    b += [# the left loop (red) and right loop (cream), crossing
          "<path d='M120 92 C84 48 34 60 40 96 C46 128 92 122 120 100 Z' fill='url(#kr)'/>",
          "<path d='M120 92 C156 48 206 60 200 96 C194 128 148 122 120 100 Z' fill='url(#kc)'/>",
          "<path d='M52 92 C64 80 92 82 112 96' fill='none' stroke='#6E0616' stroke-width='2.5' opacity='.5'/>",
          "<path d='M188 92 C176 80 148 82 128 96' fill='none' stroke='#8A6A30' stroke-width='2.5' opacity='.5'/>",
          "<path d='M42 92 C40 70 70 60 96 74' fill='none' stroke='url(#gd)' stroke-width='4'/>",
          "<path d='M198 92 C200 70 170 60 144 74' fill='none' stroke='url(#gd)' stroke-width='4'/>",
          # the middle wrap where the two cloths are bound
          "<path d='M100 84 C108 74 132 74 140 84 L144 116 C132 126 108 126 96 116 Z' fill='url(#kr)'/>",
          "<path d='M106 86 C114 80 128 80 136 86 L138 112 C128 118 112 118 102 112 Z' fill='url(#kc)' opacity='.9'/>",
          "<path d='M100 98 C112 104 128 104 140 98' fill='none' stroke='#6E0616' stroke-width='3' opacity='.55'/>",
          "<path d='M100 84 C108 74 132 74 140 84' fill='none' stroke='url(#gd)' stroke-width='3'/>",
          # a coin and a betel nut peeking out of the knot, a sprig of durva, a few grains of rice
          "<circle cx='92' cy='122' r='13' fill='url(#coin)' stroke='#8A5A14' stroke-width='1'/><circle cx='92' cy='122' r='8' fill='none' stroke='#8A5A14' stroke-width='1' opacity='.6'/>",
          "<ellipse cx='150' cy='124' rx='11' ry='10' fill='url(#nut)'/><path d='M142 120 C148 126 154 126 158 120' fill='none' stroke='#3A1A08' stroke-width='1' opacity='.6'/>",
          "<path d='M118 120 C116 136 112 148 106 158 M120 120 C124 138 128 150 134 160 M119 120 C120 140 120 152 118 166' fill='none' stroke='#5E8C2E' stroke-width='2.2' stroke-linecap='round'/>"]
    random.seed(6)
    for _ in range(10):
        x, y = 120 + random.uniform(-44, 44), 60 + random.uniform(-14, 14)
        b.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='3.4' ry='1.5' transform='rotate({random.randrange(0, 180)} {f(x)} {f(y)})' fill='#FFF8E6' stroke='#D7C7A0' stroke-width='.4'/>")
    return svg(240, 220, ''.join(b), d)

def jaal():       # the background: a quiet zari jaal on maroon silk, tileable (90x90)
    b = ["<rect width='90' height='90' fill='#5E0A16'/>",
         "<path d='M45 0 C60 22 60 68 45 90 M45 0 C30 22 30 68 45 90 M0 45 C22 30 68 30 90 45 M0 45 C22 60 68 60 90 45' fill='none' stroke='#C79A3E' stroke-width='1' opacity='.28'/>",
         "<circle cx='45' cy='45' r='3' fill='#C79A3E' opacity='.5'/><circle cx='0' cy='0' r='2' fill='#C79A3E' opacity='.4'/><circle cx='90' cy='90' r='2' fill='#C79A3E' opacity='.4'/>"
         "<circle cx='90' cy='0' r='2' fill='#C79A3E' opacity='.4'/><circle cx='0' cy='90' r='2' fill='#C79A3E' opacity='.4'/>"]
    return svg(90, 90, ''.join(b))

def band():       # the border between the parts: a short length of gota with a red stripe and a tiny knot in the middle (240x30)
    d = GOLD
    b = ["<rect x='0' y='11' width='240' height='8' fill='url(#gd)'/>", "<rect x='0' y='14' width='240' height='2' fill='#B10F26'/>"]
    for x in range(0, 240, 12):
        b.append(f"<circle cx='{x + 6}' cy='9' r='1.6' fill='#C9922E'/><circle cx='{x + 6}' cy='21' r='1.6' fill='#C9922E'/>")
    b += ["<rect x='100' y='4' width='40' height='22' fill='#FBF3E6'/>",
          "<path d='M120 15 C110 4 98 6 100 15 C102 22 112 20 120 15 Z' fill='#B10F26'/><path d='M120 15 C130 4 142 6 140 15 C138 22 128 20 120 15 Z' fill='#E9CF94' stroke='#B8924E' stroke-width='.8'/>",
          "<circle cx='120' cy='15' r='3.6' fill='url(#gd)'/>"]
    return svg(240, 30, ''.join(b), d)

for name, fn in [('chunri.svg', chunri), ('patka.svg', patka), ('knot.svg', knot), ('jaal.svg', jaal), ('band.svg', band)]:
    save(name, fn())
