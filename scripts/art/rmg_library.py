"""NYOTLY Design Library — Royal Mirror Garden: preserve originals, cut out production assets, write the manifest.

usage:  python3 -I scripts/art/rmg_library.py <folder with the uploaded files>      (needs Pillow, numpy, scipy)
Re-runnable. Originals are copied byte-for-byte and never overwritten. Masters and delivery files are rebuilt from the
originals, so improving a cut-out here never touches the originals. Assets are versioned (-v1); a replacement ships as -v2.

  design-library/originals/royal-mirror-garden/<nn>-<name>.<ext>      untouched originals (private, not deployed)
  design-library/royal-mirror-garden/<category>/rmg-NNN-<name>-v1.png  production master (lossless, trimmed)
  public/library/royal-mirror-garden/<category>/...-v1.webp            web delivery (+ -800 for phones, + -128 for petals)
  design-library/royal-mirror-garden/catalogue.json                    full manifest (originals, assets, missing, reserved)
  public/library/royal-mirror-garden/catalogue.json                    public subset for Admin → Design library (no internal paths)
"""
import sys, json, shutil, hashlib, pathlib
from math import gcd
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

ROOT = pathlib.Path(__file__).resolve().parents[2]
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else None
KEY, THEME, OCC = 'royal-mirror-garden', 'Royal Mirror Garden', 'Marriage & Wedding'
ORIG = ROOT / 'design-library/originals' / KEY; MASTER = ROOT / 'design-library' / KEY; PUB = ROOT / 'public/library' / KEY

# ── originals as received (upload id, archive name, what it is, how it is used). 42 uploads, 2 were byte-identical repeats. ──
ORIGINALS = [
  ('f798e159', '01-overview-sheet.webp', 'Collection overview sheet (all groups on one board, checkerboard painted in)', 'reference only — combined overview'),
  ('2cb977a9', '02-opening-sheet-v1.png', 'Opening set, round 1: card front, back, two flaps, seal, tassel (checkerboard painted in)', 'reference only — superseded'),
  ('e6b8ebb7', '03-opening-sheet-v2.png', 'Opening set, round 2 (sage corners, flat seal)', 'reference only — superseded'),
  ('836e564e', '04-opening-sheet-v3.png', 'Opening set, round 3', 'reference only — superseded'),
  ('a956030e', '05-opening-sheet-v4.png', 'Opening set, round 4 on plain white — clean gold lotus wax seal', 'source of the wax seal'),
  ('2ba60b74', '06-opening-sheet-v5-broken-alpha.png', 'Opening set, round 5 — background removal failed (black and coloured specks)', 'reference only — broken transparency'),
  ('a6d233a5', '07-card-front.webp', 'Card front: jali arch with lotus, grey smudge in the name window', 'asset (window needs cleaning)'),
  ('f4b9ca5a', '08-card-inside-peacocks.webp', 'Card inside/back: arch, peacocks, fountain, palace silhouettes', 'asset'),
  ('cb9d50ab', '09-flap-left.webp', 'Left opening flap with peacock (alpha, glow halo)', 'asset'),
  ('b93fc1a7', '10-flap-right.webp', 'Right opening flap with peacock (alpha, glow halo)', 'asset'),
  ('7d01c726', '11-lotus-medallion.webp', 'Lotus medallion with maroon ring (alpha, red halo)', 'asset'),
  ('ab1b7e73', '12-lotus-tassel.webp', 'Lotus tassel with pearls (alpha)', 'asset'),
  ('81c02a99', '13-elephants-florals-sheet.webp', 'Elephant pair + florals sheet with heavy dark haze', 'reference only — haze cannot be removed cleanly'),
  ('9bc4fa68', '14-elephant-facing-right.webp', 'Elephant facing right (alpha, glow halo)', 'asset'),
  ('54456af8', '15-elephant-facing-left.webp', 'Elephant facing left (alpha)', 'asset'),
  ('a225c742', '16-spray-lotus-on-black.webp', 'Lotus spray on solid black (no alpha)', 'asset (black removed)'),
  ('e787f3eb', '17-spray-rose.webp', 'Rose spray (alpha, olive glow)', 'asset'),
  ('039888c8', '18-spray-marigold.webp', 'Marigold spray (alpha, heavy olive glow)', 'asset'),
  ('33e60c16', '19-corner-top-left.webp', 'Lotus floral corner, top-left (alpha, yellow halo)', 'asset'),
  ('58393a55', '20-corner-bottom-right.webp', 'Lotus and rose floral corner, bottom-right (alpha, yellow halo)', 'asset'),
  ('dcadd9d8', '21-hero-scene-composite.webp', 'Complete flattened hero scene (maroon drapes, signature mark bottom-right)', 'reference only — flattened, off-palette, signed'),
  ('9db6634f', '22-sky.webp', 'Sunset sky, foliage in the top corners', 'asset'),
  ('7fd23a29', '23-clouds-checker.webp', 'Two cloud bands on painted checkerboard', 'asset (colour-to-alpha)'),
  ('de068c51', '24-palace-wall-checker.webp', 'Far palace wall with chhatris (checkerboard painted in)', 'asset (background removed)'),
  ('938b07b4', '25-arches-cypress-checker.webp', 'Arcade with cypress trees and lanterns (checkerboard)', 'asset (background removed)'),
  ('c8985d3b', '26-mandap.png', 'Central mandap on white', 'asset (background removed)'),
  ('eda690f7', '27-drapes.webp', 'Left and right blush drapes (alpha, dark centre haze)', 'asset'),
  ('13424efb', '28-reflecting-pool-checker.webp', 'Reflecting pool foreground (checkerboard)', 'asset (background removed)'),
  ('619392a3', '29-lanterns-x3-checker.webp', 'Three hanging lanterns (checkerboard)', 'asset (background removed)'),
  ('79fd309a', '30-diyas-x2-checker.webp', 'Two floating diyas with reflections (checkerboard)', 'asset (background removed)'),
  ('de60bede', '31-petals-x6-checker.webp', 'Six rose petals (checkerboard)', 'asset (background removed)'),
  ('7c30faad', '32-roller-tassels-checker.webp', 'Scroll roller with maroon tassels (checkerboard)', 'asset (background removed)'),
  ('032eea39', '33-roller-pearls-checker.webp', 'Scroll roller with pearl drops (checkerboard)', 'asset (background removed)'),
  ('a63c4d8f', '34-scroll-sheet.webp', 'Scroll sheet: paper panel, three dividers, maroon medallion, corner', 'source sheet'),
  ('ef5b6f42', '35-gate-rsvp-sheet.webp', 'Gate doors, marigold toran, RSVP card (text painted in), thank-you seal, dividers, diya bowl', 'source sheet'),
  ('aa94bca4', '36-motion-concepts-labelled.webp', 'Motion concept board with printed labels (petals, sparkle, curtain, diya glow) on dark', 'reference only — labelled concept board'),
  ('8015b404', '37-frames-sheet-a.webp', 'Frames, peacock arch, hanging strings, jasmine toran, lanterns', 'source sheet'),
  ('dabb01e9', '38-frames-sheet-b.webp', 'Bougainvillea arch, frames, cartouche, dividers, lotus bell strings, garland, diyas', 'source sheet'),
  ('5c40d525', '39-gates-extras-sheet.webp', 'Open & closed gates, cartouches, ribbons, swag drape, birdcage, lantern, bougainvillea', 'source sheet'),
  ('d2be9b67', '40-elephants-umbrella-sheet.webp', 'Elephants with chhatri, arch & oval frames, jasmine strings, garland, bells', 'source sheet'),
  # round 2 (received 4 Dec 2026, regeneration of card, arch, RSVP card, textures and hero)
  ('acf70d52', '41-round2-sheet-a.webp', 'Round 2 A: peacock double-door card with gold seal, arch, blank cartouche, 6 texture tiles, hero panorama with mandap', 'source sheet'),
  ('fb23fcd6', '42-round2-sheet-b.png', 'Round 2 B: card with maroon border and seal, arch, blank cartouche, lotus pool with diyas, garden hero, jali panel, torn paper', 'source sheet'),
  ('9963c8a3', '43-round2-sheet-c.webp', 'Round 2 C: card with maroon ribbon and peacocks, domed arch, RSVP cartouche, hero with blush mandap, 6 texture tiles', 'source sheet'),
  ('50007f66', '44-round2-sheet-d.png', 'Round 2 D: arched card with ribbon and peacocks, domed arch, tall cartouche, 4 texture tiles, palace-and-pool panorama', 'source sheet'),
  ('ebc19124', '45-round2-sheet-e.png', 'Round 2 E: card with ribbon and tassels, arch, RSVP cartouche (maroon label), 5 texture tiles, palace panorama (cropped at the foot)', 'source sheet'),
  ('bec35a85', '46-round2-sheet-f.png', 'Round 2 F: card with maroon cord and seal, arch, tall cartouche with two lines, 3 texture tiles, hero with mandap, ivory drape', 'source sheet'),
]
DUPLICATES = {'8ff028c4': '2cb977a9', '54c74292': '836e564e', '1871726d': 'acf70d52', 'a54d4fb7': 'fb23fcd6'}          # repeats of the same file — recorded, not stored twice
NO = {o[0]: o[1] for o in ORIGINALS}; BYNUM = {o[1][:2]: o[1] for o in ORIGINALS}

