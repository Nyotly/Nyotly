-- Mithila Jodi member offer: records which orders were discounted and for which member. Additive only.
-- The member's mobile is kept only as the same keyed hash used elsewhere (never the number itself).
alter table public.orders
  add column if not exists partner text check (partner is null or partner = 'mithilajodi'),
  add column if not exists partner_member_hash text check (partner_member_hash is null or partner_member_hash ~ '^[0-9a-f]{64}$'),
  add column if not exists list_amount_paise integer check (list_amount_paise is null or list_amount_paise >= amount_paise);
create index if not exists orders_partner_member_idx on public.orders (partner_member_hash) where partner_member_hash is not null;
