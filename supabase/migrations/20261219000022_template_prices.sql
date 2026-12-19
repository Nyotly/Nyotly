-- Admin-controlled design prices (₹). null = the design's own price from its code config (₹499 today).
-- Additive only. Admins already update public.templates under templates_admin_upd (RLS unchanged).
alter table public.templates add column if not exists price_inr integer;
alter table public.templates drop constraint if exists templates_price_inr_check;
alter table public.templates add constraint templates_price_inr_check check (price_inr is null or price_inr between 1 and 100000);
comment on column public.templates.price_inr is 'Price in rupees set from the admin Prices screen; null = default from the design config. Checkout reads this server-side.';
