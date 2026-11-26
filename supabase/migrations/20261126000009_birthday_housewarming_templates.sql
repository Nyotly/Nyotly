-- Midnight Lanterns (birthday) and Green Threshold (housewarming / Griha Pravesh): the first non-wedding designs.
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('midnight-lanterns-birthday-001', 'birthday', 'Midnight Lanterns', 'draft', 'interactive-website', 10),
  ('green-threshold-housewarming-001', 'housewarming', 'Green Threshold', 'draft', 'interactive-website', 20)
on conflict (id) do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'midnight-lanterns-birthday-001', id from public.occasions where slug in ('birthday-party', 'adult-birthday', 'milestone-birthday', 'surprise-birthday', 'birthday-dinner', 'theme-birthday')
on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'green-threshold-housewarming-001', id from public.occasions where slug in ('griha-pravesh', 'griha-shanti')
on conflict do nothing;
