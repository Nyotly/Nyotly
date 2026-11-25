
-- ─── Occasion catalogue ────────────────────────────────────────────────
create or replace function public.touch_updated_at() returns trigger language plpgsql set search_path = '' as $$
begin new.updated_at = now(); return new; end $$;

create table public.occasion_categories (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{0,58}[a-z0-9])$'),
  name text not null check (char_length(name) between 1 and 80),
  description text check (char_length(description) <= 400),
  icon text check (char_length(icon) <= 2000),
  image_url text check (char_length(image_url) <= 500),
  parent_id uuid references public.occasion_categories(id) on delete set null,
  sort int not null default 0,
  is_active boolean not null default true,
  is_featured boolean not null default false,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check (parent_id is distinct from id)
);
create index occasion_categories_parent_idx on public.occasion_categories(parent_id);

create table public.occasions (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{0,78}[a-z0-9])$'),
  name text not null check (char_length(name) between 1 and 100),
  description text check (char_length(description) <= 500),
  kind text not null default 'occasion' check (kind in ('occasion', 'function', 'umbrella')),
  primary_category_id uuid references public.occasion_categories(id) on delete set null,
  supports_age boolean not null default false,
  sort int not null default 0,
  is_active boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);
create index occasions_primary_category_idx on public.occasions(primary_category_id);

-- an occasion can appear in several categories (e.g. Lakshmi Puja: Festivals + Puja)
create table public.occasion_category_links (
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  category_id uuid not null references public.occasion_categories(id) on delete cascade,
  sort int not null default 0,
  primary key (occasion_id, category_id)
);
create index occasion_category_links_category_idx on public.occasion_category_links(category_id, sort);

-- regional names, alternative spellings, language variants
create table public.occasion_aliases (
  id uuid primary key default gen_random_uuid(),
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  alias text not null check (char_length(alias) between 1 and 100),
  language text check (char_length(language) <= 40),
  kind text not null default 'spelling' check (kind in ('spelling', 'regional', 'language')),
  created_at timestamptz not null default now()
);
create unique index occasion_aliases_unique on public.occasion_aliases(occasion_id, lower(alias));

create table public.traditions (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique check (slug ~ '^[a-z0-9](?:[a-z0-9-]{0,58}[a-z0-9])$'),
  name text not null check (char_length(name) between 1 and 80),
  description text check (char_length(description) <= 400),
  group_name text not null default 'regional' check (group_name in ('regional', 'religious', 'other')),
  parent_id uuid references public.traditions(id) on delete set null,
  languages text[] not null default '{}',
  sort int not null default 0,
  is_active boolean not null default true,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  check (parent_id is distinct from id)
);
create index traditions_parent_idx on public.traditions(parent_id);

-- which functions belong to which traditions; uncertain links stay 'needs_review' (hidden from customers)
create table public.occasion_traditions (
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  tradition_id uuid not null references public.traditions(id) on delete cascade,
  status text not null default 'needs_review' check (status in ('confirmed', 'needs_review')),
  note text check (char_length(note) <= 300),
  primary key (occasion_id, tradition_id)
);
create index occasion_traditions_tradition_idx on public.occasion_traditions(tradition_id);

-- functions within an umbrella occasion (Wedding Celebration → Haldi, Mehendi, …)
create table public.occasion_functions (
  parent_occasion_id uuid not null references public.occasions(id) on delete cascade,
  function_occasion_id uuid not null references public.occasions(id) on delete cascade,
  sort int not null default 0,
  primary key (parent_occasion_id, function_occasion_id),
  check (parent_occasion_id <> function_occasion_id)
);
create index occasion_functions_function_idx on public.occasion_functions(function_occasion_id);

-- templates stay separate from the catalogue: many-to-many links
create table public.template_occasions (
  template_id text not null references public.templates(id) on delete cascade,
  occasion_id uuid not null references public.occasions(id) on delete cascade,
  primary key (template_id, occasion_id)
);
create index template_occasions_occasion_idx on public.template_occasions(occasion_id);

create table public.template_traditions (
  template_id text not null references public.templates(id) on delete cascade,
  tradition_id uuid not null references public.traditions(id) on delete cascade,
  primary key (template_id, tradition_id)
);
create index template_traditions_tradition_idx on public.template_traditions(tradition_id);

-- admins: the ONLY source of admin rights (never user-editable metadata)
create table public.admin_users (
  user_id uuid primary key references auth.users(id) on delete cascade,
  email text,
  role text not null default 'admin' check (role in ('owner', 'admin')),
  created_at timestamptz not null default now()
);

create trigger occasion_categories_touch before update on public.occasion_categories for each row execute function public.touch_updated_at();
create trigger occasions_touch before update on public.occasions for each row execute function public.touch_updated_at();
create trigger traditions_touch before update on public.traditions for each row execute function public.touch_updated_at();

-- ─── RLS ───────────────────────────────────────────────────────────────
alter table public.occasion_categories enable row level security;
alter table public.occasions enable row level security;
alter table public.occasion_category_links enable row level security;
alter table public.occasion_aliases enable row level security;
alter table public.traditions enable row level security;
alter table public.occasion_traditions enable row level security;
alter table public.occasion_functions enable row level security;
alter table public.template_occasions enable row level security;
alter table public.template_traditions enable row level security;
alter table public.admin_users enable row level security;

-- a signed-in user may see only their own admin row; nobody can write it via the API
create policy admin_users_self on public.admin_users for select to anon, authenticated using (user_id = (select auth.uid()));
grant select on public.admin_users to anon, authenticated;

create or replace function public.is_admin() returns boolean language sql stable set search_path = '' as $$
  select exists (select 1 from public.admin_users where user_id = (select auth.uid()))
$$;
grant execute on function public.is_admin() to anon, authenticated;

do $$
declare t text;
begin
  -- entity tables: public sees active rows; admins see and change everything
  foreach t in array array['occasion_categories', 'occasions', 'traditions'] loop
    execute format('create policy %1$s_read on public.%1$s for select to anon, authenticated using (is_active or (select public.is_admin()))', t);
    execute format('create policy %1$s_admin_ins on public.%1$s for insert to authenticated with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_upd on public.%1$s for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_del on public.%1$s for delete to authenticated using ((select public.is_admin()))', t);
    execute format('grant select on public.%1$s to anon, authenticated; grant insert, update, delete on public.%1$s to authenticated', t);
  end loop;
  -- link tables: public read, admin write
  foreach t in array array['occasion_category_links', 'occasion_aliases', 'occasion_functions', 'template_occasions', 'template_traditions'] loop
    execute format('create policy %1$s_read on public.%1$s for select to anon, authenticated using (true)', t);
    execute format('create policy %1$s_admin_ins on public.%1$s for insert to authenticated with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_upd on public.%1$s for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()))', t);
    execute format('create policy %1$s_admin_del on public.%1$s for delete to authenticated using ((select public.is_admin()))', t);
    execute format('grant select on public.%1$s to anon, authenticated; grant insert, update, delete on public.%1$s to authenticated', t);
  end loop;
