-- Guided builder: a private, auto-saved draft beside the published versions.
-- Guests always read the published version; the draft becomes a new version only when the owner publishes it.
-- draft_rev increases on every draft save (and on publish), so a slow, older request can never overwrite newer work.
alter table public.invitations
  add column if not exists draft jsonb check (draft is null or pg_column_size(draft) < 200000),
  add column if not exists draft_rev int not null default 0,
  add column if not exists draft_saved_at timestamptz;

create or replace function public.save_invitation_draft(p_invitation_id uuid, p_content jsonb, p_base_rev int)
returns int
language plpgsql security definer set search_path = '' as $$
declare v_rev int;
begin
  update public.invitations set draft = p_content, draft_rev = draft_rev + 1, draft_saved_at = now()
   where id = p_invitation_id and status = 'active' and draft_rev = p_base_rev
  returning draft_rev into v_rev;
  if v_rev is null then
    if exists (select 1 from public.invitations where id = p_invitation_id and status = 'active') then raise exception 'draft_conflict'; end if;
    raise exception 'not_found';
  end if;
  return v_rev;
end $$;

-- After publishing: clear the draft only if nothing newer was saved meanwhile.
create or replace function public.clear_invitation_draft(p_invitation_id uuid, p_rev int)
returns int
language plpgsql security definer set search_path = '' as $$
declare v_rev int;
begin
  update public.invitations set draft = null, draft_rev = draft_rev + 1, draft_saved_at = null
   where id = p_invitation_id and draft_rev = p_rev
  returning draft_rev into v_rev;
  return coalesce(v_rev, (select draft_rev from public.invitations where id = p_invitation_id));
end $$;

revoke all on function public.save_invitation_draft(uuid, jsonb, int) from public, anon, authenticated;
revoke all on function public.clear_invitation_draft(uuid, int) from public, anon, authenticated;
grant execute on function public.save_invitation_draft(uuid, jsonb, int) to service_role;
grant execute on function public.clear_invitation_draft(uuid, int) to service_role;
