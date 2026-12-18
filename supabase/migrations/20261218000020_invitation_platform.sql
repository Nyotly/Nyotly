-- NYOTLY · Invitation Management Platform (customer dashboard, guests, RSVP engine, analytics,
-- communication log, collaborators, event day, memories, audit).
--
-- Additive only: new columns are nullable or have defaults, new tables are new. No existing row is
-- deleted or changed, except that every existing order receives a new random customer reference (orders.ref).
-- Access model unchanged: browsers never touch these tables. RLS is on, nothing is granted to anon or
-- authenticated (except admin read paths, through is_admin()), and every read or write goes through the
-- Cloudflare Worker, which checks ownership on the server.
--
-- Rollback: the new tables can be dropped and the new columns removed without affecting invitations,
-- versions, payments or existing RSVPs (rsvps keeps its original columns and meaning).

-- ─── 1. Orders: customer Order ID + registered mobile ───────────────────────────────────────────────
-- Order ID shown to the customer: NY-XXXX-XXXX-XXXX, 12 random Crockford base-32 characters (60 bits),
-- taken from gen_random_uuid() (cryptographically random). Never sequential, never derived from row ids.
create or replace function public.gen_order_ref() returns text
language plpgsql volatile set search_path = '' as $$
declare a text := '0123456789ABCDEFGHJKMNPQRSTVWXYZ'; b bytea := uuid_send(gen_random_uuid()); s text := ''; i int;
begin
  -- bytes 6 and 8 carry the uuid version/variant bits, so they are skipped: 12 × 5 = 60 random bits
  foreach i in array array[0, 1, 2, 3, 4, 5, 7, 9, 10, 11, 12, 13] loop s := s || substr(a, (get_byte(b, i) % 32) + 1, 1); end loop;
  return 'NY-' || substr(s, 1, 4) || '-' || substr(s, 5, 4) || '-' || substr(s, 9, 4);
end $$;
revoke all on function public.gen_order_ref() from public, anon, authenticated;

alter table public.orders
  add column if not exists ref text,
  -- The mobile number itself is never stored: only a keyed hash (HMAC-SHA256 with a Worker secret) to
  -- match sign-ins, and the last four digits to show "•••••• 4321" on receipts.
  add column if not exists mobile_hash text check (mobile_hash is null or mobile_hash ~ '^[0-9a-f]{64}$'),
  add column if not exists mobile_last4 text check (mobile_last4 is null or mobile_last4 ~ '^[0-9]{4}$'),
  add column if not exists mobile_source text check (mobile_source is null or mobile_source in ('checkout', 'razorpay', 'support'));
update public.orders set ref = public.gen_order_ref() where ref is null;
alter table public.orders alter column ref set default public.gen_order_ref();
alter table public.orders alter column ref set not null;
do $$ begin
  if not exists (select 1 from pg_constraint where conname = 'orders_ref_format') then
    alter table public.orders add constraint orders_ref_format check (ref ~ '^NY-[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}-[0-9A-HJKMNP-TV-Z]{4}$');
  end if;
end $$;
create unique index if not exists orders_ref_key on public.orders (ref);
create index if not exists orders_mobile_idx on public.orders (mobile_hash) where mobile_hash is not null;

-- ─── 2. Host settings per invitation (RSVP options, memories, notifications) ─────────────────────────
-- Kept apart from the design content so the design schema stays unchanged.
alter table public.invitations add column if not exists settings jsonb not null default '{}'::jsonb
  check (jsonb_typeof(settings) = 'object' and pg_column_size(settings) < 20000);

-- ─── 3. Collaborators (partner, family, planner) ─────────────────────────────────────────────────────
create table if not exists public.collaborators (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  name          text not null check (char_length(name) between 1 and 60),
  role          text not null check (role in ('admin', 'guest_manager', 'coordinator', 'viewer')),
  invite_key    text not null unique check (invite_key ~ '^[A-Za-z0-9]{12}$'),   -- half of the invite link; the other half is an HMAC only the Worker can make
  status        text not null default 'invited' check (status in ('invited', 'active', 'revoked')),
  created_at    timestamptz not null default now(),
  accepted_at   timestamptz,
  revoked_at    timestamptz
);
create index if not exists collaborators_inv_idx on public.collaborators (invitation_id, created_at);

