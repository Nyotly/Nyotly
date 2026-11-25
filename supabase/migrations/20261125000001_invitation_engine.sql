-- NYOTLY Invitation Engine — first migration
-- Access model: browsers NEVER talk to these tables directly.
-- All reads/writes go through the Cloudflare Worker using the server-only
-- secret key. RLS is enabled with no policies for anon/authenticated, and
-- table privileges are revoked from those roles, so the public API keys
-- cannot read or write anything here.

-- ─── Templates registry ────────────────────────────────────────────────
create table public.templates (
  id            text primary key check (id ~ '^[a-z0-9-]{3,80}$'),
  occasion      text not null check (occasion in ('wedding','engagement','birthday','puja','baby-shower','housewarming','anniversary','corporate','other')),
  name          text not null check (char_length(name) <= 120),
  status        text not null default 'draft' check (status in ('draft','published','retired')),
  config_version int not null default 1,
  created_at    timestamptz not null default now()
);

-- ─── Invitations ───────────────────────────────────────────────────────
create table public.invitations (
  id                uuid primary key default gen_random_uuid(),
  template_id       text not null references public.templates(id) on delete restrict,
  slug              text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{1,58}[a-z0-9])$'),
  status            text not null default 'active' check (status in ('active','suspended','archived')),
  is_demo           boolean not null default false,
  published_version int not null default 0,
  created_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now()
);
create index invitations_template_idx on public.invitations(template_id);

-- Every Save creates a new immutable version; guests always see published_version.
create table public.invitation_versions (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  version       int not null check (version > 0),
  content       jsonb not null check (pg_column_size(content) < 200000),
  created_at    timestamptz not null default now(),
  unique (invitation_id, version)
);

-- Owner access: only a SHA-256 hash of the secret token is stored.
create table public.owner_tokens (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  token_hash    text not null unique check (token_hash ~ '^[0-9a-f]{64}$'),
  created_at    timestamptz not null default now(),
  last_used_at  timestamptz,
  revoked_at    timestamptz
);
create index owner_tokens_invitation_idx on public.owner_tokens(invitation_id);

-- Uploaded media (files live in the private 'invitation-media' bucket).
create table public.media (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  path          text not null unique,
  thumb_path    text,
  mime          text not null check (mime in ('image/jpeg','image/png','image/webp')),
  bytes         int not null check (bytes > 0 and bytes <= 8388608),
  width         int check (width between 1 and 10000),
  height        int check (height between 1 and 10000),
  created_at    timestamptz not null default now(),
  deleted_at    timestamptz
);
create index media_invitation_idx on public.media(invitation_id) where deleted_at is null;

-- RSVP responses. client_key makes accidental double-submits idempotent.
create table public.rsvps (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  guest_name    text not null check (char_length(guest_name) between 1 and 80),
  attending     boolean not null,
  guest_count   int not null default 1 check (guest_count between 0 and 20),
  message       text check (char_length(message) <= 500),
  client_key    uuid not null,
  created_at    timestamptz not null default now(),
  unique (invitation_id, client_key)
);
create index rsvps_invitation_idx on public.rsvps(invitation_id, created_at desc);

-- Fixed-window rate limiting for public endpoints (keys are salted hashes, never raw IPs).
create table public.rate_limits (
  key          text primary key check (char_length(key) <= 200),
  window_start timestamptz not null,
  hits         int not null
);

-- ─── Lock everything down ──────────────────────────────────────────────
alter table public.templates           enable row level security;
alter table public.invitations         enable row level security;
alter table public.invitation_versions enable row level security;
alter table public.owner_tokens        enable row level security;
alter table public.media               enable row level security;
alter table public.rsvps               enable row level security;
alter table public.rate_limits         enable row level security;

revoke all on public.templates, public.invitations, public.invitation_versions,
              public.owner_tokens, public.media, public.rsvps, public.rate_limits
  from anon, authenticated;

-- ─── Server-side helpers (service_role only) ───────────────────────────

-- Atomically publish a new version. Fails with 'version_conflict' if someone
-- else saved since the editor loaded (optimistic concurrency).
create or replace function public.publish_invitation_version(
  p_invitation_id uuid, p_content jsonb, p_base_version int)
returns int
language plpgsql security definer set search_path = '' as $$
declare v_current int; v_next int;
begin
  select published_version into v_current
    from public.invitations where id = p_invitation_id and status = 'active'
    for update;
  if not found then raise exception 'not_found'; end if;
  if v_current <> p_base_version then raise exception 'version_conflict'; end if;
  v_next := v_current + 1;
  insert into public.invitation_versions(invitation_id, version, content)
    values (p_invitation_id, v_next, p_content);
  update public.invitations set published_version = v_next, updated_at = now()
    where id = p_invitation_id;
  return v_next;
end $$;

-- Returns true if the call is allowed, false if the limit is exceeded.
create or replace function public.hit_rate_limit(p_key text, p_limit int, p_window_seconds int)
returns boolean
language plpgsql security definer set search_path = '' as $$
declare v_hits int;
begin
  insert into public.rate_limits as r (key, window_start, hits)
    values (p_key, now(), 1)
  on conflict (key) do update set
    hits = case when r.window_start < now() - make_interval(secs => p_window_seconds) then 1 else r.hits + 1 end,
    window_start = case when r.window_start < now() - make_interval(secs => p_window_seconds) then now() else r.window_start end
  returning hits into v_hits;
  return v_hits <= p_limit;
end $$;

-- Replace the owner token (old one stops working immediately).
create or replace function public.rotate_owner_token(p_invitation_id uuid, p_new_hash text)
returns void
language plpgsql security definer set search_path = '' as $$
begin
  update public.owner_tokens set revoked_at = now()
    where invitation_id = p_invitation_id and revoked_at is null;
  insert into public.owner_tokens(invitation_id, token_hash) values (p_invitation_id, p_new_hash);
end $$;

revoke all on function public.publish_invitation_version(uuid, jsonb, int) from public, anon, authenticated;
revoke all on function public.hit_rate_limit(text, int, int)               from public, anon, authenticated;
revoke all on function public.rotate_owner_token(uuid, text)               from public, anon, authenticated;
grant execute on function public.publish_invitation_version(uuid, jsonb, int) to service_role;
grant execute on function public.hit_rate_limit(text, int, int)               to service_role;
grant execute on function public.rotate_owner_token(uuid, text)               to service_role;

-- ─── Private media bucket ──────────────────────────────────────────────
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('invitation-media', 'invitation-media', false, 8388608,
        array['image/jpeg','image/png','image/webp'])
on conflict (id) do nothing;

-- ─── First template ────────────────────────────────────────────────────
insert into public.templates (id, occasion, name, status)
values ('royal-burgundy-wedding-001', 'wedding', 'Royal Burgundy', 'published');
