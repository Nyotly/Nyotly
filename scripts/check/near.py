"""near.py jobs.json out.jpg: lines of words with art inside them or within 6 px, at any of the photographed moments. Prints a list of notes; draws the bad ones."""
import json, sys
from PIL import Image, ImageDraw
import numpy as np
notes, bad = [], []
for w, full, lines, moments in json.load(open(sys.argv[1])):
    A = [np.asarray(Image.open(f).convert('RGB'), dtype=np.int16) for f in moments]; marks = []
    for t, x, y, ww, h in lines:
        worst = 0; where = ''
        for a in A:
            H, W = a.shape[:2]; y0, y1, x0, x1 = max(0, int(y + h * .1) - 6), min(H, int(y + h * .92) + 6), max(0, int(x) - 6), min(W, int(x + ww) + 6); k = a[y0:y1, x0:x1]
            if k.shape[0] < 4 or k.shape[1] < 4: continue
            gx = np.abs(np.diff(k, axis=1, prepend=k[:, :1])).max(axis=2); gy = np.abs(np.diff(k, axis=0, prepend=k[:1])).max(axis=2); m = np.maximum(gx, gy) > 38; n = int(m.sum())
            if n > worst: worst = n; c = np.where(m.any(axis=0))[0]; where = 'left' if c.max() < 26 else 'right' if c.min() > k.shape[1] - 26 else 'across'
        if worst > 14: notes.append(f'{w}: "{t}" {where} {worst}'); marks.append((x - 6, y, x + ww + 6, y + h))
    if marks:
        im = Image.open(full).convert('RGB'); d = ImageDraw.Draw(im); [d.rectangle(m, outline=(255, 0, 200)) for m in marks]; bad.append(im)
if bad:
    H = max(i.height for i in bad); S = Image.new('RGB', (sum(i.width + 6 for i in bad), H), '#ddd'); x = 0
    for i in bad: S.paste(i, (x, 0)); x += i.width + 6
    S.save(sys.argv[2], quality=80)
print(json.dumps(notes))
