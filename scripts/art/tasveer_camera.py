"""Tasveer (tasveer-birthday-001): original artwork for a birthday invitation built on an instant camera that prints the
birthday photo. A generic, rounded instant camera in mint and cream (no real brand or model), drawn from scratch for
NYOTLY, and an illustrated party "photo" for the print. Writes SVGs to public/engine/templates/tasveer-birthday-001/assets/.

The opening's backdrop, camera and flash are full-stage pictures (400 x 600). The camera's body is at x 80..320, y 150..362 with the
print slot on its top edge at x 120..280; the flash window is at 104..156, 180..214."""
import math, os, random
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'public', 'engine', 'templates', 'tasveer-birthday-001', 'assets')
os.makedirs(OUT, exist_ok=True)
f = lambda v: f'{v:.1f}'.rstrip('0').rstrip('.')
def svg(w, h, body, defs=''):
    return f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'><defs>{defs}</defs>{body}</svg>"
def stage(body, defs=''):
    return svg(400, 600, body, defs)
def save(name, s):
    open(os.path.join(OUT, name), 'w').write(s); print(name, len(s))

CORAL, MINT, BUTTER, PEACH, INK, CREAM, LILAC = '#FF6F59', '#7ED6C1', '#FFD36E', '#FFD9C7', '#2B2B3A', '#FFF8F1', '#B9A6F2'

def backdrop():   # the peach backdrop with confetti and a table edge
    d = ("<linearGradient id='bg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFE6DA'/><stop offset='1' stop-color='#FFCDB8'/></linearGradient>"
         "<linearGradient id='tb' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#F7B9A0'/><stop offset='1' stop-color='#EFA285'/></linearGradient>")
    rnd = random.Random(14)
    o = ["<rect width='400' height='600' fill='url(#bg)'/>"]
    for _ in range(46):
        x, y = rnd.uniform(0, 400), rnd.uniform(0, 470)
        c = rnd.choice([CORAL, MINT, BUTTER, LILAC, '#FFFFFF'])
        if rnd.random() < .5:
            o.append(f"<rect x='{f(x)}' y='{f(y)}' width='7' height='3.4' rx='1.4' fill='{c}' transform='rotate({rnd.randint(0, 180)} {f(x)} {f(y)})' opacity='.85'/>")
        else:
            o.append(f"<circle cx='{f(x)}' cy='{f(y)}' r='{f(rnd.uniform(2, 3.6))}' fill='{c}' opacity='.8'/>")
    o.append("<rect x='0' y='470' width='400' height='130' fill='url(#tb)'/><path d='M0 470 H400' stroke='#FFFFFF' stroke-width='2' opacity='.6'/>")
    return o, d

