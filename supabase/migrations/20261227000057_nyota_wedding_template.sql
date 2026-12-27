-- Nyota Wedding: the complete wedding website (its working name was Rajwada; the ID was changed before it went on sale). Owner approved "Make it live" at ₹2,100
-- on 27 Dec 2026. Published from Nyota HQ (Publish button), recorded here. The price is in public/engine/prices.js (SIGNATURE).
-- Additive only: lists the design in the catalogue and makes it purchasable (the Worker checks template_is_purchasable).
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('nyota-wedding-001', 'wedding', 'Nyota Wedding', 'published', 'interactive-website', 0)
on conflict (id) do update set status = 'published', name = excluded.name;
insert into public.template_occasions (template_id, occasion_id)
select t.id, o.id from public.templates t, public.occasions o
where t.id = 'nyota-wedding-001' and o.slug = 'wedding-celebration'
on conflict do nothing;
