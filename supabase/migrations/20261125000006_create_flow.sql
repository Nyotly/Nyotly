-- Self-service creation: anyone can start an invitation from a design; guests can open it only once it is paid.
-- payment_status: unpaid (draft, private) | paid | complimentary (demos, gifts). Nothing is deleted.
alter table public.invitations add column payment_status text not null default 'unpaid'
  check (payment_status in ('unpaid', 'paid', 'complimentary'));
alter table public.invitations add column paid_at timestamptz;
update public.invitations set payment_status = case when is_demo then 'complimentary' else 'paid' end, paid_at = now();
create index invitations_payment_idx on public.invitations(payment_status, created_at desc);

-- Admins (and only admins) can list invitations and activate them after an offline payment.
create policy invitations_admin_read on public.invitations for select to authenticated using ((select public.is_admin()));
create policy invitations_admin_upd on public.invitations for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
grant select (id, slug, template_id, status, is_demo, payment_status, paid_at, published_version, created_at, updated_at) on public.invitations to authenticated;
grant update (payment_status, paid_at, status) on public.invitations to authenticated;