-- ─── 4. Customer sessions (no passwords, no OTP) ────────────────────────────────────────────────────
-- Owner sessions start from mobile number + Order ID; collaborator sessions from an invite link.
-- Only a SHA-256 hash of the session cookie is stored.
create table if not exists public.customer_sessions (
  id              uuid primary key default gen_random_uuid(),
  token_hash      text not null unique check (token_hash ~ '^[0-9a-f]{64}$'),
  mobile_hash     text check (mobile_hash is null or mobile_hash ~ '^[0-9a-f]{64}$'),
  collaborator_id uuid references public.collaborators(id) on delete cascade,
  created_at      timestamptz not null default now(),
  last_seen_at    timestamptz not null default now(),
  expires_at      timestamptz not null,
  revoked_at      timestamptz,
  check ((mobile_hash is not null) <> (collaborator_id is not null))
);
create index if not exists customer_sessions_mobile_idx on public.customer_sessions (mobile_hash) where revoked_at is null;

-- ─── 5. Guests and personal links ───────────────────────────────────────────────────────────────────
create table if not exists public.guests (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  name          text not null check (char_length(name) between 1 and 80),
  name_key      text not null check (char_length(name_key) <= 120),         -- lower(name)|phone, for duplicate checks
  family        text check (family is null or char_length(family) <= 80),
  category      text check (category is null or char_length(category) <= 40),
  phone         text check (phone is null or phone ~ '^\+?[0-9]{8,15}$'),
  email         text check (email is null or (char_length(email) <= 120 and email ~ '^[^@\s]+@[^@\s]+\.[^@\s]+$')),
  allowed       int not null default 1 check (allowed between 1 and 20),     -- people this invitation covers
  functions     text[] check (functions is null or cardinality(functions) <= 12),  -- null = every function
  greeting      text check (greeting is null or char_length(greeting) <= 160),
  notes         text check (notes is null or char_length(notes) <= 500),     -- private host notes, never shown to guests
  vip           boolean not null default false,
  table_label   text check (table_label is null or char_length(table_label) <= 40),
  link_key      text not null unique check (link_key ~ '^[A-Za-z0-9]{10}$'), -- half of the personal link
  checkin_code  text not null unique check (checkin_code ~ '^[0-9A-HJKMNP-TV-Z]{8}$'),
  link_status   text not null default 'active' check (link_status in ('active', 'revoked')),
  visits        int not null default 0,
  first_open_at timestamptz,
  last_visit_at timestamptz,
  created_at    timestamptz not null default now(),
  updated_at    timestamptz not null default now()
);
create unique index if not exists guests_dedupe_idx on public.guests (invitation_id, name_key);
create index if not exists guests_inv_idx on public.guests (invitation_id, created_at);
create index if not exists guests_family_idx on public.guests (invitation_id, family);

-- ─── 6. RSVP engine (extends the existing rsvps table; old rows keep their meaning) ─────────────────
alter table public.rsvps
  add column if not exists guest_id uuid references public.guests(id) on delete set null,
  add column if not exists response text check (response is null or response in ('yes', 'no', 'maybe')),
  add column if not exists meals jsonb check (meals is null or (jsonb_typeof(meals) = 'object' and octet_length(meals::text) <= 400)),
  add column if not exists answers jsonb check (answers is null or (jsonb_typeof(answers) = 'object' and octet_length(answers::text) <= 4000)),
  add column if not exists function_responses jsonb check (function_responses is null or (jsonb_typeof(function_responses) = 'object' and octet_length(function_responses::text) <= 2000)),
  add column if not exists revision int not null default 1,
  add column if not exists updated_at timestamptz not null default now();
create unique index if not exists rsvps_guest_once on public.rsvps (guest_id) where guest_id is not null;

-- Every change to a response keeps the previous version.
create table if not exists public.rsvp_history (
  id            bigint generated always as identity primary key,
  rsvp_id       uuid not null references public.rsvps(id) on delete cascade,
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  snapshot      jsonb not null check (octet_length(snapshot::text) <= 8000),
  created_at    timestamptz not null default now()
);
create index if not exists rsvp_history_rsvp_idx on public.rsvp_history (rsvp_id, created_at desc);
create or replace function public.rsvp_keep_history() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  insert into public.rsvp_history (rsvp_id, invitation_id, snapshot)
  values (old.id, old.invitation_id, jsonb_build_object('response', coalesce(old.response, case when old.attending then 'yes' else 'no' end),
    'guest_count', old.guest_count, 'meals', old.meals, 'answers', old.answers, 'function_responses', old.function_responses,
    'details', old.details, 'message', old.message, 'revision', old.revision, 'at', old.updated_at));
  new.revision := old.revision + 1; new.updated_at := now();
  return new;
