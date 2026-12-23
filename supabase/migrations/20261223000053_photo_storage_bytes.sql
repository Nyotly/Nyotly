-- How much the kept photos weigh, for the Worker's storage ceiling (src/store.ts). Additive: one read-only function.
create or replace function public.photo_storage_bytes()
returns bigint
language sql
stable
security definer
set search_path = public
as $$
  select (select coalesce(sum(bytes), 0) from public.media where deleted_at is null)
       + (select coalesce(sum(bytes), 0) from public.memory_photos);
$$;
revoke all on function public.photo_storage_bytes() from public, anon, authenticated;
grant execute on function public.photo_storage_bytes() to service_role;