end $$;
-- tradition links: customers only see confirmed ones
create policy occasion_traditions_read on public.occasion_traditions for select to anon, authenticated using (status = 'confirmed' or (select public.is_admin()));
create policy occasion_traditions_admin_ins on public.occasion_traditions for insert to authenticated with check ((select public.is_admin()));
create policy occasion_traditions_admin_upd on public.occasion_traditions for update to authenticated using ((select public.is_admin())) with check ((select public.is_admin()));
create policy occasion_traditions_admin_del on public.occasion_traditions for delete to authenticated using ((select public.is_admin()));
grant select on public.occasion_traditions to anon, authenticated; grant insert, update, delete on public.occasion_traditions to authenticated;
-- published templates are readable (name/status only); writes stay server-side
create policy templates_read on public.templates for select to anon, authenticated using (status = 'published' or (select public.is_admin()));
grant select on public.templates to anon, authenticated;

-- category artwork bucket: public read, admin write
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('catalogue-art', 'catalogue-art', true, 2097152, array['image/jpeg','image/png','image/webp','image/svg+xml'])
on conflict (id) do nothing;
create policy catalogue_art_admin_ins on storage.objects for insert to authenticated with check (bucket_id = 'catalogue-art' and (select public.is_admin()));
create policy catalogue_art_admin_upd on storage.objects for update to authenticated using (bucket_id = 'catalogue-art' and (select public.is_admin()));
create policy catalogue_art_admin_del on storage.objects for delete to authenticated using (bucket_id = 'catalogue-art' and (select public.is_admin()));

