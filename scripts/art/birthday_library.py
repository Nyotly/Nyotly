"""NYOTLY birthday artwork library: builds public/assets/nyotly-birthday/ from the owner's untouched sheets.
Run: python3 -I scripts/art/birthday_library.py [sheet-key ...]   (numpy, scipy, Pillow). No key = every sheet; the catalogue is always complete.
Pieces keep their real size, never enlarged: PNG = lossless cut-out, WebP = what pages load. Sizes and transparency in the catalogue are measured from the files.
Two neighbours that touch are separated by a seam that follows the edge between them, searched inside the window given for each pair."""
import sys, json, hashlib
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
ROOT = Path(__file__).resolve().parents[2]
REFS = ROOT/'design-library/nyotly-birthday/reference-pieces'
ORIG, MASK, OUT = ROOT/'design-library/originals/nyotly-birthday', ROOT/'design-library/nyotly-birthday/masks', ROOT/'public/assets/nyotly-birthday'
CATS = '''01-babies 02-children 03-teenagers 04-adults 05-couples 06-seniors 07-cakes-and-desserts 08-candles-and-sparklers 09-balloons 10-party-decorations 11-flowers 12-lights-and-lanterns 13-gifts 14-crowns-and-hats 15-confetti-and-ribbons 16-animals-and-characters 17-party-scenes 18-hobbies 19-travel-and-adventure 20-space 21-outfits 22-fashion-accessories 23-birthday-moments 24-games-and-entertainment 25-photography-and-memories 26-numbers 27-backgrounds 28-food-and-drinks 29-interactive-pieces 30-indian-traditions 31-opening-and-closing 32-family-moments 33-name-frames 34-ribbons-and-banners 35-borders-and-dividers'''.split()
CAT = {c[3:]: c for c in CATS}
LIB = dict(name='NYOTLY birthday artwork', script='scripts/art/birthday_library.py', tag='birthday')   # the housewarming library reuses these tools with its own values
# key: (file, title, how the background is removed, honest quality note)
SHEETS = {
 'people-a': ('sheet-01-people-a', 'Birthday people, set A', 'alpha', 'Clean transparency, hair included. Teenagers, adults and couples end at the chest or waist.'),
 'people-b': ('sheet-02-people-b', 'Birthday people, set B', 'haze', 'Supplied with a pale haze behind the figures; it was removed, so the finest hair is simplified.'),
 'people-c': ('sheet-03-people-c', 'Birthday people, set C', 'mask', 'No real transparency: a checkerboard is painted into the picture. Cut with a saved mask; the finest hair is simplified.'),
 'people-d': ('sheet-04-people-d', 'Birthday people, set D', 'alpha', 'Clean transparency, but 26 figures share the sheet, so each is small and most end at the waist.'),
 'people-e': ('sheet-05-people-e', 'Birthday people, set E', 'alpha', 'Clean transparency and the largest figures of the five people sheets.'),
 'cakes': ('sheet-06-cakes-and-party', 'Cakes and party pieces', 'haze', 'Supplied with a pale glow around the objects; it was removed.'),
 'decor': ('sheet-07-party-decorations', 'Party decorations', 'alpha', 'Clean transparency.'),
 'animals': ('sheet-08-animals', 'Animals and characters', 'alpha', 'Clean transparency, fur included.'),
 'scenes': ('sheet-09-party-environments', 'Party environments', 'none', 'Six finished pictures of about 765 x 340; good as banners on a phone, not as full-screen backgrounds.'),
 'hobbies': ('sheet-10-hobbies-and-themes', 'Hobbies and theme objects', 'haze', 'Supplied with a pale haze and soft shadows; they were removed.'),
 'fashion': ('sheet-11-fashion', 'Birthday fashion', 'alpha', 'Clean transparency. Some skirts touch the neighbouring outfit and are separated along the hem.'),
 'activities': ('sheet-12-activities', 'Birthday activities', 'alpha', 'Group scenes with several people each; faces are small.'),
 'gifts': ('sheet-13-gifts-and-return-gifts', 'Gifts and return gifts', 'alpha', 'Clean transparency. Some labels carry unreadable decorative writing.'),

 'photos': ('sheet-14-photography-memories', 'Photography and memories', 'mask', 'No real transparency: a checkerboard is painted into the picture. Cut with a saved mask.'),
 'numbers': ('sheet-15-milestone-numbers', 'Milestone numbers', 'haze', 'Supplied with a pale haze; it was removed. The gold digits 0 to 9 all carry roses, and the 1 wears a crown.'),
 'themes': ('sheet-16-special-themes', 'Special birthday themes', 'none', 'Nine finished pictures of about 508 x 330; use them as cards or banners, not as full-screen backgrounds.'),
 'interactive': ('sheet-18-interactive-ui', 'Interactive pieces', 'mask', 'No real transparency: one flat picture on a pale background. Cut with a saved mask. Several panels have sample words and numbers painted in.'),
 'food': ('sheet-19-food-and-celebration', 'Birthday food and celebration', 'mask', 'No real transparency: one flat picture. Cut with a saved mask. The dining tables and garden cart are kept as small pictures.'),
 'traditions': ('sheet-20-traditions-opening-closing', 'Indian traditions, opening and closing', 'mask', 'No real transparency: one flat picture. Only what the cleaner twin sheet does not have is taken from it; the family moments are small finished pictures of about 300 x 230.'),
 'opening': ('sheet-21-traditions-opening-single', 'Traditions and opening, single pieces', 'mask', 'No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. This is the cleaner twin of the sheet before it, so its version of each object is the one kept.'),
 'family': ('sheet-22-family-moments', 'Family moments', 'none', 'Fifteen finished pictures of about 300 x 335; lovely as photo cards or an album page, too small for a full screen.'),
 'frames': ('sheet-23-frames-and-ornaments', 'Frames, borders and ornaments', 'mask', 'No real transparency: a checkerboard is painted into the picture. Cut with a saved mask. All frames and ribbons are blank, ready for live words.'),
 'backgrounds': ('sheet-17-backgrounds', 'Decorative backgrounds', 'none', 'Nine finished pictures of about 508 x 335 with an empty middle for words; soft when stretched over a whole phone screen.'),
}
P = []      # (sheet, id, name, category, region, tags, options)
PATCH, BLIND = {}, {}
ROWS = {}   # sheet: [(top window, bottom window, [vertical windows], [ids])]
def row(sheet, top, bottom, cuts, items, tags='', **o):
    ids = []
    for id, name, cat, t, *x in items:
        if id: P.append((sheet, id, name, cat, None, (tags + ' ' + t).split(), {**o, **(x[0] if x else {})}))
        ids.append(id)
    assert len(cuts) == len(items) - 1, (sheet, items[0]); ROWS.setdefault(sheet, []).append((top, bottom, cuts, ids))
