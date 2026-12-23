-- Video invitations (made on the customer's phone). One row per Razorpay order; the clean video unlocks only after the
-- Worker has verified the payment with Razorpay. Additive: a new table, nothing else changes. Holds no names or numbers.
create table if not exists public.video_orders (
  id                  uuid primary key default gen_random_uuid(),
  design              text not null check (design ~ '^[a-z0-9-]{2,40}$'),
  amount_paise        integer not null check (amount_paise > 0),
  currency            text not null default 'INR' check (currency = 'INR'),
  mode                text not null check (mode in ('test', 'live')),
  provider_order_id   text not null unique check (provider_order_id ~ '^order_[A-Za-z0-9]{6,40}$'),
  provider_payment_id text unique check (provider_payment_id is null or provider_payment_id ~ '^pay_[A-Za-z0-9]{6,40}$'),
  status              text not null default 'created' check (status in ('created', 'paid', 'failed')),
  created_at          timestamptz not null default now(),
  paid_at             timestamptz
);
create index if not exists video_orders_status_idx on public.video_orders (status, mode, created_at desc);
alter table public.video_orders enable row level security;
revoke all on public.video_orders from anon, authenticated;
grant select on public.video_orders to authenticated;
drop policy if exists video_orders_admin_read on public.video_orders;
create policy video_orders_admin_read on public.video_orders for select to authenticated using ((select public.is_admin()));