-- ─── Seed: approved taxonomy (25 Nov 2026) ─────────────────────────────
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('wedding', 'Marriage & Wedding', 'Invitations for every wedding tradition and function — from Roka and Haldi to the Pheras, Nikah, Anand Karaj and Reception.', 'M9 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM15 9.5a5 5 0 1 0 0 10 5 5 0 0 0 0-10zM10 6l2-2.5L14 6l-2 2z', '/img/occasions/wedding-300.webp', 1, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('birthday', 'Birthday', 'First birthdays, milestone birthdays, surprise parties and everything in between.', 'M4 12h16v8H4zM4 15.5c2 1.5 4 1.5 6 0s4-1.5 6 0 3 1.2 4 .5M8 12V9M12 12V9M16 12V9M8 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM12 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2zM16 7.5c.6-.6.6-1.4 0-2-.6.6-.6 1.4 0 2z', '/img/occasions/birthday-300.webp', 2, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('housewarming', 'Housewarming & New Beginnings', 'Griha Pravesh, new homes, new offices and shop openings.', 'M3 11.5 12 4l9 7.5M5.5 9.5V20h13V9.5M10 20v-5h4v5', '/img/occasions/housewarming-300.webp', 3, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('festivals', 'Festivals & Celebrations', 'Diwali, Ganesh Chaturthi, Navratri, Holi, Onam and India’s many festivals.', 'M3.5 14h17c0 3-3.8 5.5-8.5 5.5S3.5 17 3.5 14zM12 11.5c-1.5-1.3-1.5-3.2 0-5.5 1.5 2.3 1.5 4.2 0 5.5z', '/img/occasions/festivals-300.webp', 4, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('puja', 'Puja & Religious Ceremonies', 'Pujas, kathas, paths, havans, jagrans and satsangs.', 'M12 6c2 2.4 2 5.4 0 8-2-2.6-2-5.6 0-8zM12 14c-3-1-5.5-3.6-6-7 3.5.4 5.6 3.3 6 7zM12 14c3-1 5.5-3.6 6-7-3.5.4-5.6 3.3-6 7zM4 15c2.5 2.6 5.2 3.5 8 3.5s5.5-.9 8-3.5', null, 5, false);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('baby', 'Baby & Children Celebrations', 'Godh Bharai, baby showers, naming ceremonies, Annaprashan and Mundan.', 'M8.5 6a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM15.5 9a2.5 3.5 0 1 0 0 7 2.5 3.5 0 0 0 0-7zM6 4.5h.01M8 3.5h.01M10.5 4h.01M13 7h.01M15 6h.01M17.5 6.5h.01', '/img/occasions/baby-300.webp', 6, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('engagement', 'Engagement & Relationships', 'Proposals, ring ceremonies, Roka, Sagai and celebrations of love.', 'M6 4h12l3 5-9 11L3 9zM3 9h18M9 4l3 16M15 4l-3 16M6 4l3 5M18 4l-3 5', '/img/occasions/engagement-300.webp', 7, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('anniversary', 'Anniversary & Family Milestones', 'Wedding anniversaries, jubilees and family reunions.', 'M6 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM8 9.7V19M6 19h4M14 3.5h4l-.4 4.6a1.6 1.6 0 0 1-3.2 0zM16 9.7V19M14 19h4', '/img/occasions/anniversary-300.webp', 8, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('corporate', 'Corporate & Professional', 'Launches, conferences, award nights, annual functions and farewells.', 'M3.5 8h17v11.5h-17zM9 8V5.5h6V8M3.5 13h17', '/img/occasions/corporate-300.webp', 9, true);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('parties', 'Parties & Social Gatherings', 'House parties, kitty parties, game nights and get-togethers.', 'M12 3.5c3 0 5 2.4 5 5.3 0 3.4-2.6 5.7-5 6.7-2.4-1-5-3.3-5-6.7 0-2.9 2-5.3 5-5.3zM12 15.5v5M10.5 20.5h3', null, 10, false);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('education', 'Education & Achievements', 'Annual days, convocations, reunions, sports days and award ceremonies.', 'M2.5 9 12 4.5 21.5 9 12 13.5zM6 11v4.5c1.8 1.6 3.8 2.5 6 2.5s4.2-.9 6-2.5V11M21.5 9v5', null, 11, false);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('religions-international', 'Other Religions & International', 'Eid, Christmas, Gurpurab, Mahavir Jayanti, Vesak and global celebrations.', 'M12 3.5a8.5 8.5 0 1 0 0 17 8.5 8.5 0 0 0 0-17zM3.5 12h17M12 3.5c2.4 2.3 3.6 5.1 3.6 8.5s-1.2 6.2-3.6 8.5c-2.4-2.3-3.6-5.1-3.6-8.5s1.2-6.2 3.6-8.5z', null, 12, false);
insert into public.occasion_categories (slug, name, description, icon, image_url, sort, is_featured) values ('personal', 'Personal & Special Occasions', 'Retirements, welcome-homes, achievements, memorials and community events.', 'M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.8l-5.2 2.8 1-5.8L3.5 9.7l5.9-.9z', null, 13, false);
insert into public.occasion_categories (slug, name, parent_id, sort) values ('islamic', 'Islamic', (select id from public.occasion_categories where slug = 'religions-international'), 1);
insert into public.occasion_categories (slug, name, parent_id, sort) values ('christian', 'Christian', (select id from public.occasion_categories where slug = 'religions-international'), 2);
insert into public.occasion_categories (slug, name, parent_id, sort) values ('sikh', 'Sikh', (select id from public.occasion_categories where slug = 'religions-international'), 3);
insert into public.occasion_categories (slug, name, parent_id, sort) values ('jain', 'Jain', (select id from public.occasion_categories where slug = 'religions-international'), 4);
insert into public.occasion_categories (slug, name, parent_id, sort) values ('buddhist', 'Buddhist', (select id from public.occasion_categories where slug = 'religions-international'), 5);
insert into public.occasion_categories (slug, name, parent_id, sort) values ('international', 'International', (select id from public.occasion_categories where slug = 'religions-international'), 6);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('wedding-celebration', 'Wedding Celebration', 'umbrella', (select id from public.occasion_categories where slug = 'wedding'), false, 1);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('save-the-date', 'Save the Date', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 2);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('roka', 'Roka', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 3);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('engagement-sagai', 'Engagement / Sagai', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 4);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('tilak', 'Tilak', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 5);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('haldi', 'Haldi', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 6);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mehendi', 'Mehendi', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 7);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('sangeet', 'Sangeet', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 8);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mandap-ceremony', 'Mandap Ceremony', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 9);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('baraat', 'Baraat', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 10);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('wedding-ceremony', 'Wedding Ceremony', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 11);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('pheras', 'Pheras', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 12);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('nikah', 'Nikah', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 13);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('anand-karaj', 'Anand Karaj', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 14);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('church-wedding', 'Church Wedding', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 15);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('reception', 'Reception', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 16);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('vidaai', 'Vidaai', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 17);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('wedding-after-party', 'Wedding After Party', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 18);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('bridal-shower', 'Bridal Shower', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 19);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('bachelor-party', 'Bachelor Party', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 20);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('bachelorette-party', 'Bachelorette Party', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 21);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('rehearsal-dinner', 'Rehearsal Dinner', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 22);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('vow-renewal', 'Vow Renewal', 'function', (select id from public.occasion_categories where slug = 'wedding'), false, 23);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('kids-birthday', 'Kids Birthday', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 24);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('adult-birthday', 'Adult Birthday', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 25);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('first-birthday', 'First Birthday', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), false, 26);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('milestone-birthday', 'Milestone Birthday', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 27);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('surprise-birthday', 'Surprise Birthday', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 28);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('theme-birthday', 'Theme Birthday', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 29);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('birthday-dinner', 'Birthday Dinner', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 30);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('birthday-party', 'Birthday Party', 'occasion', (select id from public.occasion_categories where slug = 'birthday'), true, 31);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('griha-pravesh', 'Griha Pravesh', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 32);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('vastu-shanti', 'Vastu Shanti', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 33);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('griha-shanti', 'Griha Shanti', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 34);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('satyanarayan-puja', 'Satyanarayan Puja', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 35);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('new-home-celebration', 'New Home Celebration', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 36);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('new-apartment-celebration', 'New Apartment Celebration', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 37);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('new-office-opening', 'New Office Opening', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 38);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('shop-opening', 'Shop Opening', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 39);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('business-inauguration', 'Business Inauguration', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 40);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('office-launch', 'Office Launch', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 41);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('renovated-home-celebration', 'Renovated Home Celebration', 'occasion', (select id from public.occasion_categories where slug = 'housewarming'), false, 42);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('ganesh-chaturthi', 'Ganesh Chaturthi', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 43);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('diwali', 'Diwali', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 44);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('lakshmi-puja', 'Lakshmi Puja', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 45);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('navratri', 'Navratri', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 46);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('garba', 'Garba', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 47);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('dandiya', 'Dandiya', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 48);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('durga-puja', 'Durga Puja', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 49);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('dussehra', 'Dussehra', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 50);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('holi', 'Holi', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 51);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('janmashtami', 'Janmashtami', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 52);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('dahi-handi', 'Dahi Handi', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 53);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('ram-navami', 'Ram Navami', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 54);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mahashivratri', 'Mahashivratri', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 55);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('makar-sankranti', 'Makar Sankranti', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 56);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('pongal', 'Pongal', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 57);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('onam', 'Onam', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 58);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('baisakhi', 'Baisakhi', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 59);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('chhath-puja', 'Chhath Puja', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 60);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('raksha-bandhan', 'Raksha Bandhan', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 61);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('bhai-dooj', 'Bhai Dooj', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 62);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('karwa-chauth', 'Karwa Chauth', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 63);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('teej', 'Teej', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 64);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('akshaya-tritiya', 'Akshaya Tritiya', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 65);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('guru-purnima', 'Guru Purnima', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 66);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('vasant-panchami', 'Vasant Panchami', 'occasion', (select id from public.occasion_categories where slug = 'festivals'), false, 67);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('ganesh-puja', 'Ganesh Puja', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 68);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('satyanarayan-katha', 'Satyanarayan Katha', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 69);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('sundarkand-path', 'Sundarkand Path', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 70);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('akhand-ramayan-path', 'Akhand Ramayan Path', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 71);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('bhagwat-katha', 'Bhagwat Katha', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 72);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mata-ki-chowki', 'Mata Ki Chowki', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 73);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('jagran', 'Jagran', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 74);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('rudrabhishek', 'Rudrabhishek', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 75);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('navchandi-yagna', 'Navchandi Yagna', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 76);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('havan', 'Havan', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 77);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('vastu-puja', 'Vastu Puja', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 78);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('grah-shanti', 'Grah Shanti', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 79);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('saraswati-puja', 'Saraswati Puja', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 80);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('kuldevi-puja', 'Kuldevi Puja', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 81);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('temple-pran-pratishtha', 'Temple Pran Pratishtha', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 82);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('temple-anniversary', 'Temple Anniversary', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 83);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('satsang', 'Satsang', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 84);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('bhajan-sandhya', 'Bhajan Sandhya', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 85);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('kirtan', 'Kirtan', 'occasion', (select id from public.occasion_categories where slug = 'puja'), false, 86);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('pregnancy-announcement', 'Pregnancy Announcement', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 87);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('baby-announcement', 'Baby Announcement', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 88);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('godh-bharai', 'Godh Bharai', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 89);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('baby-shower', 'Baby Shower', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 90);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('seemantham', 'Seemantham', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 91);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('valaikappu', 'Valaikappu', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 92);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('dohale-jevan', 'Dohale Jevan', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 93);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('naamkaran', 'Naamkaran', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 94);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('naming-ceremony', 'Naming Ceremony', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 95);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('cradle-ceremony', 'Cradle Ceremony', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 96);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('jatakarma', 'Jatakarma', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 97);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('annaprashan', 'Annaprashan', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 98);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mundan', 'Mundan', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 99);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('first-haircut', 'First Haircut', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 100);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('baby-welcome-party', 'Baby Welcome Party', 'occasion', (select id from public.occasion_categories where slug = 'baby'), false, 101);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('proposal-celebration', 'Proposal Celebration', 'occasion', (select id from public.occasion_categories where slug = 'engagement'), false, 102);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('engagement', 'Engagement', 'occasion', (select id from public.occasion_categories where slug = 'engagement'), false, 103);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('ring-ceremony', 'Ring Ceremony', 'occasion', (select id from public.occasion_categories where slug = 'engagement'), false, 104);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('sagai', 'Sagai', 'occasion', (select id from public.occasion_categories where slug = 'engagement'), false, 105);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('couple-celebration', 'Couple Celebration', 'occasion', (select id from public.occasion_categories where slug = 'engagement'), false, 106);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('valentines-day-celebration', 'Valentine’s Day Celebration', 'occasion', (select id from public.occasion_categories where slug = 'engagement'), false, 107);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('wedding-anniversary', 'Wedding Anniversary', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 108);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('silver-jubilee', 'Silver Jubilee', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 109);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('golden-jubilee', 'Golden Jubilee', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 110);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('diamond-jubilee', 'Diamond Jubilee', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 111);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('parents-anniversary', 'Parents’ Anniversary', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 112);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('grandparents-anniversary', 'Grandparents’ Anniversary', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 113);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('family-reunion', 'Family Reunion', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 114);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('family-get-together', 'Family Get-together', 'occasion', (select id from public.occasion_categories where slug = 'anniversary'), false, 115);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('business-launch', 'Business Launch', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 116);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('product-launch', 'Product Launch', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 117);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('company-anniversary', 'Company Anniversary', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 118);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('office-inauguration', 'Office Inauguration', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 119);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('corporate-party', 'Corporate Party', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 120);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('annual-function', 'Annual Function', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 121);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('annual-general-meeting', 'Annual General Meeting', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 122);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('conference', 'Conference', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 123);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('seminar', 'Seminar', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 124);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('workshop', 'Workshop', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 125);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('networking-event', 'Networking Event', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 126);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('award-ceremony', 'Award Ceremony', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 127);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('employee-appreciation', 'Employee Appreciation', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 128);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('retirement-party', 'Retirement Party', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 129);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('farewell-party', 'Farewell Party', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 130);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('store-launch', 'Store Launch', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 131);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('exhibition', 'Exhibition', 'occasion', (select id from public.occasion_categories where slug = 'corporate'), false, 132);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('house-party', 'House Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 133);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('cocktail-party', 'Cocktail Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 134);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('dinner-party', 'Dinner Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 135);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('pool-party', 'Pool Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 136);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('garden-party', 'Garden Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 137);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('theme-party', 'Theme Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 138);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('kitty-party', 'Kitty Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 139);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('get-together', 'Get-together', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 140);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('reunion-party', 'Reunion Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 141);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('friends-gathering', 'Friends Gathering', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 142);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('family-gathering', 'Family Gathering', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 143);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('game-night', 'Game Night', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 144);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('music-night', 'Music Night', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 145);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('dance-party', 'Dance Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 146);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('welcome-party', 'Welcome Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 147);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('graduation-party', 'Graduation Party', 'occasion', (select id from public.occasion_categories where slug = 'parties'), false, 148);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('school-annual-day', 'School Annual Day', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 149);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('college-fest', 'College Fest', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 150);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('graduation-ceremony', 'Graduation Ceremony', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 151);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('convocation', 'Convocation', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 152);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('school-reunion', 'School Reunion', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 153);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('college-reunion', 'College Reunion', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 154);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('academic-achievement-celebration', 'Academic Achievement Celebration', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 155);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('sports-day', 'Sports Day', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 156);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('competition', 'Competition', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 157);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('farewell', 'Farewell', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 158);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('freshers-party', 'Freshers Party', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 159);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('teachers-day', 'Teachers’ Day', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 160);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('childrens-day', 'Children’s Day', 'occasion', (select id from public.occasion_categories where slug = 'education'), false, 161);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('eid-al-fitr', 'Eid al-Fitr', 'occasion', (select id from public.occasion_categories where slug = 'islamic'), false, 162);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('eid-al-adha', 'Eid al-Adha', 'occasion', (select id from public.occasion_categories where slug = 'islamic'), false, 163);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('ramadan-iftar', 'Ramadan Iftar', 'occasion', (select id from public.occasion_categories where slug = 'islamic'), false, 164);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('milad-un-nabi', 'Milad-un-Nabi', 'occasion', (select id from public.occasion_categories where slug = 'islamic'), false, 165);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('aqiqah', 'Aqiqah', 'occasion', (select id from public.occasion_categories where slug = 'islamic'), false, 166);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('walima', 'Walima', 'occasion', (select id from public.occasion_categories where slug = 'islamic'), false, 167);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('christmas', 'Christmas', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 168);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('easter', 'Easter', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 169);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('baptism', 'Baptism', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 170);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('christening', 'Christening', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 171);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('first-holy-communion', 'First Holy Communion', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 172);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('confirmation', 'Confirmation', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 173);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('church-anniversary', 'Church Anniversary', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 174);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('thanksgiving-gathering', 'Thanksgiving Gathering', 'occasion', (select id from public.occasion_categories where slug = 'christian'), false, 175);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('gurpurab', 'Gurpurab', 'occasion', (select id from public.occasion_categories where slug = 'sikh'), false, 176);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('nagar-kirtan', 'Nagar Kirtan', 'occasion', (select id from public.occasion_categories where slug = 'sikh'), false, 177);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('akhand-path', 'Akhand Path', 'occasion', (select id from public.occasion_categories where slug = 'sikh'), false, 178);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mahavir-jayanti', 'Mahavir Jayanti', 'occasion', (select id from public.occasion_categories where slug = 'jain'), false, 179);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('paryushan', 'Paryushan', 'occasion', (select id from public.occasion_categories where slug = 'jain'), false, 180);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('samvatsari', 'Samvatsari', 'occasion', (select id from public.occasion_categories where slug = 'jain'), false, 181);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('jain-diksha', 'Jain Diksha', 'occasion', (select id from public.occasion_categories where slug = 'jain'), false, 182);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('buddha-purnima', 'Buddha Purnima', 'occasion', (select id from public.occasion_categories where slug = 'buddhist'), false, 183);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('vesak', 'Vesak', 'occasion', (select id from public.occasion_categories where slug = 'buddhist'), false, 184);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('buddhist-ceremonies', 'Buddhist Ceremonies', 'occasion', (select id from public.occasion_categories where slug = 'buddhist'), false, 185);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('new-years-eve', 'New Year’s Eve', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 186);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('halloween', 'Halloween', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 187);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('thanksgiving', 'Thanksgiving', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 188);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('hanukkah', 'Hanukkah', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 189);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('lunar-new-year', 'Lunar New Year', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 190);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('mothers-day', 'Mother’s Day', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 191);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('fathers-day', 'Father’s Day', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 192);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('international-womens-day', 'International Women’s Day', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 193);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('pride-celebrations', 'Pride Celebrations', 'occasion', (select id from public.occasion_categories where slug = 'international'), false, 194);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('retirement', 'Retirement', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 195);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('welcome-home', 'Welcome Home', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 196);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('achievement-celebration', 'Achievement Celebration', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 197);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('award-celebration', 'Award Celebration', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 198);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('surprise-party', 'Surprise Party', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 199);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('memorial-gathering', 'Memorial Gathering', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 200);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('celebration-of-life', 'Celebration of Life', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 201);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('community-gathering', 'Community Gathering', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 202);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('charity-event', 'Charity Event', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 203);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('fundraising-event', 'Fundraising Event', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 204);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('cultural-programme', 'Cultural Programme', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 205);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('art-exhibition', 'Art Exhibition', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 206);
insert into public.occasions (slug, name, kind, primary_category_id, supports_age, sort) values ('music-concert', 'Music Concert', 'occasion', (select id from public.occasion_categories where slug = 'personal'), false, 207);
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasion_categories where slug = 'wedding'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'save-the-date'), (select id from public.occasion_categories where slug = 'wedding'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'roka'), (select id from public.occasion_categories where slug = 'wedding'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'engagement-sagai'), (select id from public.occasion_categories where slug = 'wedding'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'tilak'), (select id from public.occasion_categories where slug = 'wedding'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'haldi'), (select id from public.occasion_categories where slug = 'wedding'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mehendi'), (select id from public.occasion_categories where slug = 'wedding'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'sangeet'), (select id from public.occasion_categories where slug = 'wedding'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mandap-ceremony'), (select id from public.occasion_categories where slug = 'wedding'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'baraat'), (select id from public.occasion_categories where slug = 'wedding'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'wedding-ceremony'), (select id from public.occasion_categories where slug = 'wedding'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'pheras'), (select id from public.occasion_categories where slug = 'wedding'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'nikah'), (select id from public.occasion_categories where slug = 'wedding'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'anand-karaj'), (select id from public.occasion_categories where slug = 'wedding'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'church-wedding'), (select id from public.occasion_categories where slug = 'wedding'), 15) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'reception'), (select id from public.occasion_categories where slug = 'wedding'), 16) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vidaai'), (select id from public.occasion_categories where slug = 'wedding'), 17) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'wedding-after-party'), (select id from public.occasion_categories where slug = 'wedding'), 18) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bridal-shower'), (select id from public.occasion_categories where slug = 'wedding'), 19) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bachelor-party'), (select id from public.occasion_categories where slug = 'wedding'), 20) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bachelorette-party'), (select id from public.occasion_categories where slug = 'wedding'), 21) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'rehearsal-dinner'), (select id from public.occasion_categories where slug = 'wedding'), 22) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vow-renewal'), (select id from public.occasion_categories where slug = 'wedding'), 23) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'kids-birthday'), (select id from public.occasion_categories where slug = 'birthday'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'adult-birthday'), (select id from public.occasion_categories where slug = 'birthday'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'first-birthday'), (select id from public.occasion_categories where slug = 'birthday'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'milestone-birthday'), (select id from public.occasion_categories where slug = 'birthday'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'surprise-birthday'), (select id from public.occasion_categories where slug = 'birthday'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'theme-birthday'), (select id from public.occasion_categories where slug = 'birthday'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'birthday-dinner'), (select id from public.occasion_categories where slug = 'birthday'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'birthday-party'), (select id from public.occasion_categories where slug = 'birthday'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'griha-pravesh'), (select id from public.occasion_categories where slug = 'housewarming'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vastu-shanti'), (select id from public.occasion_categories where slug = 'housewarming'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'griha-shanti'), (select id from public.occasion_categories where slug = 'housewarming'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'satyanarayan-puja'), (select id from public.occasion_categories where slug = 'housewarming'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'new-home-celebration'), (select id from public.occasion_categories where slug = 'housewarming'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'new-apartment-celebration'), (select id from public.occasion_categories where slug = 'housewarming'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'new-office-opening'), (select id from public.occasion_categories where slug = 'housewarming'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'shop-opening'), (select id from public.occasion_categories where slug = 'housewarming'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'business-inauguration'), (select id from public.occasion_categories where slug = 'housewarming'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'office-launch'), (select id from public.occasion_categories where slug = 'housewarming'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'renovated-home-celebration'), (select id from public.occasion_categories where slug = 'housewarming'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'ganesh-chaturthi'), (select id from public.occasion_categories where slug = 'festivals'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'diwali'), (select id from public.occasion_categories where slug = 'festivals'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'lakshmi-puja'), (select id from public.occasion_categories where slug = 'festivals'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'navratri'), (select id from public.occasion_categories where slug = 'festivals'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'garba'), (select id from public.occasion_categories where slug = 'festivals'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'dandiya'), (select id from public.occasion_categories where slug = 'festivals'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'durga-puja'), (select id from public.occasion_categories where slug = 'festivals'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'dussehra'), (select id from public.occasion_categories where slug = 'festivals'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'holi'), (select id from public.occasion_categories where slug = 'festivals'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'janmashtami'), (select id from public.occasion_categories where slug = 'festivals'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'dahi-handi'), (select id from public.occasion_categories where slug = 'festivals'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'ram-navami'), (select id from public.occasion_categories where slug = 'festivals'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mahashivratri'), (select id from public.occasion_categories where slug = 'festivals'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'makar-sankranti'), (select id from public.occasion_categories where slug = 'festivals'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'pongal'), (select id from public.occasion_categories where slug = 'festivals'), 15) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'onam'), (select id from public.occasion_categories where slug = 'festivals'), 16) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'baisakhi'), (select id from public.occasion_categories where slug = 'festivals'), 17) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'chhath-puja'), (select id from public.occasion_categories where slug = 'festivals'), 18) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'raksha-bandhan'), (select id from public.occasion_categories where slug = 'festivals'), 19) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bhai-dooj'), (select id from public.occasion_categories where slug = 'festivals'), 20) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'karwa-chauth'), (select id from public.occasion_categories where slug = 'festivals'), 21) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'teej'), (select id from public.occasion_categories where slug = 'festivals'), 22) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'akshaya-tritiya'), (select id from public.occasion_categories where slug = 'festivals'), 23) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'guru-purnima'), (select id from public.occasion_categories where slug = 'festivals'), 24) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vasant-panchami'), (select id from public.occasion_categories where slug = 'festivals'), 25) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'ganesh-puja'), (select id from public.occasion_categories where slug = 'puja'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'satyanarayan-katha'), (select id from public.occasion_categories where slug = 'puja'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'sundarkand-path'), (select id from public.occasion_categories where slug = 'puja'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'akhand-ramayan-path'), (select id from public.occasion_categories where slug = 'puja'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bhagwat-katha'), (select id from public.occasion_categories where slug = 'puja'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mata-ki-chowki'), (select id from public.occasion_categories where slug = 'puja'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'jagran'), (select id from public.occasion_categories where slug = 'puja'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'rudrabhishek'), (select id from public.occasion_categories where slug = 'puja'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'navchandi-yagna'), (select id from public.occasion_categories where slug = 'puja'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'havan'), (select id from public.occasion_categories where slug = 'puja'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vastu-puja'), (select id from public.occasion_categories where slug = 'puja'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'grah-shanti'), (select id from public.occasion_categories where slug = 'puja'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'saraswati-puja'), (select id from public.occasion_categories where slug = 'puja'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'lakshmi-puja'), (select id from public.occasion_categories where slug = 'puja'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'durga-puja'), (select id from public.occasion_categories where slug = 'puja'), 15) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'kuldevi-puja'), (select id from public.occasion_categories where slug = 'puja'), 16) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'temple-pran-pratishtha'), (select id from public.occasion_categories where slug = 'puja'), 17) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'temple-anniversary'), (select id from public.occasion_categories where slug = 'puja'), 18) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'satsang'), (select id from public.occasion_categories where slug = 'puja'), 19) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bhajan-sandhya'), (select id from public.occasion_categories where slug = 'puja'), 20) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'kirtan'), (select id from public.occasion_categories where slug = 'puja'), 21) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'pregnancy-announcement'), (select id from public.occasion_categories where slug = 'baby'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'baby-announcement'), (select id from public.occasion_categories where slug = 'baby'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'godh-bharai'), (select id from public.occasion_categories where slug = 'baby'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'baby-shower'), (select id from public.occasion_categories where slug = 'baby'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'seemantham'), (select id from public.occasion_categories where slug = 'baby'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'valaikappu'), (select id from public.occasion_categories where slug = 'baby'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'dohale-jevan'), (select id from public.occasion_categories where slug = 'baby'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'naamkaran'), (select id from public.occasion_categories where slug = 'baby'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'naming-ceremony'), (select id from public.occasion_categories where slug = 'baby'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'cradle-ceremony'), (select id from public.occasion_categories where slug = 'baby'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'jatakarma'), (select id from public.occasion_categories where slug = 'baby'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'annaprashan'), (select id from public.occasion_categories where slug = 'baby'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mundan'), (select id from public.occasion_categories where slug = 'baby'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'first-haircut'), (select id from public.occasion_categories where slug = 'baby'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'baby-welcome-party'), (select id from public.occasion_categories where slug = 'baby'), 15) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'first-birthday'), (select id from public.occasion_categories where slug = 'baby'), 16) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'proposal-celebration'), (select id from public.occasion_categories where slug = 'engagement'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'engagement'), (select id from public.occasion_categories where slug = 'engagement'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'ring-ceremony'), (select id from public.occasion_categories where slug = 'engagement'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'roka'), (select id from public.occasion_categories where slug = 'engagement'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'sagai'), (select id from public.occasion_categories where slug = 'engagement'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bridal-shower'), (select id from public.occasion_categories where slug = 'engagement'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bachelor-party'), (select id from public.occasion_categories where slug = 'engagement'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'bachelorette-party'), (select id from public.occasion_categories where slug = 'engagement'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'couple-celebration'), (select id from public.occasion_categories where slug = 'engagement'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'valentines-day-celebration'), (select id from public.occasion_categories where slug = 'engagement'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vow-renewal'), (select id from public.occasion_categories where slug = 'engagement'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'wedding-anniversary'), (select id from public.occasion_categories where slug = 'anniversary'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'silver-jubilee'), (select id from public.occasion_categories where slug = 'anniversary'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'golden-jubilee'), (select id from public.occasion_categories where slug = 'anniversary'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'diamond-jubilee'), (select id from public.occasion_categories where slug = 'anniversary'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'parents-anniversary'), (select id from public.occasion_categories where slug = 'anniversary'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'grandparents-anniversary'), (select id from public.occasion_categories where slug = 'anniversary'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'family-reunion'), (select id from public.occasion_categories where slug = 'anniversary'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'family-get-together'), (select id from public.occasion_categories where slug = 'anniversary'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'business-launch'), (select id from public.occasion_categories where slug = 'corporate'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'product-launch'), (select id from public.occasion_categories where slug = 'corporate'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'company-anniversary'), (select id from public.occasion_categories where slug = 'corporate'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'office-inauguration'), (select id from public.occasion_categories where slug = 'corporate'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'corporate-party'), (select id from public.occasion_categories where slug = 'corporate'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'annual-function'), (select id from public.occasion_categories where slug = 'corporate'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'annual-general-meeting'), (select id from public.occasion_categories where slug = 'corporate'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'conference'), (select id from public.occasion_categories where slug = 'corporate'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'seminar'), (select id from public.occasion_categories where slug = 'corporate'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'workshop'), (select id from public.occasion_categories where slug = 'corporate'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'networking-event'), (select id from public.occasion_categories where slug = 'corporate'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'award-ceremony'), (select id from public.occasion_categories where slug = 'corporate'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'employee-appreciation'), (select id from public.occasion_categories where slug = 'corporate'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'retirement-party'), (select id from public.occasion_categories where slug = 'corporate'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'farewell-party'), (select id from public.occasion_categories where slug = 'corporate'), 15) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'store-launch'), (select id from public.occasion_categories where slug = 'corporate'), 16) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'exhibition'), (select id from public.occasion_categories where slug = 'corporate'), 17) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'house-party'), (select id from public.occasion_categories where slug = 'parties'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'cocktail-party'), (select id from public.occasion_categories where slug = 'parties'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'dinner-party'), (select id from public.occasion_categories where slug = 'parties'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'pool-party'), (select id from public.occasion_categories where slug = 'parties'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'garden-party'), (select id from public.occasion_categories where slug = 'parties'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'theme-party'), (select id from public.occasion_categories where slug = 'parties'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'kitty-party'), (select id from public.occasion_categories where slug = 'parties'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'get-together'), (select id from public.occasion_categories where slug = 'parties'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'reunion-party'), (select id from public.occasion_categories where slug = 'parties'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'friends-gathering'), (select id from public.occasion_categories where slug = 'parties'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'family-gathering'), (select id from public.occasion_categories where slug = 'parties'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'game-night'), (select id from public.occasion_categories where slug = 'parties'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'music-night'), (select id from public.occasion_categories where slug = 'parties'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'dance-party'), (select id from public.occasion_categories where slug = 'parties'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'welcome-party'), (select id from public.occasion_categories where slug = 'parties'), 15) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'graduation-party'), (select id from public.occasion_categories where slug = 'parties'), 16) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'school-annual-day'), (select id from public.occasion_categories where slug = 'education'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'college-fest'), (select id from public.occasion_categories where slug = 'education'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'graduation-ceremony'), (select id from public.occasion_categories where slug = 'education'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'convocation'), (select id from public.occasion_categories where slug = 'education'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'school-reunion'), (select id from public.occasion_categories where slug = 'education'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'college-reunion'), (select id from public.occasion_categories where slug = 'education'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'academic-achievement-celebration'), (select id from public.occasion_categories where slug = 'education'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'award-ceremony'), (select id from public.occasion_categories where slug = 'education'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'sports-day'), (select id from public.occasion_categories where slug = 'education'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'competition'), (select id from public.occasion_categories where slug = 'education'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'farewell'), (select id from public.occasion_categories where slug = 'education'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'freshers-party'), (select id from public.occasion_categories where slug = 'education'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'teachers-day'), (select id from public.occasion_categories where slug = 'education'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'childrens-day'), (select id from public.occasion_categories where slug = 'education'), 14) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'eid-al-fitr'), (select id from public.occasion_categories where slug = 'islamic'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'eid-al-adha'), (select id from public.occasion_categories where slug = 'islamic'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'ramadan-iftar'), (select id from public.occasion_categories where slug = 'islamic'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'milad-un-nabi'), (select id from public.occasion_categories where slug = 'islamic'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'aqiqah'), (select id from public.occasion_categories where slug = 'islamic'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'nikah'), (select id from public.occasion_categories where slug = 'islamic'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'walima'), (select id from public.occasion_categories where slug = 'islamic'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'christmas'), (select id from public.occasion_categories where slug = 'christian'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'easter'), (select id from public.occasion_categories where slug = 'christian'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'baptism'), (select id from public.occasion_categories where slug = 'christian'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'christening'), (select id from public.occasion_categories where slug = 'christian'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'first-holy-communion'), (select id from public.occasion_categories where slug = 'christian'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'confirmation'), (select id from public.occasion_categories where slug = 'christian'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'church-anniversary'), (select id from public.occasion_categories where slug = 'christian'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'thanksgiving-gathering'), (select id from public.occasion_categories where slug = 'christian'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'gurpurab'), (select id from public.occasion_categories where slug = 'sikh'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'nagar-kirtan'), (select id from public.occasion_categories where slug = 'sikh'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'akhand-path'), (select id from public.occasion_categories where slug = 'sikh'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'anand-karaj'), (select id from public.occasion_categories where slug = 'sikh'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mahavir-jayanti'), (select id from public.occasion_categories where slug = 'jain'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'paryushan'), (select id from public.occasion_categories where slug = 'jain'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'samvatsari'), (select id from public.occasion_categories where slug = 'jain'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'jain-diksha'), (select id from public.occasion_categories where slug = 'jain'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'buddha-purnima'), (select id from public.occasion_categories where slug = 'buddhist'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'vesak'), (select id from public.occasion_categories where slug = 'buddhist'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'buddhist-ceremonies'), (select id from public.occasion_categories where slug = 'buddhist'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'new-years-eve'), (select id from public.occasion_categories where slug = 'international'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'halloween'), (select id from public.occasion_categories where slug = 'international'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'thanksgiving'), (select id from public.occasion_categories where slug = 'international'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'hanukkah'), (select id from public.occasion_categories where slug = 'international'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'lunar-new-year'), (select id from public.occasion_categories where slug = 'international'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'mothers-day'), (select id from public.occasion_categories where slug = 'international'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'fathers-day'), (select id from public.occasion_categories where slug = 'international'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'international-womens-day'), (select id from public.occasion_categories where slug = 'international'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'pride-celebrations'), (select id from public.occasion_categories where slug = 'international'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'retirement'), (select id from public.occasion_categories where slug = 'personal'), 1) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'farewell'), (select id from public.occasion_categories where slug = 'personal'), 2) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'welcome-home'), (select id from public.occasion_categories where slug = 'personal'), 3) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'achievement-celebration'), (select id from public.occasion_categories where slug = 'personal'), 4) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'award-celebration'), (select id from public.occasion_categories where slug = 'personal'), 5) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'surprise-party'), (select id from public.occasion_categories where slug = 'personal'), 6) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'memorial-gathering'), (select id from public.occasion_categories where slug = 'personal'), 7) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'celebration-of-life'), (select id from public.occasion_categories where slug = 'personal'), 8) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'community-gathering'), (select id from public.occasion_categories where slug = 'personal'), 9) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'charity-event'), (select id from public.occasion_categories where slug = 'personal'), 10) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'fundraising-event'), (select id from public.occasion_categories where slug = 'personal'), 11) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'cultural-programme'), (select id from public.occasion_categories where slug = 'personal'), 12) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'art-exhibition'), (select id from public.occasion_categories where slug = 'personal'), 13) on conflict do nothing;
insert into public.occasion_category_links (occasion_id, category_id, sort) values ((select id from public.occasions where slug = 'music-concert'), (select id from public.occasion_categories where slug = 'personal'), 14) on conflict do nothing;
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'save-the-date'), 1);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'roka'), 2);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'engagement-sagai'), 3);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'tilak'), 4);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'haldi'), 5);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'mehendi'), 6);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'sangeet'), 7);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'mandap-ceremony'), 8);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'baraat'), 9);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'wedding-ceremony'), 10);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'pheras'), 11);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'nikah'), 12);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'anand-karaj'), 13);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'church-wedding'), 14);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'reception'), 15);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'vidaai'), 16);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'wedding-after-party'), 17);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'bridal-shower'), 18);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'bachelor-party'), 19);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'bachelorette-party'), 20);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'rehearsal-dinner'), 21);
insert into public.occasion_functions (parent_occasion_id, function_occasion_id, sort) values ((select id from public.occasions where slug = 'wedding-celebration'), (select id from public.occasions where slug = 'vow-renewal'), 22);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('maithil', 'Maithil', 'regional', null, array['Maithili']::text[], 1);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('marathi', 'Marathi', 'regional', null, array['Marathi']::text[], 2);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('punjabi', 'Punjabi', 'regional', null, array['Punjabi']::text[], 3);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('bengali', 'Bengali', 'regional', null, array['Bengali']::text[], 4);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('gujarati', 'Gujarati', 'regional', null, array['Gujarati']::text[], 5);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('rajasthani', 'Rajasthani', 'regional', null, array['Rajasthani','Hindi']::text[], 6);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('south-indian', 'South Indian', 'regional', null, '{}', 7);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('tamil', 'Tamil', 'regional', (select id from public.traditions where slug = 'south-indian'), array['Tamil']::text[], 8);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('telugu', 'Telugu', 'regional', (select id from public.traditions where slug = 'south-indian'), array['Telugu']::text[], 9);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('kannada', 'Kannada', 'regional', (select id from public.traditions where slug = 'south-indian'), array['Kannada']::text[], 10);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('malayalam', 'Malayalam', 'regional', (select id from public.traditions where slug = 'south-indian'), array['Malayalam']::text[], 11);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('kashmiri', 'Kashmiri', 'regional', null, array['Kashmiri']::text[], 12);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('assamese', 'Assamese', 'regional', null, array['Assamese']::text[], 13);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('odia', 'Odia', 'regional', null, array['Odia']::text[], 14);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('awadhi', 'Awadhi', 'regional', null, array['Awadhi','Hindi']::text[], 15);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('bhojpuri', 'Bhojpuri', 'regional', null, array['Bhojpuri','Hindi']::text[], 16);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('muslim', 'Muslim', 'religious', null, '{}', 17);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('sikh', 'Sikh', 'religious', null, '{}', 18);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('christian', 'Christian', 'religious', null, '{}', 19);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('jain', 'Jain', 'religious', null, '{}', 20);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('buddhist', 'Buddhist', 'religious', null, '{}', 21);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('interfaith', 'Interfaith', 'other', null, '{}', 22);
insert into public.traditions (slug, name, group_name, parent_id, languages, sort) values ('international-western', 'International / Western', 'other', null, array['English']::text[], 23);
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'nikah'), (select id from public.traditions where slug = 'muslim'), 'confirmed');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'anand-karaj'), (select id from public.traditions where slug = 'sikh'), 'confirmed');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'church-wedding'), (select id from public.traditions where slug = 'christian'), 'confirmed');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'walima'), (select id from public.traditions where slug = 'muslim'), 'confirmed');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'maithil'), 'needs_review');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'gujarati'), 'needs_review');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'rajasthani'), 'needs_review');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'awadhi'), 'needs_review');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'bhojpuri'), 'needs_review');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'punjabi'), 'needs_review');
insert into public.occasion_traditions (occasion_id, tradition_id, status) values ((select id from public.occasions where slug = 'pheras'), (select id from public.traditions where slug = 'jain'), 'needs_review');
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'mehendi'), 'Mehndi') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'mehendi'), 'Mehandi') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'sangeet'), 'Sangeeth') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'haldi'), 'Haldi Ceremony') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'baraat'), 'Barat') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'vidaai'), 'Vidai') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'vidaai'), 'Bidaai') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'pheras'), 'Phere') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'pheras'), 'Saat Phere') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'roka'), 'Rokka') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'sagai'), 'Sagaai') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'tilak'), 'Tilak Ceremony') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'griha-pravesh'), 'Grih Pravesh') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'griha-pravesh'), 'Graha Pravesh') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'griha-pravesh'), 'Gruhapravesam') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'griha-pravesh'), 'Housewarming') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'naamkaran'), 'Namkaran') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'naamkaran'), 'Namakarana') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'annaprashan'), 'Annaprashana') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'annaprashan'), 'Mukhe Bhaat') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'annaprashan'), 'Choroonu') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'mundan'), 'Chudakarana') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'godh-bharai'), 'Godbharai') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'ganesh-chaturthi'), 'Ganeshotsav') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'ganesh-chaturthi'), 'Vinayaka Chaturthi') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'diwali'), 'Deepavali') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'navratri'), 'Navaratri') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'dussehra'), 'Vijayadashami') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'dussehra'), 'Dasara') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'janmashtami'), 'Krishna Janmashtami') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'janmashtami'), 'Gokulashtami') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'mahashivratri'), 'Maha Shivaratri') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'baisakhi'), 'Vaisakhi') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'raksha-bandhan'), 'Rakhi') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'chhath-puja'), 'Chhath') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'durga-puja'), 'Durga Pujo') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'eid-al-fitr'), 'Eid ul-Fitr') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'eid-al-fitr'), 'Meethi Eid') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'eid-al-adha'), 'Eid ul-Adha') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'eid-al-adha'), 'Bakrid') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'gurpurab'), 'Gurpurb') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'gurpurab'), 'Guru Nanak Jayanti') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'vesak'), 'Vesakha') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'buddha-purnima'), 'Buddha Jayanti') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'satyanarayan-katha'), 'Satyanarayan Puja') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'satyanarayan-puja'), 'Satyanarayan Katha') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'grah-shanti'), 'Griha Shanti') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'grah-shanti'), 'Graha Shanti') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'griha-shanti'), 'Grah Shanti') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'griha-shanti'), 'Graha Shanti') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'kitty-party'), 'Kitty') on conflict do nothing;
insert into public.occasion_aliases (occasion_id, alias) values ((select id from public.occasions where slug = 'new-years-eve'), 'New Year Party') on conflict do nothing;
insert into public.template_occasions (template_id, occasion_id) values ('royal-burgundy-wedding-001', (select id from public.occasions where slug = 'wedding-celebration'));