# ── assets ──
#  key:  alpha = genuine alpha, haze cleared · light = painted white/checkerboard removed · dark = black removed
#        cloud = colour-to-alpha against white · opaque = full image
#  status: approved (passed inspection) · draft (usable, review on device) · regenerate · reference
A = []
def add(no, name, src, cat, key, usage, box=None, split=None, status='approved', note='', motion='', reuse=(), group='', tight=False):
  A.append(dict(tight=tight, no=no, name=name, src=src, cat=cat, key=key, usage=usage, box=box, split=split, status=status, note=note, motion=motion, reuse=list(reuse), group=group))
G1, G2, G3, G4, G5, G6, GX = 'Invitation opening', 'Royal Mirror Garden hero', 'Message scroll', 'Photo gallery', 'Closing gate & RSVP', 'Motion elements', 'Extras (not in the brief)'
# Group 1
add('001', 'card-front', '07', 'opening', 'opaque', 'Closed card front; names sit in the arched window', status='regenerate', group=G1,
    note='The arched window carries a grey smudge (semi-transparent haze baked in). Usable only with a cream panel covering the window; regenerate with a clean window.')
add('002', 'card-inside', '08', 'opening', 'opaque', 'Card inside / back panel — invitation text area with peacock garden at the foot', group=G1, reuse=['wedding'])
add('003', 'flap-left', '09', 'opening', 'alpha', 'Left opening flap (hinged at the left edge)', motion='rotateY open', group=G1)
add('004', 'flap-right', '10', 'opening', 'alpha', 'Right opening flap (hinged at the right edge)', motion='rotateY open', group=G1)
add('005', 'wax-seal', '05', 'opening', 'light', 'Gold lotus wax seal — tap to open', box=(390, 665, 711, 977), status='draft', group=G1, reuse=['wedding', 'anniversary', 'engagement'],
    note='Cut from opening sheet round 4 (best seal). Small (≈330 px) — fine on phones; regenerate at 600 px+ for desktop.')
add('006', 'tassel', '12', 'opening', 'alpha', 'Hanging lotus tassel on the card', motion='gentle sway', group=G1, reuse=['wedding', 'puja'])
add('007', 'elephant-left', '14', 'opening', 'alpha', 'Left elephant, facing right (towards the centre)', motion='slide in', group=G1, reuse=['wedding'])
add('008', 'elephant-right', '15', 'opening', 'alpha', 'Right elephant, facing left (towards the centre)', motion='slide in', group=G1, reuse=['wedding'])
add('009', 'spray-rose', '17', 'florals', 'alpha', 'Rose and jasmine spray', group=G1, reuse=['wedding', 'anniversary', 'birthday', 'engagement'])
add('009', 'spray-marigold', '18', 'florals', 'alpha', 'Marigold and jasmine spray', status='draft', group=G1, reuse=['wedding', 'puja', 'haldi'],
    note='Heavy olive glow in the original; cleared by alpha threshold — check the edge softness on device.')
