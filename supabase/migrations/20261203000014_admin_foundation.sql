-- Command Centre · Phase 1 — admin foundation.
--  • Admin rights now require a completed two-step sign-in (password or email link + authenticator code = "aal2").
--  • Login IDs for admins (the ID only; passwords live in Supabase Auth as one-way hashes, never here).
--  • More roles: owner · admin · analyst (numbers only) · support (invitations & customers).
--  • An audit log: sign-ins and every admin change to the catalogue and invitations.
--  • admin_overview(): honest, admin-only totals for the Overview screen (counts only, no personal data).

-- roles + login id
alter table public.admin_users drop constraint if exists admin_users_role_check;
alter table public.admin_users add constraint admin_users_role_check check (role in ('owner', 'admin', 'analyst', 'support'));
alter table public.admin_users add column if not exists login_id text;
alter table public.admin_users add constraint admin_users_login_id_format check (login_id is null or login_id ~ '^[a-z0-9][a-z0-9._-]{2,31}$');
create unique index if not exists admin_users_login_id_key on public.admin_users (login_id);

-- admin = listed in admin_users AND signed in with the second step
-- (security definer so policies on admin_users itself can call it without recursion)
create or replace function public.is_admin() returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.admin_users where user_id = (select auth.uid()))
     and coalesce((select auth.jwt()) ->> 'aal', '') = 'aal2'
$$;

-- role check for later phases (e.g. only owner/support see customer contact details)
create or replace function public.has_admin_role(roles text[]) returns boolean language sql stable security definer set search_path = '' as $$
  select public.is_admin() and exists (select 1 from public.admin_users where user_id = (select auth.uid()) and role = any(roles))
$$;
grant execute on function public.has_admin_role(text[]) to authenticated;

-- an admin chooses their own login id (after the second step)
create or replace function public.set_my_login_id(p_login text) returns text language plpgsql security definer set search_path = '' as $$
declare v text := lower(trim(p_login));
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  if v !~ '^[a-z0-9][a-z0-9._-]{2,31}$' then raise exception 'Login ID: 3–32 letters, numbers, dot, dash or underscore.' using errcode = '22023'; end if;
  if exists (select 1 from public.admin_users where login_id = v and user_id <> auth.uid()) then raise exception 'That login ID is taken.' using errcode = '23505'; end if;
  update public.admin_users set login_id = v where user_id = auth.uid();
  return v;
end $$;
revoke all on function public.set_my_login_id(text) from public, anon;
grant execute on function public.set_my_login_id(text) to authenticated;

-- audit log
create table if not exists public.admin_audit_log (
  id         bigint generated always as identity primary key,
  at         timestamptz not null default now(),
  user_id    uuid,
  event      text not null check (char_length(event) <= 60),
  ok         boolean not null default true,
  detail     jsonb not null default '{}'::jsonb,
  country    text check (char_length(country) <= 2),
  region     text check (char_length(region) <= 60)
);
create index if not exists admin_audit_log_at_idx on public.admin_audit_log (at desc);
alter table public.admin_audit_log enable row level security;
create policy admin_audit_log_read on public.admin_audit_log for select to authenticated using ((select public.has_admin_role(array['owner', 'admin'])));
grant select on public.admin_audit_log to authenticated;
-- no insert/update/delete grants: rows come only from the triggers/functions below and the Worker (server key)

-- record a completed two-step sign-in (called by the admin page right after the code is accepted)
create or replace function public.record_admin_signin(p_method text) returns void language plpgsql security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  insert into public.admin_audit_log (user_id, event, detail) values (auth.uid(), 'signin', jsonb_build_object('method', left(coalesce(p_method, ''), 20)));
end $$;
revoke all on function public.record_admin_signin(text) from public, anon;
grant execute on function public.record_admin_signin(text) to authenticated;

-- every admin change (made with an admin's own session) is logged: which table, which row, which fields
create or replace function public.audit_admin_change() returns trigger language plpgsql security definer set search_path = '' as $$
declare n jsonb := case when tg_op = 'DELETE' then null else to_jsonb(new) end;
        o jsonb := case when tg_op = 'INSERT' then null else to_jsonb(old) end;
        changed jsonb := '{}'::jsonb; k text;
begin
  if auth.uid() is null then return null; end if;                       -- server/customer writes are not admin actions
  if tg_op = 'UPDATE' then
    for k in select jsonb_object_keys(n) loop
      if k not in ('updated_at') and (n -> k) is distinct from (o -> k) then
        changed := changed || jsonb_build_object(k, case when length((n -> k)::text) > 200 then to_jsonb('(long text)'::text) else n -> k end);
      end if;
    end loop;
    if changed = '{}'::jsonb then return null; end if;
  end if;
  insert into public.admin_audit_log (user_id, event, detail)
  values (auth.uid(), lower(tg_op), jsonb_build_object('table', tg_table_name,
          'row', coalesce(n ->> 'id', o ->> 'id', n ->> 'slug', o ->> 'slug', left(coalesce(n, o)::text, 120)),
          'name', coalesce(n ->> 'name', o ->> 'name', n ->> 'slug', o ->> 'slug'),
          'changed', changed));
  return null;
end $$;

do $$ declare t text; begin
  foreach t in array array['products','templates','occasion_categories','occasions','occasion_category_links','occasion_aliases',
                           'traditions','occasion_traditions','occasion_functions','invitations','admin_users'] loop
    execute format('drop trigger if exists %1$s_audit on public.%1$s', t);
    execute format('create trigger %1$s_audit after insert or update or delete on public.%1$s for each row execute function public.audit_admin_change()', t);
  end loop;
end $$;

-- Overview totals: counts only, admin-only
create or replace function public.admin_overview() returns jsonb language plpgsql stable security definer set search_path = '' as $$
declare r jsonb;
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  select jsonb_build_object(
    'invitations_paid',        (select count(*) from public.invitations where not is_demo and payment_status = 'paid'),
    'invitations_drafts',      (select count(*) from public.invitations where not is_demo and payment_status = 'unpaid'),
    'invitations_demo',        (select count(*) from public.invitations where is_demo),
    'invitations_today',       (select count(*) from public.invitations where not is_demo and created_at >= date_trunc('day', now() at time zone 'Asia/Kolkata') at time zone 'Asia/Kolkata'),
    'invitations_7d',          (select count(*) from public.invitations where not is_demo and created_at >= now() - interval '7 days'),
    'invitations_prev_7d',     (select count(*) from public.invitations where not is_demo and created_at >= now() - interval '14 days' and created_at < now() - interval '7 days'),
    'rsvps_total',             (select count(*) from public.rsvps r join public.invitations i on i.id = r.invitation_id where not i.is_demo),
    'rsvps_7d',                (select count(*) from public.rsvps r join public.invitations i on i.id = r.invitation_id where not i.is_demo and r.created_at >= now() - interval '7 days'),
    'designs_live',            (select count(*) from public.templates where status = 'published'),
    'designs_total',           (select count(*) from public.templates),
    'categories_active',       (select count(*) from public.occasion_categories where is_active and parent_id is null),
    'occasions_active',        (select count(*) from public.occasions where is_active),
    'tradition_reviews',       (select count(*) from public.occasion_traditions where status = 'needs_review'),
    'generated_at',            now()
  ) into r;
  return r;
end $$;
revoke all on function public.admin_overview() from public, anon;
grant execute on function public.admin_overview() to authenticated;

-- owners/admins can see the list of admins (Settings → Admins); everyone still sees their own row
create policy admin_users_team_read on public.admin_users for select to authenticated using ((select public.has_admin_role(array['owner', 'admin'])));