def box(sheet, id, name, cat, b, tags, **o): P.append((sheet, id, name, cat, b, tags.split(), o))

exec((Path(__file__).parent/'birthday_pieces.py').read_text())

def matte(key):   # RGBA as floats, alpha 0..1, with the haze or painted background taken out
    fn, _, how, _ = SHEETS[key]; im = Image.open(ORIG/f'{fn}.png')
    if how == 'none': return np.dstack([np.array(im.convert('RGB')).astype(float), np.ones(im.size[::-1])])
    i = np.array(im.convert('RGBA')).astype(float); c, a = i[..., :3], i[..., 3]
    if how == 'alpha': return np.dstack([c, np.clip((a - 14) / 232, 0, 1)])
    if how == 'haze':
        hi = 247 if key == 'people-b' else 238
        sure = nd.binary_erosion(a >= hi, iterations=3); bgm = nd.binary_erosion(a < 128, iterations=2)
        w = nd.gaussian_filter(bgm.astype(float), 14) + 1e-6; bg = np.stack([nd.gaussian_filter(c[..., k] * bgm, 14) / w for k in range(3)], -1)
        d = np.sqrt(((c - bg) ** 2).sum(-1)); soft = np.clip((a - 150) / 93, 0, 1); col = np.clip((d - 9) / 40, 0, 1)
        m = np.where(sure, 1, np.minimum(soft, np.maximum(col, np.clip((a - hi + 9) / 9, 0, 1)))); m[a < 140] = 0
        f = MASK/f'{fn}.png'
        if f.exists():   # a saved subject mask clears whatever pale rim the colours alone cannot tell apart
            s = np.array(Image.open(f)).astype(float) / 255; q = np.clip(nd.maximum_filter(s, 3) * 1.15, 0, 1)
            for x0, y0, x1, y1 in BLIND.get(key, []): q[y0:y1, x0:x1] = 1
            m = np.minimum(m, q)
        c = np.where((m > .02)[..., None], np.clip((c - bg * (1 - m[..., None])) / np.maximum(m, .2)[..., None], 0, 255), c)
        return np.dstack([c, m])
    m = np.clip((np.array(Image.open(MASK/f'{fn}.png')).astype(float) - 20) / 220, 0, 1)
    inner = nd.binary_erosion(m > .985, iterations=2); _, (y, x) = nd.distance_transform_edt(~inner, return_indices=True)
    near = nd.gaussian_filter(c[y, x], (1, 1, 0)); k = np.clip((1 - m) * 1.6, 0, 1)[..., None]
    return np.dstack([c * (1 - k) + near * k, m])
