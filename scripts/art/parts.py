#!/usr/bin/env python3
"""Numbers the parts of a design's pictures and draws the numbers on them: python3 scripts/art/parts.py <id> cover scene wide → /tmp/l/<id>-<which>.jpg
Used to write the direction files of scripts/art/live.py. Needs lxml, pillow, node and sharp (SHARP=/path/to/node_modules)."""
import sys, os, json, subprocess
from lxml import etree as E
S = 'http://www.w3.org/2000/svg'; q = lambda t: '{%s}%s' % (S, t); lab = lambda p: '.'.join(map(str, p))
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/engine/templates/')
JS = '''const sharp=require('sharp'),fs=require('fs');const J=JSON.parse(fs.readFileSync(0)),H=+process.argv[1];(async()=>{const o={};let i=0;await Promise.all([...Array(6)].map(async()=>{while(i<J.length){const [n,s]=J[i++];const {data,info}=await sharp(Buffer.from(s),{limitInputPixels:false,unlimited:true}).resize({height:H}).ensureAlpha().raw().toBuffer({resolveWithObject:true});let x0=1e9,y0=1e9,x1=-1,y1=-1;for(let y=0;y<info.height;y++)for(let x=0;x<info.width;x++)if(data[(y*info.width+x)*4+3]>8){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y}if(x1>=0)o[n]=[x0,y0,x1+1,y1+1]}}));console.log(JSON.stringify(o))})()'''
JSM = '''const sharp=require('sharp'),fs=require('fs');const J=JSON.parse(fs.readFileSync(0)),H=+process.argv[1];(async()=>{const o={};let i=0;await Promise.all([...Array(6)].map(async()=>{while(i<J.length){const [n,s]=J[i++];const {data,info}=await sharp(Buffer.from(s),{unlimited:true}).resize({height:H}).ensureAlpha().extractChannel(3).raw().toBuffer({resolveWithObject:true});o[n]=[info.width,info.height,data.toString('base64')]}}));console.log(JSON.stringify(o))})()'''
ENV = {**os.environ, 'NODE_PATH': os.environ.get('SHARP', '/tmp/rs/node_modules')}
def parts(root):
    out = []
    def walk(e, path, depth):
        for i, k in enumerate([k for k in e if isinstance(k.tag, str) and k.tag != q('defs')]):
            p = path + [i]; plain = k.tag == q('g') and not any(k.get(a) for a in ('transform', 'filter', 'clip-path', 'mask', 'class', 'opacity')) and 1 < len(k) < 40 and depth < 3
            if plain: walk(k, p, depth + 1)
            else: out.append((p, k))
    walk(root, [], 0)
    if len(out) < 3:   # the whole picture sits in one moved group: number what is inside it, each piece keeping the move
        import copy
        full = []
        for p, k in out:
            kids = [c for c in k if isinstance(c.tag, str)]
            if k.tag == q('g') and set(k.keys()) == {'transform'} and 1 < len(kids) < 80:
                for i, c in enumerate(kids): g = E.Element(q('g'), nsmap=k.nsmap); g.set('transform', k.get('transform')); g.append(copy.deepcopy(c)); full.append((p + [i], g))
            else: full.append((p, k))
        out = full
    return out
def boxes(jobs, vb, H=None):
    V = [float(x) for x in vb.split()]; H = H or 820; r = subprocess.run(['node', '-e', JS, str(H)], input=json.dumps(jobs), capture_output=True, text=True, env=ENV)
    if r.returncode: raise SystemExit(r.stderr[:600])
    s = V[3] / H; return {k: [V[0] + b[0] * s, V[1] + b[1] * s, V[0] + b[2] * s, V[1] + b[3] * s] for k, b in json.loads(r.stdout).items()}
def masks(jobs, H=205, t=48):
    import base64, numpy as np
    r = subprocess.run(['node', '-e', JSM, str(H)], input=json.dumps(jobs), capture_output=True, text=True, env=ENV)
    if r.returncode: raise SystemExit(r.stderr[:600])
    return {k: np.frombuffer(base64.b64decode(b), np.uint8).reshape(h, w) > t for k, (w, h, b) in json.loads(r.stdout).items()}
def grow(m, n=2):
    import numpy as np
    for _ in range(n):
        g = m.copy(); g[1:] |= m[:-1]; g[:-1] |= m[1:]; g[:, 1:] |= m[:, :-1]; g[:, :-1] |= m[:, 1:]; m = g
    return m
def png(svg, out, h): subprocess.run(['node', '-e', "require('sharp')(process.argv[1],{density:150,unlimited:true}).resize({height:+process.argv[3]}).png().toFile(process.argv[2])", svg, out, str(h)], check=True, env=ENV)
def main(id, w):
    from PIL import Image, ImageDraw, ImageFont
    f = f'{T}{id}/assets/{w}.svg'; root = E.parse(f, E.XMLParser(huge_tree=True)).getroot(); vb = root.get('viewBox'); V = [float(x) for x in vb.split()]
    defs = ''.join(E.tostring(d).decode() for d in root.findall(q('defs'))); P = parts(root)
    B = boxes([(lab(p), f'<svg xmlns="{S}" viewBox="{vb}">{defs}{E.tostring(k, with_tail=False).decode()}</svg>') for p, k in P], vb, 410)
    o = f'/tmp/l/{id}-{w}.jpg'; os.makedirs('/tmp/l', exist_ok=True); H = 1300 if V[3] > V[2] else 1000; png(f, o + '.png', H); im = Image.open(o + '.png').convert('RGB'); os.remove(o + '.png'); z = H / V[3]; d = ImageDraw.Draw(im); fn = ImageFont.load_default(17)
    for p, k in P:
        n = lab(p); b = B.get(n); c = k.get('class') or ''; c = '.' + c if c else ''; t = k.tag.split('}')[1]
        if not b: continue
        x, y, X, Y = [round(v) for v in b]; print(f'{n}{c or ("" if t == "g" else " " + t)} {x},{y} {X - x}x{Y - y}', end=' | ')
        if (X - x) * (Y - y) > V[2] * V[3] * .8: continue
        cx, cy = (x + X) / 2 * z, (y + Y) / 2 * z; d.rectangle((x * z, y * z, X * z, Y * z), outline='#0ff'); r = d.textbbox((cx, cy), n, font=fn, anchor='mm'); d.rectangle((r[0] - 2, r[1] - 1, r[2] + 2, r[3] + 1), fill='#000'); d.text((cx, cy), n, font=fn, fill='#fff', anchor='mm')
    im.save(o, quality=80); print()
if __name__ == '__main__':
    for a in sys.argv[2:]: print('==', sys.argv[1], a); main(sys.argv[1], a)
