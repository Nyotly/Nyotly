"""NYOTLY Design Library — Mithila Wedding artwork: preserve originals, extract individual assets, write the catalogue.

usage:  python3 -I scripts/art/mithila_library.py <folder with the 11 original sheets>
Re-runnable: originals are copied byte-for-byte (never overwritten if already present); extracted masters and
delivery files are regenerated from the originals. Asset versions are part of filenames (…-v1) so a replacement
ships as -v2 and nothing already published changes.

Output
  design-library/originals/mithila-wedding/batch-NN-<name>.png      untouched originals (private, not deployed)
  design-library/mithila-wedding/<category>/<asset>-v1.png          extracted master (lossless)
  public/library/mithila-wedding/<category>/<asset>-v1.webp         delivery file (+ -800 variant when wider)
  design-library/mithila-wedding/catalogue.json                     searchable metadata for every asset
"""
import sys, json, shutil, hashlib, pathlib
from collections import deque
from PIL import Image, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
ORIG = ROOT / 'design-library/originals/mithila-wedding'
MASTER = ROOT / 'design-library/mithila-wedding'
PUB = ROOT / 'public/library/mithila-wedding'
THEME, OCC = 'Mithila Wedding — Madhubani Heritage', 'Marriage & Wedding'

# ── the 11 original sheets as received (source upload id → archive name) ──
SHEETS = {
  'overview':   ('cec2f61c', 'batch-00-overview-board.png', 'Complete collection overview board'),
  'main':       ('cc5b87dc', 'batch-01-main-artwork.png', 'Batch 1 · entrance, cover, mandap'),
  'couple':     ('0ddd461f', 'batch-02-bride-groom.png', 'Batch 2 · bride, groom, couple, Kohbar scene'),
  'motifs':     ('2817392d', 'batch-03-motifs.png', 'Batch 3 · fish pair, peacock, lotus, turtle'),
  'motifs2':    ('63633241', 'batch-04-motifs-additional.png', 'Batch 4 · bamboo, sun & moon, turtle, parrot'),
  'backs':      ('46c83d33', 'batch-05-section-backgrounds.png', 'Batch 5 · events, gallery, venue, RSVP backgrounds'),
  'frames':     ('50a7690f', 'batch-06-borders-frames.png', 'Batch 6 · frame, corner, divider, arch'),
  'rituals':    ('95182faa', 'batch-07-rituals.png', 'Batch 7 · havan, mehendi, doli, baraat'),
  'textures':   ('c9938686', 'batch-08-textures.png', 'Batch 8 · paper, textile, vermilion fabric, gold'),
  'icons':      ('b0ef1146', 'batch-09-functional-icons.png', 'Batch 9 · 14 functional icons'),
  'animation':  ('65bb4d3b', 'batch-10-animation-concepts.png', 'Batch 10 · animation concept boards'),
}