end $$;
drop trigger if exists rsvps_history on public.rsvps;
create trigger rsvps_history before update on public.rsvps for each row
  when (old.* is distinct from new.*) execute function public.rsvp_keep_history();

-- ─── 7. Invitation analytics (per invitation; never shown to other guests) ───────────────────────────
-- kind 'request' = the link was fetched (may be a WhatsApp preview); 'visit' = a real browser stayed on the page.
create table if not exists public.invitation_events (
  id            bigint generated always as identity primary key,
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  guest_id      uuid references public.guests(id) on delete set null,
  visitor       text check (visitor is null or visitor ~ '^[0-9a-f]{16}$'),   -- hash of a random id kept in the guest's browser
  kind          text not null check (kind in ('request', 'visit', 'section', 'rsvp_open', 'rsvp_submit', 'map', 'calendar', 'gallery', 'countdown', 'audio', 'video', 'share', 'wish', 'photo')),
  detail        text check (detail is null or char_length(detail) <= 60),
  is_bot        boolean not null default false,
  created_at    timestamptz not null default now()
);
create index if not exists inv_events_idx on public.invitation_events (invitation_id, created_at desc);
create index if not exists inv_events_kind_idx on public.invitation_events (invitation_id, kind, created_at desc);
create index if not exists inv_events_guest_idx on public.invitation_events (guest_id) where guest_id is not null;

-- ─── 8. Communication log and planned reminders ─────────────────────────────────────────────────────
-- NYOTLY has no WhatsApp Business provider: a message here was PREPARED and opened in the host's own
-- WhatsApp (click-to-chat) or copied. It is never recorded as delivered.
create table if not exists public.messages (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  guest_id      uuid references public.guests(id) on delete set null,
  kind          text not null check (kind in ('invite', 'reminder', 'deadline', 'update', 'venue', 'schedule', 'thanks', 'custom')),
  channel       text not null check (channel in ('whatsapp_link', 'copied')),
  body          text not null check (char_length(body) between 1 and 2000),
  actor         text not null check (char_length(actor) <= 80),
  created_at    timestamptz not null default now()
);
create index if not exists messages_inv_idx on public.messages (invitation_id, created_at desc);

create table if not exists public.reminders (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  kind          text not null check (kind in ('reminder', 'deadline', 'update', 'thanks', 'custom')),
  due_at        timestamptz not null,
  audience      text not null default 'pending' check (audience in ('all', 'pending', 'opened_no_reply', 'yes', 'maybe', 'not_opened')),
  note          text check (note is null or char_length(note) <= 300),
  done_at       timestamptz,
  created_at    timestamptz not null default now()
);
create index if not exists reminders_inv_idx on public.reminders (invitation_id, due_at);

-- ─── 9. Event day ───────────────────────────────────────────────────────────────────────────────────
create table if not exists public.checkins (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  guest_id      uuid not null references public.guests(id) on delete cascade,
  function_name text not null default '' check (char_length(function_name) <= 80),
  arrived       int not null default 1 check (arrived between 1 and 20),
  actor         text not null check (char_length(actor) <= 80),
  created_at    timestamptz not null default now(),
  unique (guest_id, function_name)          -- a guest checks in once per function
);
create index if not exists checkins_inv_idx on public.checkins (invitation_id, created_at desc);

-- ─── 10. Memories: wishes and guest photos (hidden until the host approves) ─────────────────────────
create table if not exists public.wishes (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  guest_id      uuid references public.guests(id) on delete set null,
  name          text not null check (char_length(name) between 1 and 80),
  message       text not null check (char_length(message) between 1 and 500),
  status        text not null default 'pending' check (status in ('pending', 'approved', 'hidden')),
  client_key    uuid not null,
  created_at    timestamptz not null default now(),
  unique (invitation_id, client_key)
);
create index if not exists wishes_inv_idx on public.wishes (invitation_id, status, created_at desc);

create table if not exists public.memory_photos (
  id            uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  guest_id      uuid references public.guests(id) on delete set null,
  uploader      text not null check (char_length(uploader) between 1 and 80),
  path          text not null unique,
  thumb_path    text,
  mime          text not null check (mime in ('image/jpeg', 'image/png', 'image/webp')),
  bytes         int not null check (bytes > 0 and bytes <= 8388608),
  status        text not null default 'pending' check (status in ('pending', 'approved', 'hidden')),
  created_at    timestamptz not null default now()
);
create index if not exists memory_photos_inv_idx on public.memory_photos (invitation_id, status, created_at desc);

