-- The 15-category occasion catalogue: page text and filters for every category and occasion.
-- Additive only. Made by scripts/catalogue-sql.py from catalogue/master.txt and catalogue/content/. Safe to run twice.
-- New categories stay switched off until a design in them is published.
begin;
alter table public.occasion_categories add column if not exists seo_title text check (char_length(seo_title) <= 90),
  add column if not exists seo_description text check (char_length(seo_description) <= 200),
  add column if not exists h1 text check (char_length(h1) <= 80),
  add column if not exists intro text check (char_length(intro) <= 3000);
alter table public.occasions add column if not exists seo_title text check (char_length(seo_title) <= 90),
  add column if not exists seo_description text check (char_length(seo_description) <= 200),
  add column if not exists h1 text check (char_length(h1) <= 80),
  add column if not exists intro text check (char_length(intro) <= 3000),
  add column if not exists tips text check (char_length(tips) <= 600),
  add column if not exists related text[] not null default '{}',
  add column if not exists season text[] not null default '{}',
  add column if not exists facets jsonb not null default '{}'::jsonb;
comment on column public.occasions.facets is 'Filters: {"region":[],"religion":[],"audience":[]}';
alter table public.templates drop constraint if exists templates_occasion_check;
alter table public.templates add constraint templates_occasion_check check (occasion = any (array['wedding','engagement','birthday','puja','baby-shower','housewarming','anniversary','corporate','other','christmas','new-years-eve',
  'festivals','education','parties','entertainment','achievements','community','seasonal','religions-international','personal']));
-- the old catch-all group: its occasions now live in Seasonal & International
update public.occasion_categories set is_active = false where slug = 'international';
