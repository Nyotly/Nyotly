"""Akshar (akshar-baby-001): original artwork for a naming-ceremony invitation. At a Naamkaran the baby's name is often
written for the first time in rice on a brass thali, traced with a gold ring. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/akshar-baby-001/assets/."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'akshar-baby-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

def grain(x, y, a, s=1, fill='#FFFDF6', edge='#D9CFB8'):
    return f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='{f(4.2*s)}' ry='{f(1.8*s)}' transform='rotate({int(a)} {f(x)} {f(y)})' fill='{fill}' stroke='{edge}' stroke-width='.5'/>"

def thali():      # top view: brass plate with a beaded rim, filled with a smooth bed of rice
    random.seed(3); C = 300; b = []
    d = ("<radialGradient id='rim' cx='.42' cy='.38' r='.7'><stop offset='0' stop-color='#F6D98E'/><stop offset='.45' stop-color='#C99A42'/><stop offset='.8' stop-color='#94661E'/><stop offset='1' stop-color='#6A4512'/></radialGradient>"
         "<linearGradient id='lip' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FBE6A6'/><stop offset='.5' stop-color='#B9852F'/><stop offset='1' stop-color='#7A5016'/></linearGradient>"
         "<radialGradient id='rice' cx='.45' cy='.4' r='.65'><stop offset='0' stop-color='#FFFDF7'/><stop offset='.75' stop-color='#F4EDDD'/><stop offset='1' stop-color='#E3D7BE'/></radialGradient>"
         "<ellipse id='gr' rx='4.2' ry='1.8' fill='#FFFDF6' stroke='#D9CFB8' stroke-width='.5'/><radialGradient id='sh' cx='.5' cy='.5' r='.5'><stop offset='.84' stop-color='#000' stop-opacity='0'/><stop offset='1' stop-color='#3A2306' stop-opacity='.35'/></radialGradient>")
    b.append(f"<circle cx='{C}' cy='{C+10}' r='292' fill='#000' opacity='.35'/>")              # shadow on the cloth
    b.append(f"<circle cx='{C}' cy='{C}' r='290' fill='url(#rim)'/>")
    for i in range(72):                                                                       # beaded edge
        a = i*math.tau/72; b.append(f"<circle cx='{f(C+277*math.cos(a))}' cy='{f(C+277*math.sin(a))}' r='5.2' fill='#E9C26A' stroke='#7A5016' stroke-width='.8'/>")
    for i in range(36):                                                                       # engraved petals on the rim
        a = i*math.tau/36; x, y = C+250*math.cos(a), C+250*math.sin(a)
        b.append(f"<path d='M0 -9 C5 -4 5 4 0 9 C-5 4 -5 -4 0 -9Z' transform='translate({f(x)} {f(y)}) rotate({f(math.degrees(a)+90)})' fill='none' stroke='#7A5016' stroke-width='1.2' opacity='.7'/>")
    b.append(f"<circle cx='{C}' cy='{C}' r='232' fill='url(#lip)'/>")
    b.append(f"<circle cx='{C}' cy='{C}' r='222' fill='url(#rice)'/>")
    pts = []
    while len(pts) < 700:                                                                     # rice grains
        r = 218*math.sqrt(random.random()); a = random.random()*math.tau
        pts.append((C+r*math.cos(a), C+r*math.sin(a)))
    for x, y in pts:
        b.append(f"<use href='#gr' transform='translate({int(x)} {int(y)}) rotate({random.randrange(0, 180, 6)})'/>")
    b.append(f"<circle cx='{C}' cy='{C}' r='222' fill='url(#sh)'/>")
    b.append(f"<path d='M120 170 A222 222 0 0 1 230 92' fill='none' stroke='#FFF6D6' stroke-width='6' stroke-linecap='round' opacity='.45'/>")
    return svg(600, 600, ''.join(b), d)

def ring():       # a gold ring with a red stone, seen from above at an angle
    d = ("<linearGradient id='g' x1='0' y1='0' x2='1' y2='1'><stop offset='0' stop-color='#FFF0B8'/><stop offset='.4' stop-color='#E2B04A'/><stop offset='1' stop-color='#8A5A14'/></linearGradient>"
         "<radialGradient id='st' cx='.35' cy='.3' r='.7'><stop offset='0' stop-color='#FF8A8A'/><stop offset='.5' stop-color='#C3162B'/><stop offset='1' stop-color='#5E0712'/></radialGradient>")
    b = ["<ellipse cx='62' cy='74' rx='44' ry='30' fill='#000' opacity='.25'/>",
         "<ellipse cx='60' cy='68' rx='42' ry='28' fill='none' stroke='url(#g)' stroke-width='10'/>",
         "<path d='M22 66 A42 28 0 0 1 98 66' fill='none' stroke='#FFF6D0' stroke-width='2.5' opacity='.6'/>",
         "<path d='M44 40 L60 28 L76 40 L70 52 L50 52 Z' fill='url(#g)'/>",
         "<ellipse cx='60' cy='38' rx='12' ry='10' fill='url(#st)' stroke='#E8B850' stroke-width='2'/>",
         "<ellipse cx='56' cy='34' rx='3.5' ry='2.5' fill='#fff' opacity='.8'/>"]
    return svg(120, 110, ''.join(b), d)

def diya():       # a clay diya with a flame
    d = ("<linearGradient id='cl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#C9663A'/><stop offset='1' stop-color='#7A3216'/></linearGradient>"
         "<radialGradient id='fl' cx='.5' cy='.7' r='.6'><stop offset='0' stop-color='#FFF6C8'/><stop offset='.45' stop-color='#FFC23A'/><stop offset='1' stop-color='#E8601C' stop-opacity='0'/></radialGradient>"
         "<radialGradient id='gl' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFB347' stop-opacity='.55'/><stop offset='1' stop-color='#FFB347' stop-opacity='0'/></radialGradient>")
    b = ["<circle cx='80' cy='46' r='46' fill='url(#gl)'/>",
         "<path d='M18 74 Q80 120 142 74 Q128 66 80 70 Q32 66 18 74 Z' fill='url(#cl)'/>",
         "<path d='M128 72 Q148 64 152 54 Q140 70 124 70 Z' fill='#A8471F'/>",
         "<ellipse cx='78' cy='72' rx='58' ry='9' fill='#5A2410'/><ellipse cx='78' cy='71' rx='52' ry='6' fill='#E7B54A' opacity='.65'/>",
         "<path d='M140 60 C130 44 136 26 146 14 C150 30 158 42 148 60 Z' fill='url(#fl)'/>",
         "<path d='M24 78 Q80 104 136 78' fill='none' stroke='#E8A070' stroke-width='1.5' opacity='.5'/>"]
    return svg(160, 120, ''.join(b), d)

def marigold():   # a marigold head, ruffled
    random.seed(5); b = []
    for ring_r, n, c in ((32, 22, '#E8781E'), (24, 18, '#F29A1E'), (15, 14, '#F7B52C'), (7, 9, '#FBCB4A')):
        for i in range(n):
            a = i*math.tau/n + random.uniform(-.1, .1); x, y = 40+ring_r*math.cos(a), 40+ring_r*math.sin(a)
            b.append(f"<ellipse cx='{f(x)}' cy='{f(y)}' rx='{f(6+ring_r*.08)}' ry='{f(4.2+ring_r*.05)}' transform='rotate({f(math.degrees(a))} {f(x)} {f(y)})' fill='{c}' stroke='#B0500E' stroke-width='.5'/>")
    b.append("<circle cx='40' cy='40' r='4' fill='#9A3A0A'/>")
    return svg(80, 80, ''.join(b))

def bowl():       # a small silver bowl of kumkum
    d = "<radialGradient id='sv' cx='.4' cy='.3' r='.8'><stop offset='0' stop-color='#F4F4F2'/><stop offset='.6' stop-color='#B9BBC0'/><stop offset='1' stop-color='#7C7F86'/></radialGradient>"
    b = ["<ellipse cx='50' cy='54' rx='44' ry='12' fill='#000' opacity='.25'/>",
         "<circle cx='50' cy='46' r='40' fill='url(#sv)'/>", "<circle cx='50' cy='46' r='31' fill='#C01F2A'/>",
         "<circle cx='50' cy='46' r='31' fill='none' stroke='#7A0E16' stroke-width='2' opacity='.5'/>",
         "<ellipse cx='42' cy='38' rx='10' ry='5' fill='#E8545E' opacity='.7'/>"]
    return svg(100, 100, ''.join(b), d)

def grains():     # a line of rice with a kumkum dot in the middle, for between the parts
    random.seed(8); b = []
    for i in range(26):
        x = 8 + i*7.4 + random.uniform(-1.5, 1.5)
        if 88 < x < 112: continue
        b.append(grain(x, 12 + random.uniform(-2.5, 2.5), random.uniform(-30, 30), .85, '#FFFDF6', '#C9B994'))
    b.append("<circle cx='100' cy='12' r='6' fill='#C01F2A'/><circle cx='98' cy='10' r='1.8' fill='#F2858C'/>")
    return svg(200, 24, ''.join(b))

def silk():       # the red silk border: a woven strip of mango buta in turmeric gold
    b = ["<rect width='60' height='30' fill='#8E1B1B'/>", "<rect y='3' width='60' height='2' fill='#E6B53C'/>", "<rect y='25' width='60' height='2' fill='#E6B53C'/>",
         "<path d='M22 22 C10 20 12 8 22 8 C30 8 34 14 30 18 C28 21 24 18 26 16' fill='none' stroke='#E6B53C' stroke-width='1.6'/>",
         "<circle cx='46' cy='15' r='2.2' fill='#E6B53C'/>"]
    return svg(60, 30, ''.join(b))

for name, fn in [('thali.svg', thali), ('ring.svg', ring), ('diya.svg', diya), ('marigold.svg', marigold), ('bowl.svg', bowl), ('grains.svg', grains), ('silk.svg', silk)]:
    save(name, fn())
