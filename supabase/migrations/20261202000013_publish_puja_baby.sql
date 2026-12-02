-- Publish Diya Aarti (puja) and Moon Cradle (baby) — on the founder's instruction ("Make it live").
update public.templates set status = 'published' where id in ('diya-aarti-puja-001', 'moon-cradle-baby-001');
