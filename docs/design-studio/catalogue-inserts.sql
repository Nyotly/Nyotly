-- NYOTLY catalogue: add four designs that are already live as preview pages on nyotly.com.
--   The Heirloom Collection (wedding), Aangan (puja), Safar (birthday), Neel (housewarming, book format)
-- Prepared 19 Dec 2026 by the design studio. Checked against the repo's migrations (templates,
-- template_occasions, occasions). Safe to run more than once: rows that already exist are left alone.
-- It changes no prices (prices live in the design files, and the site-wide price is still ₹9).
-- To run: Supabase dashboard > SQL Editor > New query > paste all of this > Run.

begin;

insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('heirloom-wedding-001',   'wedding',      'The Heirloom Collection', 'published', 'interactive-website', 6),
  ('safar-birthday-001',     'birthday',     'Safar',                   'published', 'interactive-website', 11),
  ('neel-housewarming-001',  'housewarming', 'Neel',                    'published', 'interactive-website', 21),
  ('aangan-kolam-puja-001',  'puja',         'Aangan',                  'published', 'interactive-website', 31)
on conflict (id) do nothing;

-- which occasions each design is listed under
insert into public.template_occasions (template_id, occasion_id)
select 'heirloom-wedding-001', id from public.occasions where slug in ('wedding-celebration')
on conflict do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'safar-birthday-001', id from public.occasions where slug in
  ('adult-birthday', 'milestone-birthday', 'surprise-birthday', 'birthday-party', 'birthday-dinner', 'theme-birthday')
on conflict do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'neel-housewarming-001', id from public.occasions where slug in ('griha-pravesh', 'griha-shanti')
on conflict do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'aangan-kolam-puja-001', id from public.occasions where slug in
  ('lakshmi-puja', 'ganesh-puja', 'satyanarayan-katha', 'satyanarayan-puja', 'vastu-puja', 'grah-shanti',
   'havan', 'saraswati-puja', 'kuldevi-puja', 'pongal')
on conflict do nothing;

commit;

-- Check: each design should show status 'published' and a number of occasions above 0.
select t.id, t.name, t.status, count(o.occasion_id) as occasions
from public.templates t left join public.template_occasions o on o.template_id = t.id
where t.id in ('heirloom-wedding-001', 'safar-birthday-001', 'neel-housewarming-001', 'aangan-kolam-puja-001')
group by t.id, t.name, t.status order by t.id;
