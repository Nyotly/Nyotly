#!/usr/bin/env python3
"""Remove dead rules from public/site.css. A selector is dropped only if it needs a class that appears nowhere in the
site's HTML/JS/TS — neither as a whole word nor through a dynamic prefix such as `rt-${x}`. Everything else is kept.
Usage: python3 scripts/perf/purge-css.py [--write]"""
import re, sys, glob
F = 'public/site.css'
hay = ''
for g in ('public/**/*.html', 'public/**/*.js', 'src/**/*.ts', 'src/**/*.js'):
    for f in glob.glob(g, recursive=True): hay += open(f, encoding='utf8', errors='ignore').read() + '\n'
words = set(re.findall(r'[A-Za-z0-9_-]+', hay))
prefixes = {w for w in re.findall(r'([A-Za-z][A-Za-z0-9_-]*-)(?=\$\{|[\'"`])', hay) if len(w) >= 3}
used = lambda c: c in words or any(c.startswith(p) for p in prefixes)
def split_top(s, ch):
    out, d, cur = [], 0, ''
    for x in s:
        if x in '([': d += 1
        if x in ')]': d -= 1
        if x == ch and d == 0: out.append(cur); cur = ''
        else: cur += x
    return out + [cur]
def alive(sel):
    s = re.sub(r':not\((?:[^()]|\([^()]*\))*\)', '', sel)
    s = re.sub(r':(is|where|has)\((?:[^()]|\([^()]*\))*\)', '', s)   # alternatives inside: never a reason to drop
    s = re.sub(r'\[[^\]]*\]', '', s)
    return all(used(c) for c in re.findall(r'\.(-?[A-Za-z_][\w-]*)', s))
dead = set(); n = 0
def block(css):
    """yield (prelude, body|None, raw) at one nesting level; comments travel inside preludes"""
    i, start = 0, 0
    while i < len(css):
        if css.startswith('/*', i): i = css.index('*/', i) + 2; continue
        c = css[i]
        if c in '"\'':
            j = i + 1
            while css[j] != c: j += 2 if css[j] == '\\' else 1
            i = j + 1; continue
        if c == ';': yield css[start:i + 1], None; start = i = i + 1; continue
        if c == '{':
            pre = css[start:i]; d, j = 1, i + 1
            while d:
                if css.startswith('/*', j): j = css.index('*/', j) + 2; continue
                if css[j] in '"\'':
                    q = css[j]; j += 1
                    while css[j] != q: j += 2 if css[j] == '\\' else 1
                elif css[j] == '{': d += 1
                elif css[j] == '}': d -= 1
                j += 1
            yield pre, css[i + 1:j - 1]; start = i = j; continue
        i += 1
    if css[start:].strip(): yield css[start:], None
COM = re.compile(r'/\*.*?\*/', re.S)
def purge(css):
    global n; out = ''
    for pre, body in block(css):
        if body is None: out += pre; continue
        coms = ''.join(COM.findall(pre)); sel = COM.sub('', pre).strip(); lead = re.match(r'\s*', pre).group()
        if sel.startswith('@'):
            if re.match(r'@(media|supports|layer|container)', sel):
                b = purge(body)
                if COM.sub('', b).strip(): out += pre + '{' + b + '}'
                else: n += 1; out += lead + coms
            else: out += pre + '{' + body + '}'
            continue
        parts = split_top(sel, ','); live = [p for p in parts if alive(p)]
        if len(live) == len(parts): out += pre + '{' + body + '}'
        else:
            n += len(parts) - len(live); dead.update(p.strip() for p in parts if p not in live)
            out += lead + coms + (('\n' if coms else '') + ','.join(live).strip() + '{' + body + '}' if live else '')
    return out
src = open(F, encoding='utf8').read(); css = purge(src)
for _ in range(2):   # keyframes nobody uses any more
    names = re.findall(r'@keyframes\s+([\w-]+)', css)
    for k in set(names):
        if len(re.findall(r'(?<![\w-])' + re.escape(k) + r'(?![\w-])', css)) == names.count(k) and k not in words:
            css = re.sub(r'@keyframes\s+' + re.escape(k) + r'\s*\{(?:[^{}]|\{[^{}]*\})*\}\n?', '', css); n += 1
css = re.sub(r'[ \t]+\n', '\n', css); css = re.sub(r'\n{3,}', '\n\n', css)
assert css.count('{') == css.count('}')
print(f'{len(src)} -> {len(css)} bytes, {n} dropped'); print(sorted({c for s in dead for c in re.findall(r"\.([\w-]+)", s) if not used(c)})[:160])
if '--write' in sys.argv: open(F, 'w', encoding='utf8').write(css)
