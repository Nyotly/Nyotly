-- NYOTLY Studio: invitations made from scratch. Additive only; safe to run twice.
-- 1. Two "designs" stand for a from-scratch invitation (one price for weddings, one for everything else). They are never listed in the catalogue.
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('studio-wedding-001', 'wedding', 'My own design (wedding)', 'published', 'interactive-website', 9000),
  ('studio-celebration-001', 'other', 'My own design', 'published', 'interactive-website', 9001)
on conflict (id) do nothing;

-- 2. Earlier versions of a private draft, so an owner can go back. Only the Worker (service role) can reach this table.
create table if not exists public.draft_snapshots (
  id uuid primary key default gen_random_uuid(),
  invitation_id uuid not null references public.invitations(id) on delete cascade,
  content jsonb not null,
  label text not null default '' check (char_length(label) <= 60),
  created_at timestamptz not null default now()
);
create index if not exists draft_snapshots_invitation_idx on public.draft_snapshots (invitation_id, created_at desc);
alter table public.draft_snapshots enable row level security;
revoke all on public.draft_snapshots from anon, authenticated;
comment on table public.draft_snapshots is 'Earlier versions of a private invitation draft (NYOTLY Studio). The newest 20 per invitation are kept. Service role only.';

-- Keeps the present draft (or the published content when there is no draft) and removes all but the newest 20 of this invitation.
create or replace function public.keep_draft_snapshot(p_invitation_id uuid, p_content jsonb, p_label text) returns uuid
language plpgsql security definer set search_path = '' as $$
declare v_id uuid; v_last jsonb;
begin
  select s.id, s.content into v_id, v_last from public.draft_snapshots s where s.invitation_id = p_invitation_id order by s.created_at desc limit 1;
  if v_last is not distinct from p_content and v_id is not null then
    if p_label <> '' then update public.draft_snapshots set label = left(p_label, 60) where id = v_id; end if;
    return v_id;
  end if;
  insert into public.draft_snapshots (invitation_id, content, label) values (p_invitation_id, p_content, left(coalesce(p_label, ''), 60)) returning id into v_id;
  delete from public.draft_snapshots d where d.invitation_id = p_invitation_id
    and d.id not in (select k.id from public.draft_snapshots k where k.invitation_id = p_invitation_id order by k.created_at desc limit 20);
  return v_id;
end $$;
revoke all on function public.keep_draft_snapshot(uuid, jsonb, text) from public, anon, authenticated;
grant execute on function public.keep_draft_snapshot(uuid, jsonb, text) to service_role;
