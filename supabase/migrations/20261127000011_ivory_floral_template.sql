-- Luxury Ivory Floral Wedding (embossed four-flap envelope, lotus wax seal, scratch-to-reveal date). Published on the founder's instruction.
insert into public.templates (id, occasion, name, status, product_id, sort)
values ('ivory-floral-wedding-001', 'wedding', 'Ivory Floral', 'published', 'interactive-website', 4)
on conflict (id) do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'ivory-floral-wedding-001', id from public.occasions where slug = 'wedding-celebration'
on conflict do nothing;