-- ─── 11. Audit trail per invitation ─────────────────────────────────────────────────────────────────
create table if not exists public.invitation_audit (
  id            bigint generated always as identity primary key,
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  actor         text not null check (char_length(actor) <= 80),
  action        text not null check (char_length(action) <= 60),
  detail        jsonb check (detail is null or octet_length(detail::text) <= 2000),
  created_at    timestamptz not null default now()
);
create index if not exists invitation_audit_idx on public.invitation_audit (invitation_id, created_at desc);

-- ─── Lock down ──────────────────────────────────────────────────────────────────────────────────────
alter table public.collaborators     enable row level security;
alter table public.customer_sessions enable row level security;
alter table public.guests            enable row level security;
alter table public.rsvp_history      enable row level security;
alter table public.invitation_events enable row level security;
alter table public.messages          enable row level security;
alter table public.reminders         enable row level security;
alter table public.checkins          enable row level security;
alter table public.wishes            enable row level security;
alter table public.memory_photos     enable row level security;
alter table public.invitation_audit  enable row level security;
revoke all on public.collaborators, public.customer_sessions, public.guests, public.rsvp_history, public.invitation_events,
              public.messages, public.reminders, public.checkins, public.wishes, public.memory_photos, public.invitation_audit
  from anon, authenticated;

-- ─── Server helpers (service role only) ─────────────────────────────────────────────────────────────
-- Count a real visit on a personal link (first open, visit count, last visit) in one statement.
create or replace function public.note_guest_visit(p_guest uuid) returns void
language sql security definer set search_path = '' as $$
  update public.guests set visits = visits + 1, last_visit_at = now(), first_open_at = coalesce(first_open_at, now()) where id = p_guest;
$$;
revoke all on function public.note_guest_visit(uuid) from public, anon, authenticated;
revoke all on function public.rsvp_keep_history() from public, anon, authenticated;

-- ─── Command Centre (admins only): totals without exposing guest details ────────────────────────────
create or replace function public.admin_platform_summary() returns jsonb
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  return jsonb_build_object(
    'guests', (select count(*) from public.guests),
    'personal_links_opened', (select count(*) from public.guests where first_open_at is not null),
    'rsvps', (select count(*) from public.rsvps),
    'checkins', (select count(*) from public.checkins),
    'collaborators', (select count(*) from public.collaborators where status <> 'revoked'),
    'wishes_pending', (select count(*) from public.wishes where status = 'pending'),
    'photos_pending', (select count(*) from public.memory_photos where status = 'pending'),
    'active_sessions', (select count(*) from public.customer_sessions where revoked_at is null and expires_at > now()),
    'orders_with_mobile', (select count(*) from public.orders where mobile_hash is not null),
    'orders_without_mobile', (select count(*) from public.orders where mobile_hash is null and status = 'paid'),
    'storage_bytes', (select coalesce(sum(bytes), 0) from public.media where deleted_at is null) + (select coalesce(sum(bytes), 0) from public.memory_photos));
end $$;
revoke all on function public.admin_platform_summary() from public, anon;
grant execute on function public.admin_platform_summary() to authenticated;

-- Per invitation totals for the admin Invitations list (counts only).
create or replace function public.admin_invitation_stats() returns table (invitation_id uuid, guests bigint, opened bigint, rsvps bigint, yes bigint, headcount bigint, checkins bigint, last_activity timestamptz)
language plpgsql stable security definer set search_path = '' as $$
begin
  if not public.is_admin() then raise exception 'Not allowed' using errcode = '42501'; end if;
  return query
    select i.id,
      (select count(*) from public.guests g where g.invitation_id = i.id),
      (select count(*) from public.guests g where g.invitation_id = i.id and g.first_open_at is not null),
      (select count(*) from public.rsvps r where r.invitation_id = i.id),
      (select count(*) from public.rsvps r where r.invitation_id = i.id and coalesce(r.response, case when r.attending then 'yes' else 'no' end) = 'yes'),
      (select coalesce(sum(r.guest_count), 0) from public.rsvps r where r.invitation_id = i.id and coalesce(r.response, case when r.attending then 'yes' else 'no' end) = 'yes'),
      (select count(*) from public.checkins c where c.invitation_id = i.id),
      (select max(e.created_at) from public.invitation_events e where e.invitation_id = i.id and e.kind = 'visit')
    from public.invitations i where i.is_demo = false;
end $$;
revoke all on function public.admin_invitation_stats() from public, anon;
grant execute on function public.admin_invitation_stats() to authenticated;

-- Admins can read orders already (orders_admin_read). New order columns are covered by that policy;
-- mobile_hash is a keyed hash and cannot be turned back into a number.
