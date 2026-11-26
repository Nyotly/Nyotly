"""Build the Mithila Wedding template's asset snapshot from the NYOTLY Design Library.

usage: python3 -I scripts/art/mithila_template.py
The library (design-library/mithila-wedding) is the master source. A template keeps its own versioned copy in
public/engine/templates/mithila-wedding-001/assets/ so a published invitation never changes when the library is updated.
Every file here is derived from an approved/draft library asset — nothing is drawn by hand.
"""
import pathlib
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).resolve().parents[2]
LIB = ROOT / 'design-library/mithila-wedding'
OUT = ROOT / 'public/engine/templates/mithila-wedding-001/assets'
OUT.mkdir(parents=True, exist_ok=True)
lib = lambda cat, name: Image.open(LIB / cat / f'{name}-v1.png')
IVORY = (255, 245, 229)

def save(im, name, door=False):
    """Content images: <name>.webp + <name>-800.webp · door images: <name>.webp + <name>-m.webp (engine conventions)."""
    q = 88 if im.mode == 'RGBA' else 86
    im.save(OUT / f'{name}.webp', quality=q, method=6)
    small = im if im.width <= 800 else im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
    small.save(OUT / f'{name}-{"m" if door else "800"}.webp', quality=q, method=6)
    return im.size

sizes = {}
# ── Kohbar door opening: frame (doorway cut out, diya pots kept in front), two door leaves, mandap behind ──
ent = lib('main-artwork', 'mithila-wedding-entrance').convert('RGBA')
X0, Y0, X1, Y1, MID = 66, 215, 390, 752, 228
hole = Image.new('L', ent.size, 255); d = ImageDraw.Draw(hole)
d.rectangle([X0, Y0, X1 - 1, Y1 - 1], fill=0)
d.rectangle([X0, 590, 112, Y1], fill=255); d.rectangle([344, 590, X1, Y1], fill=255)   # diya pots stay on the frame
frame = ent.copy(); frame.putalpha(hole)
sizes['door-frame'] = save(frame, 'door-frame', door=True)
sizes['door-left'] = save(ent.crop((X0, Y0, MID, Y1)), 'door-left', door=True)
sizes['door-right'] = save(ent.crop((MID, Y0, X1, Y1)), 'door-right', door=True)
mandap = lib('main-artwork', 'mithila-wedding-mandap').convert('RGB')
sizes['mandap-view'] = save(mandap, 'mandap-view', door=True)
print('doorway %:', [round(X0 / ent.width * 100, 2), round(Y0 / ent.height * 100, 2), round((X1 - X0) / ent.width * 100, 2), round((Y1 - Y0) / ent.height * 100, 2)], 'frame', ent.size)

# ── content images (demo portraits, gallery, event artwork) ──
def flat(im):
    if im.mode != 'RGBA': return im.convert('RGB')
    bg = Image.new('RGBA', im.size, (*IVORY, 255)); bg.alpha_composite(im); return bg.convert('RGB')
def pad_to(im, ratio, fill=IVORY):
    """Place artwork on ivory paper at a given aspect ratio (w/h) without cropping it."""
    im = flat(im); W, H = im.size
    if W / H < ratio: nw, nh = round(H * ratio), H
    else: nw, nh = W, round(W / ratio)
    c = Image.new('RGB', (nw, nh), fill); c.paste(im, ((nw - W) // 2, (nh - H) // 2)); return c
content = {
    'bride': (lib('bride-groom', 'mithila-bride'), .8, 'Mithila illustration of the bride (demo)'),
    'groom': (lib('bride-groom', 'mithila-groom'), .8, 'Mithila illustration of the groom (demo)'),
    'couple': (lib('bride-groom', 'mithila-couple'), .8, 'Bride and groom together, Mithila painting'),
    'kohbar': (lib('bride-groom', 'mithila-kohbar-scene'), 1, 'The couple at the sacred fire under bamboo, sun and moon'),
    'mandap': (lib('main-artwork', 'mithila-wedding-mandap'), None, 'Mithila wedding mandap with the sacred fire'),
    'havan': (lib('rituals', 'mithila-havan-pheras'), None, 'Havan and pheras, Mithila painting'),
    'mehendi': (lib('rituals', 'mithila-mehendi-hands'), None, 'Bridal mehendi hands, Mithila painting'),
    'doli': (lib('rituals', 'mithila-doli'), None, 'Wedding doli, Mithila painting'),
    'baraat': (lib('rituals', 'mithila-baraat'), None, 'Baraat procession, Mithila painting'),
    'ev-tilak': (lib('rituals', 'mithila-thali'), 4 / 3, 'Puja thali for Tilak'),
    'ev-haldi': (lib('rituals', 'mithila-haldi-bowl'), 4 / 3, 'Haldi bowl with marigolds'),
    'ev-matkor': (lib('rituals', 'mithila-kalash'), 4 / 3, 'Kalash for Matkor'),
    'ev-kohbar': (lib('rituals', 'mithila-kohbar-icon'), 4 / 3, 'Kohbar motif with bamboo, sun and moon'),
    'ev-reception': (lib('rituals', 'mithila-sweets'), 4 / 3, 'Sweets for the reception'),
    'peacock': (lib('motifs', 'mithila-peacock'), 1, 'Mithila peacock'),
    'fish': (lib('motifs', 'mithila-fish-pair'), 1.5, 'Mithila fish pair with lotus'),
}
assets = {}
for name, (im, ratio, alt) in content.items():
    im = pad_to(im, ratio) if ratio else flat(im)
    w, h = save(im, name); assets[name] = (alt, w, h)
print('ASSETS = {'); [print(f"    '{k}': {{ alt: '{a}', w: {w}, h: {h} }},") for k, (a, w, h) in assets.items()]; print('}')
