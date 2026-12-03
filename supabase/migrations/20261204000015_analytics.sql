-- Command Centre · Phase 2 — private, first-party visitor analytics.
-- Events arrive only through the Worker (/api/e, server key). No raw IP is stored: the visitor id is a random
-- browser id, hashed again with a server secret. Location is Cloudflare's network estimate (country/state/city).
-- Raw events are kept 90 days, then only daily totals (analytics_daily). Admins read reports through functions.

create table if not exists public.analytics_events (
  id           bigint generated always as identity primary key,
  at           timestamptz not null default now(),
  event_id     uuid not null unique,
  event        text not null check (event in ('page_view','page_leave','search','design_preview','favourite','create_click','design_select',
                                              'personalise_start','builder_preview','checkout_start','payment_success','payment_failed',
                                              'rsvp_submit','web_vitals')),
  visitor      text not null check (visitor ~ '^[0-9a-f]{32}$'),
  session      text not null check (session ~ '^[0-9a-f]{16,32}$'),
  path         text check (char_length(path) <= 200),
  design       text check (char_length(design) <= 80),
  occasion     text check (char_length(occasion) <= 60),
  ref_host     text check (char_length(ref_host) <= 120),
  channel      text check (char_length(channel) <= 30),
  utm_source   text check (char_length(utm_source) <= 100),
  utm_medium   text check (char_length(utm_medium) <= 100),
  utm_campaign text check (char_length(utm_campaign) <= 100),
  utm_content  text check (char_length(utm_content) <= 100),
  utm_term     text check (char_length(utm_term) <= 100),
  country      text check (char_length(country) <= 2),
  region       text check (char_length(region) <= 60),
  region_code  text check (char_length(region_code) <= 10),
  city         text check (char_length(city) <= 80),
  device       text check (device in ('mobile','tablet','desktop')),
  browser      text check (char_length(browser) <= 30),
  os           text check (char_length(os) <= 30),
  screen       text check (char_length(screen) <= 20),
  is_new       boolean,
  landing      boolean,
  engaged_ms   int check (engaged_ms between 0 and 3600000),
  data         jsonb not null default '{}'::jsonb check (pg_column_size(data) <= 2000),
  internal     boolean not null default false
);
create index if not exists analytics_events_at_idx on public.analytics_events (at desc);
create index if not exists analytics_events_event_at_idx on public.analytics_events (event, at desc);
alter table public.analytics_events enable row level security;
-- no policies and no grants: nobody reads or writes this table directly except the server key

create table if not exists public.analytics_daily (
  day        date primary key,
  visitors   int not null,
  sessions   int not null,
  pageviews  int not null
);
alter table public.analytics_daily enable row level security;
-- Supabase grants new tables to anon/authenticated by default; take that away (RLS would block it anyway)
revoke all on public.analytics_events, public.analytics_daily from anon, authenticated;

-- ── the report (internal; admins reach it through admin_analytics) ──
create or replace function public.analytics_report(p_from timestamptz, p_to timestamptz, p_tz text default 'Asia/Kolkata', p_internal boolean default false)
returns jsonb language sql stable security definer set search_path = '' as $$
with e as (select * from public.analytics_events where at >= p_from and at < p_to and (p_internal or not internal)),
pv as (select * from e where event = 'page_view'),
steps as (
  select
    (select count(distinct visitor) from pv) as visit,
    (select count(distinct visitor) from e where (event = 'page_view' and (path like '/invitations%' or path like '/occasions%' or path like '/create%')) or event = 'search') as explore,
    (select count(distinct visitor) from e where (event = 'page_view' and path ~ '^/invitations/[a-z0-9-]+$') or event = 'design_preview') as design,
    (select count(distinct visitor) from e where event = 'personalise_start') as personalise,
    (select count(distinct visitor) from e where event = 'checkout_start') as checkout,
    (select count(distinct visitor) from e where event = 'payment_success') as paid),
