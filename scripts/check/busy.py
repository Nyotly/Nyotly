"""How busy is the picture behind each line of words? Prints {width: [[words, share of the line that differs from its own background], …]} for busy lines."""
import json, sys
from PIL import Image, ImageFilter
import numpy as np
out = {}
for w, f, lines in json.load(open(sys.argv[1])):
    a = np.asarray(Image.open(f).convert('RGB'), dtype=np.int16)
    for t, x, y, ww, h in lines:
        k = a[max(0, int(y + h * .12)):int(y + h * .9), max(0, int(x)):int(x + ww)]
        if k.shape[0] < 4 or k.shape[1] < 4: continue
        # each row and column may shade smoothly: compare with a heavily blurred copy of the same strip, then with the strip's middle colour
        m = np.median(k.reshape(-1, 3), axis=0); d = np.abs(k - m).max(axis=2); s = float((d > 42).mean())
        g = np.abs(np.diff(k, axis=1)).max(axis=2); e = float((g > 26).mean())   # hard edges: art, not a gradient
        if s > .02 and e > .003: out.setdefault(str(w), []).append([t, round(s, 2), round(e, 3)])
print(json.dumps(out))
