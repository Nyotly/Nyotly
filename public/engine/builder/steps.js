// NYOTLY Guided Builder — step definitions per occasion.
// A step lists what it asks for:  'section.field'  (one field)  ·  'section.*'  (every field of a section)  ·  'section'  (the
// section's on/off switch + all its fields). Only items the chosen design actually has are shown; a step with nothing
// left is skipped. Adding an occasion = adding an entry here (no changes to the builder itself).
//
// Copy (titles, help) is written per occasion so guests' hosts are only asked what makes sense for their celebration.

const music = { id: 'experience', title: 'Music & Experience', help: 'Choose the music guests can play. It never starts on its own — guests tap to play.', items: ['music.*', 'countdown.style', 'events.timer'] };
const parts = { id: 'parts', title: 'More Details', help: 'Add what your guests will ask about, and take out what you do not need. Nothing here is compulsory.', parts: true };
const rsvp = { id: 'rsvp', title: 'RSVP', help: 'Let guests reply in seconds. Only you see their responses.', items: ['rsvp'] };
const review = { id: 'review', title: 'Final Review', review: true };

export const BUILDERS = {
  wedding: [
    { id: 'couple', title: 'Couple Details', help: 'Start with your names and the wedding date. You can change anything later.', items: ['cover.partnerA', 'cover.partnerB', 'cover.date', 'cover.time', 'cover.city', 'cover.heading', 'cover.hashtag'] },
    { id: 'family', title: 'Family Details', help: 'Who is inviting? Both families can be named — everything here is optional.', items: ['invite.hosts', 'invite.request', 'family.brideTitle', 'family.brideFamily', 'family.groomTitle', 'family.groomFamily', 'family.members', 'family.message', 'roots'] },
    { id: 'events', title: 'Event Schedule', help: 'Add each ceremony — Haldi, Mehendi, Vivah, Reception… Use the arrows to reorder.', items: ['events.items'] },
    { id: 'venue', title: 'Venue & Directions', help: 'Add one venue, or a separate one for each ceremony. A Google Maps link gives guests one-tap directions.', items: ['venue.locations', 'venue.parking', 'venue.transport', 'venue.note'] },
    { id: 'photos', title: 'Photos & Gallery', help: 'Add your photos. They are resized on your phone before upload, and location data is removed.', items: ['couple.photoA', 'couple.photoB', 'gallery'] },
    { id: 'message', title: 'Invitation Message', help: 'A few warm words for your guests. Optional details can be added below.', items: ['cover.message', 'invite.blessing', 'invite.message', 'closing.message', 'info'] },
    parts, music, rsvp, review
  ],
  birthday: [
    { id: 'celebrant', title: 'Celebrant Details', help: 'Who are we celebrating, and when?', items: ['cover.partnerA', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'cover.heading'] },
    { id: 'programme', title: 'Party Programme', help: 'Welcome drinks, cake cutting, dinner… add each part of the party.', items: ['events.items'] },
    { id: 'venue', title: 'Venue', help: 'Where is the party? A Google Maps link gives guests one-tap directions.', items: ['venue.locations', 'venue.parking', 'venue.note'] },
    { id: 'message', title: 'Invitation Message', help: 'Who is hosting, and what would you like to tell your guests?', items: ['invite.hosts', 'cover.message', 'invite.message', 'closing.message', 'info'] },
    { id: 'photos', title: 'Photos & Gallery', help: 'Add a few favourite photos (optional).', items: ['gallery'] },
    parts, music, rsvp, review
  ],
  housewarming: [
    { id: 'family', title: 'Family & New Home', help: 'Your family name and the Griha Pravesh date and muhurat.', items: ['cover.partnerA', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'invite.hosts', 'family'] },
    { id: 'programme', title: 'Griha Pravesh Programme', help: 'Ganesh puja, havan, lunch… add each part of the day.', items: ['events.items'] },
    { id: 'venue', title: 'New Home Address', help: 'The address of your new home, with a map link and parking details.', items: ['venue.locations', 'venue.parking', 'venue.note'] },
    { id: 'message', title: 'Invitation Message', help: 'A blessing and a few words for your guests.', items: ['invite.blessing', 'cover.message', 'invite.message', 'closing.message', 'info'] },
    { id: 'photos', title: 'Photos', help: 'Share photos of your new home (optional).', items: ['gallery'] },
    parts, music, rsvp, review
  ],
  puja: [
    { id: 'ceremony', title: 'Ceremony Details', help: 'The puja or occasion, the hosts, and the date and muhurat.', items: ['cover.partnerA', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'invite.blessing', 'invite.hosts'] },
    { id: 'programme', title: 'Programme', help: 'Add each part of the ceremony — sankalp, path, aarti, prasad…', items: ['events.items'] },
    { id: 'venue', title: 'Venue', help: 'Where the puja will be held.', items: ['venue.locations', 'venue.parking', 'venue.note'] },
    { id: 'message', title: 'Invitation Message', help: 'Your invitation in your own words.', items: ['cover.message', 'invite.message', 'closing.message', 'info'] },
    parts, music, rsvp, review
  ],
  baby: [
    { id: 'child', title: 'Child & Celebration', help: 'The little one’s name, the celebration and the date.', items: ['cover.partnerA', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'invite.hosts'] },
    { id: 'programme', title: 'Programme', help: 'Add each part of the celebration.', items: ['events.items'] },
    { id: 'venue', title: 'Venue', help: 'Where the celebration will be held.', items: ['venue.locations', 'venue.parking', 'venue.note'] },
    { id: 'message', title: 'Family Message', help: 'A message from the family.', items: ['cover.message', 'invite.message', 'closing.message', 'info'] },
    { id: 'photos', title: 'Photos', help: 'Add a few photos (optional).', items: ['gallery'] },
    parts, music, rsvp, review
  ],
  christmas: [
    { id: 'gathering', title: 'Gathering Details', help: 'Name the celebration — Christmas Eve dinner, Christmas Day lunch, a carol evening — the hosts and the date.', items: ['cover.partnerA', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'cover.heading', 'invite.hosts'] },
    { id: 'programme', title: 'Evening Programme', help: 'Carols, dinner, gifts by the tree… add each part of the celebration.', items: ['events.items'] },
    { id: 'venue', title: 'Venue', help: 'Where you are celebrating. A Google Maps link gives guests one-tap directions.', items: ['venue.locations', 'venue.parking', 'venue.note'] },
    { id: 'message', title: 'Invitation Message', help: 'A few warm words for your guests, and anything they should know — dress code, a gift exchange.', items: ['cover.message', 'invite.message', 'closing.message', 'info'] },
    parts, music, rsvp, review
  ],
  'new-years-eve': [
    { id: 'party', title: 'Party Details', help: 'Name the party — a gala, a rooftop party, dinner with friends — the hosts and the date.', items: ['cover.partnerA', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'cover.heading', 'invite.hosts'] },
    { id: 'programme', title: 'Night Programme', help: 'Cocktails, dinner, the countdown, the after-party… add each part of the night.', items: ['events.items'] },
    { id: 'venue', title: 'Venue', help: 'Where the party is. A Google Maps link gives guests one-tap directions.', items: ['venue.locations', 'venue.parking', 'venue.note'] },
    { id: 'message', title: 'Invitation Message', help: 'What guests should know — dress code, valet, getting home after midnight.', items: ['cover.message', 'invite.message', 'closing.message', 'info'] },
    parts, music, rsvp, review
  ]
};
// occasion keys that share a builder
const ALIAS = { engagement: 'wedding', anniversary: 'wedding', 'baby-shower': 'baby', naming: 'baby', festivals: 'puja' };