add('009', 'spray-lotus', '16', 'florals', 'dark', 'Lotus and jasmine spray', status='draft', group=G1, reuse=['wedding', 'puja', 'anniversary'],
    note='Supplied on solid black (no transparency); black removed. Petal edges may keep a thin dark fringe — check on ivory.')
add('010', 'corner-01', '19', 'florals', 'alpha', 'Floral corner — top-left (mirror for top-right)', motion='gentle sway', group=G1, reuse=['wedding', 'anniversary', 'engagement'])
add('010', 'corner-02', '20', 'florals', 'alpha', 'Floral corner — bottom-right (mirror for bottom-left)', motion='gentle sway', group=G1, reuse=['wedding', 'anniversary', 'engagement'])
# Group 2
add('011', 'sky', '22', 'hero', 'opaque', 'Hero sky background (back layer)', status='draft', group=G2, motion='slow drift',
    note='1672×941 — below the 2880×1620 desktop canvas; foliage is painted into the top corners (cover with the drapes or crop). Regenerate larger without foliage.')
add('012', 'cloud-01', '23', 'hero', 'cloud', 'Upper cloud band', box=(25, 29, 1663, 472), status='draft', motion='parallax drift', group=G2, reuse=['wedding', 'anniversary'],
    note='Checkerboard painted in; separated by colour-to-alpha. Soft by nature — check the faint residue on dark skies.')
add('012', 'cloud-02', '23', 'hero', 'cloud', 'Lower cloud band', box=(14, 465, 1654, 849), status='draft', motion='parallax drift', group=G2, reuse=['wedding', 'anniversary'],
    note='As cloud-01.')
add('013', 'palace-wall', '24', 'hero', 'light', 'Far palace / haveli wall (back-middle layer)', status='draft', motion='parallax', group=G2,
    note='Checkerboard removed. 2172 px wide — below the 2880 px desktop canvas.')
add('014', 'arches-cypress', '25', 'hero', 'light', 'Middle row of arches, cypress trees and lanterns', status='draft', motion='parallax', group=G2,
    note='Checkerboard removed, including inside the arch openings. 2172 px wide.')
add('015', 'mandap', '26', 'hero', 'light', 'Central mandap; names sit in the open arch', status='draft', group=G2,
    note='White background and the arch opening removed. The lanterns glow white at their centres — check that no holes appeared.')
add('016', 'drape-left', '27', 'hero', 'alpha', 'Left blush drape (independent layer)', box=(0, 0, 593, 1024), motion='sway / part', group=G2, reuse=['wedding', 'engagement'])
add('016', 'drape-right', '27', 'hero', 'alpha', 'Right blush drape (independent layer)', box=(951, 0, 1536, 1024), motion='sway / part', group=G2, reuse=['wedding', 'engagement'])
add('017', 'reflecting-pool', '28', 'hero', 'light', 'Reflecting pool foreground', status='draft', motion='shimmer overlay', group=G2,
    note='Checkerboard removed. 2172 px wide.')
for k, b in enumerate([(295, 0, 638, 688), (922, 0, 1246, 708), (1495, 0, 1904, 679)], 1):
  add('018', f'lantern-0{k}', '29', 'hero', 'light', f'Hanging lantern {k}', box=b, motion='swing + glow', group=G2, reuse=['wedding', 'diwali', 'puja', 'eid'])
for k, b in enumerate([(111, 88, 1061, 699), (1136, 46, 2084, 704)], 1):
  add('019', f'diya-0{k}', '30', 'hero', 'light', ['Floating brass diya with petals', 'Floating lotus diya with petals'][k - 1], box=b, status='draft', motion='flicker', group=G2, reuse=['wedding', 'diwali', 'puja'],
      note='Water reflection is soft; check the reflection edge on the pool.')
for k, b in enumerate([(171, 49, 652, 335), (845, 12, 1352, 340), (1529, 43, 1988, 331), (171, 397, 624, 685), (821, 384, 1317, 693), (1510, 395, 2017, 685)], 1):
  add('020', f'petal-0{k}', '31', 'motion', 'light', f'Petal {k} — floating (020) and falling (051, 128 px)', box=b, motion='fall / float', group=G2, reuse=['wedding', 'anniversary', 'engagement', 'birthday'],
      tight=k == 3, note='Deep rose / magenta, more saturated than the blush palette; one yellow petal.' if k == 1 else ('Pale petal — cut with a tighter key; check the white base.' if k == 3 else ''))
# Group 3
add('021', 'roller-top', '32', 'scroll', 'light', 'Scroll top roller with maroon tassels', motion='unroll', group=G3, reuse=['wedding', 'puja'])
add('022', 'roller-bottom', '33', 'scroll', 'light', 'Scroll bottom roller with pearl drops', motion='unroll', group=G3, reuse=['wedding', 'puja'])
add('024', 'divider-small', '34', 'ornaments', 'light', 'Small divider — thin gold line', box=(690, 249, 1512, 400), group=G3, reuse=['all'])
add('025', 'divider-medium', '34', 'ornaments', 'light', 'Medium divider — lotus vine', box=(692, 432, 1512, 548), group=G3, reuse=['all'])
add('026', 'divider-wide', '34', 'ornaments', 'light', 'Wide divider — lotus filigree (also the best blessings-header candidate)', box=(688, 33, 1523, 228), status='draft', group=G3, reuse=['all'],
    note='820 px wide — below the 1600 px wide-divider spec.')
add('027', 'lotus-medallion', '11', 'ornaments', 'alpha', 'Lotus medallion with maroon ring', status='draft', group=G3, reuse=['wedding', 'puja'],
    note='Strong red halo in the original cleared by alpha threshold — check the scalloped edge.')
