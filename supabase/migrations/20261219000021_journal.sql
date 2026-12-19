-- NYOTLY Journal — editorial CMS (additive: new tables, a public image bucket, two new analytics event names).
-- Public pages read only what is published (Row Level Security). Writing needs an admin with the owner/admin role.
-- Drafted articles are never public: status 'review' stays private until a person approves and publishes it.

-- ── authors: real people (or the editorial team as an organisation) — never invented experts ──
create table if not exists public.journal_authors (
  id          uuid primary key default gen_random_uuid(),
  slug        text not null unique check (slug ~ '^[a-z0-9][a-z0-9-]{1,60}$'),
  name        text not null check (char_length(name) between 2 and 80),
  kind        text not null default 'person' check (kind in ('person', 'organization')),
  role        text check (char_length(role) <= 120),             -- e.g. "Co-founder, NYOTLY" — only what is true
  bio         text check (char_length(bio) <= 1200),
  avatar_url  text check (char_length(avatar_url) <= 400),
  same_as     text[] not null default '{}',                       -- real public profiles only
  created_at  timestamptz not null default now()
);

-- ── categories (topic clusters) ──
create table if not exists public.journal_categories (
  slug        text primary key check (slug ~ '^[a-z0-9][a-z0-9-]{1,60}$'),
  name        text not null check (char_length(name) between 2 and 80),
  description text check (char_length(description) <= 400),
  occasion    text check (char_length(occasion) <= 40),            -- links the category to an occasion page / designs
  sort        int not null default 100,
  created_at  timestamptz not null default now()
);

-- ── tags ──
create table if not exists public.journal_tags (
  slug        text primary key check (slug ~ '^[a-z0-9][a-z0-9-]{1,60}$'),
  name        text not null check (char_length(name) between 2 and 60)
);

-- ── articles ──
create table if not exists public.journal_posts (
  id               uuid primary key default gen_random_uuid(),
  slug             text not null check (slug ~ '^[a-z0-9][a-z0-9-]{2,100}$'),
  lang             text not null default 'en' check (lang in ('en', 'hi', 'mai', 'mr', 'bn', 'gu', 'ta', 'te', 'pa')),
  translation_of   uuid references public.journal_posts(id) on delete set null,   -- hreflang pairs, only for real reviewed translations
  status           text not null default 'draft' check (status in ('draft', 'review', 'scheduled', 'published', 'archived')),
  title            text not null check (char_length(title) between 5 and 160),
  dek              text check (char_length(dek) <= 400),             -- one-line summary under the title
  body             text not null default '' check (char_length(body) <= 120000),   -- Journal text format (see public/js/journal-md.js); never raw HTML
  category         text references public.journal_categories(slug) on update cascade,
  tags             text[] not null default '{}',
  author_id        uuid references public.journal_authors(id) on delete set null,
  reviewer_id      uuid references public.journal_authors(id) on delete set null,
  ai_assisted      boolean not null default false,                   -- shown to editors; a person must review before publishing
  seo_title        text check (char_length(seo_title) <= 90),
  meta_description text check (char_length(meta_description) <= 200),
  canonical_url    text check (canonical_url is null or canonical_url ~ '^https://'),
  hero_image       text check (char_length(hero_image) <= 400),
  hero_alt         text check (char_length(hero_alt) <= 250),
  og_image         text check (char_length(og_image) <= 400),
  related_slugs    text[] not null default '{}',
  related_designs  text[] not null default '{}',
  supersedes       text check (supersedes ~ '^/[a-z0-9/-]+$'),       -- an older URL (e.g. /guides/…) this article replaces → 301 once published
  featured         boolean not null default false,
  noindex          boolean not null default false,
  publish_at       timestamptz,                                       -- for 'scheduled'
  published_at     timestamptz,
  updated_display  timestamptz,                                       -- "Last updated" — set only for a genuine revision
  editor_notes     text check (char_length(editor_notes) <= 4000),   -- private
  created_at       timestamptz not null default now(),
  updated_at       timestamptz not null default now(),
  unique (lang, slug)
);
create index if not exists journal_posts_public_idx on public.journal_posts (status, published_at desc);
create index if not exists journal_posts_category_idx on public.journal_posts (category);

-- old slugs → new slugs (a changed slug keeps working with a 301)
create table if not exists public.journal_redirects (
  from_path  text primary key check (from_path ~ '^/[a-z0-9/-]+$'),
  to_path    text not null check (to_path ~ '^/[a-z0-9/-]*$'),
  created_at timestamptz not null default now()
);

