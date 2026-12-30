# bake.py <id>: lights the drawings of a design. Every still run of shapes becomes one picture (assets/r-<name>.webp); groups with a class, text and roads stay as they are and keep moving.
import sys, re, json, hashlib, subprocess, io, os, copy
sys.path.insert(0, os.environ.get('KIT', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lit')))
import numpy as np, cairosvg
from PIL import Image
from scipy import ndimage as nd
from xml.etree import ElementTree as E
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')) if 'REPO' not in os.environ else os.environ['REPO']
NS = 'http://www.w3.org/2000/svg'; E.register_namespace('', NS); INH = ('fill', 'stroke', 'stroke-width', 'stroke-linecap', 'stroke-linejoin', 'opacity', 'stroke-dasharray', 'fill-rule', 'fill-opacity')
SH = ('path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline')
tag = lambda e: e.tag.split('}')[-1]
def key(t):
    t = re.sub(r'<g class="is-raah">[\s\S]*?</g>', '<g class="is-raah"></g>', t); a = 5381
    for c in t: a = ((a * 33) & 0xffffffffffffffff); a = ((a & 0xffffffff) ^ ord(c)) & 0xffffffff
    D = '0123456789abcdefghijklmnopqrstuvwxyz'; o = ''
    while a: o = D[a % 36] + o; a //= 36
    return o or '0'
blur = lambda a, s: nd.gaussian_filter(a, s) if s else a
def ras(x, box, s, defs=''):
    W, H = [max(2, int(round(v * s))) for v in box[2:]]; t = f'<svg xmlns="{NS}" viewBox="{box[0]:.3f} {box[1]:.3f} {box[2]:.3f} {box[3]:.3f}" width="{W}" height="{H}">{defs}{x}</svg>'
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(bytestring=t.encode(), output_width=W, output_height=H))).convert('RGBA'), float) / 255
def colour(c):
    c = (c or '#000').strip(); named = {'white': '#ffffff', 'black': '#000000', 'red': '#ff0000'}; c = named.get(c, c)
    if c.startswith('#'): c = c[1:]; c = ''.join(z * 2 for z in c) if len(c) == 3 else c; return np.array([int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)])
    m = re.findall(r'[\d.]+', c); return np.array([float(v) / 255 for v in m[:3]]) if c.startswith('rgb') and len(m) > 2 else None