# ── assets: (id, sheet, category, box, mode, usage, notes) ──
#   mode: 'alpha' = genuine transparency, cleaned · 'cutout' = clean white background removed · 'opaque' = kept as a full image
A = []
def add(name, sheet, cat, box, mode, usage, status='approved', note='', erase=()): A.append(dict(name=name, sheet=sheet, cat=cat, box=box, mode=mode, usage=usage, status=status, note=note, erase=erase))
LOW = 'Extracted from a combined sheet — below the 2400px standard; regenerate at high resolution.'
# Main Artwork
add('mithila-wedding-entrance', 'main', 'main-artwork', (12, 20, 467, 858), 'opaque', 'Opening scene: Kohbar doors with toran and diyas', 'draft', 'Opening needs ~1170×2532 portrait. ' + LOW)
add('mithila-wedding-cover', 'main', 'main-artwork', (493, 20, 940, 858), 'opaque', 'Main cover frame: sun, peacocks, fish and lotus around open space for names', 'draft', 'Primary cover — top regeneration priority (needs ~1170×2532). ' + LOW)
add('mithila-wedding-mandap', 'main', 'main-artwork', (976, 20, 1757, 858), 'opaque', 'Wedding mandap with havan — ceremony section')
# Bride & Groom
add('mithila-bride', 'couple', 'bride-groom', (4, 84, 360, 852), 'alpha', 'Bride illustration — meet the couple')
add('mithila-groom', 'couple', 'bride-groom', (356, 12, 604, 852), 'alpha', 'Groom illustration — meet the couple')
add('mithila-couple', 'couple', 'bride-groom', (632, 28, 1092, 852), 'alpha', 'Bride and groom standing together — cover / closing')
add('mithila-kohbar-scene', 'couple', 'bride-groom', (1104, 60, 1760, 824), 'alpha', 'Couple at the havan under bamboo, sun and moon — Kohbar')
# Traditional Motifs
add('mithila-fish-pair', 'motifs', 'motifs', (12, 24, 792, 544), 'alpha', 'Fish pair with lotus — fertility and good fortune')
add('mithila-peacock', 'motifs', 'motifs', (864, 16, 1516, 552), 'alpha', 'Peacock — love and beauty')
add('mithila-lotus', 'motifs', 'motifs', (28, 564, 732, 992), 'alpha', 'Lotus with buds — purity')
add('mithila-turtle', 'motifs', 'motifs', (776, 600, 1496, 984), 'alpha', 'Turtle — stability')
add('mithila-bamboo', 'motifs2', 'motifs', (24, 20, 752, 520), 'alpha', 'Bamboo grove — lineage (Kohbar)')
add('mithila-sun-moon', 'motifs2', 'motifs', (800, 16, 1512, 524), 'alpha', 'Sun and moon — eternity')
add('mithila-turtle-alt', 'motifs2', 'motifs', (56, 564, 732, 964), 'alpha', 'Turtle variation')
add('mithila-parrot', 'motifs2', 'motifs', (828, 536, 1476, 1012), 'alpha', 'Parrot on branch — love messenger')
add('mithila-elephant', 'overview', 'motifs', (1376, 466, 1533, 606), 'cutout', 'Elephant — prosperity (small)', 'draft', 'Only on the overview board (~150px). ' + LOW)
# Section backgrounds
add('mithila-events-background', 'backs', 'section-backgrounds', (12, 15, 755, 502), 'opaque', 'Events / schedule background: pillars, kalash, toran')
add('mithila-gallery-background', 'backs', 'section-backgrounds', (778, 15, 1522, 502), 'opaque', 'Gallery background: birds and creepers')
add('mithila-venue-background', 'backs', 'section-backgrounds', (12, 522, 755, 1008), 'opaque', 'Venue & map background: village house and road')
add('mithila-rsvp-background', 'backs', 'section-backgrounds', (778, 522, 1522, 1008), 'opaque', 'RSVP & closing background: scalloped arch with fish')
# Borders & frames
add('mithila-wedding-border', 'frames', 'borders-frames', (20, 24, 720, 992), 'alpha', 'Rectangular Madhubani frame (open centre)')
add('mithila-corner', 'frames', 'borders-frames', (768, 20, 1184, 306), 'alpha', 'Corner ornament (top-left; mirror for other corners)')
add('mithila-wedding-divider', 'frames', 'borders-frames', (796, 316, 1464, 448), 'alpha', 'Horizontal lotus divider', note='A stray fragment of the corner ornament (top-left, 32×44px) is erased during extraction.', erase=[(0, 0, 32, 44)])
add('mithila-arch', 'frames', 'borders-frames', (744, 464, 1504, 996), 'alpha', 'Ornamental wedding arch with peacocks and fish')
# Rituals (near-opaque artwork on paper — kept as vignettes)
add('mithila-havan-pheras', 'rituals', 'rituals', (0, 0, 753, 503), 'opaque', 'Havan and pheras — Vivah')
add('mithila-mehendi-hands', 'rituals', 'rituals', (756, 0, 1536, 503), 'opaque', 'Bridal mehendi hands — Mehendi')
add('mithila-doli', 'rituals', 'rituals', (0, 513, 753, 1007), 'opaque', 'Wedding doli — Vidaai / closing')
add('mithila-baraat', 'rituals', 'rituals', (756, 513, 1536, 1007), 'opaque', 'Baraat procession — Baraat / Tilak')
add('mithila-thali', 'overview', 'rituals', (10, 856, 170, 998), 'cutout', 'Puja thali — Tilak (small)', 'draft', LOW)
add('mithila-haldi-bowl', 'overview', 'rituals', (181, 856, 335, 995), 'cutout', 'Haldi bowl — Haldi (small)', 'draft', LOW)
add('mithila-kalash', 'overview', 'rituals', (499, 850, 656, 1001), 'cutout', 'Kalash — Matkor (small)', 'draft', LOW)
add('mithila-kohbar-icon', 'overview', 'rituals', (871, 856, 1049, 995), 'cutout', 'Kohbar motif — Kohbar (small)', 'draft', LOW)
add('mithila-sweets', 'overview', 'rituals', (1069, 859, 1229, 995), 'cutout', 'Sweets — Reception (small)', 'draft', LOW)
# Textures
add('mithila-paper-ivory', 'textures', 'textures', (0, 0, 765, 509), 'opaque', 'Handmade ivory paper (not seamless)', 'approved', 'Not seamless: used stretched/blended, not tiled.')
add('mithila-textile-pattern', 'textures', 'textures', (770, 0, 1536, 509), 'opaque', 'Mithila textile pattern band')
add('mithila-vermilion-fabric', 'textures', 'textures', (0, 515, 765, 1024), 'opaque', 'Vermilion red fabric')
add('mithila-gold-texture', 'textures', 'textures', (770, 515, 1536, 1024), 'opaque', 'Antique gold texture')
# Functional icons (badge on paper; background removed where clean)
ICONS = ['calendar', 'location', 'clock', 'phone', 'hotel', 'parking', 'food', 'travel', 'dress-code', 'weather', 'gift', 'camera', 'music', 'rsvp']
GRID = [(28, 30, 330, 330), (330, 30, 628, 330), (628, 30, 912, 330), (912, 30, 1206, 330), (1206, 30, 1510, 330),
        (28, 345, 330, 652), (330, 345, 628, 652), (628, 345, 912, 652), (912, 345, 1206, 652), (1206, 345, 1510, 652),
        (110, 668, 430, 985), (440, 668, 760, 985), (775, 668, 1095, 985), (1105, 668, 1425, 985)]
