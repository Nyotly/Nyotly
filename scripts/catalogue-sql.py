#!/usr/bin/env python3
"""Turns the occasion catalogue into safe, repeatable SQL (additive: nothing is deleted, existing ids and addresses stay).
  python3 scripts/catalogue-sql.py taxonomy > supabase/migrations/…_catalogue_taxonomy.sql     from catalogue/master.txt and catalogue/content/*.md
  python3 scripts/catalogue-sql.py designs <id …> > supabase/migrations/…_designs_….sql         publishes checked designs and links them to their occasions"""
import json, re, sys, glob, os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
q = lambda s: 'null' if s in (None, '') else "'" + s.replace("'", "''") + "'"
arr = lambda l: 'array[' + ','.join(q(x) for x in l) + ']::text[]' if l else "'{}'::text[]"

def master():
    cat, out = None, []
    for l in open('catalogue/master.txt'):
        l = l.strip()
        if not l or l[0] == '#': continue
        m = re.match(r'\[([a-z-]+)\]\s*(.+)', l)
        if m: cat = (m[1], m[2]); continue
        p = [x.strip() for x in l.split('|')] + ['', '']
        out.append(dict(cat=cat[0], catname=cat[1], name=p[0], slug=p[1], mark=p[2][:1], ref=p[2][1:].strip()))
    return out

def content():
    cats, occ = {}, {}
    for f in sorted(glob.glob('catalogue/content/*.md')):
        if f.endswith('README.md'): continue
        cur = None
        for l in open(f):
            l = l.rstrip('\n')
            if l.startswith('## '): cur = occ[l[3:].strip()] = {}
            elif l.startswith('# '): cur = cats[l[2:].strip()] = {}
            elif cur is not None and (m := re.match(r'([a-z0-9]+):\s*(.*)', l)): cur[m[1]] = m[2].strip()
    return cats, occ

def taxonomy():
    M = master(); C, O = content(); order = list(dict.fromkeys(m['cat'] for m in M)); bad = []
    print(open('catalogue/schema.sql').read())
    icons = json.load(open('catalogue/icons.json'))
    for i, c in enumerate(order, 1):
        t = C.get(c) or bad.append(c) or {}
        print(f"insert into public.occasion_categories (slug, name, icon, sort, is_active, is_featured) values ({q(c)}, {q(t.get('name') or c)}, {q(icons.get(c))}, {i}, false, false) on conflict (slug) do nothing;")
        print(f"update public.occasion_categories set name={q(t.get('name'))}, description={q(t.get('blurb'))}, seo_title={q(t.get('title'))}, seo_description={q(t.get('desc'))}, h1={q(t.get('h1'))}, intro={q(t.get('intro'))}, sort={i} where slug={q(c)};")
    n = 0; seen = set()
    for m in M:
        s = m['slug']; t = O.get(s)
        if m['mark'] == '>':   # listed here too; its home is another category
            shared.append(m); continue
        if s in seen: continue
        seen.add(s); n += 1
        if not t: bad.append(s); continue
        fac = {k: [x.strip() for x in t.get(k, '').split(',') if x.strip()] for k in ('region', 'religion', 'audience')}
        season = [x.strip().lower() for x in t.get('season', '').split(',') if x.strip() and x.strip().lower() != 'any']
        rel = [x.strip() for x in t.get('related', '').split(',') if x.strip()]
        print(f"insert into public.occasions (slug, name, kind, sort) values ({q(s)}, {q(t.get('name') or m['name'])}, 'occasion', {n}) on conflict (slug) do nothing;")
        print(f"update public.occasions set name={q(t.get('name') or m['name'])}, description={q(t.get('blurb'))}, seo_title={q(t.get('title'))}, seo_description={q(t.get('desc'))}, h1={q(t.get('h1'))}, intro={q(t.get('intro'))}, tips={q(t.get('tips'))}, related={arr(rel)}, season={arr(season)}, facets={q(json.dumps(fac, ensure_ascii=False))}::jsonb, sort={n}, is_active=true, primary_category_id=(select id from public.occasion_categories where slug={q(m['cat'])}) where slug={q(s)};")
        print(f"insert into public.occasion_category_links (occasion_id, category_id, sort) select o.id, c.id, {n} from public.occasions o, public.occasion_categories c where o.slug={q(s)} and c.slug={q(m['cat'])} on conflict (occasion_id, category_id) do update set sort = excluded.sort;")
        for a in [x.strip() for x in t.get('aliases', '').split(';') if x.strip()]:
            print(f"insert into public.occasion_aliases (occasion_id, alias) select id, {q(a)} from public.occasions where slug={q(s)} on conflict do nothing;")
        if m['mark'] == '=': print(f"insert into public.template_occasions (template_id, occasion_id) select t.id, o.id from public.templates t, public.occasions o where t.id={q(m['ref'].split()[0])} and o.slug={q(s)} on conflict do nothing;")
    for m in shared:
        print(f"insert into public.occasion_category_links (occasion_id, category_id, sort) select o.id, c.id, o.sort from public.occasions o, public.occasion_categories c where o.slug={q((m['ref'] or m['slug']).split()[0])} and c.slug={q(m['cat'])} on conflict do nothing;")
    print('commit;')
    if bad: sys.exit('MISSING TEXT: ' + ', '.join(bad))
shared = []

def designs(ids):
    src = open('public/engine/templates/index.js').read(); D = {d['id']: d for d in json.loads(src[src.index('['):src.rindex(']') + 1])}
    M = {m['slug']: (i, m['cat']) for i, m in enumerate(master(), 1) if m['mark'] != '>'}; cats = set(); R = {}
    for m in master():
        if m['mark'] == '=': R.setdefault(m['ref'].split()[0], []).append(m['slug'])
    print('-- Publishes designs that passed every check. Safe to run twice.\nbegin;')
    for i in ids:
        d = D[i]; fr = (d.get('for') or []) + R.get(i, []); n = M[fr[0]][0] if fr and fr[0] in M else 0
        price = d['price'] if (d['price'] == 999) != (d['occasion'] == 'wedding') else None
        print(f"insert into public.templates (id, occasion, name, status, product_id, sort, price_inr) values ({q(i)}, {q(d['occasion'])}, {q(d['name'])}, 'published', 'interactive-website', {100 + n}, {price or 'null'}) on conflict (id) do update set status='published';")
        for s in fr:
            cats.add(M[s][1]); print(f"insert into public.template_occasions (template_id, occasion_id) select {q(i)}, id from public.occasions where slug={q(s)} on conflict do nothing;")
    print(f"update public.occasion_categories set is_active=true where slug in ({', '.join(q(c) for c in sorted(cats))});\ncommit;")

if sys.argv[1:2] == ['taxonomy']: taxonomy()
elif sys.argv[1:2] == ['designs']: designs(sys.argv[2:])
else: sys.exit(__doc__)
