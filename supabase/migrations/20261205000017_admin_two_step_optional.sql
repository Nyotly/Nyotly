-- Command Centre · owner's decision (5 Dec 2026): sign in with login ID + password for now; the authenticator
-- (two-step) can be switched back on later by setting admin_config.require_two_step = true. Nothing else changes:
-- admin rights still come only from admin_users, sign-in attempts stay rate-limited and audited.
create table if not exists public.admin_config (
  id               boolean primary key default true check (id),
  require_two_step boolean not null default false,
  updated_at       timestamptz not null default now()
);
insert into public.admin_config (id, require_two_step) values (true, false) on conflict (id) do nothing;
alter table public.admin_config enable row level security;
revoke all on public.admin_config from anon, authenticated;

create or replace function public.is_admin() returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.admin_users where user_id = (select auth.uid()))
     and (coalesce((select auth.jwt()) ->> 'aal', '') = 'aal2'
          or not coalesce((select require_two_step from public.admin_config where id), true))
$$;
