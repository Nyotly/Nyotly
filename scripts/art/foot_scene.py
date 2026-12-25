"""Ends an invitation inside its own cover picture: sets look.foot in config.js and --foot* in theme.css (rules in kit.css, look.foot).
    python3 scripts/art/foot_scene.py <id> …"""
import re, os, sys
T = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/engine/templates/')
def ratio(f): w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', open(f).read(600)).groups()); return round(h / w, 3)
for i in sys.argv[1:]:
    w = os.path.exists(f'{T}{i}/assets/wide.svg'); kind = 'wide' if w else 'scene'; p = f'{T}{i}/config.js'; t = open(p).read()
    t = re.sub(r"foot: '\w+', ?", '', t); m = re.search(r'\n\s*look: \{ ?', t)
    if not m: print('no look', i); continue
    t = t[:m.end()] + f"foot: '{kind}', " + t[m.end():]; open(p, 'w').write(t)
    p = f'{T}{i}/theme.css'; t = open(p).read(); t = re.sub(r'\n[^\n]*\{--foot:url[^\n]*', '', t).rstrip('\n'); u = f'/engine/templates/{i}/assets/'
    t += f'\n[data-theme="{i}"] .inv{{--foot:url({u}cover.svg);--foot-r:{ratio(f"{T}{i}/assets/cover.svg")}' + (f';--foot-wide:url({u}wide.svg);--foot-wr:{ratio(f"{T}{i}/assets/wide.svg")}' if w else '') + '}\n'; open(p, 'w').write(t)
    if 'kit.css' not in t and "from '../../kit.js'" not in open(f'{T}{i}/config.js').read(): print('check: no kit', i)
