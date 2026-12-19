#!/usr/bin/env python3
"""Christmas and New Year's Eve occasion circles, drawn for NYOTLY in the style of the owner's ivory watercolour set:
soft sage leaves, blush pink, brushed gold, thin warm outlines. Each icon is drawn on a transparent 600 square and laid
over the plain ivory circle (the New home circle with its house taken out, so the leaf sprigs and gold rim match)."""
import math, sys
OUT = sys.argv[1]
DEFS = '''<defs>
 <linearGradient id="brass" x1="0" x2="1"><stop offset="0" stop-color="#9C6E2C"/><stop offset=".35" stop-color="#F1D48E"/><stop offset=".55" stop-color="#E2B866"/><stop offset="1" stop-color="#8E6328"/></linearGradient>
 <linearGradient id="brassv" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F1D48E"/><stop offset="1" stop-color="#A97B35"/></linearGradient>
 <linearGradient id="fir" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#B4C29A"/><stop offset="1" stop-color="#7C8E64"/></linearGradient>
 <linearGradient id="firD" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93A47A"/><stop offset="1" stop-color="#66784F"/></linearGradient>
 <linearGradient id="pinkc" x1="0" x2="1"><stop offset="0" stop-color="#F0B9B5"/><stop offset="1" stop-color="#D98884"/></linearGradient>
 <radialGradient id="ball" cx=".35" cy=".35"><stop offset="0" stop-color="#FBE3DF"/><stop offset=".55" stop-color="#E9A9A6"/><stop offset="1" stop-color="#C87C78"/></radialGradient>
 <radialGradient id="ballg" cx=".35" cy=".35"><stop offset="0" stop-color="#FFF3D2"/><stop offset=".55" stop-color="#E7C27A"/><stop offset="1" stop-color="#A97B35"/></radialGradient>
 <radialGradient id="dial" cx=".45" cy=".4"><stop offset="0" stop-color="#FFFBF2"/><stop offset="1" stop-color="#F1E3CC"/></radialGradient>
 <linearGradient id="glass" x1="0" x2="1"><stop offset="0" stop-color="#FFF8E6" stop-opacity=".9"/><stop offset=".5" stop-color="#F6E2B4" stop-opacity=".75"/><stop offset="1" stop-color="#E7C987" stop-opacity=".85"/></linearGradient>
 <linearGradient id="fizz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6DA94"/><stop offset="1" stop-color="#E2B866"/></linearGradient>
</defs>'''
f = lambda v: f'{v:.1f}'
def sparkle(x, y, r, c='#D9B56A'):
    return f'<path d="M{x} {y - r}Q{x + r * .18} {y - r * .18} {x + r} {y}Q{x + r * .18} {y + r * .18} {x} {y + r}Q{x - r * .18} {y + r * .18} {x - r} {y}Q{x - r * .18} {y - r * .18} {x} {y - r}Z" fill="{c}"/>'
def svg(body): return f'<svg xmlns="http://www.w3.org/2000/svg" width="600" height="600" viewBox="0 0 600 600">{DEFS}{body}</svg>'

# ── Christmas: a soft fir with a gold star, blush and gold baubles, a gold ribbon garland, two small gifts
cx = 300
tiers = [(170, 236, 50), (214, 300, 74), (262, 366, 100)]   # top y, bottom y, half width at the bottom
tree = ''
for i, (ty, by, hw) in enumerate(tiers):
    # a tier: the sides curve out, the hem is scalloped
    n = 5 + i * 2; sc = ''
    for k in range(n):
        x0 = cx - hw + 2 * hw * k / n; x1 = cx - hw + 2 * hw * (k + 1) / n
        sc += f'Q{f((x0 + x1) / 2)} {f(by + 12)} {f(x1)} {f(by)}'
    d = f'M{cx} {ty}C{cx - hw * .3} {f(ty + (by - ty) * .35)} {f(cx - hw * .8)} {f(by - 14)} {f(cx - hw)} {by}{sc}C{f(cx + hw * .8)} {f(by - 14)} {f(cx + hw * .3)} {f(ty + (by - ty) * .35)} {cx} {ty}Z'
    tree += f'<path d="{d}" fill="url(#fir)" stroke="#6F8058" stroke-width="1.6" stroke-linejoin="round"/>'
    # needle strokes, light, as in a watercolour sketch
    for k in range(9 + i * 4):
        t = (k + .5) / (9 + i * 4); x = cx - hw * .85 + 2 * hw * .85 * t; y = by - 8 - abs(t - .5) * 10
        tree += f'<path d="M{f(x)} {f(y)} l{f((x - cx) * .05)} -16" stroke="#64764E" stroke-width="1.2" stroke-linecap="round" opacity=".45"/>'