-- keep updated_at honest; remember an old slug when it changes on a published article
create or replace function public.journal_posts_touch() returns trigger language plpgsql set search_path = '' as $$
begin
  new.updated_at := now();
  if new.status = 'published' and new.published_at is null then new.published_at := now(); end if;
  if tg_op = 'UPDATE' and old.slug <> new.slug and old.published_at is not null then
    insert into public.journal_redirects (from_path, to_path)
      values ((case when old.lang = 'en' then '' else '/' || old.lang end) || '/blog/' || old.slug,
              (case when new.lang = 'en' then '' else '/' || new.lang end) || '/blog/' || new.slug)
      on conflict (from_path) do update set to_path = excluded.to_path;
  end if;
  return new;
end $$;
drop trigger if exists journal_posts_touch on public.journal_posts;
create trigger journal_posts_touch before insert or update on public.journal_posts for each row execute function public.journal_posts_touch();

-- audit: every status change by an admin is recorded
create or replace function public.journal_posts_audit() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  if tg_op = 'INSERT' or old.status is distinct from new.status or tg_op = 'DELETE' then
    insert into public.admin_audit_log (user_id, event, detail)
      values (auth.uid(), 'journal_' || lower(tg_op),
              jsonb_build_object('slug', coalesce(new.slug, old.slug), 'from', case when tg_op = 'INSERT' then null else old.status end, 'to', case when tg_op = 'DELETE' then null else new.status end));
  end if;
  return coalesce(new, old);
end $$;
drop trigger if exists journal_posts_audit on public.journal_posts;
create trigger journal_posts_audit after insert or update or delete on public.journal_posts for each row execute function public.journal_posts_audit();

-- ── Row Level Security ──
alter table public.journal_authors enable row level security;
alter table public.journal_categories enable row level security;
alter table public.journal_tags enable row level security;
alter table public.journal_posts enable row level security;
alter table public.journal_redirects enable row level security;

create policy journal_authors_read on public.journal_authors for select to anon, authenticated using (true);
create policy journal_categories_read on public.journal_categories for select to anon, authenticated using (true);
create policy journal_tags_read on public.journal_tags for select to anon, authenticated using (true);
create policy journal_redirects_read on public.journal_redirects for select to anon, authenticated using (true);
-- public: only published (or scheduled whose time has come); admins: everything
create policy journal_posts_public_read on public.journal_posts for select to anon, authenticated
  using ((status = 'published' or (status = 'scheduled' and publish_at <= now())) and not noindex or (select public.is_admin()));

-- writes: owner / admin roles only (analyst and support can read the admin view but not publish)
create policy journal_authors_write on public.journal_authors for all to authenticated using ((select public.has_admin_role(array['owner', 'admin']))) with check ((select public.has_admin_role(array['owner', 'admin'])));
create policy journal_categories_write on public.journal_categories for all to authenticated using ((select public.has_admin_role(array['owner', 'admin']))) with check ((select public.has_admin_role(array['owner', 'admin'])));
create policy journal_tags_write on public.journal_tags for all to authenticated using ((select public.has_admin_role(array['owner', 'admin']))) with check ((select public.has_admin_role(array['owner', 'admin'])));
create policy journal_posts_write on public.journal_posts for all to authenticated using ((select public.has_admin_role(array['owner', 'admin']))) with check ((select public.has_admin_role(array['owner', 'admin'])));
create policy journal_redirects_write on public.journal_redirects for all to authenticated using ((select public.has_admin_role(array['owner', 'admin']))) with check ((select public.has_admin_role(array['owner', 'admin'])));

grant select on public.journal_authors, public.journal_categories, public.journal_tags, public.journal_posts, public.journal_redirects to anon, authenticated;
grant insert, update, delete on public.journal_authors, public.journal_categories, public.journal_tags, public.journal_posts, public.journal_redirects to authenticated;

-- ── images: public read, admin upload; images only, 5 MB ──
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('journal-media', 'journal-media', true, 5242880, array['image/webp', 'image/avif', 'image/jpeg', 'image/png'])
on conflict (id) do nothing;
create policy journal_media_admin_ins on storage.objects for insert to authenticated with check (bucket_id = 'journal-media' and (select public.has_admin_role(array['owner', 'admin'])));
create policy journal_media_admin_upd on storage.objects for update to authenticated using (bucket_id = 'journal-media' and (select public.has_admin_role(array['owner', 'admin'])));
create policy journal_media_admin_del on storage.objects for delete to authenticated using (bucket_id = 'journal-media' and (select public.has_admin_role(array['owner', 'admin'])));

-- ── analytics: two article events (scroll depth, clicks from an article to designs / create) ──
alter table public.analytics_events drop constraint if exists analytics_events_event_check;
alter table public.analytics_events add constraint analytics_events_event_check check (event in ('page_view','page_leave','search','design_preview','favourite','create_click','design_select',
  'personalise_start','builder_preview','checkout_start','payment_success','payment_failed','rsvp_submit','web_vitals','article_scroll','article_cta'));