# Group 4
add('029', 'frame-portrait', '38', 'frames', 'light', 'Portrait photo frame — window is transparent', box=(433, 9, 784, 455), status='draft', group=G4, reuse=['wedding', 'anniversary', 'birthday', 'engagement'],
    note='≈350×450 — far below the 900×1200 spec; regenerate for large photos.')
add('031', 'frame-round', '37', 'frames', 'light', 'Round lotus frame (not mirror-work) — window is transparent', box=(1025, 12, 1512, 495), status='draft', group=G4, reuse=['wedding', 'anniversary', 'birthday'],
    note='Not mirror-work as briefed; ≈490 px; a pale patch remains inside the ring at top-left. Use with a circular CSS mask, or regenerate.')
for k, b in enumerate([(58, 506, 143, 975), (140, 506, 225, 1015), (221, 506, 308, 975)], 1):
  add('032', f'hanging-string-0{k}', '37', 'frames', 'light', f'Hanging pearl and rose string {k}', box=b, motion='sway', group=G4, reuse=['wedding', 'anniversary', 'puja'])
# Group 5
add('046', 'gate-door-left', '35', 'gate', 'light', 'Left gate door (independent layer)', box=(46, 6, 529, 770), split=(2, 0), status='draft', motion='swing open', group=G5,
    note='Doors were painted side by side; separated at the gap. Maroon panels — richer than the pastel palette.')
add('047', 'gate-door-right', '35', 'gate', 'light', 'Right gate door (independent layer)', box=(46, 6, 529, 770), split=(2, 1), status='draft', motion='swing open', group=G5, note='As the left door.')
add('048', 'toran-marigold', '35', 'gate', 'light', 'Marigold and jasmine toran over the gate', box=(533, 5, 1492, 393), status='draft', group=G5, reuse=['wedding', 'puja', 'diwali', 'griha-pravesh'],
    note='One 960 px master only — the 2880×300 desktop and 1320×220 mobile versions still need a wider regeneration.')
add('050', 'thank-you-seal', '35', 'gate', 'light', 'Thank-you seal with gold ribbons', box=(1114, 301, 1452, 743), status='draft', group=G5,
    note='"Thank You" is painted into the seal (generic text, English only, no personal details). Regenerate blank if the screen must work in other languages.')
# Extras — catalogued for reuse, no brief number
X = []
def x(name, src, box, usage, split=None, reuse=('wedding',), status='approved', note='', cat='extras'):
  X.append((name, src, box, usage, split, reuse, status, note, cat))
