-- Christmas & New Year's Eve collections (Dec 2026), published on the owner's launch brief
-- ("Build both collections, test them, and make them live"). Additive only: no existing rows are changed or removed.
-- 1. Designs may now belong to the two seasonal occasions.
alter table public.templates drop constraint if exists templates_occasion_check;
alter table public.templates add constraint templates_occasion_check check (occasion = any (array[
  'wedding', 'engagement', 'birthday', 'puja', 'baby-shower', 'housewarming', 'anniversary', 'corporate', 'other', 'christmas', 'new-years-eve']));

-- 2. Two top-level categories for the site's occasion navigation (/occasions/christmas, /occasions/new-years-eve).
insert into public.occasion_categories (slug, name, description, icon, image_url, parent_id, sort, is_active, is_featured)
select v.slug, v.name, v.description, v.icon, v.image_url, null, v.sort, true, true
from (values
  ('christmas', 'Christmas', 'Christmas Eve dinners, Christmas Day lunches, carols and festive parties.',
   'M12 2.5 15.5 8H13.6l3.4 5H15l3.5 5.5h-13L9 13H7l3.4-5H8.5zM10.5 18.5h3V21h-3z', '/img/occasions/christmas-300.webp', 7),
  ('new-years-eve', 'New Year’s Eve', 'New Year’s Eve galas, rooftop parties and dinners that count down to midnight.',
   'M12 7a7 7 0 1 0 0 14 7 7 0 0 0 0-14zM12 10.5V14l2.2 1.4M12 2.5v2M8.5 3.5l1 1.6M15.5 3.5l-1 1.6', '/img/occasions/new-years-eve-300.webp', 8)
) as v(slug, name, description, icon, image_url, sort)
where not exists (select 1 from public.occasion_categories c where c.slug = v.slug);

-- 3. The existing occasions join their new categories (their current links stay).
insert into public.occasion_category_links (occasion_id, category_id, sort)
select o.id, c.id, 0 from public.occasions o join public.occasion_categories c on c.slug = o.slug
where o.slug in ('christmas', 'new-years-eve')
  and not exists (select 1 from public.occasion_category_links l where l.occasion_id = o.id and l.category_id = c.id);

-- 4. The six designs: listed and purchasable at the standard price (price_inr stays null → the design's catalogue price).
insert into public.templates (id, occasion, name, status, product_id, sort) values
  ('enchanted-christmas-001', 'christmas', 'The Enchanted Christmas', 'published', 'interactive-website', 60),
  ('manor-christmas-001', 'christmas', 'Christmas at the Manor', 'published', 'interactive-website', 61),
  ('soiree-christmas-001', 'christmas', 'The Golden Christmas Soirée', 'published', 'interactive-website', 62),
  ('midnight-gold-nye-001', 'new-years-eve', 'Midnight in Gold', 'published', 'interactive-website', 70),
  ('midnight-gala-nye-001', 'new-years-eve', 'The Midnight Gala', 'published', 'interactive-website', 71),
  ('sparkle-nye-001', 'new-years-eve', 'A Night of Sparkle', 'published', 'interactive-website', 72)
on conflict (id) do update set status = 'published';

insert into public.template_occasions (template_id, occasion_id)
select t.id, o.id from (values
  ('enchanted-christmas-001', 'christmas'), ('manor-christmas-001', 'christmas'), ('soiree-christmas-001', 'christmas'),
  ('midnight-gold-nye-001', 'new-years-eve'), ('midnight-gala-nye-001', 'new-years-eve'), ('sparkle-nye-001', 'new-years-eve')
) as t(id, occ) join public.occasions o on o.slug = t.occ
on conflict do nothing;