-- content performance for the admin (counts from real events only; nothing estimated)
create or replace function public.admin_journal_performance(p_from timestamptz, p_to timestamptz) returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare span interval := p_to - p_from;
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  return jsonb_build_object(
    'articles', coalesce((
      with ev as (select * from public.analytics_events where not internal and at >= p_from and at < p_to and path like '/blog/%'),
      prev as (select path, count(*) filter (where event = 'page_view') v from public.analytics_events where not internal and at >= p_from - span and at < p_from and path like '/blog/%' group by path),
      landing as (select session, path from public.analytics_events where not internal and at >= p_from and at < p_to and event = 'page_view' and landing and path like '/blog/%'),
      conv as (select l.path, count(distinct e.session) filter (where e.event = 'checkout_start') checkouts
               from landing l join public.analytics_events e on e.session = l.session and e.at >= p_from and e.at < p_to + interval '1 day' group by l.path)
      select jsonb_agg(x order by x.views desc) from (
        select ev.path,
               count(*) filter (where event = 'page_view') views,
               count(distinct visitor) filter (where event = 'page_view') visitors,
               count(*) filter (where event = 'page_view' and landing and channel in ('google', 'search')) organic,
               count(*) filter (where event = 'page_view' and landing and channel not in ('google', 'search', 'direct')) referral,
               round(avg(engaged_ms) filter (where event = 'page_leave'))::int engaged_ms,
               count(*) filter (where event = 'article_scroll' and (data->>'dp')::int >= 75) read_75,
               count(*) filter (where event = 'article_cta') cta,
               coalesce(max(p.v), 0) prev_views,
               coalesce(max(c.checkouts), 0) checkouts
        from ev left join prev p on p.path = ev.path left join conv c on c.path = ev.path
        group by ev.path) x), '[]'::jsonb),
    'trend', coalesce((select jsonb_agg(jsonb_build_object('d', d, 'views', v, 'organic', o) order by d) from (
        select (at at time zone 'Asia/Kolkata')::date d, count(*) filter (where event = 'page_view') v,
               count(*) filter (where event = 'page_view' and landing and channel in ('google', 'search')) o
        from public.analytics_events where not internal and at >= p_from and at < p_to and path like '/blog%' group by 1) t), '[]'::jsonb));
end $$;
revoke all on function public.admin_journal_performance(timestamptz, timestamptz) from public, anon;
grant execute on function public.admin_journal_performance(timestamptz, timestamptz) to authenticated;

-- ── starting taxonomy (topic clusters) and the editorial team as author ──
insert into public.journal_categories (slug, name, description, occasion, sort) values
  ('wedding-invitations', 'Wedding Invitations', 'Ideas, wording, etiquette and planning for Indian wedding invitations — digital and printed.', 'wedding', 10),
  ('birthday-invitations', 'Birthday Invitations', 'First birthdays, milestones and surprise parties: invitation ideas and wording.', 'birthday', 20),
  ('housewarming', 'Housewarming & New Beginnings', 'Griha Pravesh, Vastu Shanti and new-home celebrations.', 'housewarming', 30),
  ('puja-ceremonies', 'Puja & Religious Ceremonies', 'Invitations for pujas, kathas and religious gatherings, written with care.', 'puja', 40),
  ('baby-celebrations', 'Baby & Family Celebrations', 'Baby showers, Godh Bharai, naming ceremonies, Annaprashan and Mundan.', 'baby', 50),
  ('digital-invitations', 'Digital Invitation Guides', 'How digital and interactive invitations work: links, RSVP, privacy and sharing.', null, 60),
  ('wording-etiquette', 'Wording & Etiquette', 'What to write and when to send it — in English and Hindi.', null, 70),
  ('event-planning', 'Event Planning', 'Checklists, guest lists, RSVPs and event-day coordination.', null, 80),
  ('traditions', 'Indian Traditions', 'The meaning behind ceremonies and regional customs, explained carefully.', null, 90),
  ('nyotly-updates', 'NYOTLY Updates', 'New designs and product updates from NYOTLY.', null, 100)
on conflict (slug) do nothing;

insert into public.journal_authors (slug, name, kind, role, bio) values
  ('nyotly-editorial', 'NYOTLY Editorial Team', 'organization', 'The team behind NYOTLY',
   'The people who design and build NYOTLY invitation websites. We write about what we work on every day: invitations, wording, RSVPs and the celebrations they are for.')
on conflict (slug) do nothing;
