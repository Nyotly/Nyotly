-- Second interactive-website template: Mandir Bagh (scroll-story wedding with key & door opening).
-- Starts as draft; published only after it has been tested end to end.
insert into public.templates (id, occasion, name, status, product_id, sort)
values ('temple-dawn-wedding-001', 'wedding', 'Mandir Bagh', 'draft', 'interactive-website', 1)
on conflict (id) do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'temple-dawn-wedding-001', id from public.occasions where slug = 'wedding-celebration'
on conflict do nothing;
