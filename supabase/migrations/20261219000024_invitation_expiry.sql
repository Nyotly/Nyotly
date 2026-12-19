-- Invitations are removed 6 months after the event (owner's instruction, 19 Dec 2026; Terms §"How long it stays online").
-- What is removed: the invitation's content and every personal record attached to it — guests, RSVPs, wishes, photos,
-- messages, reminders, check-ins, collaborators, editing links, versions and drafts. Uploaded files are removed from
-- storage by the Worker using the paths this function returns.
-- What is kept: the invitations row itself (slug, design, payment status, archived_at) and its orders, because payment
-- records must be kept for accounts and tax; customers can still see their receipt in My Invitations.
-- Demo invitations are never touched. An invitation without a valid event date is never removed automatically.
-- Additive only; nothing here runs on its own — the Worker's nightly job calls it.

alter table public.invitations add column if not exists archived_at timestamptz;

create or replace function public.invitation_event_date(p_invitation_id uuid) returns date
language sql stable security definer set search_path = public as $$
  select case when v.content->'cover'->>'date' ~ '^\d{4}-\d{2}-\d{2}$' then (v.content->'cover'->>'date')::date end
  from public.invitations i join public.invitation_versions v on v.invitation_id = i.id and v.version = i.published_version
  where i.id = p_invitation_id
$$;

-- p_apply = false: only lists what would be removed (a dry run). p_apply = true: removes, at most p_limit per call.
create or replace function public.expire_invitations(p_apply boolean default false, p_limit int default 50)
returns table (invitation_id uuid, event_date date, paths text[])
language plpgsql security definer set search_path = public as $$
declare r record; ps text[];
begin
  for r in
    select i.id, public.invitation_event_date(i.id) as ed
    from public.invitations i
    where i.status = 'active' and not i.is_demo
      and public.invitation_event_date(i.id) is not null
      and public.invitation_event_date(i.id) + interval '6 months' < (now() at time zone 'Asia/Kolkata')::date
    order by 2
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
