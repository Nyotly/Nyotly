-- First Puja and Baby designs: Diya Aarti (puja) and Moon Cradle (baby & children). Added as drafts; published on the founder's instruction.
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('diya-aarti-puja-001', 'puja', 'Diya Aarti', 'draft', 'interactive-website', 30),
  ('moon-cradle-baby-001', 'baby-shower', 'Moon Cradle', 'draft', 'interactive-website', 40)
on conflict (id) do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'diya-aarti-puja-001', id from public.occasions where slug in
  ('satyanarayan-katha', 'ganesh-puja', 'lakshmi-puja', 'saraswati-puja', 'durga-puja', 'havan', 'grah-shanti', 'vastu-puja', 'rudrabhishek', 'sundarkand-path',
   'akhand-ramayan-path', 'bhagwat-katha', 'bhajan-sandhya', 'kirtan', 'satsang', 'jagran', 'mata-ki-chowki', 'kuldevi-puja', 'navchandi-yagna')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'moon-cradle-baby-001', id from public.occasions where slug in
  ('naamkaran', 'naming-ceremony', 'annaprashan', 'cradle-ceremony', 'baby-welcome-party', 'baby-announcement', 'jatakarma', 'mundan', 'first-haircut')
on conflict do nothing;
