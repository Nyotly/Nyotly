-- Design studio batches 1–3 go live on the owner's instruction ("make it live", 19 Dec 2026):
-- Aangan (puja), Safar (birthday), Neel (housewarming / Griha Pravesh). Lists them and makes them purchasable.
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('aangan-kolam-puja-001', 'puja', 'Aangan', 'published', 'interactive-website', 31),
  ('safar-birthday-001', 'birthday', 'Safar', 'published', 'interactive-website', 11),
  ('neel-housewarming-001', 'housewarming', 'Neel', 'published', 'interactive-website', 21)
on conflict (id) do update set status = 'published';

insert into public.template_occasions (template_id, occasion_id)
select 'aangan-kolam-puja-001', id from public.occasions where slug in
  ('satyanarayan-katha', 'ganesh-puja', 'lakshmi-puja', 'saraswati-puja', 'durga-puja', 'havan', 'grah-shanti', 'vastu-puja', 'rudrabhishek', 'sundarkand-path',
   'akhand-ramayan-path', 'bhagwat-katha', 'bhajan-sandhya', 'kirtan', 'satsang', 'jagran', 'mata-ki-chowki', 'kuldevi-puja', 'navchandi-yagna')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'safar-birthday-001', id from public.occasions where slug in ('birthday-party', 'adult-birthday', 'milestone-birthday', 'surprise-birthday', 'birthday-dinner', 'theme-birthday')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'neel-housewarming-001', id from public.occasions where slug in ('griha-pravesh', 'griha-shanti')
on conflict do nothing;
