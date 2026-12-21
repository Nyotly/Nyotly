-- 16 studio designs go live (owner's SQL, 22 Dec 2026). Safe to run twice.
begin;
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('gathbandhan-wedding-001',   'wedding',      'Gathbandhan', 'published', 'interactive-website', 10),
  ('thapa-haldi-wedding-001',   'wedding',      'Thapa',       'published', 'interactive-website', 11),
  ('mandap-wedding-001',        'wedding',      'Mandap',      'published', 'interactive-website', 12),
  ('patang-birthday-001',       'birthday',     'Patang',      'published', 'interactive-website', 14),
  ('inaam-birthday-001',        'birthday',     'Inaam',       'published', 'interactive-website', 15),
  ('tasveer-birthday-001',      'birthday',     'Tasveer',     'published', 'interactive-website', 16),
  ('khidki-housewarming-001',   'housewarming', 'Khidki',      'published', 'interactive-website', 24),
  ('saamaan-housewarming-001',  'housewarming', 'Saamaan',     'published', 'interactive-website', 25),
  ('dehleez-housewarming-001',  'housewarming', 'Dehleez',     'published', 'interactive-website', 26),
  ('purna-kalash-puja-001',     'puja',         'Purna',       'published', 'interactive-website', 34),
  ('deepdaan-puja-001',         'puja',         'Deepdaan',    'published', 'interactive-website', 35),
  ('havan-puja-001',            'puja',         'Havan',       'published', 'interactive-website', 36),
  ('tulsi-puja-001',            'puja',         'Tulsi',       'published', 'interactive-website', 37),
  ('jhoola-baby-001',           'baby-shower',  'Jhoola',      'published', 'interactive-website', 45),
  ('khilona-baby-001',          'baby-shower',  'Khilona',     'published', 'interactive-website', 46),
  ('bulbule-baby-001',          'baby-shower',  'Bulbule',     'published', 'interactive-website', 47)
on conflict (id) do update set status = 'published';

insert into public.template_occasions (template_id, occasion_id)
select x.template_id, o.id from (values
  ('gathbandhan-wedding-001','wedding-celebration'),('gathbandhan-wedding-001','wedding-ceremony'),
  ('thapa-haldi-wedding-001','haldi'),('thapa-haldi-wedding-001','wedding-celebration'),
  ('mandap-wedding-001','wedding-ceremony'),('mandap-wedding-001','mandap-ceremony'),('mandap-wedding-001','pheras'),('mandap-wedding-001','wedding-celebration'),
  ('patang-birthday-001','kids-birthday'),('patang-birthday-001','birthday-party'),('patang-birthday-001','theme-birthday'),
  ('inaam-birthday-001','kids-birthday'),('inaam-birthday-001','birthday-party'),('inaam-birthday-001','theme-birthday'),
  ('tasveer-birthday-001','adult-birthday'),('tasveer-birthday-001','milestone-birthday'),('tasveer-birthday-001','birthday-party'),('tasveer-birthday-001','surprise-birthday'),
  ('khidki-housewarming-001','griha-pravesh'),('khidki-housewarming-001','housewarming'),('khidki-housewarming-001','new-home-celebration'),
  ('saamaan-housewarming-001','new-home-celebration'),('saamaan-housewarming-001','new-apartment-celebration'),('saamaan-housewarming-001','griha-pravesh'),('saamaan-housewarming-001','housewarming'),
  ('dehleez-housewarming-001','griha-pravesh'),('dehleez-housewarming-001','housewarming'),('dehleez-housewarming-001','new-home-celebration'),('dehleez-housewarming-001','vastu-shanti'),
  ('purna-kalash-puja-001','satyanarayan-katha'),('purna-kalash-puja-001','satyanarayan-puja'),('purna-kalash-puja-001','ganesh-puja'),('purna-kalash-puja-001','lakshmi-puja'),('purna-kalash-puja-001','vastu-puja'),('purna-kalash-puja-001','havan'),('purna-kalash-puja-001','puja'),
  ('deepdaan-puja-001','puja'),('deepdaan-puja-001','chhath-puja'),('deepdaan-puja-001','diwali'),('deepdaan-puja-001','lakshmi-puja'),
  ('havan-puja-001','havan'),('havan-puja-001','griha-shanti'),('havan-puja-001','navchandi-yagna'),('havan-puja-001','vastu-shanti'),('havan-puja-001','puja'),
  ('tulsi-puja-001','puja'),('tulsi-puja-001','satsang'),('tulsi-puja-001','bhajan-sandhya'),
  ('jhoola-baby-001','godh-bharai'),('jhoola-baby-001','baby-shower'),('jhoola-baby-001','seemantham'),('jhoola-baby-001','valaikappu'),
  ('khilona-baby-001','naamkaran'),('khilona-baby-001','naming-ceremony'),('khilona-baby-001','annaprashan'),('khilona-baby-001','baby-welcome-party'),
  ('bulbule-baby-001','naamkaran'),('bulbule-baby-001','naming-ceremony'),('bulbule-baby-001','baby-welcome-party'),('bulbule-baby-001','baby-shower')
) as x(template_id, slug) join public.occasions o on o.slug = x.slug
on conflict do nothing;
commit;