def camera_parts():
    d = ("<linearGradient id='cb' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFFBF5'/><stop offset='1' stop-color='#F1E6D8'/></linearGradient>"
         "<linearGradient id='ct' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#9AE3D1'/><stop offset='1' stop-color='#6CC7B1'/></linearGradient>"
         "<radialGradient id='ln' cx='.42' cy='.38' r='.6'><stop offset='0' stop-color='#5B6B8C'/><stop offset='.5' stop-color='#2B3350'/><stop offset='1' stop-color='#12162A'/></radialGradient>"
         "<linearGradient id='fw' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#E8EEF2'/><stop offset='1' stop-color='#B9C4CC'/></linearGradient>")
    o = ["<ellipse cx='200' cy='372' rx='132' ry='12' fill='#B5664A' opacity='.3'/>",
         "<rect x='80' y='150' width='240' height='212' rx='34' fill='url(#cb)'/>",
         "<path d='M80 196 V184 Q80 150 114 150 H286 Q320 150 320 184 V196Z' fill='url(#ct)'/>",
         "<rect x='120' y='147' width='160' height='7' rx='3.5' fill='#2B2B3A'/>",                                  # the print slot
         "<rect x='104' y='180' width='52' height='34' rx='8' fill='url(#fw)'/><path d='M110 190 h40 M110 198 h40 M110 206 h40' stroke='#FFFFFF' stroke-width='1.4' opacity='.8'/>",   # flash window
         "<rect x='250' y='176' width='40' height='26' rx='7' fill='#2B2B3A'/><rect x='256' y='181' width='14' height='9' rx='3' fill='#4A5576'/>",   # viewfinder
         "<circle cx='292' cy='140' r='11' fill='" + CORAL + "'/><rect x='282' y='138' width='20' height='12' fill='" + CORAL + "'/><circle cx='292' cy='137' r='8' fill='#FF8C7A'/>",   # shutter button
         "<circle cx='200' cy='266' r='70' fill='#E9DDCB'/><circle cx='200' cy='266' r='60' fill='#2B2B3A'/><circle cx='200' cy='266' r='50' fill='url(#ln)'/>",
         "<circle cx='200' cy='266' r='34' fill='none' stroke='#5B6B8C' stroke-width='1.4' opacity='.7'/><ellipse cx='184' cy='248' rx='12' ry='8' fill='#FFFFFF' opacity='.35'/><circle cx='214' cy='282' r='4' fill='#FFFFFF' opacity='.25'/>",
         "<rect x='80' y='322' width='240' height='40' rx='0' fill='" + CORAL + "' opacity='.0'/>",
         "<path d='M96 336 h208' stroke='#E6D7C4' stroke-width='2'/>",
         "<circle cx='112' cy='300' r='5' fill='" + BUTTER + "'/><circle cx='112' cy='318' r='5' fill='" + MINT + "'/><circle cx='112' cy='282' r='5' fill='" + CORAL + "'/>"]
    # a little paper party hat on the camera, at a jaunty angle
    o.append("<g transform='rotate(14 316 118)'><path d='M296 140 L316 72 L336 140Z' fill='" + LILAC + "'/><path d='M302 120 L330 120 M306 104 L326 104 M311 88 L321 88' stroke='#FFFFFF' stroke-width='4' opacity='.8'/>"
             "<circle cx='316' cy='70' r='7' fill='" + BUTTER + "'/><path d='M294 140 Q316 146 338 140' stroke='#9C86DC' stroke-width='3' fill='none'/></g>")
    return o, d

def scene():   # the backdrop alone: the print rises between it and the camera
    bo, bd = backdrop()
    return stage(''.join(bo), bd)

def body():   # the camera at its place on the stage
    co, cd = camera_parts()
    return stage(''.join(co), cd)

def flash():   # the flash firing: the window lit and a burst of light
    d = "<radialGradient id='fl' cx='.5' cy='.5' r='.5'><stop offset='0' stop-color='#FFFFFF' stop-opacity='.95'/><stop offset='.35' stop-color='#FFF6D8' stop-opacity='.6'/><stop offset='1' stop-color='#FFF6D8' stop-opacity='0'/></radialGradient>"
    rays = ''.join(f"<path d='M130 197 L{f(130 + 120 * math.cos(a))} {f(197 + 120 * math.sin(a))}' stroke='#FFFFFF' stroke-width='3' stroke-linecap='round' opacity='.7'/>" for a in [i * math.pi / 6 for i in range(12)])
    return stage(f"<circle cx='130' cy='197' r='140' fill='url(#fl)'/>{rays}<rect x='104' y='180' width='52' height='34' rx='8' fill='#FFFFFF'/>", d)

