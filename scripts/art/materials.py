# materials.py: surfaces for section backgrounds, 320 px (240 on the page) and seamless. Light and shade only, for background-blend-mode: hard-light, so any colour can lie under them. Written to public/engine/party-kit/m/.
import numpy as np, os
from PIL import Image
from scipy import ndimage as nd
S = 480; O = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public', 'engine', 'party-kit', 'm'); y, x = np.mgrid[0:S, 0:S].astype(float); T = 2 * np.pi / S; r = np.random.default_rng(11)
def N(sy, sx=None, seed=0): g = nd.gaussian_filter(np.random.default_rng(seed + 3).standard_normal((S, S)), (sy, sx or sy), mode='wrap'); return g / g.std()
def lit(h, k=1., spec=0.):
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) / 2; gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) / 2; n = np.stack([-gx * k, -gy * k, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); l = n @ np.array([-.42, -.62, .66]) - .66; return l + spec * np.clip(n @ np.array([-.2, -.34, .92]), 0, 1) ** 60
def out(name, l, w=.55, b=.55, q=90):      # grey around the middle: half grey changes nothing under background-blend-mode: hard-light
    l = l - np.median(l); a = np.where(l > 0, l * w, l * b); im = np.asarray(Image.fromarray(((.5 + np.clip(a, -.4, .4) * .62) * 255).astype('uint8')).resize((320, 320), Image.LANCZOS)); f = f'{O}/{name}.webp'; Image.fromarray(im).convert('RGB').save(f, quality=q, method=6); print(name, os.path.getsize(f) // 1024, 'KB')
c = lambda f, v: np.cos(T * f * v)
tri = lambda v, p: np.abs(((v / p) % 1) - .5) * 2
def dots(p, R, h=1): 
    o = np.zeros((S, S)); 
    for ox, oy in ((0, 0), (p / 2, p / 2)): dx = ((x + ox) % p) - p / 2; dy = ((y + oy) % p) - p / 2; o = np.maximum(o, np.sqrt(np.clip(R * R - dx * dx - dy * dy, 0, None)))
    return o * h
M = {
 'linen': lambda: lit(.9 * (np.sin(T * 80 * x + .5 * N(9, 3, 1)) * (np.sin(T * 40 * (y)) > 0) + np.sin(T * 80 * y + .5 * N(3, 9, 2)) * (np.sin(T * 40 * y) <= 0)) + .35 * N(1.1, 7, 3), .5),
 'plaster': lambda: lit(3.2 * N(26, seed=4) + .5 * N(7, 11, 5) + .1 * N(1.5, seed=6), .5),
 'oxide': lambda: .16 * N(46, seed=7) + .06 * N(9, seed=8) + .03 * N(1, seed=9),
 'towel': lambda: lit(1.5 * N(1.8, seed=10) + 2.2 * np.clip(np.sin(T * 4 * y), -.2, .2) * 5, .5),
 'wood': lambda: lit(1.5 * N(60, 2.2, 12) + .5 * N(30, .9, 13) - 3 * np.exp(-((x % 120) / 2.2) ** 2) - 3 * np.exp(-((120 - x % 120) / 2.2) ** 2), .8) + .05 * N(70, 5, 14),
 'kraft': lambda: .05 * N(1, 6, 15) + .05 * N(6, 1, 16) + .05 * N(.8, seed=17) + .06 * N(30, seed=18),
 'velvet': lambda: .10 * N(40, 24, 19) + .06 * N(3, 1, 20) + .04 * N(.8, seed=21),
 'tiles': lambda: lit(9 * np.minimum(1, np.minimum(1 - tri(x, 80), 1 - tri(y, 80)) * 5.5) ** .5 + .5 * N(14, seed=22), .5, .0) - .32 * ((np.minimum(1 - tri(x, 80), 1 - tri(y, 80)) < .055)),
 'marble': lambda: -.5 * np.exp(-np.abs(np.sin(T * 1 * x + T * 1 * y + 1.1 * N(60, seed=23) + .25 * N(9, seed=27))) * 26) * np.clip(N(40, seed=26) * .8 + .35, 0, 1) + .1 * N(40, seed=24) - .22 * np.exp(-np.abs(np.sin(T * 1 * x - T * 2 * y + 1.2 * N(44, seed=25) + .2 * N(8, seed=28))) * 40) * np.clip(N(30, seed=29) * .8 + .2, 0, 1),
 'clay': lambda: lit(1.5 * N(10, 30, 26) - 1.2 * (N(2.2, seed=27) > 2.7) + .16 * N(1.4, seed=28), .7),
 'quilt': lambda: lit(13 * np.sqrt(np.clip((1 - tri(x + y, 120)) * (1 - tri(x - y, 120)), 0, 1)) + .07 * N(1.6, seed=29), .62),
 'knit': lambda: lit(5 * np.abs(np.sin(T * 15 * x)) ** .7 * (1.3 + np.sin(T * 24 * (y + 9 * np.abs(((x / 32) % 1) - .5) * 2))) + .6 * N(1.4, seed=30), .42),
 'jute': lambda: lit(4.5 * np.where(((x // 24).astype(int) + (y // 24).astype(int)) % 2 == 0, np.sqrt(np.clip(1 - ((x % 24) / 12 - 1) ** 2, 0, 1)) + .12 * np.sin(T * 120 * x), np.sqrt(np.clip(1 - ((y % 24) / 12 - 1) ** 2, 0, 1)) + .12 * np.sin(T * 120 * y)) + .4 * N(1.2, seed=31), .5),
 'satin': lambda: .34 * np.sin(T * 3 * x + 1.1 * np.sin(T * y) + .7 * N(60, 30, 32)) + .14 * np.sin(T * 7 * x + 1.6 * np.sin(T * y + 1)) + .02 * N(.8, seed=33),
 'terrazzo': lambda: (lambda n: .5 * np.clip((n > 1.35) * 1., 0, 1) - .34 * (n < -1.5))(N(5, seed=34)) + .05 * N(1, seed=35),
 'felt': lambda: lit(.8 * N(1.5, seed=36) + 1. * N(4, seed=37), .5),
 'bindi': lambda: lit(dots(60, 7, .9) + .4 * N(2, seed=38), .62, .25),
 'cord': lambda: lit(4.6 * np.abs(np.sin(T * 20 * x)) ** .6 + .7 * N(3, 1, 39), .5),
 'stone': lambda: lit(2.2 * N(4, seed=41) + 3 * N(20, seed=42), .5) - .1 * (N(1.3, seed=43) > 1.6),
 'ripple': lambda: .3 * np.sin(T * 9 * y + 1.6 * np.sin(T * 2 * x) + .9 * N(24, 46, 44)) ** 3 + .12 * np.sin(T * 17 * y + 2 * np.sin(T * 3 * x + 1)),
 'grass': lambda: lit(2.2 * N(9, 1.3, 45) + 1.2 * N(4, 1.1, 46), .6),
}
W = {'tiles': (.7, .6), 'quilt': (.5, .5), 'oxide': (.5, .6), 'satin': (.55, .5), 'marble': (.7, .5)}
def soften():   # after out(): quieter surfaces, so words on them stay easy to read; velvet keeps its nap and loses its clouds
    from scipy.ndimage import gaussian_filter as G
    for k, f in {'satin': .38, 'velvet': 1, 'marble': .6, 'kraft': .6, 'oxide': .6, 'ripple': .65, 'grass': .6, 'knit': .6, 'tiles': .8, 'clay': .7, 'plaster': .8, 'stone': .5, 'quilt': .75, 'terrazzo': .75, 'wood': .7, 'bindi': .8, 'towel': .8, 'linen': .9, 'felt': .8, 'jute': .85, 'cord': .8}.items():
        a = np.asarray(Image.open(f'{O}/{k}.webp').convert('L'), float) - 127
        if k in ('velvet', 'marble', 'kraft', 'oxide'): a = a - .8 * G(a, 9, mode='wrap')
        v = a * f; d = np.clip(-v, 0, None)[..., None]; Image.fromarray(np.clip(127 + v[..., None] + d * [.42, .1, -.12], 0, 255).round().astype('uint8')).save(f'{O}/{k}.webp', quality=84, method=6)   # warm in the shadows, so a pale wall never looks grey
if __name__ == '__main__':
    import sys
    for k in (sys.argv[1:] or M): out(k, M[k](), *W.get(k, (.5, .5)))
    if not sys.argv[1:]: soften()
    n = len(M); im = Image.new('RGB', (6 * 330, ((n + 5) // 6) * 330)); C = ['#B5121B', '#1F6A6E', '#F2C14E', '#C2E0E4', '#4E7A2E', '#FBF3DE']
    for i, k in enumerate(M): t = np.asarray(Image.open(f'{O}/{k}.webp').convert('RGB'), float) / 255; b = np.asarray(Image.new('RGB', (320, 320), C[i % 6]), float) / 255; v = np.where(t < .5, 2 * t * b, 1 - 2 * (1 - t) * (1 - b)); im.paste(Image.fromarray((v * 255).astype('uint8')), ((i % 6) * 330, (i // 6) * 330))
    im.save('/tmp/s/mats.jpg', quality=88)