def level(rgba, w, W): return np.interp(np.arange(W), [p[0] for p in w], [p[1] for p in w]) if isinstance(w, list) else seam(rgba, 'y', *w, 0, W)   # a list of points is a hand-set line
def seam(rgba, axis, lo, hi, a0, a1):   # cheapest path from a0 to a1: through empty space first, then along the strongest edge
    v = rgba if axis == 'x' else rgba.transpose(1, 0, 2); v = v[a0:a1, lo:hi]; g = nd.gaussian_filter(v[..., :3].mean(-1), .8)
    e = np.hypot(nd.sobel(g, 0), nd.sobel(g, 1)) + sum(np.abs(nd.sobel(nd.gaussian_filter(v[..., k], .8), 1)) for k in range(3)) / 3; e = np.clip(e / 160, 0, 1)
    cost = .02 + v[..., 3] * (1.05 - e); n, w = cost.shape; D = cost.copy(); B = np.zeros((n, w), int); R = 3
    for r in range(1, n):
        q = np.stack([np.concatenate([np.full(max(0, -s), np.inf), D[r - 1][max(0, s):w + min(0, s)], np.full(max(0, s), np.inf)]) + abs(s) * .1 for s in range(-R, R + 1)]); b = q.argmin(0); B[r] = b - R; D[r] += q[b, np.arange(w)]
    p = np.zeros(n, int); p[-1] = D[-1].argmin()
    for r in range(n - 1, 0, -1): p[r - 1] = np.clip(p[r] + B[r][p[r]], 0, w - 1)
    return nd.gaussian_filter1d(p.astype(float), 1.5) + lo
def save(rgba, m, id, cat, o):
    m = m.astype(float); a = rgba[..., 3] * m; l, n = nd.label(a > .12, np.ones((3, 3)))
    if n:
        # a loose bit that carries on beyond the cut belongs to the neighbour, so it goes
        z = np.bincount(l.ravel()); z[0] = 0; edge = nd.binary_dilation((m < .5) & (rgba[..., 3] > .3), iterations=2); t = np.bincount(l[edge], minlength=n + 1); bad = [j for j in range(1, n + 1) if t[j] > 3 and z[j] < z.max()]
        if bad and not o.get('keep'): a[np.isin(l, bad)] = 0; l[np.isin(l, bad)] = 0
    if n:
        z = np.bincount(l.ravel(), minlength=n + 1)[1:]; keep = z > (24 if o.get('many') else max(z.max() * o.get('drop', .03), 60)); keepm = np.isin(l, np.nonzero(keep)[0] + 1)
        a = a * nd.binary_dilation(keepm, iterations=3)
    ys, xs = np.nonzero(a > .06); assert len(ys), f'nothing found for {id}'; e = 0 if o.get('photo') else 2; s = np.s_[max(ys.min() - e, 0):ys.max() + 1 + e, max(xs.min() - e, 0):xs.max() + 1 + e]
    im = Image.fromarray(np.dstack([rgba[..., :3][s], np.where(a[s] < .02, 0, a[s]) * 255]).round().clip(0, 255).astype('uint8'), 'RGBA')
    if o.get('band'):   # digits keep one shared height so any two stand level side by side
        s = np.s_[o['band'][0]:o['band'][1], s[1]]; im = Image.fromarray(np.dstack([rgba[..., :3][s], np.where(a[s] < .02, 0, a[s]) * 255]).round().clip(0, 255).astype('uint8'), 'RGBA')
    d = REFS if o.get('reference') else OUT/CAT[cat]; d.mkdir(parents=True, exist_ok=True)
    if o.get('photo') and o.get('reference'): im.convert('RGB').save(d/f'{id}.png', optimize=True)
    elif o.get('photo'): im.convert('RGB').save(d/f'{id}.webp', quality=90, method=6)
    elif o.get('reference'): im.save(d/f'{id}.png', optimize=True)
    else: im.save(d/f'{id}.png', optimize=True); im.save(d/f'{id}.webp', quality=90, method=6, exact=False)
