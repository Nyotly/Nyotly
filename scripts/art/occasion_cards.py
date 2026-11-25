"""Original NYOTLY occasion invitation artworks for the homepage Floating Invitation Gallery.
Five portrait invitations (600×880 SVG) with their own personality. Names are fictional samples.
Render: python3 scripts/art/occasion_cards.py <outdir>  → <outdir>/<name>.html (rendered by render-cards.cjs)."""
import base64, pathlib, sys, math, random

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else '.')
OUT.mkdir(parents=True, exist_ok=True)
W, H = 600, 880
FONTS = 'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400&family=Pinyon+Script&family=Great+Vibes&family=Tiro+Devanagari+Hindi&family=Manrope:wght@600;700&family=Fredoka:wght@500;600&display=block'

def data_uri(path, mime):
    return f'data:{mime};base64,' + base64.b64encode((ROOT / path).read_bytes()).decode()

FL_L = data_uri('public/img/home/florals-left.svg', 'image/svg+xml')
FL_R = data_uri('public/img/home/florals-right.svg', 'image/svg+xml')
LEAVES = data_uri('public/img/home/corner.svg', 'image/svg+xml')
SEAL = data_uri('public/seal.webp', 'image/webp')
ROSE = (ROOT / 'public/engine/templates/royal-burgundy-wedding-001/assets/rose-ornament.svg').read_text()
ROSE_INNER = ROSE[ROSE.index('>') + 1:ROSE.rindex('</svg>')]

def rose(x, y, w, color):
    s = w / 300
    return f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="{color}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" color="{color}">{ROSE_INNER}</g>'

def cusped_arch(x, y, w, h, stroke, sw=1.6, fill='none'):
    cx = x + w / 2
    return (f'<path d="M{x} {y+h} V{y+h*0.36} C{x} {y+h*0.18} {x+w*0.2} {y+h*0.1} {x+w*0.34} {y+h*0.07} '
            f'C{x+w*0.42} {y+h*0.055} {cx-8} {y+h*0.03} {cx} {y} C{cx+8} {y+h*0.03} {x+w*0.58} {y+h*0.055} {x+w*0.66} {y+h*0.07} '
            f'C{x+w*0.8} {y+h*0.1} {x+w} {y+h*0.18} {x+w} {y+h*0.36} V{y+h}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')

def text(x, y, s, size, family, color, weight=400, style='normal', anchor='middle', ls=0, extra=''):
    return f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" font-style="{style}" fill="{color}" text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{s}</text>'

def frame(color, inset=18, r=22):
    return (f'<rect x="{inset}" y="{inset}" width="{W-2*inset}" height="{H-2*inset}" rx="{r}" fill="none" stroke="{color}" stroke-width="1.4"/>'
            f'<rect x="{inset+8}" y="{inset+8}" width="{W-2*inset-16}" height="{H-2*inset-16}" rx="{r-6}" fill="none" stroke="{color}" stroke-width=".7" opacity=".6"/>')

SERIF = "'Cormorant Garamond', serif"; SCRIPT = "'Pinyon Script', cursive"; VIBES = "'Great Vibes', cursive"; UI = "Manrope, sans-serif"; DEV = "'Tiro Devanagari Hindi', serif"; ROUND = "Fredoka, sans-serif"

