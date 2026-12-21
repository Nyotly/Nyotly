-- Audit hardening, 21 Dec 2026. Additive and reversible; no customer record is changed or deleted by running this file.

-- 1 · A signed-in host sees only the orders they have proven (mobile number + that order's ID), not every order that
--     happens to carry the same mobile number. Sessions made before this column exists prove nothing → sign in again.
alter table public.customer_sessions add column if not exists order_ids uuid[] not null default '{}';

-- 2 · Automatic removal (6 months after the event) must never act on a mistyped year:
--     the invitation itself must also be older than 6 months, and a later date in the host's unsaved draft counts.
create or replace function public.invitation_event_date(p_invitation_id uuid) returns date
language sql stable security definer set search_path = public as $$
  select greatest(
    case when v.content->'cover'->>'date' ~ '^\d{4}-\d{2}-\d{2}$' then (v.content->'cover'->>'date')::date end,
    case when v.content->'cover'->>'date' ~ '^\d{4}-\d{2}-\d{2}$' and i.draft->'cover'->>'date' ~ '^\d{4}-\d{2}-\d{2}$' then (i.draft->'cover'->>'date')::date end)
  from public.invitations i join public.invitation_versions v on v.invitation_id = i.id and v.version = i.published_version
  where i.id = p_invitation_id
$$;
create or replace function public.expire_invitations(p_apply boolean default false, p_limit int default 50)
returns table (invitation_id uuid, event_date date, paths text[])
language plpgsql security definer set search_path = public as $$
declare r record; ps text[];
begin
  for r in
    select i.id, public.invitation_event_date(i.id) as ed
    from public.invitations i
    where i.status = 'active' and not i.is_demo
      and greatest(i.created_at, coalesce(i.paid_at, i.created_at)) < now() - interval '6 months'
      and public.invitation_event_date(i.id) is not null
      and public.invitation_event_date(i.id) + interval '6 months' < (now() at time zone 'Asia/Kolkata')::date
    order by 2, 1
    limit greatest(1, least(p_limit, 500))
  loop
    select coalesce(array_agg(p) filter (where p is not null), '{}') into ps from (
      select m.path as p from public.media m where m.invitation_id = r.id
      union all select m.thumb_path from public.media m where m.invitation_id = r.id
      union all select x.path from public.memory_photos x where x.invitation_id = r.id
      union all select x.thumb_path from public.memory_photos x where x.invitation_id = r.id) s;
    if p_apply then
      delete from public.checkins        where checkins.invitation_id = r.id;
      delete from public.reminders       where reminders.invitation_id = r.id;
      delete from public.messages        where messages.invitation_id = r.id;
      delete from public.rsvp_history    where rsvp_history.invitation_id = r.id;
      delete from public.rsvps           where rsvps.invitation_id = r.id;
      delete from public.guests          where guests.invitation_id = r.id;
      delete from public.wishes          where wishes.invitation_id = r.id;
      delete from public.memory_photos   where memory_photos.invitation_id = r.id;
      delete from public.media           where media.invitation_id = r.id;
      delete from public.invitation_events where invitation_events.invitation_id = r.id;
      delete from public.collaborators   where collaborators.invitation_id = r.id;
      delete from public.owner_tokens    where owner_tokens.invitation_id = r.id;
      delete from public.invitation_audit where invitation_audit.invitation_id = r.id;
      delete from public.invitation_versions where invitation_versions.invitation_id = r.id;
      update public.invitations set status = 'archived', archived_at = now(), published_version = 0, draft = null, settings = '{}'::jsonb, updated_at = now()
        where id = r.id;
    end if;
    invitation_id := r.id; event_date := r.ed; paths := ps; return next;
  end loop;
end $$;
revoke all on function public.expire_invitations(boolean, int) from public, anon, authenticated;
revoke all on function public.invitation_event_date(uuid) from public, anon, authenticated;
grant execute on function public.expire_invitations(boolean, int) to service_role;
grant execute on function public.invitation_event_date(uuid) to service_role;

-- 3 · "Numbers only" team roles (analyst, support) can look but not change prices, designs or publishing.
do $$
declare p record;
begin
  for p in select tablename, policyname, cmd from pg_policies where schemaname = 'public'
    and policyname ~ '_admin_(ins|upd|del)$'
    and tablename in ('occasion_categories','occasions','traditions','occasion_category_links','occasion_aliases','occasion_functions',
                      'template_occasions','template_traditions','occasion_traditions','products','templates','invitations')
  loop
    if p.cmd = 'INSERT' then
      execute format('alter policy %I on public.%I with check ((select public.has_admin_role(array[''owner'',''admin''])))', p.policyname, p.tablename);
    elsif p.cmd = 'DELETE' then
      execute format('alter policy %I on public.%I using ((select public.has_admin_role(array[''owner'',''admin''])))', p.policyname, p.tablename);
    elsif p.cmd = 'UPDATE' then
      execute format('alter policy %I on public.%I using ((select public.has_admin_role(array[''owner'',''admin'']))) with check ((select public.has_admin_role(array[''owner'',''admin''])))', p.policyname, p.tablename);
    end if;
  end loop;
end $$;

-- 4 · Journal: editors' private notes are not for visitors. The website reads articles through the Worker, never as "anon".
revoke select on public.journal_posts from anon;
-- 5 · Visitors never write to these tables (row security already refuses it; now the permission is gone too).
revoke insert, update, delete, truncate, references, trigger on
  public.journal_posts, public.journal_authors, public.journal_categories, public.journal_redirects, public.journal_tags,
  public.occasion_aliases, public.occasion_categories, public.occasion_category_links, public.occasion_functions, public.occasion_traditions,
  public.occasions, public.products, public.template_occasions, public.template_traditions, public.traditions, public.admin_users from anon;

-- 6 · Nightly housekeeping: used-up rate-limit counters and long-expired sign-ins (technical rows, no customer content).
create or replace function public.housekeeping() returns void
language sql security definer set search_path = '' as $$
  delete from public.rate_limits where window_start < now() - interval '3 days';
  delete from public.customer_sessions where expires_at < now() - interval '30 days';
$$;
revoke all on function public.housekeeping() from public, anon, authenticated;
grant execute on function public.housekeeping() to service_role;

-- 7 · Payments safety net: find recent unpaid orders quickly.
create index if not exists orders_unpaid_recent_idx on public.orders (created_at desc) where status in ('created', 'failed');
