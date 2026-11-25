-- Products (central product switch) + template product/status/order + launch catalogue.
-- Non-destructive: nothing is deleted; inactive things are flags that admins can switch back on.

create table public.products (
  id text primary key check (id ~ '^[a-z0-9-]{2,40}$'),   -- stable identifiers: never rename
  name text not null check (char_length(name) <= 80),
  description text check (char_length(description) <= 300),
  status text not null default 'inactive' check (status in ('active', 'inactive')),
  sort int not null default 0,
  updated_at timestamptz not null default now()
);
create trigger products_touch before update on public.products for each row execute function public.touch_updated_at();

insert into public.products (id, name, description, status, sort) values
  ('interactive-website', 'Interactive Invitation Website', 'Animated invitation website with music, schedule, gallery, maps and RSVP.', 'active', 1),
  ('digital-card', 'Digital Invitation Card', 'Personalised invitation image for WhatsApp and social sharing.', 'inactive', 2),
  ('video', 'Video Invitation', 'Cinematic video invitation (MP4).', 'inactive', 3),
  ('print', 'Traditional Print Invitation', 'Print-ready PDF invitation.', 'inactive', 4);

-- templates: which product they belong to, ordering, and an explicit 'inactive' state
alter table public.templates add column product_id text not null default 'interactive-website' references public.products(id) on update cascade;
alter table public.templates add column sort int not null default 0;
alter table public.templates drop constraint templates_status_check;
alter table public.templates add constraint templates_status_check check (status in ('draft', 'published', 'inactive', 'retired'));
create index templates_product_idx on public.templates(product_id);

-- a template is purchasable only if it is published AND its product is active (use in any future checkout)
create or replace function public.template_is_purchasable(p_template_id text) returns boolean
language sql stable set search_path = '' as $$
  select exists (select 1 from public.templates t join public.products p on p.id = t.product_id
                 where t.id = p_template_id and t.status = 'published' and p.status = 'active')
$$;
grant execute on function public.template_is_purchasable(text) to anon, authenticated, service_role;

alter table public.products enable row level security;
create policy products_read on public.products for select to anon, authenticated using (true);
create policy products_admin_upd on public.products for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
grant select on public.products to anon, authenticated; grant update (status, sort, name, description) on public.products to authenticated;

-- admins may manage template visibility/order (not ids); everything else stays server-side
create policy templates_admin_upd on public.templates for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
grant update (status, sort, name, product_id) on public.templates to authenticated;

-- Launch catalogue: the five initial categories are live; the other eight stay in the taxonomy, inactive.
update public.occasion_categories set is_active = (slug in ('wedding', 'birthday', 'housewarming', 'puja', 'baby')),
                                      is_featured = (slug in ('wedding', 'birthday', 'housewarming', 'puja', 'baby'))
 where parent_id is null;
update public.occasion_categories set image_url = '/img/occasions/puja-300.webp' where slug = 'puja' and image_url is null;
