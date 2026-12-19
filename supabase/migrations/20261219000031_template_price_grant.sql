-- Fix: the admin Prices screen failed with "permission denied for table templates" because the price_inr column
-- (added in 20261219000022) was never included in the column-level update grant. Only the column grant is added;
-- the templates_admin_upd RLS policy still limits updates to admins.
grant update (price_inr) on public.templates to authenticated;