x('scroll-panel', '34', (8, 0, 659, 1008), 'Arched paper panel with lotus corners — invitation / scroll body', reuse=('wedding', 'puja', 'anniversary'), status='draft', note='Opaque paper inside the frame (intended).')
x('medallion-maroon', '34', (686, 581, 1079, 968), 'Gold lotus medallion on maroon', reuse=('wedding', 'puja'))
x('corner-maroon', '34', (1117, 611, 1497, 966), 'Gold filigree corner on maroon', reuse=('wedding', 'puja'))
x('divider-lotus-gold', '35', (30, 801, 559, 947), 'Lotus filigree divider', reuse=('all',))
x('divider-knot', '35', (578, 826, 1007, 938), 'Gold knot divider', reuse=('all',))
x('diya-bowl', '35', (1048, 749, 1508, 1002), 'Brass urli with floating diyas and petals', reuse=('wedding', 'diwali', 'puja'))
x('arch-peacock-frame', '37', (509, 1, 1022, 504), 'Jasmine arch with peacocks and lotus — photo or names frame', reuse=('wedding', 'anniversary'))
x('frame-portrait-gold', '37', (81, 5, 474, 499), 'Gold jali portrait frame', reuse=('wedding', 'anniversary', 'birthday'), status='regenerate', note='Window was cream, so the cut-out window is ragged. Use a CSS mask shaped like the arch, or regenerate with a transparent window.')
x('toran-jasmine-rose', '37', (346, 534, 1047, 981), 'Jasmine and rose toran', reuse=('wedding', 'puja'))
x('lantern-jasmine-large', '37', (1067, 496, 1294, 1009), 'Lantern with jasmine vine', reuse=('wedding', 'diwali', 'eid'))
x('lantern-jasmine-small', '37', (1316, 496, 1507, 975), 'Small lantern with jasmine vine', reuse=('wedding', 'diwali', 'eid'))
x('arch-bougainvillea', '38', (1, 1, 423, 475), 'Ivory arch with bougainvillea and lantern', reuse=('wedding', 'engagement'))
x('frame-square-gold', '38', (433, 9, 784, 455), '', status='skip')
x('frame-oval', '38', (790, 8, 1522, 479), 'Oval lotus frame — window transparent', split=(2, 0), reuse=('wedding', 'anniversary', 'birthday'))
x('cartouche', '38', (790, 8, 1522, 479), 'Scalloped paper cartouche — blank RSVP / note card', split=(2, 1), reuse=('wedding', 'anniversary', 'birthday', 'puja'))
x('divider-lotus-bar', '38', (127, 486, 707, 600), 'Lotus bar divider', reuse=('all',))
x('divider-lotus-vine', '38', (767, 475, 1462, 598), 'Lotus vine divider', reuse=('all',))
for k, b in enumerate([(47, 593, 117, 905), (98, 593, 185, 991), (167, 593, 237, 906)], 1): x(f'lotus-bell-string-0{k}', '38', b, f'Lotus and bell string {k}', reuse=('wedding', 'puja'))
x('toran-jasmine-bells', '38', (271, 601, 927, 1007), 'Jasmine garland with bells', reuse=('wedding', 'puja'))
x('diya-gold', '38', (965, 678, 1208, 900), 'Gold diya', reuse=('wedding', 'diwali', 'puja'))
x('diya-lotus', '38', (1217, 684, 1510, 903), 'Lotus diya', reuse=('wedding', 'diwali', 'puja'))
x('gate-open', '39', (17, 7, 610, 539), 'Arched gate, doors open, with peacocks (doors painted in — not separate)', status='draft', note='Doors are part of the image; use 046/047 for animation.')
x('gate-closed', '39', (604, 2, 1048, 538), 'Arched gate, doors closed (doors painted in)', status='draft', note='Doors are part of the image — closest candidate for 045; regenerate the empty arch.')
x('cartouche-lotus', '39', (1069, 3, 1526, 379), 'Cartouche with lotus sides — blank RSVP / name card', reuse=('wedding', 'anniversary', 'birthday'))
x('ribbon-maroon', '39', (1041, 377, 1535, 514), 'Maroon ribbon banner', reuse=('all',))
x('drape-swag', '39', (4, 546, 665, 1010), 'Ivory swag drape on gold rod', split=(2, 0), reuse=('wedding', 'engagement'))
x('birdcage', '39', (4, 546, 665, 1010), 'Gold birdcage with songbird and bougainvillea', split=(2, 1), reuse=('wedding', 'anniversary'))
x('lantern-gold', '39', (675, 546, 824, 960), 'Gold lantern on chain', reuse=('wedding', 'diwali', 'eid'))
x('bougainvillea-cascade', '39', (789, 546, 1067, 990), 'Bougainvillea cascade', reuse=('wedding', 'birthday', 'anniversary'))
x('ribbon-ivory', '39', (1064, 525, 1514, 641), 'Ivory ribbon banner', reuse=('all',))
x('plaque-lotus', '39', (1069, 643, 1509, 966), 'Lotus plaque with a line — blank name / RSVP card', reuse=('wedding', 'anniversary'))
x('elephants-chhatri', '40', (39, 8, 739, 530), 'Elephant pair under a chhatri with lotus', reuse=('wedding',))
x('frame-arch-floral', '40', (745, 12, 1121, 525), 'Floral jharokha arch frame — window transparent', reuse=('wedding', 'anniversary'))
x('frame-oval-lotus', '40', (1121, 17, 1523, 527), 'Oval lotus frame — window transparent', reuse=('wedding', 'anniversary', 'birthday'))
for k, b in enumerate([(73, 525, 153, 966), (150, 525, 232, 999), (228, 525, 307, 964)], 1): x(f'jasmine-string-0{k}', '40', b, f'Jasmine string with lotus {k}', reuse=('wedding', 'puja'))
x('toran-jasmine', '40', (371, 571, 1053, 921), 'Jasmine and rose garland', reuse=('wedding', 'puja'))
x('bell-large', '40', (1107, 525, 1309, 1001), 'Temple bell with maroon tassel', reuse=('wedding', 'puja'))
x('bell-small', '40', (1325, 525, 1481, 866), 'Small temple bell with pearl', reuse=('wedding', 'puja'))
R2 = []
def r2(no, name, src, cat, key, box, usage, status='draft', note='', reuse=(), group=G1, motion=''): R2.append((no, name, src, cat, key, box, usage, status, note, reuse, group, motion))
CARD = 'Option for the closed card front — founder to choose one. Seal is painted in: place the separate 005 seal on top for the tap-to-open moment.'
for L, src, box, extra in [('a', '41', (84, 12, 479, 484), 'peacocks on a double door, gold lotus seal'), ('b', '42', (13, 7, 464, 608), 'maroon border, maroon seal with gold cord and tassels'),
                           ('c', '43', (95, 13, 506, 522), 'maroon ribbon, gold seal, peacocks'), ('d', '44', (23, 1, 465, 590), 'arched top, maroon ribbon, gold seal, peacocks'),
                           ('e', '45', (82, 11, 454, 500), 'maroon ribbon, gold seal and tassels'), ('f', '46', (31, 26, 467, 555), 'maroon cord, maroon seal and tassels')]:
  r2('001', f'card-front-opt-{L}', src, 'opening', 'light', box, f'Closed card front — {extra}', note=CARD + ' ≈440 px wide; regenerate the chosen one at 1200×1800.')
ARCH = 'Empty arch — the opening is transparent. ≈500 px wide; regenerate the chosen one larger for desktop.'
for L, src, box in [('a', '41', (509, 3, 1014, 489)), ('b', '42', (467, 4, 1042, 607)), ('c', '43', (579, 4, 1180, 525)), ('d', '44', (474, 1, 1058, 593)), ('e', '45', (516, 5, 1014, 499)), ('f', '46', (481, 6, 1041, 527))]:
  r2('045', f'gate-arch-opt-{L}', src, 'gate', 'light', box, 'Closing gate arch with bougainvillea and lantern (doors 046/047 sit inside)', note=ARCH, group=G5, reuse=('wedding', 'engagement', 'anniversary'))
for L, src, box, n in [('a', '41', (1031, 16, 1488, 488), ''), ('b', '42', (1061, 4, 1534, 397), 'Landscape shape. '), ('d', '44', (1050, 32, 1378, 556), 'Tall shape. '), ('f', '46', (1059, 13, 1423, 553), 'Tall, two writing lines. ')]:
  r2('049', f'rsvp-card-opt-{L}', src, 'gate', 'light', box, 'Blank RSVP / note card — text rendered by the invitation', note=n + 'Blank, reusable. ≈330–470 px; regenerate the chosen one at 900×1200.', group=G5, reuse=('wedding', 'anniversary', 'birthday', 'engagement', 'puja'))
for L, src, box in [('c', '43', (1209, 31, 1631, 531)), ('e', '45', (1058, 8, 1483, 510))]:
  r2('049', f'rsvp-card-titled-opt-{L}', src, 'gate', 'light', box, 'RSVP card with the word "RSVP" painted in', note='Carries the generic word "RSVP" only (no personal details) — English only. Prefer a blank card.', group=G5)
