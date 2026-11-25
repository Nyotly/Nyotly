"""Generate the occasion-catalogue migration (schema + RLS + seed) from taxonomy.py."""
import re, sys, unicodedata
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from taxonomy import *

def slug(n):
    n = unicodedata.normalize('NFKD', n.replace('’', '').replace("'", '').replace('&', 'and')).encode('ascii', 'ignore').decode()
    return re.sub(r'-+', '-', re.sub(r'[^a-z0-9]+', '-', n.lower())).strip('-')
q = lambda v: 'null' if v is None else "'" + str(v).replace("'", "''") + "'"
ART = {k: f'/img/occasions/{k}-300.webp' for k in ['wedding', 'birthday', 'engagement', 'anniversary', 'housewarming', 'baby', 'festivals', 'corporate']}

schema = r'''
-- ─── Occasion catalogue ────────────────────────────────────────────────
create or replace function public.touch_updated_at() returns trigger language plpgsql set search_path = '' as $$
begin new.updated_at = now(); return new; end $$;

create table public.occasion_categories (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{0,58}[a-z0-9])$'),
  name text not null check (char_length(name) between 1 and 80),
  description text check (char_length(description) <= 400),
  icon text check (char_length(icon) <= 2000),
  image_url text check (char_length(image_url) <= 500),
  parent_id uuid references public.occasion_categories(id) on delete set null,
  sort int not null default 0,
  is_active boolean not null default true,
  is_featured boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check (parent_id is distinct from id)
);
create index occasion_categories_parent_idx on public.occasion_categories(parent_id);

create table public.occasions (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{0,78}[a-z0-9])$'),
  name text not null check (char_length(name) between 1 and 100),
  description text check (char_length(description) <= 500),
  kind text not null default 'occasion' check (kind in ('occasion', 'function', 'umbrella')),
  primary_category_id uuid references public.occasion_categories(id) on delete set null,
  supports_age boolean not null default false,
  sort int not null default 0,
  is_active boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index occasions_primary_category_idx on public.occasions(primary_category_id);

-- an occasion can appear in several categories (e.g. Lakshmi Puja: Festivals + Puja)
create table public.occasion_category_links (
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  category_id uuid not null references public.occasion_categories(id) on delete cascade,
  sort int not null default 0,
  primary key (occasion_id, category_id)
);
create index occasion_category_links_category_idx on public.occasion_category_links(category_id, sort);

-- regional names, alternative spellings, language variants
create table public.occasion_aliases (
  id uuid primary key default gen_random_uuid(),
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  alias text not null check (char_length(alias) between 1 and 100),
  language text check (char_length(language) <= 40),
  kind text not null default 'spelling' check (kind in ('spelling', 'regional', 'language')),
  created_at timestamptz not null default now()
);
create unique index occasion_aliases_unique on public.occasion_aliases(occasion_id, lower(alias));

create table public.traditions (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{0,58}[a-z0-9])$'),
  name text not null check (char_length(name) between 1 and 80),
  description text check (char_length(description) <= 400),
  group_name text not null default 'regional' check (group_name in ('regional', 'religious', 'other')),
  parent_id uuid references public.traditions(id) on delete set null,
  languages text[] not null default '{}',
  sort int not null default 0,
  is_active boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check (parent_id is distinct from id)
);
create index traditions_parent_idx on public.traditions(parent_id);

-- which functions belong to which traditions; uncertain links stay 'needs_review' (hidden from customers)
create table public.occasion_traditions (
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  tradition_id uuid not null references public.traditions(id) on delete cascade,
  status text not null default 'needs_review' check (status in ('confirmed', 'needs_review')),
  note text check (char_length(note) <= 300),
  primary key (occasion_id, tradition_id)
);
create index occasion_traditions_tradition_idx on public.occasion_traditions(tradition_id);

-- functions within an umbrella occasion (Wedding Celebration → Haldi, Mehendi, …)
create table public.occasion_functions (
  parent_occasion_id uuid not null references public.occasions(id) on delete cascade,
  function_occasion_id uuid not null references public.occasions(id) on delete cascade,
  sort int not null default 0,
  primary key (parent_occasion_id, function_occasion_id),
  check (parent_occasion_id <> function_occasion_id)
);
create index occasion_functions_function_idx on public.occasion_functions(function_occasion_id);

-- templates stay separate from the catalogue: many-to-many links
create table public.template_occasions (
  template_id text not null references public.templates(id) on delete cascade,
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  primary key (template_id, occasion_id)
);
create index template_occasions_occasion_idx on public.template_occasions(occasion_id);

create table public.template_traditions (
  template_id text not null references public.templates(id) on delete cascade,
  tradition_id uuid not null references public.traditions(id) on delete cascade,
  primary key (template_id, tradition_id)
);
create index template_traditions_tradition_idx on public.template_traditions(tradition_id);

-- admins: the ONLY source of admin rights (never user-editable metadata)
create table public.admin_users (
  user_id uuid primary key references auth.users(id) on delete cascade,
  email text,
  role text not null default 'admin' check (role in ('owner', 'admin')),
  created_at timestamptz not null default now()
);

create trigger occasion_categories_touch before update on public.occasion_categories for each row execute function public.touch_updated_at();
create trigger occasions_touch before update on public.occasions for each row execute function public.touch_updated_at();
create trigger traditions_touch before update on public.traditions for each row execute function public.touch_updated_at();

-- ─── RLS ───────────────────────────────────────────────────────────────
alter table public.occasion_categories enable row level security;
alter table public.occasions enable row level security;
alter table public.occasion_category_links enable row level security;
alter table public.occasion_aliases enable row level security;
alter table public.traditions enable row level security;
alter table public.occasion_traditions enable row level security;
alter table public.occasion_functions enable row level security;
alter table public.template_occasions enable row level security;
alter table public.template_traditions enable row level security;
alter table public.admin_users enable row level security;

-- a signed-in user may see only their own admin row; nobody can write it via the API
create policy admin_users_self on public.admin_users for select to anon, authenticated using (user_id = (select auth.uid()));
grant select on public.admin_users to anon, authenticated;

create or replace function public.is_admin() returns boolean language sql stable set search_path = '' as $$
  select exists (select 1 from public.admin_users where user_id = (select auth.uid()))
$$;
grant execute on function public.is_admin() to anon, authenticated;

do $$
declare t text;
begin
  -- entity tables: public sees active rows; admins see and change everything
  foreach t in array array['occasion_categories', 'occasions', 'traditions'] loop
    execute format('create policy %1$s_read on public.%1$s for select to anon, authenticated using (is_active or (select public.is_admin()))', t);
    execute format('create policy %1$s_admin_ins on public.%1$s for insert to authenticated with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_upd on public.%1$s for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_del on public.%1$s for delete to authenticated using ((select public.is_admin()))', t);
    execute format('grant select on public.%1$s to anon, authenticated; grant insert, update, delete on public.%1$s to authenticated', t);
  end loop;
  -- link tables: public read, admin write
  foreach t in array array['occasion_category_links', 'occasion_aliases', 'occasion_functions', 'template_occasions', 'template_traditions'] loop
    execute format('create policy %1$s_read on public.%1$s for select to anon, authenticated using (true)', t);
    execute format('create policy %1$s_admin_ins on public.%1$s for insert to authenticated with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_upd on public.%1$s for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_del on public.%1$s for delete to authenticated using ((select public.is_admin()))', t);
    execute format('grant select on public.%1$s to anon, authenticated; grant insert, update, delete on public.%1$s to authenticated', t);
  end loop;
end $$;
-- tradition links: customers only see confirmed ones
create policy occasion_traditions_read on public.occasion_traditions for select to anon, authenticated using (status = 'confirmed' or (select public.is_admin()));
create policy occasion_traditions_admin_ins on public.occasion_traditions for insert to authenticated with check ((select public.is_admin()));
create policy occasion_traditions_admin_upd on public.occasion_traditions for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy occasion_traditions_admin_del on public.occasion_traditions for delete to authenticated using ((select public.is_admin()));
grant select on public.occasion_traditions to anon, authenticated; grant insert, update, delete on public.occasion_traditions to authenticated;
-- published templates are readable (name/status only); writes stay server-side
create policy templates_read on public.templates for select to anon, authenticated using (status = 'published' or (select public.is_admin()));
grant select on public.templates to anon, authenticated;

-- category artwork bucket: public read, admin write
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('catalogue-art', 'catalogue-art', true, 2097152, array['image/jpeg','image/png','image/webp','image/svg+xml'])
on conflict (id) do nothing;
create policy catalogue_art_admin_ins on storage.objects for insert to authenticated with check (bucket_id = 'catalogue-art' and (select public.is_admin()));
create policy catalogue_art_admin_upd on storage.objects for update to authenticated using (bucket_id = 'catalogue-art' and (select public.is_admin()));
create policy catalogue_art_admin_del on storage.objects for delete to authenticated using (bucket_id = 'catalogue-art' and (select public.is_admin()));
'''

