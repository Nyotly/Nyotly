"""Patang (patang-birthday-001): original artwork for a child's birthday invitation. On a rooftop on a clear afternoon a
paper kite (patang) lies against the parapet next to a wooden charkhi of pink manja; one tap and the kite climbs into the
sky with the child's name on little flags along its tail. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/patang-birthday-001/assets/."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'patang-birthday-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

def kite(a, b, c, tail, pid):   # a patang: a paper diamond in two colours with a moon in the middle, its bow and spine, a paper tail (200x240)
    d = (f"<linearGradient id='{pid}a' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='{a[0]}'/><stop offset='1' stop-color='{a[1]}'/></linearGradient>"
         f"<linearGradient id='{pid}b' x1='1' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{b[0]}'/><stop offset='1' stop-color='{b[1]}'/></linearGradient>")
    T, L, R, B = (100, 8), (8, 106), (192, 106), (100, 204)
    b_ = [f"<path d='M{T[0]} {T[1]} L{L[0]} {L[1]} L{B[0]} {B[1]} Z' fill='url(#{pid}a)'/>",
          f"<path d='M{T[0]} {T[1]} L{R[0]} {R[1]} L{B[0]} {B[1]} Z' fill='url(#{pid}b)'/>",
          f"<circle cx='100' cy='112' r='26' fill='{c}'/>",
          f"<path d='M100 86 A26 26 0 0 1 100 138 Z' fill='#000' opacity='.08'/>",
          f"<path d='M{T[0]} {T[1]} L{L[0]} {L[1]} L{B[0]} {B[1]} L{R[0]} {R[1]} Z' fill='none' stroke='#5A3A1A' stroke-width='1.6' stroke-linejoin='round' opacity='.55'/>",
          "<path d='M100 8 L100 204' stroke='#8A5A2A' stroke-width='3' stroke-linecap='round'/>",          # the spine (kanni)
          "<path d='M10 104 Q100 46 190 104' fill='none' stroke='#8A5A2A' stroke-width='3' stroke-linecap='round'/>",   # the bow (kamaan)
          "<path d='M100 8 L60 58 M100 8 L140 58' stroke='#fff' stroke-width='2' opacity='.35'/>",
          f"<path d='M100 204 L82 236 L118 236 Z' fill='{tail}' stroke='#5A3A1A' stroke-width='1' stroke-linejoin='round' opacity='.95'/>",
          "<path d='M100 204 L100 236' stroke='#5A3A1A' stroke-width='1' opacity='.4'/>"]
    return svg(200, 240, ''.join(b_), d)

def charkhi():    # a wooden charkhi (reel) wound with pink manja, lying on its side (160x120)
    d = ("<linearGradient id='w' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#C98A4B'/><stop offset='1' stop-color='#7A4A1E'/></linearGradient>"
         "<linearGradient id='m' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FF8FB2'/><stop offset='.5' stop-color='#E8457A'/><stop offset='1' stop-color='#A81E50'/></linearGradient>")
    b = ["<ellipse cx='80' cy='108' rx='70' ry='8' fill='#000' opacity='.22'/>",
         "<rect x='4' y='54' width='26' height='10' rx='4' fill='url(#w)'/><rect x='130' y='54' width='26' height='10' rx='4' fill='url(#w)'/>",   # handles
         "<rect x='38' y='26' width='84' height='62' rx='6' fill='url(#m)'/>"]
    for i in range(12):
        y = 30 + i * 5
        b.append(f"<path d='M40 {y} Q80 {y + 3} 120 {y}' fill='none' stroke='#FFD0DF' stroke-width='.8' opacity='.6'/>")
    b += ["<ellipse cx='34' cy='58' rx='8' ry='42' fill='url(#w)' stroke='#5A3412' stroke-width='1'/>",
          "<ellipse cx='126' cy='58' rx='8' ry='42' fill='url(#w)' stroke='#5A3412' stroke-width='1'/>",
          "<ellipse cx='126' cy='58' rx='3' ry='16' fill='#5A3412' opacity='.5'/>",
          "<path d='M30 20 L38 96 M122 20 L130 96' stroke='#5A3412' stroke-width='1.2' opacity='.5'/>"]
    return svg(160, 120, ''.join(b), d)

def skyline():    # rooftops of an old city in the afternoon: flat roofs, parapets, black water tanks, a dome, washing on a line (800x240)
    random.seed(21)
    pal = ['#E9B98C', '#DDA77A', '#F0CFA5', '#D2946A', '#EBC39C', '#C98A62']
    b = []
    x = -10
    while x < 810:
        w = random.randint(70, 130); h = random.randint(90, 190); c = random.choice(pal)
        top = 240 - h
        b.append(f"<rect x='{x}' y='{top}' width='{w}' height='{h}' fill='{c}'/>")
        b.append(f"<rect x='{x - 3}' y='{top - 6}' width='{w + 6}' height='8' fill='{c}' stroke='#9A6A48' stroke-width='.8' opacity='.95'/>")
        for wx in range(x + 12, x + w - 16, 26):          # windows
            for wy in range(top + 20, 230, 34):
                b.append(f"<rect x='{wx}' y='{wy}' width='12' height='16' rx='6' fill='#8A5A3E' opacity='.45'/>")
        r = random.random()
        if r < .45:                                        # a water tank on the roof
            tx = x + random.randint(10, max(11, w - 40))
            b.append(f"<rect x='{tx}' y='{top - 34}' width='30' height='28' rx='4' fill='#2E2A28'/><ellipse cx='{tx + 15}' cy='{top - 34}' rx='15' ry='4' fill='#4A4440'/>")
            b.append(f"<path d='M{tx + 4} {top - 26} L{tx + 4} {top - 10} M{tx + 26} {top - 26} L{tx + 26} {top - 10}' stroke='#5A5450' stroke-width='1.2'/>")
        elif r < .6:                                       # an antenna
            ax = x + w // 2
            b.append(f"<path d='M{ax} {top - 6} L{ax} {top - 44} M{ax - 14} {top - 36} L{ax + 14} {top - 36} M{ax - 10} {top - 28} L{ax + 10} {top - 28}' stroke='#6A4A38' stroke-width='1.4'/>")
        elif r < .7:                                       # a small dome with a finial
            dx = x + w // 2
            b.append(f"<path d='M{dx - 24} {top - 4} Q{dx - 24} {top - 44} {dx} {top - 50} Q{dx + 24} {top - 44} {dx + 24} {top - 4} Z' fill='#F4DCBA' stroke='#B88A60' stroke-width='.8'/>")
            b.append(f"<path d='M{dx} {top - 50} L{dx} {top - 64}' stroke='#B88A60' stroke-width='2'/><circle cx='{dx}' cy='{top - 66}' r='3' fill='#D8A040'/>")
        x += w + random.randint(-6, 10)
    # washing on a line across two roofs
    b.append("<path d='M300 98 Q360 112 420 100' fill='none' stroke='#7A5A48' stroke-width='1'/>")
    for i, c in enumerate(['#3E8FD8', '#F2B705', '#E8457A', '#5BB36A']):
        cx = 318 + i * 26; cy = 102 + 8 * math.sin(math.pi * (i + 1) / 5)
        b.append(f"<rect x='{cx}' y='{f(cy)}' width='14' height='20' rx='2' fill='{c}' opacity='.85'/>")
    b.append("<rect width='800' height='240' fill='#BFE3F2' opacity='.16'/>")    # a little haze
    return svg(800, 240, ''.join(b))

def parapet():    # the parapet of our own terrace, close up: plastered wall top with a jali, a tulsi pot (800x170)
    d = ("<linearGradient id='pw' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFF4E2'/><stop offset='.2' stop-color='#F3DFC2'/><stop offset='1' stop-color='#D9BC98'/></linearGradient>"
         "<linearGradient id='pt' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#B5532E'/><stop offset='.5' stop-color='#D9743E'/><stop offset='1' stop-color='#8E3A1E'/></linearGradient>")
    b = ["<rect x='0' y='30' width='800' height='140' fill='url(#pw)'/>",
         "<rect x='-4' y='18' width='808' height='16' rx='3' fill='#FFF8EC' stroke='#C9A47E' stroke-width='1'/>",
         "<rect x='0' y='34' width='800' height='4' fill='#000' opacity='.06'/>"]
    for i in range(10):                                   # jali: rows of little arches
        x = 40 + i * 76
        for j in range(2):
            y = 62 + j * 44
            b.append(f"<path d='M{x} {y + 28} L{x} {y + 8} Q{x + 14} {y - 6} {x + 28} {y + 8} L{x + 28} {y + 28} Z' fill='#B89470' opacity='.35'/>")
    b += ["<ellipse cx='705' cy='20' rx='40' ry='6' fill='#000' opacity='.15'/>",
          "<path d='M672 -30 L738 -30 L728 18 L682 18 Z' fill='url(#pt)'/>", "<rect x='666' y='-38' width='78' height='12' rx='3' fill='#C9643A'/>",
          "<path d='M690 -40 C682 -70 676 -84 664 -96 M700 -40 C700 -76 704 -96 712 -110 M714 -40 C724 -68 738 -80 752 -88' fill='none' stroke='#3E6B22' stroke-width='3' stroke-linecap='round'/>"]
    for (x, y) in ((664, -96), (670, -86), (712, -110), (706, -96), (752, -88), (740, -82), (700, -70), (684, -66), (726, -62)):
        b.append(f"<ellipse cx='{x}' cy='{y}' rx='9' ry='5' transform='rotate(-30 {x} {y})' fill='#4E8A2C' stroke='#2E5A16' stroke-width='.6'/>")
    return svg(800, 170, ''.join(b), d).replace("viewBox='0 0 800 170'", "viewBox='0 -120 800 290'").replace("height='170'", "height='290'")

def cloud():      # a soft afternoon cloud (300x110)
    b = ["<g fill='#fff' opacity='.9'>", "<ellipse cx='90' cy='72' rx='70' ry='30'/>", "<ellipse cx='150' cy='54' rx='62' ry='40'/>",
         "<ellipse cx='214' cy='70' rx='66' ry='30'/>", "<ellipse cx='150' cy='84' rx='120' ry='20'/>", "</g>",
         "<ellipse cx='150' cy='92' rx='112' ry='10' fill='#DDEFF8' opacity='.7'/>"]
    return svg(300, 110, ''.join(b))

def bunting():    # a string of little paper flags for between the parts (240x36)
    cols = ['#E8457A', '#F2B705', '#3E8FD8', '#5BB36A', '#F07A2A', '#9A5BD6']
    b = ["<path d='M0 6 Q120 18 240 6' fill='none' stroke='#5A3A1A' stroke-width='1.4'/>"]
    for i in range(8):
        x = 8 + i * 30; y = 6 + 12 * math.sin(math.pi * (x + 9) / 240) * .8
        b.append(f"<path d='M{x} {f(y)} L{x + 22} {f(y)} L{x + 11} {f(y + 24)} Z' fill='{cols[i % 6]}'/>")
    return svg(240, 36, ''.join(b))

PINK = (('#FF6FA0', '#D92D6A'), ('#FFD23F', '#F2A600'), '#2E7DD1', '#FF6FA0')
GREEN = (('#7CD38A', '#3E9C52'), ('#FFF4D6', '#F2DFA6'), '#E8457A', '#3E9C52')
BLUE = (('#6EC1FF', '#2E7DD1'), ('#FFFFFF', '#E3EEF8'), '#F2B705', '#2E7DD1')
for name, fn in [('kite.svg', lambda: kite(*PINK, 'k')), ('kite-green.svg', lambda: kite(*GREEN, 'g')), ('kite-blue.svg', lambda: kite(*BLUE, 'b')),
                 ('charkhi.svg', charkhi), ('skyline.svg', skyline), ('parapet.svg', parapet), ('cloud.svg', cloud), ('bunting.svg', bunting)]:
    save(name, fn())