TEX = 'Small tile (≈240 px) cut from a sheet; not verified seamless. Fine as a soft CSS background; regenerate 1200×1200 seamless.'
T = [('023', 'paper-a', '41', (287, 500, 520, 681)), ('023', 'plaster-c', '43', (1194, 545, 1428, 729)), ('023', 'paper-e', '45', (52, 515, 329, 717)),
     ('033', 'jali-a', '41', (31, 500, 274, 681)), ('033', 'marble-a', '41', (534, 500, 770, 681)), ('033', 'jali-c', '43', (950, 545, 1185, 729)), ('033', 'marble-c', '43', (950, 739, 1185, 925)),
     ('033', 'marble-d', '44', (1395, 15, 1660, 236)), ('033', 'jali-d', '44', (1395, 244, 1660, 462)), ('033', 'jali-e', '45', (637, 517, 894, 717)), ('033', 'marble-pink-e', '45', (920, 517, 1197, 717)),
     ('033', 'wall-panel-e', '45', (1220, 518, 1484, 717)), ('033', 'damask-emboss-f', '46', (1456, 16, 1655, 160)), ('033', 'jali-f', '46', (1456, 173, 1656, 327)), ('033', 'marble-f', '46', (1452, 341, 1657, 512)),
     (None, 'floral-lotus-a', '41', (784, 500, 1016, 681)), (None, 'damask-gold-a', '41', (1030, 500, 1249, 681)), (None, 'velvet-maroon-a', '41', (1263, 499, 1505, 681)),
     (None, 'floral-vine-c', '43', (1437, 545, 1664, 729)), (None, 'damask-maroon-c', '43', (1194, 739, 1429, 925)), (None, 'satin-champagne-c', '43', (1437, 739, 1664, 925)),
     (None, 'damask-ivory-d', '44', (1395, 469, 1660, 674)), (None, 'velvet-maroon-d', '44', (1395, 681, 1660, 928)), (None, 'damask-ivory-e', '45', (352, 516, 614, 717))]
for no, name, src, box in T:
  x0, y0, x1, y1 = box
  r2(no or 'x', f'texture-{name}', src, 'textures', 'opaque', (x0 + 6, y0 + 6, x1 - 6, y1 - 6), f'{"Paper" if no == "023" else "Wall / surface" if no == "033" else "Surface"} texture — {name.rsplit("-", 1)[0].replace("-", " ")}',
     note=TEX + (' Maroon — accents only.' if 'maroon' in name else ''), reuse=('all',), group=G3 if no == '023' else G4 if no == '033' else GX)
r2('x', 'jali-panel-b', '42', 'textures', 'light', (1015, 616, 1254, 1010), 'Arched jali screen panel', status='approved', reuse=('wedding', 'eid', 'anniversary'), group=GX)
r2('x', 'paper-torn-b', '42', 'textures', 'light', (1263, 621, 1527, 1006), 'Torn-edge parchment sheet — note / message card', status='approved', reuse=('all',), group=GX)
r2('017', 'reflecting-pool-opt-b', '42', 'hero', 'light', (1044, 417, 1519, 599), 'Lotus pool with corner diyas (angled view)', note='Alternative to 017; ≈475 px wide.', group=G2, motion='shimmer overlay')
r2('016', 'drape-ivory-opt-f', '46', 'hero', 'light', (1474, 528, 1661, 932), 'Ivory drape with gold tie-back (right side; mirror for left)', note='Single small drape (≈190 px); alternative to 016.', group=G2, motion='sway / part', reuse=('wedding', 'engagement'))
HERO = 'Flattened panorama — one picture, so no parallax layers. ≈1536–1660 px wide: sharp on phones, soft on large desktops. Could serve as a simple hero backdrop or a reference for layer regeneration.'
for L, src, box, d in [('a', '41', (0, 689, 1536, 1024), 'mandap with gold drapes over the pool'), ('b', '42', (12, 616, 999, 1011), 'garden corridor to the palace at sunset'),
                       ('c', '43', (13, 546, 940, 925), 'blush mandap reflected in the pool, diyas'), ('d', '44', (13, 591, 1384, 928), 'palace, chhatris and long pool'),
                       ('e', '45', (0, 727, 1536, 1024), 'palace across the pool (cropped at the foot)'), ('f', '46', (9, 564, 1457, 930), 'mandap before the palace arcade')]:
  r2('x', f'hero-panorama-{L}', src, 'hero', 'opaque', (box[0] + 4, box[1] + 4, box[2] - 4, box[3] - 4), f'Hero panorama — {d}', note=HERO + (' Foot of the image is cut off.' if L == 'e' else ''), group=G2)

for k, r in enumerate([r for r in X if r[6] != 'skip'], 1):
  name, src, box, usage, split, reuse, status, note, cat = r
  add(f'x{k:02d}', name, src, cat, 'light', usage, box=box, split=split, status=status, note=note, reuse=reuse, group=GX)
xn = k
for no, name, src, cat, key, box, usage, status, note, reuse, group, motion in R2:
  if no == 'x': xn += 1; no = f'x{xn:02d}'
  add(no, name, src, cat, key, usage, box=box, status=status, note=note, reuse=reuse, group=group, motion=motion)

# briefed but not supplied (or not usable) — never marked complete
MISSING = [
  ('001', 'Card front at 1200×1800', 'round 2 supplied 6 clean options (≈440 px) — choose one, then regenerate it full size'),
  ('023', 'Seamless ivory paper texture 1200×1200', 'round 2 gave small tiles (≈240 px), not verified seamless'),
  ('028', 'Family-blessings header ornament 1000×300', 'not supplied — 026 wide divider can stand in'),
  ('030', 'Landscape photo frame 1200×900', 'not supplied'),
  ('031', 'Mirror-work frame 1000×1000', 'not supplied — round lotus frame used as stand-in'),
  ('033', 'Seamless wall texture 1200×1200', 'round 2 gave small jali / marble / wall tiles (≈240 px), not verified seamless'),
  ('045', 'Empty gate arch, mobile + desktop', 'round 2 supplied 6 options (≈500 px) — choose one, then regenerate larger'),
  ('048', 'Marigold toran at 2880×300 and 1320×220', 'one 960 px master only'),
  ('049', 'RSVP card illustration 900×1200', 'round 2 supplied 4 blank options (≈330–470 px) + 2 with "RSVP" — choose one, then regenerate full size'),
  ('052', 'Soft light rays 1600×1600', 'not supplied (concept board only)'),
  ('053', 'Seamless pond shimmer 1024×256', 'not supplied'),
  ('054', 'Long cloud strip 2000×600', 'not supplied — 012 cloud bands can stand in'),
  ('055', 'Shehnai / sitar instrumental loop 60–90 s', 'not supplied — licence required'),
  ('056', 'Wax-seal break sound 1–2 s', 'not supplied — licence required'),
  ('057', 'Palace gate opening sound 1–2 s', 'not supplied — licence required'),
  ('hero', 'Hero layers at 2880×1620 (desktop) / 1320×2600 (mobile)', 'layers are 1536–2172 px wide; mobile works, desktop will be soft'),
]
RESERVED = [f'{n:03d}' for n in range(34, 45)]
REFERENCE = ['01', '02', '03', '04', '06', '13', '21', '36']   # kept, not cut — see ORIGINALS[...]['use']

