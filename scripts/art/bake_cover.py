# bake_cover.py <id> [file]: lights a whole drawing file of a design (assets/cover.svg) into one picture, assets/cover-lit.webp
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bake as B; from bake import *
_sh = B.shade
def near(g, m, col, s, *a, **q):      # the same light, worked out only round the shape: many times quicker on a large drawing
    ys, xs = np.where(m > .01)
    if not len(ys): return
    p = int(14 * s); w = (slice(max(0, ys.min() - p), ys.max() + p), slice(max(0, xs.min() - p), xs.max() + p)); v = g[w].copy(); _sh(v, m[w], col[w], s, *a, **q); g[w] = v
B.shade = near
def flat(e, inh, T='', C=None):      # as in bake.py, but a clip keeps the place it was drawn in when the shapes under it are moved
    st = dict(inh); [st.__setitem__(k, e.attrib[k]) for k in INH if k in e.attrib and k != 'opacity']; st['opacity'] = float(inh.get('opacity', 1)) * float(e.attrib.get('opacity', 1)); T2 = (T + ' ' + e.attrib.get('transform', '')).strip(); cp = e.attrib.get('clip-path')
    if tag(e) == 'g': return [q for ch in e for q in flat(ch, st, T2, (cp, T2) if cp else C)]
    if tag(e) not in SH: return []
    x = copy.deepcopy(e); [x.attrib.pop(k, None) for k in INH + ('transform', 'clip-path')]; x.tail = None; x = E.tostring(x, encoding='unicode'); C = (cp, T2) if cp else C
    return [(f'<g clip-path="{C[0]}"><g transform="{T2[len(C[1]):].strip()}">{x}</g></g>'.replace(' transform=""', ''), st, C[1])] if C else [(x, st, T2)]
def one(ID, f='cover.svg', k=3.2):
    d = f'{ROOT}/public/engine/templates/{ID}/assets'; root = E.fromstring(open(f'{d}/{f}').read()); vb = [float(v) for v in root.attrib['viewBox'].split()]; defs = re.sub(r'xmlns="[^"]*"', '', ''.join(E.tostring(x, encoding='unicode') for x in root.iter(f'{{{NS}}}defs')))
    sh = [q for e in root if tag(e) not in ('defs', 'style', 'title') for q in flat(e, {'opacity': 1})]; g = bake(sh, vb, k, defs, vb, max(vb[2:]) * .04)
    if os.environ.get('SHOW'): print(len(sh), g[..., 3].min())
    text = [E.tostring(x, encoding='unicode') for x in root.iter(f'{{{NS}}}text')]
    if text:      # words lie on top, as they are drawn
        def keep(e): 
            for c in list(e):
                if tag(c) in ('text', 'defs', 'tspan'): continue
                if any(tag(x) == 'text' for x in c.iter()): keep(c)
                else: e.remove(c)
        keep(root); r = np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=E.tostring(root), output_width=g.shape[1], output_height=g.shape[0]))).convert('RGBA'), float) / 255; a = r[..., 3:]; g[..., :3] = g[..., :3] * (1 - a) + r[..., :3] * a
    im = Image.fromarray((np.clip(g, 0, 1) * 255).astype('uint8'), 'RGBA'); im = im.convert('RGB') if g[..., 3].min() > .99 else im; n = f.replace('.svg', '-lit.webp'); im.resize((int(vb[2] * 2.7), int(vb[3] * 2.7)), Image.LANCZOS).save(f'{d}/{n}', quality=82, method=5); print(ID, im.size, os.path.getsize(f'{d}/{n}') // 1024, 'KB')
one(*sys.argv[1:3])
