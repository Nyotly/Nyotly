-- RSVP extra answers (Wedding library: functions attending, dietary, accessibility, stay, transport).
-- Additive and optional; stays private like the rest of rsvps (RLS on, no public policy — only the Worker and the owner API read it).
alter table public.rsvps add column if not exists details jsonb
  check (details is null or (jsonb_typeof(details) = 'object' and octet_length(details::text) <= 2000));
