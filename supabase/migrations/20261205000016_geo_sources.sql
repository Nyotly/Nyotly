-- Command Centre · Phase 3 — Geography and Acquisition reports, built on analytics_events (Phase 2).
-- Location = Cloudflare's network estimate (approximate). Counts only — never a list of individual visits.

-- ── where visitors are ──
create or replace function public.geo_report(p_from timestamptz, p_to timestamptz, p_tz text default 'Asia/Kolkata', p_internal boolean default false)
returns jsonb language sql stable security definer set search_path = '' as $$
with e as (select * from public.analytics_events where at >= p_from and at < p_to and (p_internal or not internal)),
pv as (select * from e where event = 'page_view'),
st as (                                                         -- Indian states / union territories
  select coalesce(nullif(region_code, ''), region) code, max(region) region,
         count(distinct visitor) filter (where event = 'page_view') visitors,
         count(distinct session) filter (where event = 'page_view') sessions,
         count(distinct visitor) filter (where (event = 'page_view' and path ~ '^/invitations/[a-z0-9-]+$') or event = 'design_preview') previews,
         count(distinct visitor) filter (where event = 'personalise_start') personalise,
         count(distinct visitor) filter (where event = 'checkout_start') checkouts
  from e where country = 'IN' and coalesce(region_code, region) is not null group by 1),
top_st as (select code from st order by visitors desc limit 3),
days as (select d::date as day from generate_series((p_from at time zone p_tz)::date, ((p_to - interval '1 second') at time zone p_tz)::date, interval '1 day') d)
select jsonb_build_object(
  'visitors', (select count(distinct visitor) from pv),
  'india', (select count(distinct visitor) from pv where country = 'IN'),
  'unknown', (select count(distinct visitor) from pv where country is null or country = 'XX' or country = 'T1'),
  'states', (select coalesce(jsonb_agg(st order by st.visitors desc), '[]'::jsonb) from st),
  'cities', (select coalesce(jsonb_agg(t order by t.visitors desc), '[]'::jsonb) from (
      select city, max(region) region, country, count(distinct visitor) visitors from pv where city is not null group by city, country order by 4 desc limit 15) t),
  'countries', (select coalesce(jsonb_agg(t order by t.visitors desc), '[]'::jsonb) from (
      select country, count(distinct visitor) visitors from pv where country is not null and country not in ('XX', 'T1') group by 1 order by 2 desc limit 15) t),
  'trend', (select coalesce(jsonb_agg(jsonb_build_object('code', s.code, 'region', (select region from st where st.code = s.code),
              'daily', (select jsonb_agg(coalesce(x.v, 0) order by d.day) from days d left join (
                  select (at at time zone p_tz)::date as day, count(distinct visitor) v from pv
                  where country = 'IN' and coalesce(nullif(region_code, ''), region) = s.code group by 1) x on x.day = d.day))), '[]'::jsonb) from top_st s),
  'days', (select jsonb_agg(day order by day) from days)
)
$$;
revoke all on function public.geo_report(timestamptz, timestamptz, text, boolean) from public, anon, authenticated;

-- ── where visits come from (each visit is credited to the source of its first page) ──
create or replace function public.sources_report(p_from timestamptz, p_to timestamptz, p_internal boolean default false)
returns jsonb language sql stable security definer set search_path = '' as $$
with e as (select * from public.analytics_events where at >= p_from and at < p_to and (p_internal or not internal)),
land as (select distinct on (session) session, channel, ref_host, utm_source, utm_medium, utm_campaign
         from e where event = 'page_view' and landing order by session, at),
s as (
  select e.session, coalesce(l.channel, 'unknown') channel, l.ref_host, l.utm_source, l.utm_medium, l.utm_campaign,
         min(e.visitor) visitor,
         bool_or((e.event = 'page_view' and e.path ~ '^/invitations/[a-z0-9-]+$') or e.event = 'design_preview') previewed,
         bool_or(e.event = 'personalise_start') personalised,
         bool_or(e.event = 'checkout_start') checkout
  from e left join land l on l.session = e.session
  where e.event in ('page_view', 'design_preview', 'personalise_start', 'checkout_start')
  group by 1, 2, 3, 4, 5, 6)
select jsonb_build_object(
  'sessions', (select count(*) from s),
  'channels', (select coalesce(jsonb_agg(t order by t.sessions desc), '[]'::jsonb) from (
      select channel, count(*) sessions, count(distinct visitor) visitors, count(*) filter (where previewed) previews,
             count(*) filter (where personalised) personalise, count(*) filter (where checkout) checkouts from s group by 1) t),
  'referrers', (select coalesce(jsonb_agg(t order by t.sessions desc), '[]'::jsonb) from (
      select ref_host host, count(*) sessions, count(*) filter (where checkout) checkouts from s where ref_host is not null group by 1 order by 2 desc limit 15) t),
  'campaigns', (select coalesce(jsonb_agg(t order by t.sessions desc), '[]'::jsonb) from (
      select coalesce(utm_campaign, '(no campaign name)') campaign, coalesce(utm_source, '—') source, coalesce(utm_medium, '—') medium,
             count(*) sessions, count(*) filter (where previewed) previews, count(*) filter (where personalised) personalise, count(*) filter (where checkout) checkouts
      from s where utm_source is not null or utm_medium is not null or utm_campaign is not null group by 1, 2, 3 order by 4 desc limit 25) t)
)
$$;
revoke all on function public.sources_report(timestamptz, timestamptz, boolean) from public, anon, authenticated;

-- admins only (two-step sign-in), any period up to 400 days
create or replace function public.admin_geo(p_from timestamptz, p_to timestamptz) returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  if p_to <= p_from or p_to - p_from > interval '400 days' then raise exception 'Choose a period of up to 400 days.' using errcode = '22023'; end if;
  return public.geo_report(p_from, p_to, 'Asia/Kolkata', false) || jsonb_build_object('since', (select min(at) from public.analytics_events where not internal));
end $$;
revoke all on function public.admin_geo(timestamptz, timestamptz) from public, anon;
grant execute on function public.admin_geo(timestamptz, timestamptz) to authenticated;

create or replace function public.admin_sources(p_from timestamptz, p_to timestamptz) returns jsonb language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  if p_to <= p_from or p_to - p_from > interval '400 days' then raise exception 'Choose a period of up to 400 days.' using errcode = '22023'; end if;
  return public.sources_report(p_from, p_to, false) || jsonb_build_object('since', (select min(at) from public.analytics_events where not internal));
end $$;
revoke all on function public.admin_sources(timestamptz, timestamptz) from public, anon;
grant execute on function public.admin_sources(timestamptz, timestamptz) to authenticated;

-- the geography and channel reports filter by country/region and session
create index if not exists analytics_events_session_idx on public.analytics_events (session);
