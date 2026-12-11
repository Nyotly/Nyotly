-- Phase 4 · Razorpay payments: one row per Razorpay order. Written only by the Worker (server key);
-- admins can read. Card / UPI / bank details are never stored — only Razorpay's order and payment ids.
create table if not exists public.orders (
  id                  uuid primary key default gen_random_uuid(),
  invitation_id       uuid not null references public.invitations(id) on delete restrict,
  template_id         text not null references public.templates(id) on delete restrict,
  amount_paise        integer not null check (amount_paise > 0),
  currency            text not null default 'INR' check (currency = 'INR'),
  provider            text not null default 'razorpay' check (provider = 'razorpay'),
  mode                text not null check (mode in ('test', 'live')),
  provider_order_id   text not null unique check (provider_order_id ~ '^order_[A-Za-z0-9]{6,40}$'),
  provider_payment_id text unique check (provider_payment_id is null or provider_payment_id ~ '^pay_[A-Za-z0-9]{6,40}$'),
  status              text not null default 'created' check (status in ('created', 'paid', 'failed')),
  failure_reason      text check (failure_reason is null or length(failure_reason) <= 200),
  created_at          timestamptz not null default now(),
  paid_at             timestamptz,
  updated_at          timestamptz not null default now()
);
create index if not exists orders_invitation_idx on public.orders (invitation_id, created_at desc);
create index if not exists orders_status_idx on public.orders (status, mode, created_at desc);

alter table public.orders enable row level security;
revoke all on public.orders from anon, authenticated;
grant select on public.orders to authenticated;
drop policy if exists orders_admin_read on public.orders;
create policy orders_admin_read on public.orders for select to authenticated using ((select public.is_admin()));

-- Records a verified payment exactly once. Live payments publish the invitation; test payments never do.
create or replace function public.mark_order_paid(p_provider_order_id text, p_payment_id text, p_amount_paise integer)
returns boolean
language plpgsql security definer set search_path = '' as $$
declare o public.orders;
begin
  update public.orders
     set status = 'paid', provider_payment_id = p_payment_id, paid_at = now(), updated_at = now(), failure_reason = null
   where provider_order_id = p_provider_order_id and status in ('created', 'failed') and amount_paise = p_amount_paise
  returning * into o;
  if not found then return false; end if;
  if o.mode = 'live' then
    update public.invitations set payment_status = 'paid', paid_at = now(), updated_at = now()
     where id = o.invitation_id and payment_status = 'unpaid';
  end if;
  return true;
end $$;
revoke all on function public.mark_order_paid(text, text, integer) from public, anon, authenticated;
