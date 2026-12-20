"""Barkat (barkat-housewarming-001): original artwork for a housewarming invitation built on the doodh ubalna ritual,
the first milk boiled over in the new kitchen for plenty in the home. Drawn from scratch for NYOTLY.
Writes SVGs to public/engine/templates/barkat-housewarming-001/assets/."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'barkat-housewarming-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

# shared pot geometry (viewBox 400 x 300): rim centre (200,92), lip rx 158 ry 36
CX, RY0 = 200, 92
BRASS = ("<linearGradient id='br' x1='0' x2='1'><stop offset='0' stop-color='#6E4A16'/><stop offset='.18' stop-color='#B9862E'/>"
         "<stop offset='.36' stop-color='#F3D488'/><stop offset='.48' stop-color='#D6A548'/><stop offset='.72' stop-color='#9C6A20'/>"
         "<stop offset='.9' stop-color='#C89640'/><stop offset='1' stop-color='#5E3E12'/></linearGradient>")
LIP = ("<linearGradient id='lp' x1='0' x2='1'><stop offset='0' stop-color='#8A5C1C'/><stop offset='.3' stop-color='#F7DE97'/>"
       "<stop offset='.55' stop-color='#C9963F'/><stop offset='1' stop-color='#7A5016'/></linearGradient>")
def ell(cx, cy, rx, ry, a0, a1, n=48):
    return [(cx + rx*math.cos(a0 + (a1-a0)*i/n), cy + ry*math.sin(a0 + (a1-a0)*i/n)) for i in range(n+1)]
def poly(pts): return 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in pts)

def pot_back():   # back half of the lip and the dark inside of the pot
    inner = f"<ellipse cx='{CX}' cy='{RY0+4}' rx='146' ry='30' fill='url(#in)'/>"
    back = poly(ell(CX, RY0, 158, 36, math.pi, 2*math.pi) + ell(CX, RY0+3, 146, 30, 2*math.pi, math.pi)) + 'Z'
    d = BRASS + LIP + "<radialGradient id='in' cx='.5' cy='.2' r='.8'><stop offset='0' stop-color='#3B260A'/><stop offset='1' stop-color='#1B1105'/></radialGradient>"
    return svg(400, 300, inner + f"<path d='{back}' fill='url(#lp)'/>", d)

def pot_front():  # body, engraved band and the front half of the lip
    body = f"M50 98 C36 150 40 232 112 274 Q200 290 288 274 C360 232 364 150 350 98 Z"
    band = "M44 150 C120 176 280 176 356 150 L358 166 C280 192 120 192 42 166 Z"
    front = poly(ell(CX, RY0, 158, 36, 0, math.pi) + ell(CX, RY0+3, 146, 30, math.pi, 0)) + 'Z'
    dots = ''.join(f"<circle cx='{f(60+i*20.8)}' cy='{f(162+9*math.sin(math.pi*(i/14)))}' r='2.4' fill='#6E4A16' opacity='.55'/>" for i in range(15))
    leaves = ''.join(f"<path d='M{f(70+i*37)} {f(214+10*math.sin(math.pi*i/7))}c6 -8 16 -8 20 0c-6 6 -14 6 -20 0z' fill='none' stroke='#6E4A16' stroke-width='1.6' opacity='.5'/>" for i in range(8))
    shine = "<path d='M118 112 C98 160 104 214 140 256' fill='none' stroke='#FFF4CF' stroke-width='9' stroke-linecap='round' opacity='.35'/>"
    shade = "<path d='M330 108 C346 160 340 220 286 268' fill='none' stroke='#4A300C' stroke-width='14' stroke-linecap='round' opacity='.25'/>"
    d = BRASS + LIP
    return svg(400, 300, f"<path d='{body}' fill='url(#br)'/><path d='{band}' fill='#8C5E1E' opacity='.45'/>{dots}{leaves}{shine}{shade}"
               f"<path d='{front}' fill='url(#lp)'/><path d='{poly(ell(CX, RY0, 158, 36, 0, math.pi))}' fill='none' stroke='#5E3E12' stroke-width='1.4' opacity='.5'/>", d)

def milk():       # the milk at rest, just under the rim
    d = "<radialGradient id='mk' cx='.45' cy='.35' r='.7'><stop offset='0' stop-color='#FFFDF6'/><stop offset='1' stop-color='#EDE2C8'/></radialGradient>"
    return svg(400, 300, f"<ellipse cx='{CX}' cy='{RY0+8}' rx='140' ry='25' fill='url(#mk)'/><ellipse cx='{CX-30}' cy='{RY0+4}' rx='60' ry='8' fill='#fff' opacity='.7'/>", d)

def foam():       # the milk rising over the rim as a cloud of foam; its lower part hides behind the front of the pot
    random.seed(4); b = []
    d = "<radialGradient id='fm' cx='.4' cy='.3' r='.75'><stop offset='0' stop-color='#FFFFFF'/><stop offset='.7' stop-color='#FBF5E6'/><stop offset='1' stop-color='#E9DDC1'/></radialGradient>"
    rim = ell(CX, RY0+6, 152, 34, 0, math.pi, 40)       # lower edge follows the lip
    top = [(52, 98), (64, 70), (98, 52), (140, 44), (170, 30), (200, 26), (232, 30), (262, 42), (304, 50), (336, 68), (348, 98)]
    path = 'M' + ' L'.join(f'{f(x)} {f(y)}' for x, y in rim) + ' ' + ' '.join(f'L{f(x)} {f(y)}' for x, y in top) + 'Z'
    b.append(f"<path d='{path}' fill='url(#fm)' stroke='#E4D6B6' stroke-width='1' stroke-linejoin='round'/>")
    for x, y, r in [(80,78,18),(112,58,20),(150,46,22),(186,36,24),(222,38,22),(258,46,22),(296,58,20),(326,78,18),(130,80,16),(200,70,18),(270,80,16)]:
        b.append(f"<circle cx='{x}' cy='{y}' r='{r}' fill='url(#fm)'/>")
    for _ in range(22):
        x = random.uniform(80, 320); y = random.uniform(44, 100) + abs(x-200)*.12
        b.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(random.uniform(2.5,7))}' fill='none' stroke='#E2D3B0' stroke-width='.9'/>")
    return svg(400, 300, ''.join(b), d)

def spill():      # milk running over the front of the lip and down the pot, unevenly
    random.seed(9); b = []
    d = "<linearGradient id='sp' x1='0' x2='1'><stop offset='0' stop-color='#E9DDC1'/><stop offset='.35' stop-color='#FFFFFF'/><stop offset='1' stop-color='#E3D5B5'/></linearGradient>"
    lip_o = ell(CX, RY0, 160, 38, .06, math.pi-.06, 60); lip_i = ell(CX, RY0-8, 156, 12, math.pi-.06, .06, 60)
    b.append(f"<path d='{poly(lip_o + lip_i)}Z' fill='url(#sp)'/>")
    for x, L, w in [(70, 30, 15), (104, 62, 13), (128, 24, 10), (160, 46, 16), (196, 84, 15), (232, 36, 12), (262, 58, 15), (298, 26, 12), (330, 40, 12)]:
        y0 = RY0 + 38*math.sqrt(max(0, 1-((x-CX)/160)**2)) - 4
        b.append(f"<path d='M{f(x-w-6)} {f(y0-2)} Q{f(x-w)} {f(y0+4)} {f(x-w*.8)} {f(y0+L*.55)} C{f(x-w*.8)} {f(y0+L+w*.9)} {f(x+w*.8)} {f(y0+L+w*.9)} {f(x+w*.8)} {f(y0+L*.55)} Q{f(x+w)} {f(y0+4)} {f(x+w+6)} {f(y0-2)} Z' fill='url(#sp)'/>")
        b.append(f"<ellipse cx='{f(x-w*.3)}' cy='{f(y0+L*.5)}' rx='{f(w*.2)}' ry='{f(L*.25+3)}' fill='#fff' opacity='.85'/>")
    return svg(400, 300, ''.join(b), d)

def stove():      # a black iron burner with four pan supports
    d = ("<linearGradient id='st' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3A332E'/><stop offset='1' stop-color='#141110'/></linearGradient>"
         "<radialGradient id='bn' cx='.5' cy='.4' r='.6'><stop offset='0' stop-color='#6B625A'/><stop offset='1' stop-color='#1E1A17'/></radialGradient>")
    b = ["<ellipse cx='200' cy='86' rx='196' ry='30' fill='url(#st)'/>",
         "<ellipse cx='200' cy='80' rx='190' ry='26' fill='#2A2420'/>",
         "<ellipse cx='200' cy='64' rx='78' ry='14' fill='url(#bn)'/>",
         "<ellipse cx='200' cy='60' rx='52' ry='9' fill='#4A423C'/>"]
    for x in (120, 160, 240, 280):
        b.append(f"<path d='M{x} 66 L{x+(3 if x<200 else -3)} 40 L{x+(11 if x<200 else -11)} 40 L{x+(12 if x<200 else -12)} 68 Z' fill='#1A1614'/>")
    b.append("<path d='M30 76 Q200 96 370 76' fill='none' stroke='#8A7E72' stroke-width='1.5' opacity='.4'/>")
    return svg(400, 120, ''.join(b), d)

def flame():      # a ring of flame tongues, blue with gold tips
    b = []; d = ("<linearGradient id='fl' x1='0' y1='1' x2='0' y2='0'><stop offset='0' stop-color='#2B5BD8'/><stop offset='.55' stop-color='#6FA0FF'/>"
                 "<stop offset='.8' stop-color='#F5B941'/><stop offset='1' stop-color='#FFE7A0' stop-opacity='.2'/></linearGradient>")
    for i in range(13):
        a = math.pi*i/12; x = 200 - 66*math.cos(a); s = .7 + .3*math.sin(a)
        h = 44*s; w = 8*s
        b.append(f"<path d='M{f(x-w)} 62 C{f(x-w)} {f(62-h*.5)} {f(x-w*.2)} {f(62-h*.8)} {f(x)} {f(62-h)} C{f(x+w*.2)} {f(62-h*.8)} {f(x+w)} {f(62-h*.5)} {f(x+w)} 62 Z' fill='url(#fl)' opacity='{f(.75+.25*s)}'/>")
    return svg(400, 80, ''.join(b), d)

def tile():       # an Athangudi-style cement tile: red oxide, ochre and cream, a flower in a square
    d = ""
    b = ["<rect width='80' height='80' fill='#9E3B22'/>",
         "<rect x='3' y='3' width='74' height='74' fill='none' stroke='#F4E7CC' stroke-width='1.5'/>",
         "<path d='M40 8 L72 40 L40 72 L8 40 Z' fill='#D39A2C'/>",
         "<path d='M40 16 L64 40 L40 64 L16 40 Z' fill='#F4E7CC'/>"]
    for k in range(4):
        a = k*90
        b.append(f"<path d='M40 40 C34 32 34 24 40 18 C46 24 46 32 40 40 Z' fill='#9E3B22' transform='rotate({a} 40 40)'/>")
        b.append(f"<path d='M40 40 C46 36 52 36 56 40 C52 44 46 44 40 40 Z' fill='#4F7A3A' transform='rotate({a+45} 40 40)'/>")
    b.append("<circle cx='40' cy='40' r='5' fill='#D39A2C'/><circle cx='40' cy='40' r='2' fill='#2A211C'/>")
    for x, y in ((0, 0), (80, 0), (0, 80), (80, 80)):
        b.append(f"<path d='M{x} {y} m-12 0 a12 12 0 0 0 24 0 a12 12 0 0 0 -24 0' fill='#2A211C'/><circle cx='{x}' cy='{y}' r='5' fill='#D39A2C'/>")
    return svg(80, 80, ''.join(b), d)

def toran():      # mango leaves and marigolds on a thread (repeats across)
    b = ["<path d='M0 6 Q40 14 80 6' fill='none' stroke='#B98A3E' stroke-width='1.6'/>"]
    for x, rot in ((12, -8), (28, -3), (52, 3), (68, 8)):
        b.append(f"<g transform='translate({x} {9 + (3 if 20<x<60 else 0)}) rotate({rot})'><path d='M0 0 C-7 10 -6 24 0 32 C6 24 7 10 0 0 Z' fill='#4F7A3A'/><path d='M0 2 V30' stroke='#2F5524' stroke-width='.9'/></g>")
    for x in (40,):
        b.append(f"<circle cx='{x}' cy='14' r='6' fill='#E8781E'/><circle cx='{x}' cy='14' r='3.4' fill='#F2A516'/><circle cx='{x}' cy='14' r='1.4' fill='#7A1E10'/>")
    return svg(80, 46, ''.join(b))

def pot_icon():   # small whole pot with milk spilling, for section heads and the closing
    return None

for name, fn in [('pot-back.svg', pot_back), ('pot-front.svg', pot_front), ('milk.svg', milk), ('foam.svg', foam), ('spill.svg', spill),
                 ('stove.svg', stove), ('flame.svg', flame), ('tile.svg', tile), ('toran.svg', toran)]:
    save(name, fn())

# a complete pot (back, milk, foam, front, spill) for the page and the share images
import re
def inner(s): return re.sub(r"^<svg[^>]*>|</svg>$", '', s)
def ids(s, p): return s.replace("id='", f"id='{p}").replace("url(#", f"url(#{p}")
whole = ''.join(f"<g>{inner(ids(fn(), p))}</g>" for p, fn in (('a', pot_back), ('b', milk), ('c', foam), ('d', pot_front), ('e', spill)))
save('pot-whole.svg', f"<svg xmlns='http://www.w3.org/2000/svg' width='400' height='300' viewBox='0 0 400 300'>{whole}</svg>")