days as (select d::date as day from generate_series((p_from at time zone p_tz)::date, ((p_to - interval '1 second') at time zone p_tz)::date, interval '1 day') d),
last_pv as (select distinct on (session) session, path from pv order by session, at desc)
select jsonb_build_object(
  'totals', (select jsonb_build_object(
      'visitors', count(distinct visitor), 'sessions', count(distinct session), 'pageviews', count(*),
      'new_visitors', count(distinct visitor) filter (where is_new),
      'engaged_s', coalesce((select sum(engaged_ms) from e where event = 'page_leave'), 0) / 1000) from pv),
  'daily', (select coalesce(jsonb_agg(jsonb_build_object('day', d.day, 'visitors', coalesce(x.visitors, 0), 'sessions', coalesce(x.sessions, 0),
              'pageviews', coalesce(x.pageviews, 0), 'new_visitors', coalesce(x.new_visitors, 0)) order by d.day), '[]'::jsonb)
            from days d left join (select (at at time zone p_tz)::date as day, count(distinct visitor) visitors, count(distinct session) sessions, count(*) pageviews,
                                          count(distinct visitor) filter (where is_new) new_visitors from pv group by 1) x on x.day = d.day),
  'hourly', (select coalesce(jsonb_agg(jsonb_build_object('h', h, 'pageviews', coalesce(x.n, 0), 'visitors', coalesce(x.v, 0)) order by h), '[]'::jsonb)
             from generate_series(0, 23) h left join (select extract(hour from at at time zone p_tz)::int hr, count(*) n, count(distinct visitor) v from pv group by 1) x on x.hr = h),
  'pages', (select coalesce(jsonb_agg(t order by t.pageviews desc), '[]'::jsonb) from (select path, count(*) pageviews, count(distinct visitor) visitors from pv group by path order by 2 desc limit 15) t),
  'landing', (select coalesce(jsonb_agg(t order by t.n desc), '[]'::jsonb) from (select path, count(*) n from pv where landing group by path order by 2 desc limit 10) t),
  'exits', (select coalesce(jsonb_agg(t order by t.n desc), '[]'::jsonb) from (select path, count(*) n from last_pv group by path order by 2 desc limit 10) t),
  'funnel', (select jsonb_build_object('visit', visit, 'explore', explore, 'design', design, 'personalise', personalise, 'checkout', checkout, 'paid', paid) from steps),
  'devices', (select coalesce(jsonb_agg(t order by t.visitors desc), '[]'::jsonb) from (
      select p.device, count(distinct p.visitor) visitors,
             (select count(distinct c.visitor) from e c where c.event = 'checkout_start' and c.device = p.device) checkouts
      from pv p where p.device is not null group by p.device) t),
  'browsers', (select coalesce(jsonb_agg(t order by t.visitors desc), '[]'::jsonb) from (select coalesce(browser, 'Other') browser, count(distinct visitor) visitors from pv group by 1 order by 2 desc limit 8) t),
  'os', (select coalesce(jsonb_agg(t order by t.visitors desc), '[]'::jsonb) from (select coalesce(os, 'Other') os, count(distinct visitor) visitors from pv group by 1 order by 2 desc limit 8) t),
  'screens', (select coalesce(jsonb_agg(t order by t.visitors desc), '[]'::jsonb) from (select coalesce(screen, 'Unknown') screen, count(distinct visitor) visitors from pv group by 1 order by 2 desc) t),
  'searches', (select coalesce(jsonb_agg(t order by t.n desc), '[]'::jsonb) from (
      select lower(data ->> 'q') q, count(*) n, count(*) filter (where (data ->> 'n') = '0') zero from e where event = 'search' and coalesce(data ->> 'q', '') <> '' group by 1 order by 2 desc limit 15) t),
  'vitals', (select jsonb_build_object(
      'samples', count(*),
      'lcp_p75', percentile_cont(0.75) within group (order by (data ->> 'lcp')::numeric) filter (where data ? 'lcp'),
      'cls_p75', percentile_cont(0.75) within group (order by (data ->> 'cls')::numeric) filter (where data ? 'cls'),
      'inp_p75', percentile_cont(0.75) within group (order by (data ->> 'inp')::numeric) filter (where data ? 'inp')) from e where event = 'web_vitals'),
  'since', (select min(at) from public.analytics_events where p_internal or not internal)
)
$$;
revoke all on function public.analytics_report(timestamptz, timestamptz, text, boolean) from public, anon, authenticated;

-- admins: any period (max 400 days)
create or replace function public.admin_analytics(p_from timestamptz, p_to timestamptz) returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  if p_to <= p_from or p_to - p_from > interval '400 days' then raise exception 'Choose a period of up to 400 days.' using errcode = '22023'; end if;
  return public.analytics_report(p_from, p_to, 'Asia/Kolkata', false);
end $$;
revoke all on function public.admin_analytics(timestamptz, timestamptz) from public, anon;
grant execute on function public.admin_analytics(timestamptz, timestamptz) to authenticated;

-- admins: the live pulse for the Overview (today = India time), with the same time yesterday for comparison
create or replace function public.admin_live() returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare t0 timestamptz := date_trunc('day', now() at time zone 'Asia/Kolkata') at time zone 'Asia/Kolkata';
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  return (select jsonb_build_object(
    'online',   (select count(distinct visitor) from public.analytics_events where not internal and at > now() - interval '5 minutes'),
    'active',   (select count(distinct session) from public.analytics_events where not internal and at > now() - interval '30 minutes'),
    'today',    (select jsonb_build_object('visitors', count(distinct visitor), 'sessions', count(distinct session), 'pageviews', count(*), 'new_visitors', count(distinct visitor) filter (where is_new))
                 from public.analytics_events where not internal and event = 'page_view' and at >= t0),
    'yesterday',(select jsonb_build_object('visitors', count(distinct visitor), 'sessions', count(distinct session), 'pageviews', count(*))
                 from public.analytics_events where not internal and event = 'page_view' and at >= t0 - interval '1 day' and at < now() - interval '1 day'),
    'since',    (select min(at) from public.analytics_events where not internal)));
end $$;
revoke all on function public.admin_live() from public, anon;
grant execute on function public.admin_live() to authenticated;

-- nightly (Worker cron): keep daily totals, then delete raw events older than 90 days
create or replace function public.analytics_prune() returns int language plpgsql security definer set search_path = '' as $$
declare cutoff timestamptz := date_trunc('day', now() at time zone 'Asia/Kolkata') at time zone 'Asia/Kolkata' - interval '90 days'; n int;
begin
  insert into public.analytics_daily (day, visitors, sessions, pageviews)
  select (at at time zone 'Asia/Kolkata')::date, count(distinct visitor), count(distinct session), count(*)
  from public.analytics_events where event = 'page_view' and not internal and at < cutoff group by 1
  on conflict (day) do nothing;
  delete from public.analytics_events where at < cutoff;
  get diagnostics n = row_count;
  return n;
end $$;
revoke all on function public.analytics_prune() from public, anon, authenticated;