trunk = f'<path d="M{cx - 14} 372 H{cx + 14} L{cx + 12} 396 H{cx - 12}Z" fill="#A57A55" stroke="#7A5638" stroke-width="1.4"/>'
garland = ''
for (y0, w0), (y1, w1) in (((234, 22), (254, 30)), ((292, 40), (322, 52))):
    garland += f'<path d="M{cx - w0} {y0} Q{cx} {y0 + 26} {cx + w1} {y1}" fill="none" stroke="url(#brass)" stroke-width="4.5" stroke-linecap="round"/>'
balls = ''
for x, y, r, g in ((cx - 18, 210, 8, 'ballg'), (cx + 22, 250, 9, 'ball'), (cx - 44, 278, 10, 'ball'), (cx + 8, 310, 9, 'ballg'),
                   (cx + 56, 330, 11, 'ball'), (cx - 62, 342, 10, 'ballg'), (cx - 14, 352, 10, 'ball'), (cx + 36, 288, 7, 'ballg')):
    balls += f'<line x1="{x}" y1="{y - r - 6}" x2="{x}" y2="{y - r}" stroke="#A97B35" stroke-width="1.2"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#{g})" stroke="#B9746F" stroke-width=".9"/>'
star = ''.join(f'<path d="M{cx} 172 L{f(cx + 30 * math.cos(math.radians(a)))} {f(150 + 30 * math.sin(math.radians(a)))}" stroke="#E8C77A" stroke-width="1.4" opacity=".7"/>' for a in range(-180, 1, 30))
pts = ' '.join(f'{f(cx + (20 if k % 2 == 0 else 8.5) * math.cos(math.radians(-90 + k * 36)))},{f(152 + (20 if k % 2 == 0 else 8.5) * math.sin(math.radians(-90 + k * 36)))}' for k in range(10))
star += f'<polygon points="{pts}" fill="url(#brass)" stroke="#9C6E2C" stroke-width="1.3" stroke-linejoin="round"/>'
def gift(x, y, w, h, fill, bow):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{fill}" stroke="#B9746F" stroke-width="1.3"/>'
            f'<rect x="{x + w / 2 - 4}" y="{y}" width="8" height="{h}" fill="{bow}"/><rect x="{x}" y="{y + h * .38}" width="{w}" height="7" fill="{bow}"/>'
            f'<path d="M{x + w / 2} {y} C{x + w / 2 - 18} {y - 18} {x + w / 2 - 22} {y - 2} {x + w / 2} {y}Z M{x + w / 2} {y} C{x + w / 2 + 18} {y - 18} {x + w / 2 + 22} {y - 2} {x + w / 2} {y}Z" fill="{bow}" stroke="#A97B35" stroke-width="1"/>')
gifts = gift(212, 398, 52, 42, 'url(#pinkc)', '#E7C27A') + gift(330, 406, 44, 34, '#FBF1E1', '#D98884') + gift(262, 412, 34, 28, '#E8EEDB', '#E7C27A')
shadow = '<ellipse cx="300" cy="446" rx="118" ry="10" fill="#C8A27A" opacity=".18"/>'
holly = ''.join(f'<path d="M{x} {y} q12 -10 24 0 q-12 10 -24 0Z" fill="#8FA275" stroke="#6F8058" stroke-width="1" transform="rotate({r} {x} {y})"/>' for x, y, r in ((276, 462, -20), (300, 462, 200)))
holly += '<circle cx="296" cy="458" r="4.5" fill="#D98884"/><circle cx="304" cy="462" r="4.5" fill="#C87C78"/>'
sparks = sparkle(226, 168, 9) + sparkle(380, 196, 7) + sparkle(392, 140, 5, '#E9A9A6') + sparkle(214, 230, 5, '#E9A9A6')
xmas = svg(shadow + trunk + tree + garland + balls + star + gifts + sparks)
open(f'{OUT}/christmas-icon.svg', 'w').write(xmas)

# ── New Year's Eve: a brass mantel clock at midnight, two champagne coupes raised in front, streamers and confetti
clock = (f'<path d="M222 318 C222 230 250 170 300 158 C350 170 378 230 378 318 Z" fill="url(#brass)" stroke="#8E6328" stroke-width="1.8" stroke-linejoin="round"/>'
         f'<path d="M212 318 H388 L380 338 H220Z" fill="url(#brassv)" stroke="#8E6328" stroke-width="1.5"/>'
         f'<rect x="232" y="338" width="16" height="12" rx="3" fill="#B98A44"/><rect x="352" y="338" width="16" height="12" rx="3" fill="#B98A44"/>'
         f'<circle cx="300" cy="148" r="9" fill="url(#brass)" stroke="#8E6328" stroke-width="1.4"/>'
         f'<circle cx="300" cy="246" r="58" fill="#C8A060" stroke="#8E6328" stroke-width="1.5"/><circle cx="300" cy="246" r="50" fill="url(#dial)" stroke="#B98A44" stroke-width="1.2"/>')
