-- Third interactive-website template: Rangmanch (glitter & curtain opening).
-- Starts as draft; published only after it has been tested end to end.
insert into public.templates (id, occasion, name, status, product_id, sort)
values ('velvet-stage-wedding-001', 'wedding', 'Rangmanch', 'draft', 'interactive-website', 2)
on conflict (id) do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'velvet-stage-wedding-001', id from public.occasions where slug = 'wedding-celebration'
on conflict do nothing;
