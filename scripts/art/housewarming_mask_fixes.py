"""Two hand corrections to the saved housewarming masks. Safe to run again: python3 -I scripts/art/housewarming_mask_fixes.py"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
R = Path(__file__).resolve().parents[2]; O, M = R/'design-library/originals/nyotly-housewarming', R/'design-library/nyotly-housewarming/masks'
def poly(size, pts): i = Image.new('L', (size[0] * 4, size[1] * 4)); ImageDraw.Draw(i).polygon([(x * 4, y * 4) for x, y in pts], fill=255); return np.array(i.resize(size, Image.BOX))
# toran: door wood and wall that came along with the flowers
f = M/'sheet-09-grand-entrance.png'; m = np.array(Image.open(f).convert('L')); c = np.array(Image.open(O/f.name).convert('RGB')).astype(float); Y, X = np.mgrid[:m.shape[0], :m.shape[1]]
zone = (X > 398) & (X < 1142) & (Y > 88) & (Y < 540); r, g, b = nd.gaussian_filter(c, (1, 1, 0)).transpose(2, 0, 1); wood = zone & (m > 20) & (r > g * 1.18) & (r < 170); l, n = nd.label(wood); z = np.bincount(l.ravel()); z[0] = 0
wood = nd.binary_dilation(np.isin(l, np.nonzero(z > 60)[0]), iterations=2); m[wood] = 0; m[zone & ((Y < 100) & (abs(X - 768) > 14) | (X < 410) | (X > 1128))] = 0; m[(Y > 545) & (Y < 566) & (X > 398) & (X < 466) & ((X < 420) | (X > 444) | (Y > 557))] = 0; m[(Y > 215) & zone & (X > 456) & (X < 1080) & (g < r)] = 0; Image.fromarray(m).save(f)
# the indigo drape, traced by hand
f = M/'sheet-10-indigo-block-print.png'; i = Image.open(f).convert('L'); p = poly(i.size, [(1305, 0), (1301, 40), (1290, 72), (1275, 120), (1262, 165), (1250, 205), (1238, 250), (1228, 300), (1218, 345), (1210, 390), (1203, 430), (1198, 480), (1194, 530), (1195, 585), (1191, 614), (1181, 642), (1166, 670), (1141, 701), (1111, 733), (1086, 761), (1061, 790), (1041, 812), (1021, 827), (1000, 842), (960, 856), (920, 873), (880, 886), (860, 890), (830, 884), (800, 886), (760, 899), (720, 921), (680, 946), (650, 966), (626, 985), (616, 1000), (626, 1015), (640, 1024), (738, 1024), (757, 1010), (770, 985), (785, 965), (805, 953), (825, 955), (840, 972), (855, 1000), (872, 1024), (1536, 1024), (1536, 0)]); Image.fromarray(np.maximum(np.array(i), p)).save(f)