for n, b in zip(ICONS, GRID): add(f'mithila-icon-{n}', 'icons', 'icons', b, 'opaque', f'Functional icon — {n.replace("-", " ")}', 'draft',
    'Badge fill matches the paper, so the background cannot be removed cleanly (tested); shown with a soft edge fade. Regenerate as transparent PNG. ' + LOW)
# Animation concepts (reference boards — not production frames)
for n, b, u in [('envelope-opening', (10, 15, 443, 534), 'Envelope opening concept'), ('door-opening', (465, 15, 1073, 534), 'Kohbar door opening concept'),
                ('floating-peacock', (1077, 15, 1516, 534), 'Floating peacock & lotus concept'), ('baraat-motion', (10, 563, 443, 1001), 'Baraat movement concept'),
                ('varmala', (465, 563, 1073, 1001), 'Varmala ceremony sequence concept'), ('havan-flame', (1077, 563, 1516, 1001), 'Havan flame growth concept')]:
    add(f'mithila-concept-{n}', 'animation', 'animation', b, 'opaque', u, 'draft', 'Concept board (arrows, ghosted frames) — reference for motion, not a production asset.')

# ── helpers ──
def clean_alpha(im):
    """Genuine transparency: drop faint halo, firm up the body, keep only real artwork (remove stray specks)."""
    r, g, b, a = im.split()
    a = a.point(lambda v: 0 if v < 48 else 255 if v > 210 else int((v - 48) * 255 / 162))
    small = a.resize((max(1, im.width // 2), max(1, im.height // 2)))
    W, H = small.size; px = small.load(); seen = bytearray(W * H); keep = Image.new('L', small.size, 0); kp = keep.load(); comps = []
    for y in range(H):
        for x in range(W):
            if px[x, y] > 40 and not seen[y * W + x]:
                q = deque([(x, y)]); seen[y * W + x] = 1; pts = []
                while q:
                    cx, cy = q.popleft(); pts.append((cx, cy))
                    for nx, ny in ((cx + 1, cy), (cx - 1, cy), (cx, cy + 1), (cx, cy - 1)):
                        if 0 <= nx < W and 0 <= ny < H and not seen[ny * W + nx] and px[nx, ny] > 40: seen[ny * W + nx] = 1; q.append((nx, ny))
                comps.append(pts)
    big = max((len(c) for c in comps), default=0)
    for c in comps:
        if len(c) >= max(30, big * .004):
            for x, y in c: kp[x, y] = 255
    keep = keep.resize(im.size).filter(ImageFilter.MaxFilter(5))
    a = Image.composite(a, Image.new('L', im.size, 0), keep)
    return Image.merge('RGBA', (r, g, b, a))

def flood_cutout(im, is_bg):
    """Remove a background only where it is connected to the edge and matches clearly (clean white/paper)."""
    im = im.convert('RGBA'); W, H = im.size; px = im.load(); seen = bytearray(W * H); q = deque()
    for x in range(W): q.extend([(x, 0), (x, H - 1)])
    for y in range(H): q.extend([(0, y), (W - 1, y)])
    while q:
        x, y = q.popleft()
        if not (0 <= x < W and 0 <= y < H) or seen[y * W + x]: continue
        seen[y * W + x] = 1
        if not is_bg(px[x, y]): continue
        px[x, y] = (*px[x, y][:3], 0)
        q.extend([(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)])
    a = im.getchannel('A').filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.6))   # soften the cut by one pixel
    im.putalpha(a); return im

def trim(im, pad=6):
    bb = im.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox() if im.mode == 'RGBA' else None
    if not bb: return im
    x0, y0, x1, y1 = bb; return im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))

