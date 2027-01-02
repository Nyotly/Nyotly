# painted rooms for openings, drawn as shapes and lit like the rest. Usage: deewar.py <what> <out dir>
import sys, os; H0 = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H0, os.path.join(H0, '..')]; from lib import *; import bake as B
from xml.etree import ElementTree as E
W, H = 1500, 1200; Y, X = np.mgrid[0:H, 0:W].astype(float)
def put(g, svg, rmax=9, dim=1):   # svg shapes, lit, over a painted wall
    r = E.fromstring(f'<svg xmlns="{B.NS}">{svg}</svg>'); p = B.bake([q for e in r for q in B.flat(e, {})], [0, 0, W, H], 1, '', [0, 0, W, H], rmax); a = p[..., 3:]; m = p[..., 3]
    for d, s, o in ((16, 16, .26), (5, 5, .22)): g *= (1 - blur(np.roll(m, (d, d // 2), (0, 1)), s) * o)[..., None]
    g[...] = g * (1 - a * dim) + p[..., :3] * a * dim
def wall(top, mid, low, sd=3): g = ramp(Y / H, [(0, top), (.55, mid), (1, low)]); gy, gx = np.gradient(blur(noise(W, H, 40, 5, sd), 1.6)); return g * (1 + (-gx - gy) * .36 + noise(W, H, 220, 2, sd + 1) * .03)[..., None]
def panes(g, x, y, w, h, sk, c, k):   # the sun through a window, thrown on the wall
    m = np.zeros((H, W))
    for i in range(3):
        for j in range(4): u = X - (x + i * (w / 3 + 12)) + (Y - y) * sk; v = Y - (y + j * (h / 4 + 12)) - (X - x) * .12; m = np.maximum(m, ((u > 0) & (u < w / 3) & (v > 0) & (v < h / 4)).astype(float))
    g += (blur(m, 7) * k * (.75 + .25 * noise(W, H, 120, 2, 9)))[..., None] * hexc(c)
def studio_(f):
    g = wall('#fff3e0', '#fbdfba', '#eec490'); panes(g, 620, 270, 360, 520, .34, '#ffdf9a', .2); ink = '#5a6c98'; P = lambda x, y, w, h, t, q, c='#fffdf6': f'<g transform="rotate({t} {x + w / 2} {y})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c}"/><g transform="translate({x} {y})" fill="none" stroke="{ink}" stroke-width="2.6" opacity=".9">{q}</g><circle cx="{x + 14}" cy="{y + 13}" r="7" fill="#DD4A35"/><circle cx="{x + w - 14}" cy="{y + 13}" r="7" fill="#DD4A35"/></g>'
    elev = '<path d="M26 170H214M44 170V92H196V170M36 92L120 44L204 92M60 170V120H86V170M104 116H136V144H104ZM154 116H182V144H154ZM120 116V144M168 116V144M58 78H182"/>'; plan = '<path d="M24 34H196V206H24ZM24 112H110M110 34V80M110 130V206M150 112H196M110 112A34 34 0 0 1 144 146M40 50H76V84H40ZM140 160H178V190H140ZM126 48V96M134 48V96M142 48V96"/>'; sec = '<path d="M20 150H240M40 150V60L130 30L220 60V150M40 105H220M88 150V105M170 105V60M100 150L156 105M50 90H76M184 90H208"/>'
    put(g, P(470, 350, 240, 210, -2.5, elev) + P(786, 372, 220, 240, 2, plan) + P(96, 400, 260, 190, 1.5, sec) + P(1180, 360, 240, 210, -1.8, elev) + P(540, 640, 170, 130, 3, '<path d="M20 100Q60 30 90 60T150 40M20 112H150M40 100V84M70 74V60M110 64V48"/>', '#FFF1C8') + P(820, 672, 150, 120, -3, '<path d="M75 20L130 100H20ZM75 20V100M46 62H104"/>', '#DDEBE4'), 6, .78)
    # a brass lamp over the table, a shelf of rolls and models
    put(g, '<path d="M298 0V232" fill="none" stroke="#3A3026" stroke-width="7"/><path d="M212 318Q222 232 298 228Q374 232 384 318Z" fill="#2F7A6C"/><path d="M212 316H384V328H212Z" fill="#C8902E"/><rect x="1090" y="742" width="430" height="20" fill="#A8713C"/><rect x="-20" y="742" width="400" height="20" fill="#A8713C"/>' + ''.join(f'<rect x="{x}" y="{742 - h}" width="{w}" height="{h}" rx="3" fill="{c}"/>' for x, w, h, c in ((1120, 26, 124, '#C23A26'), (1148, 20, 108, '#24407A'), (1170, 30, 134, '#E4A83A'), (1202, 22, 112, '#4F8A7C'), (40, 30, 128, '#24407A'), (72, 22, 110, '#E4A83A'), (96, 28, 120, '#C23A26'))) + '<path d="M1290 742V650L1350 606L1410 650V742Z" fill="#E4C79A"/><path d="M1270 660L1350 596L1430 660L1420 674L1350 618L1280 674Z" fill="#B98A54"/><path d="M1328 742V696H1366V742Z" fill="#7A5632"/><path d="M212 742L222 676H298L308 742Z" fill="#C96A48"/><path d="M260 682Q214 650 210 598Q256 614 260 660Q262 590 304 566Q316 620 268 682Z" fill="#5E9A5A"/>', 12)
    g += glow(520, '#ffc860')[0:0] if 0 else 0; add(g, glow(300, '#ffd88a') * .5, 0, 80); d = np.clip((Y - 850) / 350, 0, 1)[..., None]; g *= 1 - .1 * d; v = 1 - .22 * np.clip(np.hypot((X - 750) / 1050, (Y - 560) / 800) - .5, 0, 1); save(np.clip(g * v[..., None], 0, 1), f, None, 76, .004)
if __name__ == '__main__': o = sys.argv[2]; {'studio': lambda: studio_(o + '/kamra-studio.webp')}[sys.argv[1]]()
