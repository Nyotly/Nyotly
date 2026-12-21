#!/usr/bin/env python3
"""Small versions of pictures shown small: 160px design thumbnails (home strip) and a 480px logo. Artwork unchanged."""
import glob, os
from PIL import Image
for f in glob.glob('public/img/designs/*-phone-400.webp'):
    o = f.replace('-400.webp', '-160.webp')
    if not os.path.exists(o) or os.path.getmtime(o) < os.path.getmtime(f):
        i = Image.open(f).convert('RGB'); i.resize((160, round(160 * i.height / i.width)), Image.LANCZOS).save(o, quality=78, method=6)
i = Image.open('public/logo-t.webp').convert('RGBA'); i.resize((480, 152), Image.LANCZOS).save('public/logo-t-480.webp', quality=88, alpha_quality=92, method=6)