seed = ['\n-- ─── Seed: approved taxonomy (25 Nov 2026) ─────────────────────────────']
cid = lambda s: f"(select id from public.occasion_categories where slug = {q(s)})"
oid = lambda s: f"(select id from public.occasions where slug = {q(s)})"
tid = lambda s: f"(select id from public.traditions where slug = {q(s)})"
for i, (s, n, d, icon, feat) in enumerate(CATEGORIES):
    seed.append(f"insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ({q(s)}, {q(n)}, {q(d)}, {q(icon)}, {q(ART.get(s))}, {i + 1}, {'true' if feat else 'false'});")
for i, (p, s, n) in enumerate(SUBCATEGORIES):
    seed.append(f"insert into public.occasion_categories (slug, name, parent_id, sort) values ({q(s)}, {q(n)}, {cid(p)}, {i + 1});")

seen = {}; links = []; order = []
def add_occ(name, cat, kind='occasion'):
    s = slug(name)
    if s not in seen:
        seen[s] = (name, cat, kind); order.append(s)
    links.append((s, cat))
    return s
# wedding first so shared wedding functions get Marriage & Wedding as their primary category
add_occ('Wedding Celebration', 'wedding', 'umbrella')
fn_slugs = [add_occ(f, 'wedding', 'function') for f in WEDDING_FUNCTIONS]
for cat, names in OCCASIONS.items():
    if cat == 'wedding': continue
    for nm in names: add_occ(nm, cat)