def photo():   # the party photo printed by the camera (300 x 300): balloons, a cake with candles, bunting, a warm room
    d = ("<linearGradient id='wl' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#FFE3C9'/><stop offset='1' stop-color='#FFC9A8'/></linearGradient>"
         "<radialGradient id='lt' cx='.5' cy='.62' r='.55'><stop offset='0' stop-color='#FFF1C2' stop-opacity='.75'/><stop offset='1' stop-color='#FFF1C2' stop-opacity='0'/></radialGradient>")
    o = ["<rect width='300' height='300' fill='url(#wl)'/>", "<rect width='300' height='300' fill='url(#lt)'/>"]
    # bunting
    o.append("<path d='M0 28 Q150 70 300 28' stroke='#C98A6A' stroke-width='1.4' fill='none'/>")
    for i in range(11):
        t = (i + .5) / 11; x = 300 * t; y = (1 - t) ** 2 * 28 + 2 * (1 - t) * t * 70 + t ** 2 * 28
        o.append(f"<path d='M{f(x - 10)} {f(y - 2)} L{f(x + 10)} {f(y - 2)} L{f(x)} {f(y + 18)}Z' fill='{[CORAL, MINT, BUTTER, LILAC][i % 4]}'/>")
    # balloons on the left and right with strings
    for cx, cy, c in [(52, 112, CORAL), (84, 88, BUTTER), (70, 146, LILAC), (250, 104, MINT), (222, 132, CORAL), (262, 150, BUTTER)]:
        o.append(f"<path d='M{cx} {cy + 26} Q{cx + 6} {cy + 70} {cx - 4} {cy + 120}' stroke='#B07A60' stroke-width='1' fill='none'/>"
                 f"<ellipse cx='{cx}' cy='{cy}' rx='21' ry='25' fill='{c}'/><path d='M{cx - 4} {cy + 25} l4 6 l4 -6z' fill='{c}'/><ellipse cx='{cx - 7}' cy='{cy - 9}' rx='5' ry='8' fill='#FFFFFF' opacity='.45'/>")
    # the table and the cake with candles
    o.append("<rect x='0' y='232' width='300' height='68' fill='#E58E72'/><path d='M0 232 H300' stroke='#FFFFFF' stroke-width='2' opacity='.5'/>")
    o.append("<ellipse cx='150' cy='234' rx='70' ry='9' fill='#FFFFFF'/><rect x='94' y='186' width='112' height='46' rx='8' fill='#FFF8F1'/>"
             "<path d='M94 196 Q108 208 122 196 Q136 208 150 196 Q164 208 178 196 Q192 208 206 196 V190 H94Z' fill='" + CORAL + "'/>"
             "<rect x='108' y='150' width='84' height='38' rx='7' fill='#FFF8F1'/><path d='M108 160 Q122 170 136 160 Q150 170 164 160 Q178 170 192 160 V154 H108Z' fill='" + MINT + "'/>")
    for i, x in enumerate((122, 140, 158, 176)):
        o.append(f"<rect x='{x - 2.5}' y='126' width='5' height='24' rx='2' fill='{[BUTTER, LILAC, CORAL, MINT][i]}'/><path d='M{x} 112 Q{x + 6} 120 {x} 126 Q{x - 6} 120 {x} 112Z' fill='#FFB13B'/><circle cx='{x}' cy='121' r='2' fill='#FFF6D8'/>")
    for x, y, c in [(40, 252, BUTTER), (262, 258, MINT), (226, 280, LILAC), (70, 282, CORAL)]:
        o.append(f"<circle cx='{x}' cy='{y}' r='4' fill='{c}'/>")
    return svg(300, 300, ''.join(o), d)

def band():   # page divider: a strip of three tiny instant prints (240 x 30)
    o = []
    for i, (x, rot, c) in enumerate([(60, -6, CORAL), (120, 3, MINT), (180, -2, BUTTER)]):
        o.append(f"<g transform='rotate({rot} {x} 15)'><rect x='{x - 16}' y='1' width='32' height='28' rx='2' fill='#FFFFFF' stroke='#E8D9CC'/><rect x='{x - 13}' y='4' width='26' height='18' fill='{c}'/></g>")
    return svg(240, 30, ''.join(o))

def camera_icon():   # the camera alone for the cover and the closing (240 x 200)
    co, cd = camera_parts()
    inner = ''.join(co)
    return svg(240, 200, f"<g transform='translate(-80 -60)'>{inner}</g>", cd)

save('scene.svg', scene()); save('body.svg', body()); save('flash.svg', flash()); save('photo.svg', photo()); save('band.svg', band()); save('camera.svg', camera_icon())