def build(key):
    rgba = matte(key); H, W = rgba.shape[:2]
    for x0, y0, x1, y1, dx in PATCH.get(key, []): rgba[y0:y1, x0:x1] = rgba[y0:y1, x0 + dx:x1 + dx]   # hem repaired with its own neighbouring cloth
    info = {p[1]: p for p in P if p[0] == key}; Y, X = np.mgrid[0:H, 0:W]
    for top, bottom, cuts, ids in ROWS.get(key, []):
        t = np.zeros(W, int) if top is None else level(rgba, top, W); b = np.full(W, H) if bottom is None else level(rgba, bottom, W); y0, y1 = max(int(t.min()), 0), min(int(np.ceil(b.max())), H); soft = lambda d: np.clip((d - .5) / 1.5, 0, 1); band = (1 if top is None else soft(Y - t[None])) * (1 if bottom is None else soft(b[None] - Y))
        v = rgba.copy(); v[..., 3] *= band; L = [np.full(H, -9.)]
        for cut in cuts:
            if isinstance(cut, list): L.append(np.interp(np.arange(H), [c[0] for c in cut], [c[1] for c in cut])); continue
            lo, hi = cut; q = np.full(H, float(lo)); q[y0:y1] = seam(v, 'x', lo, hi, y0, y1); L.append(q)
        L.append(np.full(H, W + 9.))
        for k, id in enumerate(ids):
            if not id: continue
            m = band * soft(X - L[k][:, None]) * soft(L[k + 1][:, None] - X); o = info[id][6]
            for h in o.get('not_', ()): m = np.where((X >= h[0]) & (X < h[2]) & (Y >= h[1]) & (Y < h[3]), 0, m)
            if o.get('flat'):   # someone else's head pokes into the base: end the figure in a straight line above it
                cols = [x for x in range(W) if m[int(b[x]) - 4, x] > .9 and rgba[int(b[x]) - 4, x, 3] > .8]
                if cols: m = np.where(Y < min(b[x] for x in cols) - 1, m, 0)
            save(rgba, m, id, info[id][3], o)
    for _, id, _, cat, b, _, o in info.values():
        if b is None: continue
        m = (X >= b[0]) & (X < b[2]) & (Y >= b[1]) & (Y < b[3])
        if o.get('photo') or o.get('plain'):   # finished pictures and worded panels are cut from the untouched sheet
            c = np.array(Image.open(ORIG/f'{SHEETS[key][0]}.png').convert('RGB')).astype(float); x0, y0, x1, y1 = b[0], b[1], min(b[2], W), min(b[3], H)
            if o.get('photo'):   # trim the pale gutter between pictures
                pale = lambda q: q.min(-1).mean() > 205 and q.mean(-1).std() < 26
                for _ in range(14):
                    x0 += pale(c[y0:y1, x0]); x1 -= pale(c[y0:y1, x1 - 1]); y0 += pale(c[y0, x0:x1]); y1 -= pale(c[y1 - 1, x0:x1])
                x0, y0, x1, y1 = x0 + 2, y0 + 2, x1 - 2, y1 - 2; m = (X >= x0) & (X < x1) & (Y >= y0) & (Y < y1)
            save(np.dstack([c, np.ones((H, W))]), m, id, cat, {**o, 'photo': 1, 'keep': 1}); continue
        if o.get('glow'):   # light drawn on a pale sheet: how far each point is from the sheet's own colour becomes its opacity
            c = np.array(Image.open(ORIG/f'{SHEETS[key][0]}.png').convert('RGB')).astype(float)[b[1]:b[3], b[0]:b[2]]; bg = np.array(o['glow'], float); d = np.clip((bg - c) / bg, 0, 1).max(-1); q = np.clip((d - .035) / (o.get('gain', .62)), 0, 1); g = np.zeros_like(rgba); g[b[1]:b[3], b[0]:b[2]] = np.dstack([np.clip((c - bg * (1 - q[..., None])) / np.maximum(q, .06)[..., None], 0, 255), q]); save(g, m, id, cat, {**o, 'keep': 1}); continue
        for h in o.get('not_', ()): m &= ~((X >= h[0]) & (X < h[2]) & (Y >= h[1]) & (Y < h[3]))
        if o.get('disc'): cx, cy, rad = o['disc']; m = np.clip(rad - np.hypot(X - cx, Y - cy), 0, 1); full_a = rgba.copy(); full_a[..., 3] = 1; save(full_a, m, id, cat, {**o, 'keep': 1}); continue
        if o.get('own'):   # keep only shapes that lie inside the box, so a neighbour's edge never comes along
            l, n = nd.label(rgba[..., 3] > .2); full = np.bincount(l.ravel(), minlength=n + 1); part = np.bincount(l[m], minlength=n + 1); ok = [j for j in range(1, n + 1) if part[j] > .8 * full[j]]
            if ok and part[ok].max() > .5 * part[1:].max(): m = nd.binary_dilation(np.isin(l, ok), iterations=3)
            else: print('  touches a neighbour, cut on its box:', id)
        if o.get('only'):   # hand-drawn outline where a neighbour touches
            big = Image.new('L', (W * 4, H * 4)); ImageDraw.Draw(big).polygon([(x * 4, y * 4) for x, y in o['only']], fill=255); m = m * (np.array(big.resize((W, H), Image.BOX)) / 255.)
        save(rgba, m, id, cat, o)
    return key