def real_alpha(im):
    if im.mode != 'RGBA': return False
    h = im.getchannel('A').histogram(); n = im.width * im.height
    return sum(h[:16]) / n > .02 and sum(h[240:]) / n > .2

# ── run ──
if SRC is None: sys.exit(__doc__)
ORIG.mkdir(parents=True, exist_ok=True)
originals = {}
for key, (uid, fname, desc) in SHEETS.items():
    src = SRC / f'{uid}-image.png'; dst = ORIG / fname
    if not dst.exists(): shutil.copyfile(src, dst)
    im = Image.open(dst)
    originals[key] = dict(file=f'design-library/originals/mithila-wedding/{fname}', description=desc, width=im.width, height=im.height, mode=im.mode,
                          transparency='genuine alpha' if real_alpha(im) else ('alpha channel present but near-opaque (not real transparency)' if im.mode == 'RGBA' else 'none'),
                          sha256=hashlib.sha256(dst.read_bytes()).hexdigest())

cat_names = {'main-artwork': 'Main Artwork', 'bride-groom': 'Bride & Groom', 'motifs': 'Traditional Motifs', 'section-backgrounds': 'Section Backgrounds',
             'borders-frames': 'Borders & Frames', 'rituals': 'Wedding Rituals', 'textures': 'Textures', 'icons': 'Functional Icons', 'animation': 'Animation Assets'}
