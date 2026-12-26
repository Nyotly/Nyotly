-- Swarn Sutra: Interactive Invitation Website design for weddings — embossed envelope tied with a golden thread under a
-- gold wax seal. Owner approved "Make it live" (26 Dec 2026). Published from Nyota HQ (Publish button), recorded here.
-- Additive only: lists the design in the catalogue and makes it purchasable (the Worker checks template_is_purchasable).
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('swarn-sutra-wedding-001', 'wedding', 'Swarn Sutra', 'published', 'interactive-website', 9)
on conflict (id) do update set status = 'published';
insert into public.template_occasions (template_id, occasion_id)
select t.id, o.id from public.templates t, public.occasions o
where t.id = 'swarn-sutra-wedding-001' and o.slug = 'wedding-celebration'
on conflict do nothing;
