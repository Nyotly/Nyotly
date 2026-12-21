"""Purna (purna-kalash-puja-001): original artwork for a puja invitation. Every puja begins by setting up the purna kalash:
a copper pot filled with water, mango leaves fanned round its mouth, a coconut wrapped in red cloth on top, mauli thread
tied at the neck and a swastik drawn in kumkum on its belly. Drawn from scratch for NYOTLY.
The pot's layers share one 400x460 frame so they stack exactly: kalash (body and open mouth), water, lip (the front of
the rim, drawn over the leaves and the coconut), mauli and swastik. Writes SVGs to
public/engine/templates/purna-kalash-puja-001/assets/."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'purna-kalash-puja-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

W, H = 400, 460
CX, RIM_Y, RIM_RX, RIM_RY = 200, 104, 98, 20          # the rim's ellipse
COPPER = ("<linearGradient id='cu' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#5A1E08'/><stop offset='.16' stop-color='#9A3E16'/>"
          "<stop offset='.36' stop-color='#E59A62'/><stop offset='.46' stop-color='#F6C79A'/><stop offset='.58' stop-color='#C46A34'/>"
          "<stop offset='.84' stop-color='#7E2E10'/><stop offset='1' stop-color='#4A1806'/></linearGradient>")

def belly_path():
    return ("M138 168 C52 186 30 300 74 380 C102 432 150 444 200 444 C250 444 298 432 326 380 C370 300 348 186 262 168 Z")

def kalash():     # the copper pot: belly, neck, rim with its open mouth, a foot, engraved bands and a sheen
    d = (COPPER +
         "<radialGradient id='shade' cx='.5' cy='.42' r='.62'><stop offset='.55' stop-color='#000' stop-opacity='0'/><stop offset='1' stop-color='#1E0800' stop-opacity='.45'/></radialGradient>"
         "<linearGradient id='lipg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F8D2A8'/><stop offset='.5' stop-color='#C4693A'/><stop offset='1' stop-color='#6E260C'/></linearGradient>"
         "<radialGradient id='mouth' cx='.5' cy='.6' r='.7'><stop offset='0' stop-color='#2A0E04'/><stop offset='1' stop-color='#4E1C08'/></radialGradient>"
         "<clipPath id='bc'><path d='" + belly_path() + "'/></clipPath>")
    b = ["<ellipse cx='200' cy='446' rx='150' ry='14' fill='#000' opacity='.3'/>",
         "<ellipse cx='200' cy='436' rx='86' ry='16' fill='#5A1E08'/><ellipse cx='200' cy='432' rx='86' ry='14' fill='url(#cu)'/>",
         f"<path d='{belly_path()}' fill='url(#cu)'/>",
         "<g clip-path='url(#bc)'>",
         "<path d='" + belly_path() + "' fill='url(#shade)'/>",
         # engraved bands following the belly: a double line with a row of small petals near the shoulder, a beaded line low down
         "<path d='M70 222 Q200 250 330 222' fill='none' stroke='#5A1E08' stroke-width='2.2' opacity='.6'/>",
         "<path d='M64 236 Q200 266 336 236' fill='none' stroke='#5A1E08' stroke-width='1.4' opacity='.5'/>",
         "<path d='M72 222 Q200 250 328 222' fill='none' stroke='#FFE2C2' stroke-width='1' opacity='.35' transform='translate(0 1.6)'/>"]
    for i in range(15):                                          # petals between the shoulder lines
        t = i / 14; x = 76 + t * 248; y = 229 + 14 * math.sin(math.pi * t)
        b.append(f"<path d='M0 -5 C3 -2 3 2 0 5 C-3 2 -3 -2 0 -5Z' transform='translate({f(x)} {f(y)})' fill='none' stroke='#5A1E08' stroke-width='1' opacity='.55'/>")
    b += ["<path d='M84 388 Q200 414 316 388' fill='none' stroke='#5A1E08' stroke-width='1.8' opacity='.55'/>"]
    for i in range(22):
        t = i / 21; x = 92 + t * 216; y = 398 + 11 * math.sin(math.pi * t)
        b.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='1.8' fill='#5A1E08' opacity='.5'/>")
    b += ["<path d='M128 196 C96 236 92 312 116 372' fill='none' stroke='#FFF1DC' stroke-width='14' stroke-linecap='round' opacity='.28'/>",   # sheen
          "<path d='M136 200 C112 238 110 300 124 350' fill='none' stroke='#FFF8EE' stroke-width='4' stroke-linecap='round' opacity='.5'/>",
          "<path d='M300 214 C318 260 318 320 300 368' fill='none' stroke='#2A0A02' stroke-width='18' stroke-linecap='round' opacity='.18'/>",
          "</g>",
          # neck
          "<path d='M136 172 C142 148 140 128 122 112 L278 112 C260 128 258 148 264 172 C240 160 160 160 136 172 Z' fill='url(#cu)'/>",
          "<path d='M136 172 C160 160 240 160 264 172' fill='none' stroke='#3A1204' stroke-width='3' opacity='.55'/>",
          "<path d='M150 118 C156 132 156 150 150 166' fill='none' stroke='#FFF1DC' stroke-width='5' stroke-linecap='round' opacity='.35'/>",
          # rim and mouth
          f"<ellipse cx='{CX}' cy='{RIM_Y + 4}' rx='{RIM_RX}' ry='{RIM_RY}' fill='#5A1E08'/>",
          f"<ellipse cx='{CX}' cy='{RIM_Y}' rx='{RIM_RX}' ry='{RIM_RY}' fill='url(#lipg)'/>",
          f"<ellipse cx='{CX}' cy='{RIM_Y - 1}' rx='{RIM_RX - 16}' ry='{RIM_RY - 7}' fill='url(#mouth)'/>"]
    return svg(W, H, ''.join(b), d)

def lip():        # the front half of the rim, drawn again over the leaves and the coconut so they sit inside the mouth
    d = ("<linearGradient id='lipf' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F8D2A8'/><stop offset='.45' stop-color='#D07A44'/><stop offset='1' stop-color='#6E260C'/></linearGradient>")
    rx, ry, irx, iry, y = RIM_RX, RIM_RY, RIM_RX - 16, RIM_RY - 7, RIM_Y
    # outer front arc (left → right along the bottom of the rim), then back along the inner mouth's front arc
    p = (f"M{CX - rx} {y} A{rx} {ry} 0 0 0 {CX + rx} {y} L{CX + irx} {y - 1} A{irx} {iry} 0 0 1 {CX - irx} {y - 1} Z")
    b = [f"<path d='{p}' fill='url(#lipf)'/>",
         f"<path d='M{CX - rx + 6} {y + 6} A{rx - 6} {ry - 6} 0 0 0 {CX + rx - 6} {y + 6}' fill='none' stroke='#FFE6C8' stroke-width='1.6' opacity='.45'/>"]
    return svg(W, H, ''.join(b), d)

def water():      # water just reaching the mouth, with a soft shine; shows when it has been poured
    d = ("<radialGradient id='wa' cx='.45' cy='.45' r='.6'><stop offset='0' stop-color='#E8F4F4'/><stop offset='.6' stop-color='#9FC3C6'/><stop offset='1' stop-color='#4F7A80'/></radialGradient>")
    b = [f"<ellipse cx='{CX}' cy='{RIM_Y}' rx='{RIM_RX - 18}' ry='{RIM_RY - 8.5}' fill='url(#wa)'/>",
         f"<ellipse cx='{CX - 22}' cy='{RIM_Y - 3}' rx='26' ry='3' fill='#fff' opacity='.7'/>",
         f"<ellipse cx='{CX + 30}' cy='{RIM_Y + 2}' rx='14' ry='2' fill='#fff' opacity='.5'/>"]
    return svg(W, H, ''.join(b), d)

def mauli():      # red and yellow cotton thread wound round the neck, a knot with two loose ends
    random.seed(11); b = []
    cols = ['#C8102E', '#C8102E', '#F2B705', '#C8102E', '#E8541E', '#F2B705']
    for i in range(24):
        y = 128 + i * 1.4
        half = 66 + abs(y - 140) * .18
        c = cols[i % len(cols)]
        sag = 5 + random.uniform(-1, 1)
        b.append(f"<path d='M{f(CX - half)} {f(y - 2)} Q{CX} {f(y + sag)} {f(CX + half)} {f(y - 2)}' fill='none' stroke='{c}' stroke-width='1.9' stroke-linecap='round'/>")
    b.append(f"<path d='M{CX - 68} 126 Q{CX} 132 {CX + 68} 126' fill='none' stroke='#7A0A18' stroke-width='1' opacity='.5'/>")
    # the knot at the front and two ends hanging down over the shoulder
    b += [f"<circle cx='{CX + 26}' cy='146' r='5' fill='#C8102E' stroke='#7A0A18' stroke-width='1'/>",
          f"<path d='M{CX + 24} 150 C{CX + 20} 170 {CX + 28} 186 {CX + 20} 204' fill='none' stroke='#C8102E' stroke-width='2.4' stroke-linecap='round'/>",
          f"<path d='M{CX + 30} 150 C{CX + 38} 168 {CX + 34} 184 {CX + 42} 200' fill='none' stroke='#F2B705' stroke-width='2.2' stroke-linecap='round'/>",
          f"<path d='M{CX + 18} 202 l4 6 M{CX + 40} 198 l4 6' stroke='#C8102E' stroke-width='1.6' stroke-linecap='round'/>"]
    return svg(W, H, ''.join(b))

def swastik():    # drawn in kumkum on the belly, with the four dots, hand-made rather than ruled
    c, s = (200, 310), 40
    x, y = c
    k = "fill='none' stroke='#B8101E' stroke-width='8' stroke-linecap='round' stroke-linejoin='round'"
    arms = (f"M{x} {y - s} L{x} {y + s} M{x - s} {y} L{x + s} {y} "
            f"M{x} {y - s} L{x + s - 4} {y - s + 1} M{x + s} {y} L{x + s - 1} {y + s - 4} "
            f"M{x} {y + s} L{x - s + 4} {y + s - 1} M{x - s} {y} L{x - s + 1} {y - s + 4}")
    b = [f"<path d='{arms}' {k} opacity='.92'/>",
         f"<path d='{arms}' fill='none' stroke='#E8505C' stroke-width='2' stroke-linecap='round' opacity='.35' transform='translate(-1.5 -1.5)'/>"]
    for dx, dy in ((-20, -20), (20, -20), (20, 20), (-20, 20)):
        b.append(f"<circle cx='{x + dx}' cy='{y + dy}' r='5.5' fill='#B8101E'/>")
    # a few grains of akshat stuck to the kumkum
    random.seed(4)
    for _ in range(9):
        gx, gy = x + random.uniform(-48, 48), y + random.uniform(-48, 48)
        b.append(f"<ellipse cx='{f(gx)}' cy='{f(gy)}' rx='3.4' ry='1.5' transform='rotate({random.randrange(0, 180)} {f(gx)} {f(gy)})' fill='#FFF8E6' stroke='#D7C7A0' stroke-width='.4'/>")
    return svg(W, H, ''.join(b))

def leaf():       # one mango leaf, pointing up, its stalk at the bottom centre (60x210)
    d = ("<linearGradient id='lf' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#23461A'/><stop offset='.48' stop-color='#4E7F2C'/>"
         "<stop offset='.52' stop-color='#3E6B22'/><stop offset='1' stop-color='#1C3A14'/></linearGradient>")
    outline = "M30 208 C14 170 4 120 8 78 C12 40 24 14 30 2 C36 14 48 40 52 78 C56 120 46 170 30 208 Z"
    b = [f"<path d='{outline}' fill='url(#lf)' stroke='#173010' stroke-width='1'/>",
         "<path d='M30 208 L30 10' stroke='#B9CF7A' stroke-width='1.6' opacity='.8'/>"]
    for i in range(9):
        y = 40 + i * 17
        b.append(f"<path d='M30 {y + 10} Q22 {y + 3} 13 {y - 2} M30 {y + 10} Q38 {y + 3} 47 {y - 2}' fill='none' stroke='#9CB860' stroke-width='.8' opacity='.55'/>")
    b.append("<path d='M18 60 C16 96 18 140 26 176' fill='none' stroke='#86B04E' stroke-width='3' stroke-linecap='round' opacity='.35'/>")
    return svg(60, 210, ''.join(b), d)

def coconut():    # a coconut wrapped in red cloth with a gold zari edge, its husk and tuft showing on top (200x230)
    random.seed(7)
    d = ("<radialGradient id='hk' cx='.4' cy='.3' r='.8'><stop offset='0' stop-color='#B07A44'/><stop offset='.6' stop-color='#7A4A22'/><stop offset='1' stop-color='#4A2A10'/></radialGradient>"
         "<linearGradient id='cl' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#6E0A12'/><stop offset='.35' stop-color='#C3162B'/><stop offset='.5' stop-color='#E0303C'/><stop offset='.75' stop-color='#A50F20'/><stop offset='1' stop-color='#5E0710'/></linearGradient>"
         "<clipPath id='nut'><ellipse cx='100' cy='126' rx='70' ry='92'/></clipPath>")
    b = ["<ellipse cx='100' cy='126' rx='70' ry='92' fill='url(#hk)'/>"]
    for _ in range(46):                                          # husk fibres on the top
        x = random.uniform(48, 152); y = random.uniform(40, 92); L = random.uniform(10, 22); a = random.uniform(-.5, .5) + (x - 100) / 70
        b.append(f"<path d='M{f(x)} {f(y)} l{f(L * math.sin(a))} {f(L * math.cos(a))}' stroke='#3E2208' stroke-width='1' opacity='.55' clip-path='url(#nut)'/>")
    b += ["<path d='M100 36 C96 22 88 14 80 8 M100 36 C100 20 104 10 110 2 M100 36 C106 24 116 18 124 14 M100 36 C94 26 86 24 76 22' fill='none' stroke='#5A3412' stroke-width='3' stroke-linecap='round'/>",
          "<path d='M100 36 C100 24 102 16 106 8' fill='none' stroke='#9A6A36' stroke-width='1.4' stroke-linecap='round'/>"]
    # the red cloth, tied round the nut, gathered at the top just below the husk; its edge a gold zari band
    cloth = "M28 112 C34 96 60 86 100 84 C140 86 166 96 172 112 C178 160 168 204 150 222 L50 222 C32 204 22 160 28 112 Z"
    b.append(f"<path d='{cloth}' fill='url(#cl)'/>")
    for x0 in (52, 74, 100, 126, 148):                           # folds
        b.append(f"<path d='M{x0 + (100 - x0) * .25} 92 C{x0 - 4} 140 {x0 + 4} 180 {x0 + (x0 - 100) * .15} 220' fill='none' stroke='#5E0710' stroke-width='2.2' opacity='.45'/>")
        b.append(f"<path d='M{x0 + (100 - x0) * .25 + 4} 94 C{x0} 140 {x0 + 8} 180 {x0 + (x0 - 100) * .15 + 4} 218' fill='none' stroke='#FF6B70' stroke-width='1' opacity='.3'/>")
    b.append("<path d='M30 110 C40 98 64 90 100 88 C136 90 160 98 170 110' fill='none' stroke='#E9B640' stroke-width='7'/>")
    b.append("<path d='M30 110 C40 98 64 90 100 88 C136 90 160 98 170 110' fill='none' stroke='#8A5A10' stroke-width='7' stroke-dasharray='2 5' opacity='.6'/>")
    for x, y in ((60, 150), (100, 136), (140, 150), (78, 190), (122, 190), (100, 172)):     # gold butis
        b.append(f"<g transform='translate({x} {y})'><circle r='3.6' fill='#E9B640'/><circle r='1.4' fill='#8A5A10'/></g>")
    b.append("<path d='M40 120 C34 150 36 186 48 210' fill='none' stroke='#FF9DA0' stroke-width='5' stroke-linecap='round' opacity='.22'/>")
    return svg(200, 230, ''.join(b), d)

def lota():       # a small copper lota that pours the water (side view, upright; the page tilts it) (160x150)
    d = COPPER
    b = ["<path d='M44 52 C14 66 12 120 40 138 C62 150 98 150 120 138 C148 120 146 66 116 52 Z' fill='url(#cu)'/>",
         "<path d='M50 54 C54 44 54 34 44 24 L116 24 C106 34 106 44 110 54 C96 48 64 48 50 54 Z' fill='url(#cu)'/>",
         "<ellipse cx='80' cy='22' rx='42' ry='9' fill='#E59A62'/><ellipse cx='80' cy='21' rx='34' ry='6' fill='#3A1204'/>",
         "<path d='M40 80 C34 100 38 118 48 128' fill='none' stroke='#FFF1DC' stroke-width='6' stroke-linecap='round' opacity='.35'/>",
         "<path d='M30 96 Q80 110 130 96' fill='none' stroke='#5A1E08' stroke-width='1.6' opacity='.5'/>"]
    return svg(160, 150, ''.join(b), d)

def diya():       # a brass diya on a short stand; the flame is a separate piece so the page can light it (120x110)
    d = ("<linearGradient id='br' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='#7A5016'/><stop offset='.4' stop-color='#F2CF7A'/><stop offset='.6' stop-color='#C9963E'/><stop offset='1' stop-color='#6A4512'/></linearGradient>")
    b = ["<ellipse cx='60' cy='104' rx='34' ry='6' fill='#000' opacity='.3'/>",
         "<path d='M40 104 L80 104 L72 92 L48 92 Z' fill='url(#br)'/>", "<rect x='54' y='70' width='12' height='24' fill='url(#br)'/>",
         "<path d='M14 56 Q60 92 106 56 Q96 50 60 52 Q24 50 14 56 Z' fill='url(#br)'/>",
         "<path d='M98 54 Q112 48 116 40 Q106 54 94 54 Z' fill='#B8862E'/>",
         "<ellipse cx='60' cy='55' rx='44' ry='7' fill='#5A3A0A'/><ellipse cx='60' cy='54' rx='38' ry='4.5' fill='#E7B54A' opacity='.7'/>",
         "<path d='M106 46 l6 -4' stroke='#F5E6C0' stroke-width='3' stroke-linecap='round'/>"]
    return svg(120, 110, ''.join(b), d)

def flame():      # the diya's flame with its glow (60x80)
    d = ("<radialGradient id='fl' cx='.5' cy='.72' r='.6'><stop offset='0' stop-color='#FFF8D6'/><stop offset='.45' stop-color='#FFC23A'/><stop offset='1' stop-color='#E8601C' stop-opacity='0'/></radialGradient>"
         "<radialGradient id='gl' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFB347' stop-opacity='.6'/><stop offset='1' stop-color='#FFB347' stop-opacity='0'/></radialGradient>")
    b = ["<circle cx='30' cy='44' r='30' fill='url(#gl)'/>",
         "<path d='M30 74 C18 60 22 38 30 18 C38 38 42 60 30 74 Z' fill='url(#fl)'/>",
         "<path d='M30 72 C25 64 27 54 30 46 C33 54 35 64 30 72 Z' fill='#FFFDF0' opacity='.85'/>"]
    return svg(60, 80, ''.join(b), d)

def chowki():     # a low wooden chowki with a red cloth over it and a little heap of rice where the pot stands (600x180)
    random.seed(9)
    d = ("<linearGradient id='wd' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#8A4E24'/><stop offset='1' stop-color='#4A2410'/></linearGradient>"
         "<linearGradient id='rc' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#D12A30'/><stop offset='1' stop-color='#8E1018'/></linearGradient>"
         "<radialGradient id='ri' cx='.5' cy='.3' r='.7'><stop offset='0' stop-color='#FFFDF6'/><stop offset='1' stop-color='#E9DFC6'/></radialGradient>"
         "<ellipse id='g' rx='4' ry='1.7' fill='#FFFDF6' stroke='#D4C6A2' stroke-width='.45'/>")
    b = ["<ellipse cx='300' cy='168' rx='290' ry='12' fill='#000' opacity='.28'/>",
         "<rect x='40' y='92' width='26' height='76' rx='3' fill='url(#wd)'/><rect x='534' y='92' width='26' height='76' rx='3' fill='url(#wd)'/>",
         "<path d='M16 40 L584 40 L596 70 L4 70 Z' fill='url(#rc)'/>",                  # the cloth on top
         "<path d='M4 70 L596 70 L590 118 C560 124 540 108 512 118 C484 128 462 110 434 120 C406 130 384 112 356 122 C328 132 300 114 272 124 C244 134 222 116 194 124 C166 132 144 114 116 122 C88 130 66 112 38 120 L10 118 Z' fill='#B0141E'/>",
         "<path d='M10 112 C38 114 66 106 116 116 C166 126 222 110 272 118 C322 126 384 106 434 114 C484 122 540 102 590 112' fill='none' stroke='#E9B640' stroke-width='5'/>",
         "<path d='M4 70 L596 70' stroke='#7A0A12' stroke-width='2' opacity='.6'/>"]
    for i in range(18):                                          # a row of small gold dots on the drape
        x = 30 + i * 32; b.append(f"<circle cx='{x}' cy='92' r='3' fill='#E9B640' opacity='.85'/>")
    b.append("<ellipse cx='300' cy='52' rx='132' ry='22' fill='url(#ri)'/>")   # rice heap under the pot
    pts = []
    while len(pts) < 220:
        a = random.random() * math.tau; r = math.sqrt(random.random())
        pts.append((300 + 128 * r * math.cos(a), 52 + 20 * r * math.sin(a)))
    for x, y in pts:
        b.append(f"<use href='#g' transform='translate({int(x)} {int(y)}) rotate({random.randrange(0, 180, 9)})'/>")
    return svg(600, 180, ''.join(b), d)

def cloth():      # the background: saffron silk with small gold butis, tileable (80x80)
    b = ["<rect width='80' height='80' fill='#C9780E'/>",
         "<path d='M40 26 C34 30 34 38 40 42 C46 38 46 30 40 26 Z' fill='#F5C24A' opacity='.55'/>",
         "<circle cx='40' cy='34' r='1.6' fill='#8A4A06' opacity='.6'/>",
         "<circle cx='0' cy='74' r='2.2' fill='#F5C24A' opacity='.45'/><circle cx='80' cy='74' r='2.2' fill='#F5C24A' opacity='.45'/>",
         "<path d='M0 0 L80 0' stroke='#E39A22' stroke-width='1' opacity='.4'/>"]
    return svg(80, 80, ''.join(b))

def band():       # the border used on the page: a strip of mango leaves on a red-thread line with marigolds (240x36)
    b = ["<path d='M0 8 Q60 14 120 8 Q180 2 240 8' fill='none' stroke='#C8102E' stroke-width='2'/>"]
    for i in range(6):
        x = 20 + i * 40
        b.append(f"<path d='M{x} 9 C{x - 7} 18 {x - 5} 28 {x} 34 C{x + 5} 28 {x + 7} 18 {x} 9 Z' fill='#3E6B22' stroke='#1C3A14' stroke-width='.7'/>")
        b.append(f"<path d='M{x} 10 L{x} 32' stroke='#9CB860' stroke-width='.7'/>")
    for x in (40, 120, 200):
        b.append(f"<circle cx='{x}' cy='9' r='5' fill='#F29A1E' stroke='#B0500E' stroke-width='.6'/><circle cx='{x}' cy='9' r='2' fill='#FBCB4A'/>")
    return svg(240, 36, ''.join(b))

def kalash_whole():   # the finished kalash in one picture, for the page and the cover (400x560: leaves rise above the frame)
    k, l, w, m, sw = kalash(), lip(), water(), mauli(), swastik()
    inner = lambda s: s[s.index('>') + 1: s.rindex('</svg>')]
    lf, cn = leaf(), coconut()
    leaves = ''
    for a in (-70, -46, -22, 22, 46, 70, 0):
        leaves += f"<g transform='translate({CX} {RIM_Y + 100}) rotate({a} 0 -6)'><svg x='-30' y='-210' width='60' height='210' viewBox='0 0 60 210'>{inner(lf)}</svg></g>"
    nut = f"<svg x='{CX - 82}' y='{RIM_Y + 100 - 172}' width='164' height='189' viewBox='0 0 200 230'>{inner(cn)}</svg>"
    # each layer keeps its own defs; ids differ enough between pieces (cu is shared and identical)
    body = (f"<g transform='translate(0 100)'>{inner(k)}{inner(w)}</g>{leaves}{nut}"
            f"<g transform='translate(0 100)'>{inner(l)}{inner(m)}{inner(sw)}</g>")
    return svg(400, 560, body)

for name, fn in [('kalash.svg', kalash), ('lip.svg', lip), ('water.svg', water), ('mauli.svg', mauli), ('swastik.svg', swastik),
                 ('leaf.svg', leaf), ('coconut.svg', coconut), ('lota.svg', lota), ('diya.svg', diya), ('flame.svg', flame),
                 ('chowki.svg', chowki), ('cloth.svg', cloth), ('band.svg', band), ('kalash-whole.svg', kalash_whole)]:
    save(name, fn())