for k in range(60):
    a = math.radians(k * 6 - 90); r0 = 41 if k % 5 else 37
    clock += f'<line x1="{f(300 + r0 * math.cos(a))}" y1="{f(246 + r0 * math.sin(a))}" x2="{f(300 + 45 * math.cos(a))}" y2="{f(246 + 45 * math.sin(a))}" stroke="#8E6328" stroke-width="{2.2 if k % 5 == 0 else .8}" stroke-linecap="round"/>'
clock += ('<path d="M300 246 L300 212" stroke="#5E4222" stroke-width="4.5" stroke-linecap="round"/><path d="M300 246 L300 202" stroke="#8E6328" stroke-width="2.4" stroke-linecap="round"/>'
          '<circle cx="300" cy="246" r="4.5" fill="#D98884" stroke="#8E6328" stroke-width="1"/>'
          '<path d="M282 304 Q300 296 318 304" fill="none" stroke="#F3D99C" stroke-width="2" opacity=".8"/>')
def coupe(x, y, tilt, k=1.3):
    return (f'<g transform="translate({x} {y}) scale({k}) translate({-x} {-y}) rotate({tilt} {x} {y + 80})">'
            f'<path d="M{x - 30} {y} Q{x} {y + 40} {x + 30} {y} Z" fill="url(#glass)" stroke="#B98A44" stroke-width="1.6" stroke-linejoin="round"/>'
            f'<path d="M{x - 24} {y + 6} Q{x} {y + 34} {x + 24} {y + 6} Z" fill="url(#fizz)" opacity=".9"/>'
            + ''.join(f'<circle cx="{x + dx}" cy="{y + dy}" r="1.6" fill="#FFF6DC"/>' for dx, dy in ((-8, 14), (4, 18), (10, 10), (-2, 24)))
            + f'<path d="M{x} {y + 20} V{y + 72}" stroke="#D9B56A" stroke-width="3"/><ellipse cx="{x}" cy="{y + 76}" rx="20" ry="5" fill="url(#glass)" stroke="#B98A44" stroke-width="1.4"/></g>')
glasses = coupe(258, 312, 18) + coupe(342, 312, -18)
clink = ''.join(f'<path d="M300 {300 - k * 2} l{f(10 * math.cos(math.radians(a)))} {f(10 * math.sin(math.radians(a)))}" stroke="#D9B56A" stroke-width="2" stroke-linecap="round"/>' for k, a in ((0, -50), (0, -90), (0, -130)))
stream = ('<path d="M196 196 C214 180 206 212 226 198 C246 184 236 220 214 222" fill="none" stroke="#E9A9A6" stroke-width="3.2" stroke-linecap="round"/>'
          '<path d="M404 186 C386 172 396 206 376 194 C356 182 366 216 388 216" fill="none" stroke="url(#brass)" stroke-width="3.2" stroke-linecap="round"/>'
          '<path d="M206 300 C192 284 222 280 210 266" fill="none" stroke="url(#brass)" stroke-width="2.6" stroke-linecap="round"/>'
          '<path d="M394 296 C410 282 380 276 392 260" fill="none" stroke="#E9A9A6" stroke-width="2.6" stroke-linecap="round"/>')
conf = ''
for x, y, c, r in ((214, 150, '#E9A9A6', 3.5), (384, 146, '#D9B56A', 3), (236, 128, '#D9B56A', 2.5), (362, 124, '#E9A9A6', 2.5), (196, 250, '#A9B88E', 3),
                   (404, 246, '#D9B56A', 3), (222, 400, '#E9A9A6', 3), (380, 404, '#A9B88E', 3), (300, 112, '#D9B56A', 2.5)):
    conf += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>'
conf += sparkle(250, 168, 8) + sparkle(352, 168, 8) + sparkle(300, 92, 6, '#E9A9A6') + sparkle(210, 352, 6) + sparkle(392, 348, 6)
shadow = '<ellipse cx="300" cy="420" rx="96" ry="9" fill="#C8A27A" opacity=".18"/>'
bow = ('<path d="M300 318 C278 300 266 318 280 326 C288 330 296 324 300 318Z M300 318 C322 300 334 318 320 326 C312 330 304 324 300 318Z" fill="url(#pinkc)" stroke="#C0706C" stroke-width="1.2"/>'
       '<circle cx="300" cy="319" r="4.5" fill="#D98884" stroke="#C0706C"/>')
clink = sparkle(300, 292, 10)
nye = svg(shadow + '<g transform="translate(300 196) scale(.8) translate(-300 -250)">' + clock + bow + '</g>' + glasses + clink + stream + conf)
open(f'{OUT}/new-years-eve-icon.svg', 'w').write(nye)
print('ok')
