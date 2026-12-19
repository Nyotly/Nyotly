-- Design studio batches 4 and 5: Kantha (baby: Annaprashan, Naamkaran) and Patrika (wedding, a book).
-- Lists them in the catalogue and makes them purchasable. Additive only; price_inr stays null (the design's own price).
-- Run only once the owner has said these two go live.
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('patrika-wedding-001', 'wedding', 'Patrika', 'published', 'interactive-website', 7),
  ('kantha-baby-001', 'baby-shower', 'Kantha', 'published', 'interactive-website', 43)
on conflict (id) do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'patrika-wedding-001', id from public.occasions where slug in ('wedding-celebration')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'kantha-baby-001', id from public.occasions where slug in
  ('annaprashan', 'naamkaran', 'naming-ceremony', 'baby-welcome-party', 'cradle-ceremony')
on conflict do nothing;