# ── image work ──
def arr(im): return np.asarray(im.convert('RGBA')).astype(np.int16)
def keep_main(alpha, min_frac=.12):
  """Drop specks and parts of neighbours: keep the biggest piece and others at least min_frac of it that don't touch the crop edge."""
  m = nd.binary_dilation(alpha > 40, iterations=3); lab, n = nd.label(m)
  if n <= 1: return alpha
  sizes = nd.sum(m, lab, range(1, n + 1)); big = sizes.max(); keep = np.zeros(n + 1, bool)
  edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
  for k in range(1, n + 1):
    if sizes[k - 1] == big or (sizes[k - 1] >= big * min_frac and k not in edge): keep[k] = True
  return np.where(keep[lab], alpha, 0)
def key_light(a, tight=False):
  rgb = a[..., :3]; mx, mn = rgb.max(2), rgb.min(2)
  bg = (mn > 236) & ((mx - mn) < 8) if tight else (mn > 222) & ((mx - mn) < 16)
  lab, n = nd.label(bg); H, W = bg.shape
  sizes = nd.sum(bg, lab, range(1, n + 1)); edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
  isbg = np.zeros(n + 1, bool)
  for k in range(1, n + 1): isbg[k] = k in edge or sizes[k - 1] > max(1500, H * W * .004)   # outside + photo windows; small highlights stay
  isbg[0] = False
  al = np.where(isbg[lab], 0, 255).astype(np.uint8)
  al = np.asarray(Image.fromarray(al).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7)))   # eat the 1px light fringe, soften
  return al.astype(np.int16)
def key_dark(a):
  bg = a[..., :3].max(2) < 40; lab, n = nd.label(bg)
  edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
  al = np.where(np.isin(lab, list(edge)), 0, 255).astype(np.uint8)
  al = np.asarray(Image.fromarray(al).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7)))
  return al.astype(np.int16)
def key_cloud(a):
  rgb = a[..., :3]; mx, mn = rgb.max(2), rgb.min(2)
  al = np.clip(np.maximum((238 - mn) / 30, (mx - mn - 10) / 22), 0, 1)      # checkerboard (neutral, ≥240) → 0; tinted cloud → opaque
  al = np.asarray(Image.fromarray((al * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1))); return al.astype(np.int16)
def key_alpha(a):
  al = a[..., 3].copy(); al[al < 150] = 0                        # the uploads carry a wide semi-transparent glow — clear it
  return np.asarray(Image.fromarray(al.astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6))).astype(np.int16) * (al > 0)
def pick_piece(alpha, parts, idx):
  """Two pieces painted close together (doors, drape + birdcage): keep the idx-th of the `parts` biggest pieces, left to right."""
  lab, n = nd.label(nd.binary_dilation(alpha > 40, iterations=2)); sizes = nd.sum(lab > 0, lab, range(1, n + 1))
  big = sorted(np.argsort(sizes)[::-1][:parts] + 1, key=lambda k: nd.center_of_mass(lab == k)[1])
  return np.where(nd.binary_dilation(lab == big[idx], iterations=1), alpha, 0)
def trim(im, pad=4):
  bb = im.getchannel('A').point(lambda v: 255 if v > 10 else 0).getbbox()
  return im if not bb else im.crop((max(0, bb[0] - pad), max(0, bb[1] - pad), min(im.width, bb[2] + pad), min(im.height, bb[3] + pad)))
def alpha_ok(im):
  if im.mode != 'RGBA': return False
  h = im.getchannel('A').histogram(); n = im.width * im.height
  return sum(h[:16]) / n > .02 and sum(h[240:]) / n > .1

def build(a):
  im = Image.open(ORIG / BYNUM[a['src']])
  if a['key'] == 'opaque': return (im.crop(a['box']) if a['box'] else im).convert('RGB'), (list(a['box']) if a['box'] else None)
  full = arr(im); box = a['box'] or (0, 0, im.width, im.height)
  x0, y0, x1, y1 = box; c = full[y0:y1, x0:x1].copy()
  al = key_light(c, a['tight']) if a['key'] == 'light' else {'dark': key_dark, 'cloud': key_cloud, 'alpha': key_alpha}[a['key']](c)
  if a['split']: al = pick_piece(al, *a['split'])
  elif a['key'] != 'cloud': al = keep_main(al)
  c[..., 3] = al
  out = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8), 'RGBA')
  return trim(out), list(box)

SPEC = {'023': (1200, 1200), '033': (1200, 1200), '049': (900, 1200), '001': (1200, 1800), '002': (1200, 1800), '003': (600, 1800), '004': (600, 1800), '005': (600, 600), '006': (300, 900), '007': (1200, 1200), '008': (1200, 1200),
        '009': (1000, 1000), '010': (1200, 1200), '011': (2880, 1620), '021': (1200, 160), '022': (1200, 160), '024': (400, 80), '025': (800, 100), '026': (1600, 120),
        '027': (600, 600), '029': (900, 1200), '031': (1000, 1000), '032': (200, 600), '048': (2880, 300), '050': (600, 600), '051': (128, 128)}