/** Resolve the steps for a design: keep only items its schema has; drop empty steps. */
export function stepsFor(config) {
  const defs = BUILDERS[config.occasion] || BUILDERS[ALIAS[config.occasion]] || BUILDERS.wedding;
  const secs = Object.fromEntries(config.schema.sections.map(s => [s.key, s]));
  return defs.map(st => {
    if (st.review) return st;
    if (st.parts) return config.schema.sections.some(s => s.optional) ? { ...st, items: [{ kind: 'parts', keys: config.schema.sections.filter(s => s.optional).map(s => s.key) }] } : null;
    const items = [];
    for (const it of st.items) {
      const [sk, fk] = it.split('.'); const sec = secs[sk]; if (!sec) continue;
      if (!fk) items.push({ kind: 'section', sec });
      else if (fk === '*') sec.fields.filter(f => f.type !== 'id').forEach(f => items.push({ kind: 'field', sec, f }));
      else { const f = sec.fields.find(x => x.key === fk); if (f) items.push({ kind: 'field', sec, f }); }
    }
    return items.length ? { ...st, items } : null;
  }).filter(Boolean);
}

/** Paths a step owns (for step-level validation). */
export function pathsOf(step) {
  return step.items ? step.items.flatMap(it => it.kind === 'parts' ? it.keys.map(k => k + '.') : it.kind === 'section' ? it.sec.key + '.' : `${it.sec.key}.${it.f.key}`) : [];
}