age = {'kids-birthday', 'adult-birthday', 'milestone-birthday', 'surprise-birthday', 'theme-birthday', 'birthday-dinner', 'birthday-party'}
for i, s in enumerate(order):
    name, cat, kind = seen[s]
    seed.append(f"insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ({q(s)}, {q(name)}, {q(kind)}, {cid(cat)}, {'true' if s in age else 'false'}, {i + 1});")
pos = {}
for s, cat in links:
    pos[cat] = pos.get(cat, 0) + 1
    seed.append(f"insert into public.occasion_category_links (occasion_id, category_id, sort) values ({oid(s)}, {cid(cat)}, {pos[cat]}) on conflict do nothing;")
for i, s in enumerate(fn_slugs):
    seed.append(f"insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ({oid('wedding-celebration')}, {oid(s)}, {i + 1});")
for i, (s, n, g, parent, langs) in enumerate(TRADITIONS):
    arr = "array[" + ",".join(q(l) for l in langs) + "]::text[]" if langs else "'{}'"
    seed.append(f"insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ({q(s)}, {q(n)}, {q(g)}, {tid(parent) if parent else 'null'}, {arr}, {i + 1});")
for o, t, st in TRADITION_LINKS:
    assert o in seen, o
    seed.append(f"insert into public.occasion_traditions (occasion_id, tradition_id, status) values ({oid(o)}, {tid(t)}, {q(st)});")
for o, als in ALIASES.items():
    assert o in seen, o
    for a in als:
        seed.append(f"insert into public.occasion_aliases (occasion_id, alias) values ({oid(o)}, {q(a)}) on conflict do nothing;")
for t, o in TEMPLATE_OCCASIONS:
    seed.append(f"insert into public.template_occasions (template_id, occasion_id) values ({q(t)}, {oid(o)});")

open(sys.argv[1], 'w').write(schema + '\n'.join(seed) + '\n')
shared = [s for s in order if sum(1 for x, _ in links if x == s) > 1]
print(f"categories {len(CATEGORIES)} (+{len(SUBCATEGORIES)} sub) · occasions {len(order)} · category links {len(set(links))} · functions {len(fn_slugs)} · traditions {len(TRADITIONS)} · aliases {sum(map(len, ALIASES.values()))}")
print('shared across categories:', ', '.join(shared))
