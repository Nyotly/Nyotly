-- The Heirloom Collection: an Interactive Invitation Website design (folded-paper keepsake card, wax seal with the couple's initials).
-- Lists the design in the catalogue and makes it purchasable (the Worker checks template_is_purchasable).
insert into public.templates (id, occasion, name, status, product_id, sort)
values ('heirloom-wedding-001', 'wedding', 'The Heirloom Collection', 'published', 'interactive-website', 6)
on conflict (id) do nothing;
insert into public.template_occasions (template_id, occasion_id)
select 'heirloom-wedding-001', id from public.occasions where slug = 'wedding-celebration'
on conflict do nothing;
