-- Royal Mirror Garden: an Interactive Invitation Website design (gatefold opening, palace-garden cover, closing gate).
insert into public.templates (id, occasion, name, status, product_id, sort)
values ('royal-mirror-garden-wedding-001', 'wedding', 'Royal Mirror Garden', 'published', 'interactive-website', 5)
on conflict (id) do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'royal-mirror-garden-wedding-001', id from public.occasions where slug = 'wedding-celebration'
on conflict do nothing;