alpha = lambda c: float(re.findall(r'[\d.]+', c)[3]) if c.startswith('rgba') else 1.
rng = np.random.default_rng(4)
def shade(g, m, col, s, big, line, rmax, k=.9, sp=.2):       # one shape in relief: a pillowed edge, light from the upper left, a soft shadow on what lies under it
    H, W = m.shape; on = m > .5
    if not on.any(): 
        a = m[..., None]; g[..., :3] = g[..., :3] * (1 - a) + col * a; g[..., 3] = g[..., 3] + m * (1 - g[..., 3]); return
    if not big: d = max(1, int(2.6 * s)); sh = blur(np.roll(m, (d, int(d * .5)), (0, 1)), 2.6 * s) * .34; g[..., :3] *= (1 - np.clip(sh * (1 - m), 0, 1))[..., None]
    dt = nd.distance_transform_edt(np.pad(on, 1))[1:-1, 1:-1]; inr = dt.max(); R = 3 * s if big else np.clip((.95 if line else .62) * inr, 1.2, rmax * s); q = 1 - np.clip(dt / R, 0, 1); h = blur(R * np.sqrt(np.clip(1 - q * q, 0, 1)), max(.8, .5 * s)); gy, gx = np.gradient(h)
    n = np.stack([-gx * k, -gy * k, np.ones_like(h)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); L = np.clip(n @ np.array([-.42, -.62, .66]), 0, 1); t = .12 + .62 * L ** 1.3; spec = np.clip(n @ np.array([-.2, -.34, .92]), 0, 1) ** 46 * (0 if big else sp)
    f = np.interp(t, [0, .25, .48, 1], [.36, .7, 1, 1]); w = np.interp(t, [0, .48, .66, 1], [0, 0, .24, .6]); tex = 1 + GR[:H, :W] * (.026 if not line else .018) * (1.25 - .6 * col.mean(-1)); yy = np.linspace(1.05, .93, H)[:, None] if not line else 1
    c = col * f[..., None]; c = c + (1 - c) * w[..., None]; c = np.clip(c * (tex * yy)[..., None] + spec[..., None], 0, 1); a = m[..., None]; g[..., :3] = c * a + g[..., :3] * (1 - a); g[..., 3] = m + g[..., 3] * (1 - m)
GR = nd.gaussian_filter(rng.standard_normal((3200, 3200)), (1.1, 1.1)); GR /= GR.std()
def flat(e, inh, T=''):      # the shapes of a still element, with what they inherit
    st = dict(inh); 
    for k in INH:
        if k in e.attrib and k != 'opacity': st[k] = e.attrib[k]
    st['opacity'] = float(inh.get('opacity', 1)) * float(e.attrib.get('opacity', 1)); T2 = T + (' ' + e.attrib['transform'] if 'transform' in e.attrib else ''); cp = e.attrib.get('clip-path')
    if tag(e) == 'g': return [q for ch in e for q in flat(ch, {**st, **({'_clip': cp} if cp else {})}, T2)]
    if tag(e) not in SH: return []
    x = copy.deepcopy(e); [x.attrib.pop(k, None) for k in INH + ('transform',)]; x.tail = None; return [(E.tostring(x, encoding='unicode'), st, T2.strip())]
def bake(shapes, box, s, defs, vb, rmax):
    W, H = [max(2, int(round(v * s))) for v in box[2:]]; g = np.zeros((H, W, 4)); area = vb[2] * vb[3] * s * s
    for x, st, T in shapes:
        fill, stroke = st.get('fill', '#000'), st.get('stroke', 'none'); sw = float(st.get('stroke-width', 1)); op = st['opacity'] * float(st.get('fill-opacity', 1)) * alpha(fill if fill != 'none' else stroke); wrap = lambda a, x=x, T=T: f'<g transform="{T}">' * bool(T) + f'<g {a} stroke-linejoin="round" stroke-linecap="{st.get("stroke-linecap", "butt")}" fill-rule="{st.get("fill-rule", "nonzero")}"' + (f' stroke-dasharray="{st["stroke-dasharray"]}"' if st.get('stroke-dasharray') and fill == 'none' else '') + (f' clip-path="{st["_clip"]}"' if '_clip' in st else '') + f'>{x}</g>' + '</g>' * bool(T)
        ec = colour(stroke) if stroke not in ('none', None) and 'url' not in stroke else None; edge = ec is not None and (ec @ [.3, .59, .11] < .42 and sw <= 4.5)
        if fill != 'none':
            r = ras(wrap(f'fill="{"#fff" if "url" not in fill else fill}" stroke="none"'), box, s, defs); m = r[..., 3]
            col = r[..., :3] if 'url' in fill else np.broadcast_to(colour(fill), r[..., :3].shape)
            if ec is not None and edge and 'url' not in fill: m = np.maximum(m, ras(wrap(f'fill="#fff" stroke="#fff" stroke-width="{sw}"'), box, s, defs)[..., 3])
            big = m.sum() > .62 * area
            if op < .97 or 'url' in fill and m.min() > .9: a = (m * op)[..., None]; g[..., :3] = np.where(g[..., 3:] > 0, g[..., :3] * (1 - a) + col * a, col); g[..., 3] = g[..., 3] + a[..., 0] * (1 - g[..., 3])
            else: shade(g, m, col, s, big, False, rmax)
        if ec is not None and not (edge and fill != 'none') and sw > .4:
            m = ras(wrap(f'fill="none" stroke="#fff" stroke-width="{sw}"'), box, s, defs)[..., 3]
            if op < .97: a = (m * op)[..., None]; g[..., :3] = np.where(g[..., 3:] > 0, g[..., :3] * (1 - a) + ec * a, ec); g[..., 3] = g[..., 3] + a[..., 0] * (1 - g[..., 3])
            else: shade(g, m, np.broadcast_to(ec, g[..., :3].shape), s, False, True, rmax)
    return g
def run(ID):
    d = f'{ROOT}/public/engine/templates/{ID}'; css = open(f'{d}/theme.css').read(); likha = lambda days: json.loads(subprocess.run(['node', '--import', './scripts/art/collect-hook.mjs', 'scripts/art/collect.mjs', ID, str(days)], cwd=ROOT, capture_output=True, text=True, check=True).stdout); marks, later = likha(0), {key(t) for t in likha(-3)}; daily = [t for t in marks if key(t) not in later]; marks = [t for t in marks if key(t) in later]   # what changes with the day is left as it is
    if daily: print(ID, 'changes every day:', daily[0][:90])
   
    drawn = {c for r in re.findall(r'([^{}]+)\{([^{}]*)\}', css) if re.search(r'(?:^|;)\s*(?:fill|stroke|stroke-dash\w*|d)\s*:', r[1]) for c in re.findall(r'\.([\w-]+)', r[0])}
    conf = json.load(open(f'{d}/bake.json')) if os.path.exists(f'{d}/bake.json') else {}; P, seen, tot = {}, {}, 0
    for t in marks:
        src = t; t = re.sub(r'<(\w+)((?:\s+[\w:-]+="[^"]*")+)', lambda q: '<' + q[1] + ''.join(f' {k}="{v}"' for k, v in reversed({k: v for k, v in reversed(re.findall(r'([\w:-]+)="([^"]*)"', q[2]))}.items())), t)   # a second attribute of the same name is dropped, as a browser does
        try: root = E.fromstring(t if 'xmlns' in t else t.replace('<svg', f'<svg xmlns="{NS}"', 1))
        except E.ParseError as x: print('unread', x, t[:90]); continue
        if tag(root) != 'svg' or 'viewBox' not in root.attrib: continue
        vb = [float(v) for v in root.attrib['viewBox'].split()]; big = max(vb[2:]); s0 = (860 if big >= 170 else 520 if big > 110 else 330) / big; rmax = big * .085
        defs = ''.join(E.tostring(x, encoding='unicode').replace(' xmlns="%s"' % NS, '') for x in root.iter(f'{{{NS}}}defs')); defs = re.sub(r'xmlns="[^"]*"', '', defs)
        def alive(e): return tag(e) not in SH + ('g',) or any(k in e.attrib for k in ('class', 'style', 'pathLength', 'id', 'filter', 'mask', 'data-x')) or any(k in e.attrib and e.attrib[k] not in ('none', 'inherit') and 'url' not in e.attrib[k] and colour(e.attrib[k]) is None for k in ('fill', 'stroke')) or any(alive(c) for c in e)
        def picture(run_, inh, sc):
            nonlocal tot
            sh = [q for e in run_ for q in flat(e, inh)]
            if not sh: return []
            if any('fill' not in st for _, st, _ in sh) and (ID in ('storytelling-day-001', 'trade-show-001') or re.search(r'svg\b[^{},]*\{[^}]*\bfill:', css)): return list(run_)   # its colour comes from the page
            set_ = [c for _, st, _ in sh for c in (st.get('fill', '#000'), st.get('stroke')) if c not in (None, 'none') and 'url' not in c and colour(c) is None]; over = None   # a colour that the page sets: the shape stays, and its light and shade lie on it
            if set_:
                if len(sh) != 1 or len(run_) != 1: return list(run_)
                over = copy.deepcopy(run_[0]); x, st, T = sh[0]; st = {**st}; line_ = st.get('fill') == 'none'; st['stroke' if line_ else 'fill'] = '#808080'
                if not line_: st['stroke'] = 'none'
                sh = [(x, st, T)]
            s = min(s0 * sc, 6); m = .6; box = [vb[0] - vb[2] * m, vb[1] - vb[3] * m, vb[2] * (1 + 2 * m), vb[3] * (1 + 2 * m)] if sc == 1 and not inh.get('_moved') else [-big * 1.3 / min(sc, 1), -big * 1.3 / min(sc, 1), big * 2.6 / min(sc, 1), big * 2.6 / min(sc, 1)]
            q = .25 * s; a = sum(ras(f'<g transform="{T}">{x}</g>'.replace('<g transform="">', '<g>') if False else (f'<g transform="{T}">' * bool(T) + f'<g fill="{"none" if st.get("fill") == "none" else "#000"}" stroke="{"none" if st.get("stroke", "none") == "none" else "#000"}" stroke-width="{st.get("stroke-width", 1)}" stroke-linecap="round" stroke-linejoin="round">{x}</g>' + '</g>' * bool(T)), box, q)[..., 3] for x, st, T in sh); ys, xs = np.where(a > .02)
            if not len(ys): return list(run_)
            b = [box[0] + (xs.min() - 1) / q, box[1] + (ys.min() - 1) / q, (xs.max() - xs.min() + 3) / q, (ys.max() - ys.min() + 3) / q]
            if '_clipbox' in inh or inh.get('_clip') or True and not inh.get('_moved') and tag(root) == 'svg' and inh.get('_inclip'): x0, y0 = max(b[0], vb[0]), max(b[1], vb[1]); b = [x0, y0, min(b[0] + b[2], vb[0] + vb[2]) - x0, min(b[1] + b[3], vb[1] + vb[3]) - y0]
            if b[2] <= 0 or b[3] <= 0: return []
            g = bake(sh, b, s, defs, vb, rmax)
            if over is not None: v = g[..., :3].mean(-1) / np.maximum(1, 1) - .5; g = np.dstack([np.repeat((v > 0)[..., None] * 1., 3, -1), np.clip(np.abs(v) * 1.9, 0, .8) * g[..., 3]])
            im = Image.fromarray((np.clip(g, 0, 1) * 255).astype('uint8'), 'RGBA'); hx = hashlib.sha1(im.tobytes()).hexdigest()[:8]; n = f'r-{hx}.webp'
            if n not in seen: im.save(f'{d}/assets/{n}', quality=84, method=5); seen[n] = os.path.getsize(f'{d}/assets/{n}'); tot += seen[n]
            i = E.Element(f'{{{NS}}}image', {'href': f'/engine/templates/{ID}/assets/{n}', **{k: f'{v:.2f}' for k, v in zip(('x', 'y', 'width', 'height'), b)}}); return [i] if over is None else [over, i]
        def walk(e, inh, sc):
            st = dict(inh)
            for k in INH:
                if k in e.attrib and k != 'opacity': st[k] = e.attrib[k]
            if 'transform' in e.attrib or 'class' in e.attrib: st['_moved'] = True
            if 'clip-path' in e.attrib: st['_inclip'] = True; st.pop('_moved', None)
            for v in re.findall(r'scale\(([-\d.]+)', e.attrib.get('transform', '')): sc = sc * abs(float(v)) or sc
            out, buf = [], []
            def flush():
                if buf: out.extend(picture(buf[:], st, sc)); buf.clear()
            for c in list(e):
                if tag(c) == 'g' and c.attrib.get('class') == 'is-raah': flush(); out.append(c)
                elif not alive(c): buf.append(c)
                else:
                    flush(); cl = c.attrib.get('class', '').split()
                    if tag(c) == 'g' and not drawn & set(cl): walk(c, st, sc); out.append(c)
                    elif tag(c) in SH and not drawn & set(cl) and 'pathLength' not in c.attrib and 'id' not in c.attrib:
                        g = E.Element(f'{{{NS}}}g', {k: c.attrib[k] for k in ('class', 'style') if k in c.attrib}); x = copy.deepcopy(c); [x.attrib.pop(k, None) for k in ('class', 'style')]; r = picture([x], {**st, '_moved': True}, sc); g.extend(r); out.append(g if r else c)
                    elif tag(c) in SH and drawn & set(cl) and 'pathLength' not in c.attrib and 'fill' not in c.attrib and 'fill' not in st and not any(re.search(r'\.' + k + r'\b[^{}]*\{[^}]*(?:transform|animation|stroke-dash|opacity|stroke:)', css) for k in cl): x = copy.deepcopy(c); [x.attrib.pop(k, None) for k in ('class', 'style')]; x.attrib['fill'] = 'var(--)'; r = picture([x], {**st, '_moved': True}, sc); out.append(c); out.extend(r[1:])   # filled by the stylesheet: only light and shade
                    else: out.append(c)
            flush(); [e.remove(c) for c in list(e)]; e.extend(out)
        walk(root, {'opacity': 1}, 1); P[key(src)] = E.tostring(root, encoding='unicode').replace('ns0:', '').replace(':ns0', '')
    for f in os.listdir(f'{d}/assets'):
        if re.fullmatch(r'r-[0-9a-f]{8}\.webp', f) and f not in seen: os.remove(f'{d}/assets/{f}')
    open(f'{d}/paint.js', 'w').write('// The lit drawings of this design, by the drawing they stand for (party-kit/paint.js). Made by scripts/art/bake.py; do not edit.\nexport default {\n' + ',\n'.join(f"  '{k}': {json.dumps(v, ensure_ascii=False)}" for k, v in P.items()) + '\n};\n'); print(ID, len(marks), 'drawings,', len(seen), 'pictures,', tot // 1024, 'KB')
if __name__ == '__main__': [run(i) for i in sys.argv[1:]]
