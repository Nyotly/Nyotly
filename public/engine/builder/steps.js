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
    { id: 'couple', title: 'Couple Details', help: 'First tell us who is making the card, then the names and the wedding date. You can change anything later.', items: ['cover.hostSide', 'cover.partnerA', 'cover.partnerB', 'cover.date', 'cover.time', 'cover.city', 'cover.heading', 'cover.hashtag'] },
    { id: 'family', title: 'Family Details', help: 'Who is inviting? Fill in your own side first. Everything here is optional.', items: ['invite.hosts', 'invite.request', 'family.brideShow', 'family.brideTitle', 'family.brideFamily', 'family.bridePhoto', 'family.groomShow', 'family.groomTitle', 'family.groomFamily', 'family.groomPhoto', 'family.members', 'family.message', 'roots'] },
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
// The rest of the celebrations ask for the same things in their own words: [first step, its help, programme, its help, venue help, words help].
const COVER = ['cover.partnerA', 'cover.partnerB', 'cover.subtitle', 'cover.date', 'cover.time', 'cover.city', 'cover.heading', 'cover.hashtag', 'invite.hosts'];
const WORDS = {
  engagement: ['Names & Date', 'The names on the invitation, who is inviting, and the date.', 'Programme', 'Ring ceremony, games, dinner… add each part of the celebration.', 'Where you are celebrating.', 'A few warm words for your guests.'],
  anniversary: ['Names & Date', 'Who is celebrating, how many years, and the date.', 'Evening Programme', 'Welcome, a toast, a few songs, dinner… add each part of the evening.', 'Where you are celebrating.', 'Say what these years have meant, and what guests should know.'],
  parties: ['Party Details', 'Name the party or the host, and the date. You can change anything later.', 'Party Plan', 'Music, games, food, the last song… add each part of the party.', 'Where the party is.', 'Tell guests what kind of party it is and what to bring.'],
  education: ['School & Event', 'The school or event name, the line below it, and the date.', 'Programme', 'Gates open, assembly, performances, prizes… add each part of the day.', 'The hall, ground or campus, and which gate to use.', 'What parents and students should know before they come.'],
  corporate: ['Company & Event', 'The company or event name, the line below it, and the date.', 'Agenda', 'Registration, keynote, sessions, networking… add each part of the event.', 'The venue, the hall and how to enter.', 'Why the event matters, and what attendees should know.'],
  entertainment: ['Show Details', 'The name of the show or exhibition, the artist or host, and the date.', 'Running Order', 'Doors, opening act, main show, interval… add each part.', 'The hall or gallery, and which entrance to use.', 'What the audience is coming to see.'],
  achievements: ['Achiever Details', 'Whose success is it, what did they achieve, and when are you celebrating?', 'Programme', 'Welcome, a few words, dinner… add each part of the celebration.', 'Where you are celebrating.', 'Say how they got here, and thank those who helped.'],
  community: ['Event Details', 'The event or organisation, the line below it, and the date.', 'Plan for the Day', 'Registration, activities, thanks… add each part of the day.', 'Where people should come.', 'Why it matters, who can join and what to bring.'],
  seasonal: ['Occasion Details', 'The names on the invitation, the line below them, and the date.', 'Programme', 'Add each part of the celebration.', 'Where you are gathering.', 'A few words for the people you are inviting.'],
  personal: ['Occasion Details', 'The name on the invitation, the line below it, and the date.', 'Programme', 'Add each part of the gathering.', 'Where you are gathering.', 'Your invitation in your own words.'],
  festivals: ['Festival Details', 'Who is inviting, the line below the name, and the date.', 'Programme', 'Puja, music, games, food… add each part of the celebration.', 'Where you are celebrating.', 'Your greeting, and anything guests should know.'],
  memorial: ['Name & Date', 'The name of the person you are remembering, and the date of the prayer.', 'Order of the Day', 'Prayer, tributes, meal… add each part.', 'Where the family will be.', 'A few words from the family.']
};
for (const [k, [first, help, plan, planHelp, where, words]] of Object.entries(WORDS)) BUILDERS[k] = [
  { id: 'details', title: first, help, items: COVER }, { id: 'programme', title: plan, help: planHelp, items: ['events.items'] },
  { id: 'venue', title: 'Venue', help: `${where} A Google Maps link gives guests one-tap directions.`, items: ['venue.locations', 'venue.parking', 'venue.transport', 'venue.note'] },
  { id: 'message', title: 'Invitation Message', help: words, items: ['invite.blessing', 'cover.message', 'invite.request', 'invite.message', 'closing.message', 'info'] },
  { id: 'photos', title: 'Photos', help: 'Add a few photos (optional). They are resized on your phone, and location data is removed.', items: ['gallery'] }, parts, music, rsvp, review];
// occasion keys that share a builder
const ALIAS = { 'baby-shower': 'baby', naming: 'baby' };

/** Resolve the steps for a design: keep only items its schema has; drop empty steps. */
export function stepsFor(config) {
  const defs = (/^memorial-/.test(config.id || '') && BUILDERS.memorial) || BUILDERS[config.occasion] || BUILDERS[ALIAS[config.occasion]] || BUILDERS.personal;
  const secs = Object.fromEntries(config.schema.sections.map(s => [s.key, s]));
  const steps = defs.map(st => {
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
  // “More Details” opens every part of the page, so whatever no other step asks for is checked there
  const pt = steps.flatMap(st => st.items || []).find(it => it.kind === 'parts');
  if (pt) { const own = new Set(steps.flatMap(pathsOf)); pt.rest = config.schema.sections.filter(s => !s.internal && !s.optional && !own.has(s.key + '.')).flatMap(s => s.fields.map(f => `${s.key}.${f.key}`)).filter(p => !own.has(p)); }
  return steps;
}

/** Paths a step owns (for step-level validation). */
export function pathsOf(step) {
  return step.items ? step.items.flatMap(it => it.kind === 'parts' ? [...it.keys.map(k => k + '.'), ...(it.rest || [])] : it.kind === 'section' ? it.sec.key + '.' : `${it.sec.key}.${it.f.key}`) : [];
}
