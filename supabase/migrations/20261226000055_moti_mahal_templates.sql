-- Moti Mahal (two colourways): Interactive Invitation Website designs for weddings — carved pearl envelope tied with a
-- satin ribbon and sealed with wax. Owner approved "Make it live both A and B" (26 Dec 2026).
-- Additive only: lists both designs in the catalogue and makes them purchasable (the Worker checks template_is_purchasable).
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('moti-mahal-blush-wedding-001', 'wedding', 'Moti Mahal · Blush', 'published', 'interactive-website', 7),
  ('moti-mahal-ivory-wedding-001', 'wedding', 'Moti Mahal · Ivory', 'published', 'interactive-website', 8)
on conflict (id) do update set status = 'published';
insert into public.template_occasions (template_id, occasion_id)
select t.id, o.id from public.templates t, public.occasions o
where t.id in ('moti-mahal-blush-wedding-001', 'moti-mahal-ivory-wedding-001') and o.slug = 'wedding-celebration'
on conflict do nothing;
