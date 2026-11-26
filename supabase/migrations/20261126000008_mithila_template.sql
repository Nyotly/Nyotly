-- Fourth interactive-website template: Mithila Wedding — Madhubani Heritage (Kohbar door opening).
-- Starts as draft; published only after it has been tested end to end. Tagged to the Maithil tradition so the
-- Cultural Wedding Finder shows it first for Maithil weddings (untagged designs still suit every tradition).
insert into public.templates (id, occasion, name, status, product_id, sort)
values ('mithila-wedding-001', 'wedding', 'Mithila Wedding', 'draft', 'interactive-website', 3)
on conflict (id) do nothing;

insert into public.template_occasions (template_id, occasion_id)
select 'mithila-wedding-001', id from public.occasions where slug = 'wedding-celebration'
on conflict do nothing;

insert into public.template_traditions (template_id, tradition_id)
select 'mithila-wedding-001', id from public.traditions where slug = 'maithil'
on conflict do nothing;
