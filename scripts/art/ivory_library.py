"""NYOTLY Design Library — Luxury Ivory Floral Wedding: preserve originals, extract production assets, write the catalogue.

usage:  python3 -I scripts/art/ivory_library.py <folder with the uploaded files>
Re-runnable. Originals are copied byte-for-byte and never overwritten. Assets are versioned (-v1); a replacement ships as -v2.
  design-library/originals/ivory-floral-wedding/<nn>-<name>.<ext>   untouched originals (private, not deployed)
  design-library/ivory-floral-wedding/<category>/<asset>-v1.png     production master (lossless)
  public/library/ivory-floral-wedding/<category>/<asset>-v1.webp    delivery (+ -800)
  design-library/ivory-floral-wedding/catalogue.json                full metadata · public/library/.../catalogue.json (no paths)
"""
import sys, json, shutil, hashlib, pathlib
from math import gcd
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
KEY, THEME, OCC = 'ivory-floral-wedding', 'Luxury Ivory Floral Wedding', 'Marriage & Wedding'
ORIG = ROOT / 'design-library/originals' / KEY; MASTER = ROOT / 'design-library' / KEY; PUB = ROOT / 'public/library' / KEY

# (upload id, archive name, description, how it is used)
ORIGINALS = [
  ('ca32560b-image.png', '01-envelope-back.png', 'Embossed ivory envelope back (full screen)', 'asset'),
  ('32dfafac-image.png', '02-sheet-mithila-mix-a.png', 'Combined sheet (Mithila-style frames, envelope, icons)', 'reference only — combined sheet'),
  ('dbecbb83-image.png', '03-sheet-mithila-mix-b.png', 'Combined sheet on black (Mithila-style frames, envelope, icons)', 'reference only — combined sheet'),
  ('46069d1a-image.webp', '04-flap-top.webp', 'Top envelope flap', 'asset'),
  ('3c261c16-image.webp', '05-flap-bottom.webp', 'Bottom envelope flap', 'asset'),
  ('f083ffa1-image.webp', '06-flap-left.webp', 'Left envelope flap', 'asset'),
  ('57429aec-image.webp', '07-flap-right.webp', 'Right envelope flap', 'asset'),
  ('28e7bfab-image.webp', '08-wax-seal.webp', 'Ivory lotus wax seal', 'asset'),
  ('7f383cae-image.webp', '09-cover-scene.webp', 'Cover scene: arch, lanterns, florals, couple', 'asset'),
  ('f334c3a2-image.webp', '10-arch-frame.webp', 'Floral arch frame with lanterns', 'asset'),
  ('eb4157c3-image.webp', '11-floral-corner.webp', 'Lily and rose floral corner', 'asset'),
  ('9a774c5f-image.webp', '12-gold-foil.webp', 'Gold foil texture', 'asset'),
  ('903f480d-image.webp', '13-paper-ivory.webp', 'Plain ivory paper background', 'asset'),
  ('d2b57132-image.png', '14-icons-badges-row.png', 'Timeline icons, arched badges, one row (transparent)', 'alternative icon set'),
  ('0d3f10cf-image.png', '15-icons-line-checker.png', 'Timeline icons, line art — checkerboard painted in, NOT transparent', 'reference only — fake transparency'),
  ('149573f8-image.webp', '16-icons-badges.webp', 'Timeline icons, arched badges, two rows (transparent)', 'source of the timeline icons'),
  ('598da556-image.png', '17-icons-badges-checker.png', 'Timeline icons in arched frames — checkerboard painted in, NOT transparent', 'reference only — fake transparency'),
  ('f8be5c55-image.png', '18-icons-line-checker-b.png', 'Timeline icons, line art with lotus — checkerboard painted in, NOT transparent', 'reference only — fake transparency'),
]
SRC_OF = {o[1].split('-', 1)[0]: o[1] for o in ORIGINALS}

A = []
def add(name, src, cat, usage, box=None, clean=0, mode='keep', status='approved', note=''):
  A.append(dict(name=name, src=src, cat=cat, usage=usage, box=box, clean=clean, mode=mode, status=status, note=note))
add('ivory-envelope-back', '01', 'envelope', 'Envelope background behind the four flaps', mode='opaque')
add('ivory-flap-top', '04', 'envelope', 'Top flap (opens upward)')
add('ivory-flap-bottom', '05', 'envelope', 'Bottom flap (opens downward)')
add('ivory-flap-left', '06', 'envelope', 'Left flap (opens to the left)')
add('ivory-flap-right', '07', 'envelope', 'Right flap (opens to the right)')
add('ivory-wax-seal', '08', 'wax-seal', 'Lotus wax seal on the envelope')
add('ivory-cover-scene', '09', 'cover', 'Cover: couple under the arch, names in the open space above', mode='opaque')
add('ivory-arch-frame', '10', 'arch', 'Arch frame for the names / invitation card')
add('ivory-floral-corner', '11', 'florals', 'Floral corner (top-left; mirror for other corners)', clean=70, note='Faint haze at the outer edge removed (alpha below 70 cleared).')
add('ivory-gold-foil', '12', 'textures', 'Gold foil — scratch-to-reveal surface', mode='opaque')
add('ivory-paper', '13', 'paper', 'Plain ivory paper — page background', mode='opaque')
ICONS = [('mehendi', (68, 12, 500, 380)), ('haldi', (572, 12, 1000, 380)), ('sangeet', (1064, 12, 1488, 380)), ('baraat', (1544, 8, 1984, 376)),
         ('vivah', (296, 372, 740, 740)), ('dinner', (808, 376, 1252, 740)), ('reception', (1316, 372, 1760, 740))]
