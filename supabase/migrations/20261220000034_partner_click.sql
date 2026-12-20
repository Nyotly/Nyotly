-- Brand collaboration: allow one more browser analytics event, partner_click (which partner, which placement; nothing personal).
-- Widens the allowed list only; no rows change. Run BEFORE deploying the Worker that accepts the event
-- (a batch holding an event the constraint rejects would be dropped as a whole).
alter table public.analytics_events drop constraint if exists analytics_events_event_check;
alter table public.analytics_events add constraint analytics_events_event_check check (event in ('page_view','page_leave','search','design_preview','favourite','create_click','design_select',
  'personalise_start','builder_preview','checkout_start','payment_success','payment_failed','rsvp_submit','web_vitals','article_scroll','article_cta','partner_click'));