def measure(f): im = Image.open(f); return im.width, im.height, im.mode == 'RGBA' and im.getextrema()[3][0] < 255
def catalogue():
    A, R = [], []; web = lambda f: '/' + str(f.relative_to(ROOT/'public'))
    for s, id, name, cat, _, tags, o in P:
        if o.get('reference'): f = REFS/f'{id}.png'; w, h, al = measure(f); R.append(dict(id=id, name=name, file=str(f.relative_to(ROOT)), width=w, height=h, why=o['reference'], source=SHEETS[s][0])); continue
        f = OUT/CAT[cat]/f'{id}.{"webp" if o.get("photo") else "png"}'; w, h, al = measure(f)
        a = dict(id=id, name=name, category=cat, path=web(f), webPath=web(f.with_suffix('.webp')), format=f.suffix[1:], width=w, height=h, transparent=al, kind='scene' if o.get('group') or o.get('photo') else 'individual', tags=list(dict.fromkeys([LIB['tag']] + tags)), status=o.get('status', 'ready'), sharpUpTo=dict(width=w // 2, height=h // 2), source=SHEETS[s][0], provenance='Artwork supplied by the NYOTLY owner on 28 December 2026; licence documents not supplied.')
        if o.get('note'): a['notes'] = o['note']
        A.append(a)
    ids = [a['id'] for a in A]; assert len(ids) == len(set(ids)), 'two pieces share an id'
    S = [dict(id=k, name=t, file=str((ORIG/f'{fn}.png').relative_to(ROOT)), realTransparency=m in ('alpha', 'haze'), quality=q, pieces=[p[1] for p in P if p[0] == k], sha256=hashlib.sha256((ORIG/f'{fn}.png').read_bytes()).hexdigest()) for k, (fn, t, m, q) in SHEETS.items()]
    (OUT/'asset-manifest.json').write_text(json.dumps(dict(library=LIB['name'], generatedBy=LIB['script'], note='Sizes and transparency are measured from the files. "sharpUpTo" is the largest size, in screen points, that stays crisp on a modern phone.', categories=[dict(key=c[3:], folder=c, count=sum(a['category'] == c[3:] for a in A)) for c in CATS], assets=A, referencePieces=R, referenceSheets=S), indent=1, ensure_ascii=False))
    print(len(A), 'pieces,', len(R), 'reference pieces from', len(S), 'sheets')
if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(3) as ex:
        for k in ex.map(build, sys.argv[1:] or list(SHEETS)): print('cut', k, flush=True)
    if all(((REFS/f'{p[1]}.png') if p[6].get('reference') else OUT/CAT[p[3]]/f'{p[1]}.webp').exists() for p in P): catalogue()