def meets(no, w, h):
  s = SPEC.get(no)
  if not s: return None
  return max(w, h) >= max(s) * .9 or (w >= s[0] * .9 and h >= s[1] * .9)

if SRC is None: sys.exit(__doc__)
ORIG.mkdir(parents=True, exist_ok=True)
originals = []
for up, name, desc, use in ORIGINALS:
  f = next(SRC.glob(up + '-*')); dst = ORIG / name
  if not dst.exists(): shutil.copyfile(f, dst)
  im = Image.open(dst); rgba = im.convert('RGBA')
  tr = 'genuine alpha' if 'A' in im.mode and alpha_ok(rgba) else ('none — white or checkerboard background painted in' if 'checker' in name or 'sheet' in name or 'mandap' in name else ('none — solid black background' if 'black' in name else 'none (full picture)'))
  originals.append(dict(file=f'design-library/originals/{KEY}/{name}', upload_id=up, description=desc, use=use, width=im.width, height=im.height, format=im.format, mode=im.mode,
                        transparency=tr, bytes=dst.stat().st_size, sha256=hashlib.sha256(dst.read_bytes()).hexdigest(),
                        duplicates_received=[d for d, o in DUPLICATES.items() if o == up]))
records = []
for d in [p for p in PUB.rglob('*.webp')]: d.unlink()                # delivery is fully regenerated
for a in A:
  im, box = build(a)
  fname = f"rmg-{a['no']}-{a['name']}-v1"
  mp = MASTER / a['cat'] / f'{fname}.png'; mp.parent.mkdir(parents=True, exist_ok=True); im.save(mp, optimize=True)
  dl = []
  if a['status'] != 'reference':
    pp = PUB / a['cat'] / f'{fname}.webp'; pp.parent.mkdir(parents=True, exist_ok=True)
    im.save(pp, quality=90 if im.mode == 'RGBA' else 86, method=6); dl.append(f"/library/{KEY}/{a['cat']}/{fname}.webp")
    if im.width > 800:
      im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS).save(PUB / a['cat'] / f'{fname}-800.webp', quality=86, method=6); dl.append(f"/library/{KEY}/{a['cat']}/{fname}-800.webp")
    if a['no'] == '020':                                              # 051 falling-petal sprites — derived, not stored twice
      t = im.copy(); t.thumbnail((128, 128), Image.LANCZOS); t.save(PUB / a['cat'] / f'{fname}-128.webp', quality=88, method=6); dl.append(f"/library/{KEY}/{a['cat']}/{fname}-128.webp")
  g = gcd(im.width, im.height); transparent = im.mode == 'RGBA'; ok = meets(a['no'], im.width, im.height)
  status = a['status']
  records.append(dict(id=f"rmg-{a['no']}-{a['name']}-v1", brief_no=a['no'] if not a['no'].startswith('x') else None, name=f"rmg-{a['name']}", group=a['group'], occasion=OCC, theme=THEME,
    category={'opening': 'Invitation opening', 'florals': 'Florals', 'hero': 'Hero scene layers', 'motion': 'Motion pieces', 'scroll': 'Message scroll', 'ornaments': 'Ornaments & dividers',
              'frames': 'Photo frames & strings', 'gate': 'Closing gate & RSVP', 'textures': 'Textures', 'extras': 'Extras'}[a['cat']], category_key=a['cat'],
    master=str(mp.relative_to(ROOT)), delivery=dl, file_role='master (lossless PNG) + web derivatives (WebP)', format='PNG master · WebP delivery',
    width=im.width, height=im.height, aspect_ratio=f'{im.width // g}:{im.height // g}', transparent=transparent, transparency_verified=transparent and alpha_ok(im),
    transparency_method={'alpha': 'original alpha, glow halo cleared', 'light': 'painted white / checkerboard removed', 'dark': 'black background removed', 'cloud': 'colour-to-alpha against white', 'opaque': 'opaque by design'}[a['key']],
    layer=('independent layer' if transparent else 'background'), animation=a['motion'] or None, source=f"design-library/originals/{KEY}/{BYNUM[a['src']]}", source_box=box,
    brief_size=SPEC.get(a['no']), meets_brief_size=ok, usage=a['usage'], reuse=a['reuse'], approval_status=status,
    needs_regeneration=status == 'regenerate' or ok is False, notes=a['note'] or ('' if ok is not False else 'Smaller than the briefed size — fine on phones, regenerate larger for desktop.'), version=1))
out = dict(library='NYOTLY Design Library', theme=THEME, theme_key=KEY, occasion=OCC, generated_by='scripts/art/rmg_library.py',
           statuses={'approved': 'passed inspection — production-ready', 'draft': 'usable, check on device before launch', 'regenerate': 'kept, but needs new artwork'},
           originals=originals, duplicates_received=DUPLICATES, reference_only=[BYNUM[r] for r in REFERENCE], assets=records,
           missing=[dict(brief_no=n, item=i, state=s) for n, i, s in MISSING], reserved_numbers=RESERVED,
           audio=dict(required=['055 instrumental loop', '056 seal break', '057 gate opening'], supplied=[], licence_register=f'design-library/{KEY}/licensing-register.md'))
(MASTER / 'catalogue.json').write_text(json.dumps(out, indent=2, ensure_ascii=False))
PK = ('id', 'brief_no', 'name', 'group', 'occasion', 'theme', 'category', 'category_key', 'delivery', 'width', 'height', 'aspect_ratio', 'transparent', 'animation', 'usage', 'reuse', 'approval_status', 'needs_regeneration', 'notes', 'version')
(PUB / 'catalogue.json').write_text(json.dumps(dict(theme=THEME, theme_key=KEY, occasion=OCC, assets=[{k: r[k] for k in PK} for r in records if r['delivery']]), ensure_ascii=False))
st = {}
for r in records: st[r['approval_status']] = st.get(r['approval_status'], 0) + 1
print(f'{len(originals)} originals kept · {len(records)} assets {st} · {sum(r["transparent"] for r in records)} transparent · {len(MISSING)} missing')
