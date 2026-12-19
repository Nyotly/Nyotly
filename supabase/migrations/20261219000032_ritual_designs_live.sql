-- Five ritual designs go live on the owner's instruction ("Add minimum 3 designs in each occasion", 19 Dec 2026):
-- Make a Wish (birthday), Pehli Chaabi (housewarming), Pushpanjali (puja), Kangan (godh bharai) and Nanhe Kadam (naamkaran).
-- Additive only: new templates rows and their occasion links.
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('make-a-wish-birthday-001', 'birthday', 'Make a Wish', 'published', 'interactive-website', 12),
  ('pehli-chaabi-housewarming-001', 'housewarming', 'Pehli Chaabi', 'published', 'interactive-website', 22),
  ('pushpanjali-puja-001', 'puja', 'Pushpanjali', 'published', 'interactive-website', 32),
  ('kangan-baby-001', 'baby-shower', 'Kangan', 'published', 'interactive-website', 41),
  ('nanhe-kadam-baby-001', 'baby-shower', 'Nanhe Kadam', 'published', 'interactive-website', 42)
on conflict (id) do update set status = 'published';

insert into public.template_occasions (template_id, occasion_id)
select 'make-a-wish-birthday-001', id from public.occasions where slug in
  ('birthday-party', 'adult-birthday', 'milestone-birthday', 'surprise-birthday', 'birthday-dinner', 'theme-birthday', 'kids-birthday')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'pehli-chaabi-housewarming-001', id from public.occasions where slug in
  ('griha-pravesh', 'griha-shanti', 'new-home-celebration', 'house-party', 'vastu-shanti')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'pushpanjali-puja-001', id from public.occasions where slug in
  ('satyanarayan-katha', 'ganesh-puja', 'lakshmi-puja', 'saraswati-puja', 'durga-puja', 'havan', 'grah-shanti', 'vastu-puja', 'rudrabhishek', 'sundarkand-path',
   'akhand-ramayan-path', 'bhagwat-katha', 'bhajan-sandhya', 'kirtan', 'satsang', 'jagran', 'mata-ki-chowki', 'kuldevi-puja', 'navchandi-yagna')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'kangan-baby-001', id from public.occasions where slug in
  ('godh-bharai', 'baby-shower', 'seemantham', 'valaikappu', 'dohale-jevan')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'nanhe-kadam-baby-001', id from public.occasions where slug in
  ('naamkaran', 'naming-ceremony', 'annaprashan', 'cradle-ceremony', 'baby-welcome-party', 'baby-announcement', 'jatakarma', 'mundan', 'first-haircut', 'first-birthday')
on conflict do nothing;