# ───────────── 1. Wedding — Royal Burgundy ─────────────
def wedding():
    damask = ''.join(f'<path transform="translate({x} {y})" d="M0 -14c7 6 7 16 0 22-7-6-7-16 0-22zM0 8c-9 0-15 5-18 11 9 1 15-4 18-11zM0 8c9 0 15 5 18 11-9 1-15-4-18-11z" fill="none" stroke="#E4C98E" stroke-opacity=".08" stroke-width="1.2"/>'
                     for y in range(30, H, 70) for x in range((y // 70 % 2) * 35 + 20, W, 70))
    palace = ('<g fill="url(#gold)" opacity=".95" transform="translate(0 56)">'
              '<rect x="150" y="690" width="300" height="70"/><rect x="132" y="755" width="336" height="10"/>'
              '<path d="M240 690 C240 640 360 640 360 690Z"/><rect x="297" y="604" width="6" height="34"/><circle cx="300" cy="600" r="6"/>'
              '<path d="M172 690 C172 662 212 662 212 690Z M388 690 C388 662 428 662 428 690Z"/>'
              + ''.join(f'<path d="M{x} 760 V722 C{x} 708 {x+18} 708 {x+18} 722 V760Z" fill="#650D25" opacity=".55"/>' for x in range(160, 440, 30)) +
              '</g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<radialGradient id="bg" cx=".5" cy=".38" r=".75"><stop offset="0" stop-color="#9A2340"/><stop offset=".55" stop-color="#650D25"/><stop offset="1" stop-color="#36050F"/></radialGradient>
<linearGradient id="gold" x1="0" x2="1" y1="0" y2="1"><stop offset="0" stop-color="#F6DFA4"/><stop offset=".45" stop-color="#C99A48"/><stop offset="1" stop-color="#8C6424"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".45" r=".5"><stop offset="0" stop-color="#FFE7B0" stop-opacity=".35"/><stop offset="1" stop-color="#FFE7B0" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>{damask}
<ellipse cx="300" cy="360" rx="300" ry="330" fill="url(#glow)"/>
{frame('#C99A48')}
{cusped_arch(96, 150, 408, 640, 'url(#gold)', 2)}
{cusped_arch(110, 172, 380, 618, '#E4C98E', .8)}
{rose(195, 196, 210, '#E4C98E')}
{text(300, 318, 'The Wedding of', 30, SERIF, '#F3DDA6', style='italic')}
{text(300, 404, 'Amit', 88, SCRIPT, '#FBEBC4')}
{text(300, 452, '&amp;', 34, SERIF, '#C99A48', style='italic')}
{text(300, 530, 'Janaki', 88, SCRIPT, '#FBEBC4')}
<path d="M220 566h62M318 566h62" stroke="#C99A48" stroke-width="1"/><path d="M300 558l7 8-7 8-7-8z" fill="#C99A48"/>
{text(300, 606, 'SATURDAY · 20 FEBRUARY 2027', 15, UI, '#E4C98E', 700, ls=3)}
{text(300, 634, 'JAIPUR', 13, UI, '#C99A48', 700, ls=5)}
{palace}
<image href="{FL_L}" x="-30" y="610" width="270" height="270"/>
<image href="{FL_R}" x="360" y="610" width="270" height="270"/>
<image href="{SEAL}" x="262" y="40" width="76" height="76" style="filter:saturate(.9)"/>
</svg>'''

# ───────────── 2. Birthday — Midnight party ─────────────
def birthday():
    random.seed(7)
    bulbs = ''
    for k, (y0, sag) in enumerate([(70, 60), (120, 50)]):
        pts = [(x, y0 + sag * math.sin(math.pi * x / W)) for x in range(-10, W + 20, 40)]
        bulbs += f'<path d="M{" L".join(f"{x:.0f} {y:.0f}" for x, y in pts)}" stroke="#2B1840" stroke-width="1.6" fill="none"/>'
        for i, (x, y) in enumerate(pts[1:-1]):
            c = ['#FFD36E', '#FF8FB1', '#9DE0FF', '#FFF1C9'][(i + k) % 4]
            bulbs += f'<circle cx="{x}" cy="{y+9}" r="14" fill="{c}" opacity=".18"/><ellipse cx="{x}" cy="{y+9}" rx="5" ry="7" fill="{c}"/>'
    confetti = ''.join(f'<rect x="{random.randint(30,570)}" y="{random.randint(180,820)}" width="{random.choice([6,8,10])}" height="4" rx="2" fill="{random.choice(["#FFD36E","#FF8FB1","#C9A7FF","#7EE0C3","#FFFFFF"])}" opacity=".85" transform="rotate({random.randint(0,180)} {random.randint(30,570)} {random.randint(180,820)})"/>' for _ in range(55))
    def balloon(x, y, c1, c2, s=1):
        return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 70 C-8 110 14 140 0 190" stroke="#E9D7FF" stroke-opacity=".7" stroke-width="1.4" fill="none"/>'
                f'<ellipse cx="0" cy="0" rx="44" ry="54" fill="url(#{c1})"/><ellipse cx="-14" cy="-20" rx="10" ry="16" fill="#fff" opacity=".35"/>'
                f'<path d="M-6 52 L6 52 L0 62Z" fill="{c2}"/></g>')
    cake = ('<g transform="translate(300 640)">'
            '<ellipse cx="0" cy="118" rx="150" ry="14" fill="#000" opacity=".25"/>'
            '<rect x="-140" y="40" width="280" height="76" rx="12" fill="#FFF3F7"/><path d="M-140 58c25 18 45 18 70 0s45-18 70 0 45 18 70 0 45-18 70 0v-8h-280z" fill="#FF8FB1"/>'
            '<rect x="-100" y="-30" width="200" height="74" rx="12" fill="#FFF9EE"/><path d="M-100 -12c20 14 35 14 50 0s30-14 50 0 30 14 50 0 30-14 50 0v-8h-200z" fill="#C9A7FF"/>'
            '<rect x="-150" y="112" width="300" height="10" rx="5" fill="url(#gold)"/>'
            + ''.join(f'<rect x="{x-5}" y="-78" width="10" height="48" rx="3" fill="{c}"/><ellipse cx="{x}" cy="-90" rx="10" ry="16" fill="#FFD36E" opacity=".35"/><path d="M{x} -100 C{x+7} -90 {x+5} -82 {x} -80 C{x-5} -82 {x-7} -90 {x} -100Z" fill="#FFE08A"/>'
                      for x, c in [(-50, '#FF8FB1'), (0, '#9DE0FF'), (50, '#FFD36E')]) +
            '</g>')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B0F33"/><stop offset=".55" stop-color="#3A1650"/><stop offset="1" stop-color="#5A1D4F"/></linearGradient>
<radialGradient id="glow" cx=".5" cy=".72" r=".5"><stop offset="0" stop-color="#FFB86B" stop-opacity=".45"/><stop offset="1" stop-color="#FFB86B" stop-opacity="0"/></radialGradient>
<radialGradient id="b1" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFD9A0"/><stop offset=".6" stop-color="#E7A93E"/><stop offset="1" stop-color="#A86F16"/></radialGradient>
<radialGradient id="b2" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#FFC4D8"/><stop offset=".6" stop-color="#F0709A"/><stop offset="1" stop-color="#A8325C"/></radialGradient>
<radialGradient id="b3" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#E7DAFF"/><stop offset=".6" stop-color="#A784F0"/><stop offset="1" stop-color="#6440B0"/></radialGradient>
<linearGradient id="gold" x1="0" x2="1"><stop offset="0" stop-color="#F6DFA4"/><stop offset=".5" stop-color="#C99A48"/><stop offset="1" stop-color="#8C6424"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<ellipse cx="300" cy="640" rx="320" ry="260" fill="url(#glow)"/>
{bulbs}{confetti}
{balloon(86, 300, 'b1', '#A86F16')}{balloon(520, 270, 'b2', '#A8325C', .95)}{balloon(470, 380, 'b3', '#6440B0', .7)}
{frame('#E7C27A')}
{text(300, 232, "YOU'RE INVITED TO", 15, UI, '#F6E3B8', 700, ls=5)}
{text(300, 318, 'Myra', 104, VIBES, '#FFE2B0')}
{text(300, 384, 'turns five!', 44, SERIF, '#FFD6E5', 500, style='italic')}
<path d="M210 416h180" stroke="#E7C27A" stroke-width="1"/>
{text(300, 450, 'SATURDAY · 14 MARCH · 4 PM', 14, UI, '#F6E3B8', 700, ls=3)}
{cake}
</svg>'''

# ───────────── 3. Housewarming — Griha Pravesh ─────────────
def housewarming():
    toran = ''
    for i, x in enumerate(range(20, W, 26)):
        y = 40 + 14 * math.sin(i * .9)
        toran += f'<path d="M{x} 26 Q{x+6} {y+40} {x} {y+70}" stroke="#3F7A3A" stroke-width="2" fill="none"/>' if i % 2 else ''
        toran += f'<path d="M{x} 30 C{x-10} 50 {x-6} 78 {x} 92 C{x+6} 78 {x+10} 50 {x} 30Z" fill="{["#4E8A3E","#3F7A3A","#5E9A48"][i%3]}"/>' if i % 3 == 0 else ''
    marigolds = ''.join(f'<circle cx="{x}" cy="{26 + 6*math.sin(x/30)}" r="12" fill="{["#F0A12B","#E07A2E","#F4B740"][(x//26)%3]}"/><circle cx="{x}" cy="{26 + 6*math.sin(x/30)}" r="5" fill="#B5531A"/>' for x in range(14, W, 26))
    hang = ''.join(f'<g>{"".join(f"<circle cx={chr(34)}{x}{chr(34)} cy={chr(34)}{40+k*16}{chr(34)} r={chr(34)}8{chr(34)} fill={chr(34)}{c}{chr(34)}/>" for k, c in enumerate(["#F4B740","#E07A2E","#F0A12B","#E07A2E","#F4B740","#E07A2E"]))}</g>' for x in (44, 556))
    rangoli = ''.join(f'<path transform="rotate({a} 300 820)" d="M300 820 C288 790 288 770 300 752 C312 770 312 790 300 820Z" fill="{["#E07A2E","#C2185B","#F4B740","#2E7D6B"][i%4]}" opacity=".9"/>' for i, a in enumerate(range(0, 360, 30)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFF8EC"/><stop offset="1" stop-color="#F6E6CC"/></linearGradient>
<linearGradient id="door" x1="0" x2="1"><stop offset="0" stop-color="#8A4B22"/><stop offset=".5" stop-color="#A9612E"/><stop offset="1" stop-color="#7A3F1A"/></linearGradient>
<radialGradient id="light" cx=".5" cy=".7" r=".6"><stop offset="0" stop-color="#FFF3C9"/><stop offset=".6" stop-color="#FFD98A"/><stop offset="1" stop-color="#F0A12B"/></radialGradient>
<linearGradient id="brass" x1="0" x2="1"><stop offset="0" stop-color="#9C6E2A"/><stop offset=".45" stop-color="#F3D27A"/><stop offset="1" stop-color="#8A5E20"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<g opacity=".08" stroke="#9C6E2A" fill="none">{''.join(f'<circle cx="{x}" cy="{y}" r="22"/>' for x in range(0, W+60, 60) for y in range(120, H, 60))}</g>
{frame('#C99A48')}
<g transform="translate(0 74)"><!-- carved doorway -->
<path d="M150 860 V430 C150 330 220 270 300 250 C380 270 450 330 450 430 V860Z" fill="#EAD3AE" stroke="#B7894A" stroke-width="3"/>
<path d="M176 860 V440 C176 350 236 298 300 280 C364 298 424 350 424 440 V860Z" fill="url(#light)"/>
<path d="M176 860 V440 C176 350 236 298 300 280 V860Z" fill="url(#door)" transform="skewY(-2) translate(-10 6)" opacity=".95"/>
<g stroke="#C99A48" stroke-width="1.6" fill="none" opacity=".8"><rect x="196" y="470" width="70" height="120" rx="6"/><rect x="196" y="610" width="70" height="120" rx="6"/></g>
<circle cx="276" cy="640" r="6" fill="url(#brass)"/>
</g>
{marigolds}{toran}{hang}
{text(300, 168, 'GRIHA PRAVESH', 15, UI, '#A9612E', 700, ls=6)}
{text(300, 228, 'Welcome Home', 66, VIBES, '#7A2E12')}
<!-- kalash -->
<g transform="translate(470 700)"><path d="M-34 0 C-50 30 -46 70 0 80 C46 70 50 30 34 0Z" fill="url(#brass)"/><rect x="-26" y="-10" width="52" height="14" rx="4" fill="url(#brass)"/>
<path d="M-6 -10 C-30 -30 -40 -50 -30 -64 M6 -10 C30 -30 40 -50 30 -64 M0 -10 V-60" stroke="#3F7A3A" stroke-width="6" stroke-linecap="round"/><ellipse cx="0" cy="-40" rx="20" ry="22" fill="#8A5A2B"/>
<path d="M-24 30h48" stroke="#B3263E" stroke-width="4"/></g>
<g transform="translate(130 760)"><path d="M-14 0 h28 l-4 16 h-20z" fill="url(#brass)"/><path d="M0 -4 C6 -14 4 -22 0 -26 C-4 -22 -6 -14 0 -4Z" fill="#FFB648"/></g>
{rangoli}<circle cx="300" cy="820" r="10" fill="#FFF3C9"/>
{text(300, 272, 'The Sharma Family', 26, SERIF, '#6A2C05', 600)}
{text(300, 300, 'invites you to bless their new home', 19, SERIF, '#6A2C05', style='italic')}
</svg>'''

# ───────────── 4. Puja — Saffron mandala ─────────────
def puja():
    petals = ''.join(f'<path transform="rotate({a} 300 470)" d="M300 470 C286 420 286 386 300 356 C314 386 314 420 300 470Z" fill="none" stroke="#F3D27A" stroke-width="1.2" opacity=".55"/>' for a in range(0, 360, 20))
    rings = ''.join(f'<circle cx="300" cy="470" r="{r}" fill="none" stroke="#F3D27A" stroke-width="{w}" opacity="{o}" stroke-dasharray="{d}"/>' for r, w, o, d in [(150, 1.4, .6, ''), (170, .8, .45, '2 6'), (196, 1.2, .35, ''), (226, .8, .3, '1 8')])
    bells = ''.join(f'<g transform="translate({x} 0)"><path d="M0 0 V{L}" stroke="#E4C98E" stroke-width="1.4"/><path d="M-14 {L+30} C-14 {L+8} -8 {L} 0 {L} C8 {L} 14 {L+8} 14 {L+30}Z" fill="url(#brass)"/><circle cx="0" cy="{L+34}" r="4" fill="url(#brass)"/></g>' for x, L in [(120, 120), (480, 120), (70, 80), (530, 80)])
    garland = ''.join(f'<circle cx="{40 + 8*math.sin(k)}" cy="{180 + k*22}" r="10" fill="{["#F0A12B","#E07A2E","#F4B740"][k%3]}"/><circle cx="{560 - 8*math.sin(k)}" cy="{180 + k*22}" r="10" fill="{["#F0A12B","#E07A2E","#F4B740"][k%3]}"/>' for k in range(26))
    lotus = '<g transform="translate(300 790)">' + ''.join(f'<path transform="rotate({a})" d="M0 0 C-18 -26 -14 -56 0 -70 C14 -56 18 -26 0 0Z" fill="{c}"/>' for a, c in [(-60, '#F29BB2'), (60, '#F29BB2'), (-30, '#F7B9C9'), (30, '#F7B9C9'), (0, '#FCD3DE')]) + '</g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<radialGradient id="bg" cx=".5" cy=".5" r=".8"><stop offset="0" stop-color="#E86A1E"/><stop offset=".5" stop-color="#B8380F"/><stop offset="1" stop-color="#5E1208"/></radialGradient>
<radialGradient id="flame" cx=".5" cy=".6" r=".5"><stop offset="0" stop-color="#FFF6C9"/><stop offset=".5" stop-color="#FFC04D" stop-opacity=".7"/><stop offset="1" stop-color="#FF8A1E" stop-opacity="0"/></radialGradient>
<linearGradient id="brass" x1="0" x2="1"><stop offset="0" stop-color="#9C6E2A"/><stop offset=".45" stop-color="#F8DC8C"/><stop offset="1" stop-color="#8A5E20"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
{rings}{petals}
<circle cx="300" cy="470" r="130" fill="url(#flame)" opacity=".75"/>
{bells}{garland}
{frame('#F3D27A')}
{text(300, 196, '॥ शुभ ॥', 30, DEV, '#FFE7A8')}
{text(300, 262, 'Satyanarayan Puja', 52, SERIF, '#FFF1D0', 600, style='italic')}
{text(300, 298, 'AT THE GUPTA RESIDENCE', 14, UI, '#FFDDA0', 700, ls=4)}
<!-- diya -->
<g transform="translate(300 520)"><path d="M0 -96 C26 -66 22 -34 0 -22 C-22 -34 -26 -66 0 -96Z" fill="#FFE27A"/><path d="M0 -76 C12 -60 10 -42 0 -34 C-10 -42 -12 -60 0 -76Z" fill="#FFF9DC"/>
<path d="M-90 -14 C-70 30 70 30 90 -14 C60 -6 -60 -6 -90 -14Z" fill="url(#brass)"/><path d="M-90 -14 C-60 -26 60 -26 90 -14 C60 -6 -60 -6 -90 -14Z" fill="#6E3A0E"/>
<path d="M-30 24 L30 24 L22 60 L-22 60Z" fill="url(#brass)"/><ellipse cx="0" cy="62" rx="46" ry="8" fill="url(#brass)"/></g>
{lotus}
{text(300, 684, 'SUNDAY · 22 MARCH · 10 AM', 14, UI, '#FFE7A8', 700, ls=3)}
</svg>'''

# ───────────── 5. Baby — Moonlit naming ceremony ─────────────
def baby():
    random.seed(3)
    stars = ''.join(f'<path transform="translate({random.randint(40,560)} {random.randint(40,500)}) scale({random.choice([.5,.7,1])})" d="M0 -10 L2.6 -3 L10 -3 L4 1.6 L6.4 9 L0 4.6 L-6.4 9 L-4 1.6 L-10 -3 L-2.6 -3Z" fill="#FFFFFF" opacity="{random.choice([.5,.7,.9])}"/>' for _ in range(26))
    mobile = ('<g transform="translate(300 70)"><path d="M-150 60 Q0 30 150 60" stroke="#C9B6E8" stroke-width="2" fill="none"/><path d="M0 -60 V40" stroke="#C9B6E8" stroke-width="1.6"/>'
              + ''.join(f'<path d="M{x} {y} V{y+L}" stroke="#C9B6E8" stroke-width="1.2"/>' + (f'<path transform="translate({x} {y+L+12})" d="M0 -12 L3.5 -4 L12 -4 L5 2 L8 11 L0 5.5 L-8 11 L-5 2 L-12 -4 L-3.5 -4Z" fill="{c}"/>' if k % 2 == 0 else f'<path transform="translate({x} {y+L+10})" d="M0 10 C-14 0 -12 -12 -4 -12 C0 -12 0 -8 0 -6 C0 -8 0 -12 4 -12 C12 -12 14 0 0 10Z" fill="{c}"/>')
                        for k, (x, y, L, c) in enumerate([(-120, 54, 50, '#FFD98A'), (-60, 44, 80, '#F7B9C9'), (0, 40, 60, '#BFE3F5'), (60, 44, 84, '#F7B9C9'), (120, 54, 46, '#FFD98A')])) + '</g>')
    elephant = ('<g transform="translate(150 700)"><ellipse cx="0" cy="0" rx="70" ry="50" fill="#C8D3EA"/><circle cx="60" cy="-24" r="38" fill="#C8D3EA"/>'
                '<path d="M86 -6 C110 10 104 46 84 52" stroke="#C8D3EA" stroke-width="16" stroke-linecap="round" fill="none"/><ellipse cx="44" cy="-26" rx="22" ry="28" fill="#F7C9D6"/>'
                '<circle cx="72" cy="-32" r="4" fill="#4A4F6A"/><rect x="-50" y="30" width="22" height="34" rx="8" fill="#C8D3EA"/><rect x="20" y="30" width="22" height="34" rx="8" fill="#C8D3EA"/></g>')
    cloud = lambda x, y, s: f'<g transform="translate({x} {y}) scale({s})" fill="#FFFFFF" opacity=".9"><circle cx="0" cy="0" r="30"/><circle cx="32" cy="-12" r="38"/><circle cx="70" cy="0" r="30"/><rect x="0" y="0" width="70" height="30"/></g>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#BFD6F2"/><stop offset=".55" stop-color="#E7DDF5"/><stop offset="1" stop-color="#FCE4EC"/></linearGradient>
<radialGradient id="moon" cx=".4" cy=".4" r=".7"><stop offset="0" stop-color="#FFF8DC"/><stop offset="1" stop-color="#FFE3A3"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg)"/>{stars}
<g transform="translate(430 250)"><circle r="78" fill="url(#moon)"/><circle cx="34" cy="-20" r="70" fill="#CFDDF3"/></g>
{mobile}
{cloud(60, 600, 1.1)}{cloud(400, 640, 1.3)}
<path d="M0 760 C150 720 450 720 600 760 V880 H0Z" fill="#FFFFFF" opacity=".7"/>
{elephant}
{frame('#D7B07A')}
{text(300, 362, 'WELCOME, LITTLE ONE', 15, UI, '#6E6A9A', 700, ls=5)}
{text(300, 440, 'Baby Aanya', 76, VIBES, '#C2557A')}
{text(300, 494, 'Naming ceremony', 34, SERIF, '#4F4B78', 500, style='italic')}
<path d="M220 520h160" stroke="#D7B07A" stroke-width="1"/>
{text(300, 556, 'SUNDAY · 5 APRIL · 11 AM', 14, UI, '#6E6A9A', 700, ls=3)}
</svg>'''

for name, fn in [('wedding', wedding), ('birthday', birthday), ('housewarming', housewarming), ('puja', puja), ('baby', baby)]:
    svg = fn()
    (OUT / f'{name}.html').write_text(f'<!doctype html><html><head><link rel="stylesheet" href="{FONTS}"><style>html,body{{margin:0;background:transparent}}svg{{display:block}}</style></head><body>{svg}</body></html>')
print('written', OUT)