records = []
IVORY = (255, 245, 229)
for a in A:
    sheet = Image.open(ORIG / SHEETS[a['sheet']][1])
    im = sheet.crop(a['box'])
    if a.get('erase'):
        im = im.convert('RGBA')
        for e in a['erase']: im.paste((0, 0, 0, 0), e)
    if a['mode'] == 'alpha': im = trim(clean_alpha(im.convert('RGBA')))
    elif a['mode'] == 'cutout': im = trim(flood_cutout(im.convert('RGB'), lambda p: p[0] > 228 and p[1] > 226 and p[2] > 215))
    elif a['mode'] == 'paper-cutout':
        base = im.convert('RGB'); corners = [base.getpixel(c) for c in ((2, 2), (base.width - 3, 2), (2, base.height - 3), (base.width - 3, base.height - 3))]
        ref = tuple(sum(c[i] for c in corners) // 4 for i in range(3))
        im = trim(flood_cutout(base, lambda p: abs(p[0] - ref[0]) + abs(p[1] - ref[1]) + abs(p[2] - ref[2]) < 70 and p[1] > 150))
    else:
        if im.mode == 'RGBA':   # near-opaque "alpha" — flatten onto ivory paper so nothing turns see-through
            bg = Image.new('RGBA', im.size, (*IVORY, 255)); bg.alpha_composite(im); im = bg
        im = im.convert('RGB')
    folder = a['cat']; ver = 'v1'
    mpath = MASTER / folder / f"{a['name']}-{ver}.png"; mpath.parent.mkdir(parents=True, exist_ok=True); im.save(mpath, optimize=True)
    ppath = PUB / folder / f"{a['name']}-{ver}.webp"; ppath.parent.mkdir(parents=True, exist_ok=True)
    transparent = im.mode == 'RGBA'
    im.save(ppath, quality=86 if not transparent else 90, method=6)
    variants = [f"/library/mithila-wedding/{folder}/{a['name']}-{ver}.webp"]
    if im.width > 800:
        v = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS); vp = PUB / folder / f"{a['name']}-{ver}-800.webp"; v.save(vp, quality=84, method=6)
        variants.append(f"/library/mithila-wedding/{folder}/{a['name']}-{ver}-800.webp")
    from math import gcd
    g = gcd(im.width, im.height)
    meets = (im.width >= 2400) or (a['cat'] == 'main-artwork' and im.width >= 1170)
    records.append(dict(
        id=f"mw-{a['name'].removeprefix('mithila-')}-{ver}", name=a['name'], occasion=OCC, theme=THEME, category=cat_names[a['cat']], category_key=a['cat'],
        master=str(mpath.relative_to(ROOT)), delivery=variants, format='PNG master · WebP delivery', width=im.width, height=im.height,
        aspect_ratio=f'{im.width // g}:{im.height // g}' if g > 1 else f'{im.width / im.height:.3f}:1', transparent=transparent,
        transparency_method={'alpha': 'genuine alpha (cleaned)', 'cutout': 'clean white background removed', 'paper-cutout': 'paper background removed from edges', 'opaque': 'none (full image)'}[a['mode']],
        version_kind='extracted from original sheet', source_sheet=originals[a['sheet']]['file'], source_box=list(a['box']),
        usage=a['usage'], approval_status=a['status'], meets_resolution_standard=meets,
        needs_regeneration=not meets, notes=a['note'] or ('' if meets else LOW), version=1))
out = dict(library='NYOTLY Design Library', occasion=OCC, theme=THEME, theme_key='mithila-wedding', generated_by='scripts/art/mithila_library.py',
           standards=dict(decorative_min_width=2400, cover_min='1170x2532', decorative_format='transparent PNG', delivery='WebP'),
           originals=originals, assets=records)
(MASTER / 'catalogue.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
print(f'{len(records)} assets · {sum(r["transparent"] for r in records)} transparent · {sum(r["needs_regeneration"] for r in records)} below standard')

# public, read-only catalogue for the admin Design Library view (no master/source paths — delivery URLs only)
PUBLIC_KEYS = ('id', 'name', 'occasion', 'theme', 'category', 'category_key', 'delivery', 'width', 'height', 'aspect_ratio', 'transparent', 'usage', 'approval_status', 'needs_regeneration', 'notes', 'version')
(PUB / 'catalogue.json').write_text(json.dumps(dict(theme=THEME, theme_key='mithila-wedding', occasion=OCC, assets=[{k: r[k] for k in PUBLIC_KEYS} for r in records]), ensure_ascii=False))
print('public catalogue written')
