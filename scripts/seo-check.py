"""Reads every page in the sitemap and reports what a search engine would object to.
python3 scripts/seo-check.py [origin]   (default https://nyotly.com)"""
import collections, concurrent.futures as F, html, json, re, sys, urllib.request
O = (sys.argv[1] if len(sys.argv) > 1 else 'https://nyotly.com').rstrip('/'); S = 'https://nyotly.com'
def get(u, n=3):
    for i in range(n):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'seo-check'}), timeout=30) as r: return r.read().decode()
        except Exception as e: err = e
    raise err
urls = re.findall(r'<loc>([^<]+)', get(O + '/sitemap.xml')); bad, words, T, D, links = [], collections.defaultdict(list), collections.Counter(), collections.Counter(), collections.Counter()
def one(u):
    try: return u, get(u.replace(S, O))
    except Exception as e: return u, e
with F.ThreadPoolExecutor(8) as ex: pages = dict(ex.map(one, urls))
known = {u.replace(S, '') or '/' for u in urls}
for u, s in pages.items():
    p = u.replace(S, '')
    if not isinstance(s, str): bad.append((p, 'did not open', str(s))); continue
    m = lambda r: html.unescape((re.search(r, s, re.S) or [0, ''])[1])
    t, d = m(r'<title>(.*?)</title>'), m(r'<meta name="description" content="([^"]*)'); T[t] += 1; D[d] += 1
    if not 20 <= len(t) <= 66: bad.append((p, f'title is {len(t)} characters', t))
    if not 70 <= len(d) <= 166: bad.append((p, f'description is {len(d)} characters', d[:60]))
    if len(re.findall('<h1', s)) != 1: bad.append((p, 'needs exactly one h1', ''))
    if m(r'rel="canonical" href="([^"]*)') != u: bad.append((p, 'canonical is not itself', m(r'rel="canonical" href="([^"]*)')))
    if 'noindex' in m(r'name="robots" content="([^"]*)'): bad.append((p, 'noindex page in the sitemap', ''))
    for j in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', s, re.S):
        try: json.loads(j)
        except ValueError as e: bad.append((p, 'structured data does not parse', str(e)))
    body = re.search(r'<main.*?</main>', re.sub(r'<(script|style|svg|template)\b.*?</\1>', ' ', s, flags=re.S), re.S); body = body[0] if body else ''
    for l in set(re.findall(r'href="(/[^"#?]*)', body)): links[l.rstrip('/') or '/'] += 1
    a = p.split('/'); words['/' + (a[1] if len(a) > 1 else '') + '/*' * (len(a) - 2)].append(len(re.sub(r'<[^>]+>', ' ', body).split()))
bad += [(t, 'same title on more than one page', n) for t, n in T.items() if n > 1] + [(d[:60], 'same description on more than one page', n) for d, n in D.items() if n > 1]
def status(l):
    try: get(O + l, 2); return l, 200
    except Exception as e: return l, str(e)
other = [l for l in links if l not in known and not re.match(r'/(preview|build|cdn)', l)]
with F.ThreadPoolExecutor(8) as ex: bad += [(l, 'link does not open', c) for l, c in ex.map(status, other) if c != 200]
bad += [(p, 'no other page links here', '') for p in known if p not in links and p not in ('/', '/about') and not p.startswith('/blog')]
print(len(urls), 'pages'); [print(f'  {k:18} {len(v):4} pages, words {min(v)} / {sorted(v)[len(v) // 2]} / {max(v)}') for k, v in sorted(words.items(), key=lambda x: -len(x[1]))]
print(len(bad), 'problems'); [print(' ', *b, sep=' | ') for b in bad[:60]]; sys.exit(bool(bad))