for n, b in ICONS: add(f'ivory-icon-{n}', '16', 'icons', f'Timeline icon — {n}', box=b, clean=40)

CATS = {'envelope': 'Envelope assets', 'wax-seal': 'Wax seal', 'cover': 'Cover scene', 'arch': 'Arch frame', 'florals': 'Floral decorations',
        'dividers': 'Dividers', 'textures': 'Gold foil texture', 'paper': 'Paper backgrounds', 'icons': 'Timeline icons'}

def trim(im, pad=4):
  bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
  if not bb: return im
  return im.crop((max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.width, bb[2] + pad), min(im.height, bb[3] + pad)))
def alpha_ok(im):
  if im.mode != 'RGBA': return False
  h = im.getchannel('A').histogram(); n = im.width * im.height
  return sum(h[:16]) / n > .02 and sum(h[240:]) / n > .1

if SRC is None: sys.exit(__doc__)
ORIG.mkdir(parents=True, exist_ok=True)
originals = []
for up, name, desc, use in ORIGINALS:
  dst = ORIG / name
  if not dst.exists(): shutil.copyfile(SRC / up, dst)
  im = Image.open(dst)
  originals.append(dict(file=f'design-library/originals/{KEY}/{name}', description=desc, use=use, width=im.width, height=im.height, mode=im.mode,
                        transparency='genuine alpha' if alpha_ok(im.convert('RGBA')) and 'A' in im.mode else ('none (checkerboard painted into the image)' if 'checker' in name else 'none'),
                        sha256=hashlib.sha256(dst.read_bytes()).hexdigest()))
records = []
for a in A:
  im = Image.open(ORIG / SRC_OF[a['src']])
  if a['box']: im = im.crop(a['box'])
  if a['mode'] == 'opaque': im = im.convert('RGB')
  else:
    im = im.convert('RGBA')
    if a['clean']:
      r, g, b, al = im.split(); t = a['clean']; al = al.point(lambda v: 0 if v < t else v); im = Image.merge('RGBA', (r, g, b, al))
    im = trim(im)
  mp = MASTER / a['cat'] / f"{a['name']}-v1.png"; mp.parent.mkdir(parents=True, exist_ok=True); im.save(mp, optimize=True)
  pp = PUB / a['cat'] / f"{a['name']}-v1.webp"; pp.parent.mkdir(parents=True, exist_ok=True)
  im.save(pp, quality=90 if im.mode == 'RGBA' else 86, method=6)
  dl = [f"/library/{KEY}/{a['cat']}/{a['name']}-v1.webp"]
  if im.width > 800:
    im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(PUB / a['cat'] / f"{a['name']}-v1-800.webp", quality=86, method=6)
    dl.append(f"/library/{KEY}/{a['cat']}/{a['name']}-v1-800.webp")
  g = gcd(im.width, im.height); transparent = im.mode == 'RGBA'
  big = im.width >= 2400 or (a['cat'] in ('cover', 'envelope', 'paper') and im.height >= 2532)
  records.append(dict(id=f"ivf-{a['name'].removeprefix('ivory-')}-v1", name=a['name'], occasion=OCC, theme=THEME, category=CATS[a['cat']], category_key=a['cat'],
    master=str(mp.relative_to(ROOT)), delivery=dl, format='PNG master · WebP delivery', width=im.width, height=im.height, aspect_ratio=f'{im.width // g}:{im.height // g}',
    transparent=transparent, transparency_verified=transparent and alpha_ok(im), source=f"design-library/originals/{KEY}/{SRC_OF[a['src']]}", source_box=a['box'],
    usage=a['usage'], approval_status=a['status'], meets_resolution_standard=big, needs_regeneration=not big,
    notes=a['note'] or ('' if big else 'Below the 2400 px / 1170×2532 standard — usable on phones; regenerate larger for large screens.'), version=1))
out = dict(library='NYOTLY Design Library', theme=THEME, theme_key=KEY, occasion=OCC, generated_by='scripts/art/ivory_library.py', originals=originals, assets=records)
(MASTER / 'catalogue.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
PK = ('id', 'name', 'occasion', 'theme', 'category', 'category_key', 'delivery', 'width', 'height', 'aspect_ratio', 'transparent', 'usage', 'approval_status', 'needs_regeneration', 'notes', 'version')
(PUB / 'catalogue.json').write_text(json.dumps(dict(theme=THEME, theme_key=KEY, occasion=OCC, assets=[{k: r[k] for k in PK} for r in records]), ensure_ascii=False))
print(f'{len(records)} assets · {sum(r["transparent"] for r in records)} transparent · {len(originals)} originals kept')
