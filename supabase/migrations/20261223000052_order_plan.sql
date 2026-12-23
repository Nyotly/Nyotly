-- Studio invitations are priced by what is used (1 card, 2 own photos, 3 guest photos). The level bought is kept with the order,
-- so later price changes never affect a paid invitation. Additive: null (every existing order and every ready design) = no limit.
alter table public.orders add column if not exists plan smallint;
alter table public.orders drop constraint if exists orders_plan_check;
alter table public.orders add constraint orders_plan_check check (plan is null or plan between 1 and 3);
comment on column public.orders.plan is 'Studio level bought: 1 card, 2 own photos, 3 guest photos. null = everything included.';
