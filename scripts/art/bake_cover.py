# bake_cover.py <id> [file]: lights a whole drawing file of a design (assets/cover.svg) into one picture, assets/cover-lit.webp
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bake as B; from bake import *
_sh = B.shade
def near(g, m, col, s, *a, **q):      # the same light, worked out only round the shape: many times quicker on a large drawing
    ys, xs = np.where(m > .01)
    if not len(ys): return
    p = int(14 * s); w = (slice(max(0, ys.min() - p), ys.max() + p), slice(max(0, xs.min() - p), xs.max() + p)); v = g[w].copy(); o = v.copy(); _sh(v, m[w], col[w], s, *a, **q); M, A0 = m[w][..., None], o[..., 3:]; v[..., :3] = np.where((A0 < .999) & (M < .999), np.clip((v[..., :3] - o[..., :3] * (1 - M) * (1 - A0)) / np.maximum(v[..., 3:], 1e-4), 0, 1), v[..., :3]); g[w] = v      # soft light over nothing keeps its colour
B.shade = near
def flat(e, inh, T='', C=None):      # as in bake.py, but a clip keeps the place it was drawn in when the shapes under it are moved
    st = dict(inh); [st.__setitem__(k, e.attrib[k]) for k in INH if k in e.attrib and k != 'opacity']; st['opacity'] = float(inh.get('opacity', 1)) * float(e.attrib.get('opacity', 1)); T2 = (T + ' ' + e.attrib.get('transform', '')).strip(); cp = e.attrib.get('clip-path')
    if tag(e) == 'g': return [q for ch in e for q in flat(ch, st, T2, (cp, T2) if cp else C)]
    if tag(e) not in SH: return []
    x = copy.deepcopy(e); [x.attrib.pop(k, None) for k in INH + ('transform', 'clip-path')]; x.tail = None; x = E.tostring(x, encoding='unicode'); C = (cp, T2) if cp else C
    return [(f'<g clip-path="{C[0]}"><g transform="{T2[len(C[1]):].strip()}">{x}</g></g>'.replace(' transform=""', ''), st, C[1])] if C else [(x, st, T2)]
def words(g, root, parts, box, defs):      # letters lie on top, as they are drawn
    def keep(e):
        if tag(e) == 'text': return True
        for c in list(e): keep(c) or e.remove(c)
        return len(e) > 0
    T = [copy.deepcopy(e) for e in parts if any(tag(x) == 'text' for x in e.iter())]; [keep(e) for e in T]
    if not T: return g
    r = ras(''.join(E.tostring(e, encoding='unicode') for e in T), box, g.shape[1] / box[2], defs); r = np.pad(r, ((0, 2), (0, 2), (0, 0)))[:g.shape[0], :g.shape[1]]; a = r[..., 3:]; g[..., :3] = g[..., :3] * (1 - a) + r[..., :3] * a; g[..., 3:] = g[..., 3:] + a * (1 - g[..., 3:]); return g
def one(ID, f='cover.svg', k=3.2):
    d = f'{ROOT}/public/engine/templates/{ID}/assets'; root = E.fromstring(open(f'{d}/{f}').read()); vb = [float(v) for v in root.attrib['viewBox'].split()]; defs = re.sub(r'xmlns="[^"]*"', '', ''.join(E.tostring(x, encoding='unicode') for x in root.iter(f'{{{NS}}}defs'))); k = min(k, 3000 / max(vb[2:])); z = min(2.7, 2000 / max(vb[2:])) if vb[2] > vb[3] else 2.7; parts = [e for e in root if tag(e) not in ('defs', 'style', 'title')]; tot = 0
    def light(parts, box, n):
        nonlocal tot
        sh = [q for e in parts for q in flat(e, {'opacity': 1})]; g = words(bake(sh, box, k, defs, vb, max(vb[2:]) * .04), root, parts, box, defs); im = Image.fromarray((np.clip(g, 0, 1) * 255).astype('uint8'), 'RGBA'); im = im.convert('RGB') if g[..., 3].min() > .99 else im; im.resize((max(2, round(box[2] * z)), max(2, round(box[3] * z))), Image.LANCZOS).save(f'{d}/{n}', quality=82, method=5); tot += os.path.getsize(f'{d}/{n}')
    if not f.startswith('live'): light(parts, vb, f.replace('.svg', '-lit.webp'))
    else:      # the moving parts, each one its own picture; engine/live.js moves them as before
        for i, e in enumerate(parts):
            if all('url' in st.get('fill', '') for _, st, _ in flat(e, {})): continue      # a beam of light has no edge to light
            box = [float(v) for v in e.attrib['data-b'].split()]; n = f.replace('.svg', f'-lit-{i}.webp'); light(list(e), box, n); [e.remove(c) for c in list(e)]; e.append(E.Element(f'{{{NS}}}image', {'href': f'/engine/templates/{ID}/assets/{n}', **{q: f'{v:.2f}' for q, v in zip(('x', 'y', 'width', 'height'), box)}}))
        open(f"{d}/{f.replace('.svg', '-lit.svg')}", 'w').write(E.tostring(root, encoding='unicode'))
    print(ID, f, tot // 1024, 'KB')
for f in (sys.argv[2:] or ['cover.svg']): one(sys.argv[1], f)
