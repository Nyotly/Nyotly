// NYOTLY Wedding Content Library — the permanent, design-independent definition of a wedding invitation.
//
// Every wedding design builds its schema from this file:  weddingSchema({ defaults, only })
//  · Section keys and field keys never change once published (existing invitations depend on them).
//  · New fields are always optional, so old content stays valid.
//  · Designs choose which sections to show and their default headings; they never redefine fields.
// Shared by the browser editor, the renderers and the Worker (server-side validation).
import { DETAIL_SECTIONS, PAGE_SECTION } from './details.js';
import { eventDesignFields, eventLayoutFields, countdownStyle, ICON_OPTIONS } from '../fields.js';

export const LIBRARY_VERSION = 1;

const t = (key, label, max, extra = {}) => ({ key, label, type: 'text', max, ...extra });
const ta = (key, label, max, extra = {}) => ({ key, label, type: 'textarea', max, ...extra });
const g = (group, f) => ({ ...f, group });   // editor sub-heading

const SIDES = [['bride', 'Bride’s side'], ['groom', 'Groom’s side'], ['both', 'Both families']];
const HOSTS = [['bride', 'Bride’s side'], ['groom', 'Groom’s side'], ['both', 'Both together']],
  HOST_NOTES = { bride: 'Her family and her functions. Her name comes first.', groom: 'His family and his functions. His name comes first.', both: 'One card for both families and all the functions.' },
  EVENT_SIDES = [['both', 'Both families'], ['bride', 'Bride’s side only'], ['groom', 'Groom’s side only']];
const ENQUIRY_TOPICS = [['travel', 'Travel & transport'], ['stay', 'Stay & hotels'], ['venue', 'Venue & directions'], ['rsvp', 'RSVP'], ['other', 'Something else']];

/* Each entry: key, number (1–16), name (library name), label (editor tab), description, fields. */
export const WEDDING_SECTIONS = [
  { n: 1, key: 'invite', name: 'The Royal Invitation', label: 'Invitation card', toggleable: true,
    description: 'The formal invitation: blessing, traditional verse, hosts and a personal greeting.',
    fields: [
      t('greeting', 'Greeting', 80, { placeholder: 'Dear family & friends' }),
      t('blessing', 'Blessing', 80, { placeholder: '॥ श्री गणेशाय नमः ॥' }),
      ta('verse', 'Traditional verse (optional)', 300),
      t('hosts', 'Hosts / invited by', 140, { placeholder: 'Mr. & Mrs. Sharma' }),
      ta('request', 'Request line', 240),
      t('connector', 'Word between the names', 12, { default: 'weds' }),
      ta('message', 'Invitation message', 400)
    ] },
  { n: 2, key: 'cover', name: 'The Wedding Announcement', label: 'Main details',
    description: 'Couple names, date, time, place, family line and hashtag — the first thing guests see.',
    fields: [
      { key: 'hostSide', label: 'Who is creating this card?', type: 'select', look: 'cards', default: 'both', options: HOSTS, notes: HOST_NOTES, help: 'You can change this at any time. Nothing you have typed is lost.' },
      t('partnerA', 'Bride’s name', 30, { required: true, placeholder: 'e.g. Janaki' }),
      t('partnerB', 'Groom’s name', 30, { required: true, placeholder: 'e.g. Amit' }),
      t('heading', 'Line above the names', 80, { default: 'Together with their families' }),
      ta('message', 'Invitation message', 300),
      { key: 'date', label: 'Wedding date', type: 'date', required: true },
      { key: 'time', label: 'Wedding time', type: 'time', required: true },
      t('city', 'City / location', 80),
      t('familyLine', 'Family names (optional)', 160, { placeholder: 'Son of … · Daughter of …' }),
      t('hashtag', 'Wedding hashtag (optional)', 40, { placeholder: '#AmitWedsJanaki' })
    ] },
  { n: 3, key: 'story', name: 'Our Story', label: 'Our story', toggleable: true,
    description: 'How it began — first meeting, milestones, proposal and engagement.',
    fields: [
      t('title', 'Heading', 60, { default: 'Our Story' }),
      ta('intro', 'Introduction', 400),
      ta('firstMet', 'How we met', 600),
      ta('firstImpression', 'First impressions', 400),
      { key: 'milestones', label: 'Milestones', type: 'list', maxItems: 10, itemLabel: 'Milestone', itemFields: [
        t('title', 'Title', 60, { required: true, placeholder: 'e.g. Our first trip' }), t('when', 'When', 40, { placeholder: 'e.g. Spring 2022' }), ta('text', 'Story', 400), { key: 'photo', label: 'Photo', type: 'image' }] },
      ta('proposal', 'The proposal', 600),
      ta('engagement', 'The engagement', 400),
      { key: 'video', label: 'Video link (optional)', type: 'link', placeholder: 'https://youtu.be/…' },
      ta('coupleMessage', 'A message from us', 400)
    ] },
  { n: 4, key: 'roots', name: 'Our Roots', label: 'Our roots', toggleable: true,
    description: 'Ancestral places, gotra and family heritage for each side.',
    fields: [
      t('title', 'Heading', 60, { default: 'Our Roots' }),
      ta('intro', 'Introduction', 400),
      { key: 'sides', label: 'Families', type: 'list', maxItems: 4, itemLabel: 'Family', itemFields: [
        t('label', 'Family', 60, { required: true, placeholder: 'e.g. The Mishra family (bride)' }),
        t('village', 'Ancestral village', 60), t('hometown', 'Hometown', 60), t('district', 'District', 60), t('state', 'State', 60), t('country', 'Country', 60),
        t('gotra', 'Gotra', 40), t('matrigotra', 'Matrigotra', 40), t('mool', 'Mool', 40), ta('heritage', 'Heritage & family history', 600)] },
      { key: 'traditions', label: 'Cultural traditions', type: 'list', maxItems: 8, itemLabel: 'Tradition', itemFields: [t('title', 'Tradition', 60, { required: true }), ta('text', 'What it means', 400)] }
    ] },
  { n: 5, key: 'couple', name: 'Meet the Bride & Groom', label: 'Bride & groom', toggleable: true,
    description: 'Portraits and profiles of the couple.',
    fields: [
      t('title', 'Heading', 60, { default: 'Meet the Bride & Groom' }),
      g('The bride', { key: 'photoA', label: 'Portrait', type: 'image' }), g('The bride', t('nameA', 'Full name', 60)), g('The bride', ta('bioA', 'Introduction', 300)),
      g('The bride', t('eduA', 'Education', 100)), g('The bride', t('workA', 'Profession', 100)), g('The bride', t('hobbiesA', 'Hobbies & interests', 140)),
      g('The bride', t('langsA', 'Languages', 100)), g('The bride', ta('messageA', 'Personal message', 300)),
      g('The bride', t('nicknameA', 'Nickname (optional)', 40)), g('The bride', ta('rootsA', 'Roots: family, hometown, ancestral village (optional)', 400)),
      g('The bride', ta('journeyA', 'Journey: achievements & milestones (optional)', 400)), g('The bride', ta('worldA', 'World: passions, favourite things, personality (optional)', 400)),
      g('The bride', ta('secretsA', 'Little secrets: childhood memories, fun facts, dreams (optional)', 400)),
      g('The groom', { key: 'photoB', label: 'Portrait', type: 'image' }), g('The groom', t('nameB', 'Full name', 60)), g('The groom', ta('bioB', 'Introduction', 300)),
      g('The groom', t('eduB', 'Education', 100)), g('The groom', t('workB', 'Profession', 100)), g('The groom', t('hobbiesB', 'Hobbies & interests', 140)),
      g('The groom', t('langsB', 'Languages', 100)), g('The groom', ta('messageB', 'Personal message', 300)),
      g('The groom', t('nicknameB', 'Nickname (optional)', 40)), g('The groom', ta('rootsB', 'Roots: family, hometown, ancestral village (optional)', 400)),
      g('The groom', ta('journeyB', 'Journey: achievements & milestones (optional)', 400)), g('The groom', ta('worldB', 'World: passions, favourite things, personality (optional)', 400)),
      g('The groom', ta('secretsB', 'Little secrets: childhood memories, fun facts, dreams (optional)', 400)),
      g('Together', ta('story', 'Short story (optional — use “Our story” for the full version)', 1200)),
      g('Together', { key: 'littleThings', label: 'The little things that make us, us (optional)', type: 'list', maxItems: 10, itemLabel: 'Little thing', itemFields: [
        t('label', 'What', 40, { required: true, placeholder: 'e.g. Favourite food' }), t('a', 'The bride', 80), t('b', 'The groom', 80)] })
    ] },
  { n: 6, key: 'family', name: 'Our Families', label: 'Families', toggleable: true,
    description: 'Parents, grandparents, siblings, hosts and blessings.',
    fields: [
      t('blessing', 'Blessing (optional)', 80, { placeholder: '॥ श्री गणेशाय नमः ॥' }),
      t('title', 'Heading', 60, { default: 'With the blessings of' }),
      ta('intro', 'Family introduction', 400),
      { key: 'brideShow', label: 'Show the bride’s family on this card', type: 'toggle', default: true },
      t('brideTitle', 'Bride’s family heading', 60, { default: 'Bride’s family' }), ta('brideFamily', 'Bride’s family: names or a few lines', 300), { key: 'bridePhoto', label: 'Bride’s family photo (optional)', type: 'image' },
      { key: 'groomShow', label: 'Show the groom’s family on this card', type: 'toggle', default: true },
      t('groomTitle', 'Groom’s family heading', 60, { default: 'Groom’s family' }), ta('groomFamily', 'Groom’s family: names or a few lines', 300), { key: 'groomPhoto', label: 'Groom’s family photo (optional)', type: 'image' },
      { key: 'members', label: 'Family members (optional)', type: 'list', maxItems: 24, itemLabel: 'Member', itemFields: [
        { key: 'side', label: 'Side', type: 'select', default: 'bride', options: SIDES }, t('relation', 'Relation', 40, { placeholder: 'e.g. Grandmother' }),
        t('name', 'Name', 80, { required: true }), { key: 'photo', label: 'Photo', type: 'image' }] },
      t('hosts', 'Hosts', 160),
      ta('message', 'Family message', 300)
    ] },
  { n: 7, key: 'countdown', name: 'The Big Day Countdown', label: 'Countdown', toggleable: true,
    description: 'A live countdown to the wedding with add-to-calendar.',
    fields: [t('title', 'Heading', 60, { default: 'The celebration begins in' }), countdownStyle('classic')] },
  { n: 8, key: 'events', name: 'Wedding Celebrations', label: 'Functions', toggleable: true,
    description: 'Every function with its own date, time, venue, dress code, rituals and countdown.',
    fields: [
      t('title', 'Heading', 60, { default: 'The celebrations' }),
      ...eventLayoutFields('spotlight'),
      { key: 'items', label: 'Functions', type: 'list', maxItems: 16, itemLabel: 'Function', itemFields: [
        { key: 'id', label: 'ID', type: 'id' },
        t('name', 'Function name', 60, { required: true, placeholder: 'e.g. Haldi' }),
        { key: 'date', label: 'Date', type: 'date', required: true }, { key: 'start', label: 'Start time', type: 'time', required: true }, { key: 'end', label: 'End time (optional)', type: 'time' },
        { key: 'side', label: 'Whose function is it?', type: 'select', default: 'both', options: EVENT_SIDES }, t('venue', 'Venue: home, community hall, hotel… (optional)', 120, { placeholder: 'e.g. At our home' }), ta('address', 'Address (optional)', 250), ta('description', 'Description', 300), { key: 'photo', label: 'Photo (optional)', type: 'image' },
        ...eventDesignFields,
        ta('rituals', 'Rituals (optional)', 300), t('hosts', 'Hosted by (optional)', 120),
        t('coordinator', 'Coordinator (optional)', 60), { key: 'coordinatorPhone', label: 'Coordinator phone', type: 'phone' },
        ta('instructions', 'Instructions for guests', 300),
        { key: 'rsvp', label: 'Ask guests about this function in the RSVP', type: 'toggle', default: true }] }
    ] },
  { n: 9, key: 'venue', name: 'Wedding Venue & Directions', label: 'Venue', toggleable: true,
    description: 'Venue, map, directions, parking, transport, entrance and accessibility.',
    fields: [
      t('title', 'Heading', 60, { default: 'The venue' }),
      t('name', 'Venue name', 100), ta('address', 'Address', 250), t('landmark', 'Landmark', 120),
      { key: 'mapsUrl', label: 'Google Maps link', type: 'url', help: 'Open the place in Google Maps, tap Share, and paste the link here.' },
      { key: 'photo', label: 'Venue photo', type: 'image' },
      { key: 'showMap', label: 'Show a map', type: 'toggle', default: true },
      { key: 'locations', label: 'More venues (one tab each)', type: 'list', maxItems: 6, itemLabel: 'Venue', itemFields: [
        t('label', 'Tab name (e.g. Haldi, Wedding)', 30), t('name', 'Venue name', 100, { required: true }), ta('address', 'Address', 250), t('landmark', 'Landmark', 120), { key: 'mapsUrl', label: 'Google Maps link (optional)', type: 'url' }] },
      g('Getting there', ta('parking', 'Parking', 200)), g('Getting there', { key: 'valet', label: 'Valet parking available', type: 'toggle', default: false }),
      g('Getting there', ta('transport', 'Transport arranged for guests', 300)), g('Getting there', ta('publicTransport', 'Public transport', 200)),
      g('Getting there', ta('entrance', 'Guest entrance', 200)), g('Getting there', ta('accessibility', 'Accessibility', 200)),
      ta('note', 'Note for guests', 200)
    ] },
  { n: 10, key: 'stay', name: 'Guest Hospitality & Stay', label: 'Stay & travel', toggleable: true,
    description: 'Hotels, rooms, check-in times, pickups, shuttles and hospitality contacts.',
    fields: [
      t('title', 'Heading', 60, { default: 'Your stay' }),
      ta('intro', 'Introduction', 400),
      { key: 'hotels', label: 'Hotels', type: 'list', maxItems: 8, itemLabel: 'Hotel', itemFields: [
        t('name', 'Hotel name', 100, { required: true }), ta('address', 'Address', 250), { key: 'mapsUrl', label: 'Google Maps link', type: 'url' },
        { key: 'bookingUrl', label: 'Booking link (optional)', type: 'link' }, { key: 'phone', label: 'Phone', type: 'phone' },
        t('rooms', 'Room types', 120), { key: 'checkIn', label: 'Check-in', type: 'time' }, { key: 'checkOut', label: 'Check-out', type: 'time' }, ta('note', 'Note (e.g. rooms held under “Mishra–Iyer wedding”)', 200)] },
      ta('pickup', 'Airport / station pickup & drop', 400),
      { key: 'shuttles', label: 'Shuttles', type: 'list', maxItems: 8, itemLabel: 'Shuttle', itemFields: [t('route', 'Route', 100, { required: true }), t('times', 'Times', 100)] },
      { key: 'contacts', label: 'Hospitality contacts', type: 'list', maxItems: 4, itemLabel: 'Contact', itemFields: [t('name', 'Name', 60, { required: true }), t('role', 'Role', 60), { key: 'phone', label: 'Phone', type: 'phone', required: true }] }
    ] },
  { n: 11, key: 'info', name: 'Dress Code & Good to Know', label: 'Good to know', toggleable: true,
    description: 'Dress code, weather, food, children, photography, gifts, parking and etiquette.',
    fields: [
      t('title', 'Heading', 60, { default: 'Good to know' }),
      ta('intro', 'Introduction', 240),
      { key: 'items', label: 'Details', type: 'list', maxItems: 14, itemLabel: 'Detail', itemFields: [
        { key: 'icon', label: 'Icon', type: 'select', default: 'info', options: ICON_OPTIONS },
        t('title', 'Title', 40, { required: true, placeholder: 'e.g. Dress code' }), ta('text', 'Details', 300)] }
    ] },
  { n: 12, key: 'gallery', name: 'Our Memories', label: 'Memories', toggleable: true,
    description: 'Photo gallery with captions and albums, plus video links.',
    fields: [
      t('title', 'Heading', 60, { default: 'Our moments' }),
      { key: 'items', label: 'Photos', type: 'list', maxItems: 24, itemLabel: 'Photo', itemFields: [
        { key: 'photo', label: 'Photo', type: 'image', required: true }, t('caption', 'Caption', 80), t('album', 'Album (optional)', 40, { placeholder: 'e.g. Engagement' })] },
      { key: 'videos', label: 'Videos (links)', type: 'list', maxItems: 6, itemLabel: 'Video', itemFields: [t('title', 'Title', 60, { required: true }), { key: 'url', label: 'Link', type: 'link', required: true }] }
    ] },
  { n: 13, key: 'rsvp', name: 'RSVP & Guest Confirmation', label: 'RSVP', toggleable: true,
    description: 'Attendance, guest count, function-wise attendance, dietary, accessibility, stay and transport.',
    fields: [
      t('title', 'Heading', 60, { default: 'Kindly respond' }),
      ta('invite', 'Invitation message', 400, { help: 'Shown above the reply form, after each guest’s own name on their personal link. In Your invitations → Guests you can write a different message for any one guest.', placeholder: 'e.g. With joy in our hearts, we invite you to bless the couple.' }),
      ta('note', 'Note', 200),
      { key: 'deadline', label: 'Respond by (optional)', type: 'date' },
      { key: 'allowGuestCount', label: 'Ask how many guests are coming', type: 'toggle', default: true },
      { key: 'maxGuests', label: 'Maximum guests per reply', type: 'number', min: 1, max: 20, default: 5 },
      g('Extra questions', { key: 'askEvents', label: 'Ask which functions they will attend', type: 'toggle', default: false }),
      g('Extra questions', { key: 'askDiet', label: 'Ask about dietary needs & allergies', type: 'toggle', default: false }),
      g('Extra questions', { key: 'askAccessibility', label: 'Ask about accessibility needs', type: 'toggle', default: false }),
      g('Extra questions', { key: 'askStay', label: 'Ask if they need accommodation', type: 'toggle', default: false }),
      g('Extra questions', { key: 'askTransport', label: 'Ask if they need transport', type: 'toggle', default: false }),
      ta('confirmation', 'Thank-you message after replying', 200)
    ] },
  { n: 14, key: 'faq', name: 'Frequently Asked Questions', label: 'Questions & answers', toggleable: true,
    description: 'Searchable, grouped questions and answers for guests.',
    fields: [
      t('title', 'Heading', 60, { default: 'Questions & answers' }),
      { key: 'search', label: 'Show a search box', type: 'toggle', default: false },
      { key: 'items', label: 'Questions', type: 'list', maxItems: 24, itemLabel: 'Question', itemFields: [
        t('category', 'Category (optional)', 40, { placeholder: 'e.g. Travel' }), t('q', 'Question', 120, { required: true }), ta('a', 'Answer', 500)] }
    ] },
  { n: 15, key: 'contacts', name: 'Need Any Help?', label: 'Help & contacts', toggleable: true,
    description: 'Family, coordinator and hospitality contacts, plus a private enquiry form.',
    fields: [
      t('title', 'Heading', 60, { default: 'For any help' }),
      ta('intro', 'Introduction', 240),
      { key: 'items', label: 'People guests can contact', type: 'list', maxItems: 8, itemLabel: 'Contact', itemFields: [
        t('name', 'Name', 60, { required: true }), t('role', 'Relation / role', 60, { placeholder: 'e.g. Bride’s brother, Hospitality' }),
        { key: 'phone', label: 'Phone number', type: 'phone', required: true }, { key: 'whatsapp', label: 'Show a WhatsApp button', type: 'toggle', default: true }] },
      { key: 'enquiry', label: 'Let guests send you a private question', type: 'toggle', default: false }
    ] },
  { n: 16, key: 'closing', name: 'With Love & Blessings', label: 'Closing', toggleable: true,
    description: 'Thank-you, blessings, couple message, monogram and sharing.',
    fields: [
      t('title', 'Heading', 60, { default: 'We hope to see you there' }),
      ta('message', 'Thank-you message', 300),
      ta('blessings', 'Family blessings', 300),
      ta('coupleMessage', 'A message from the couple', 300),
      t('monogram', 'Monogram (optional)', 8, { placeholder: 'A & J' }),
      t('signature', 'Signed', 80),
      { key: 'share', label: 'Show share buttons', type: 'toggle', default: true }
    ] }
];

/** Extra, occasion-independent section kept for owners who want something not covered above. */
export const CUSTOM_SECTION = { key: 'custom', name: 'Your own sections', label: 'Your own sections', toggleable: true,
  description: 'Anything else — a poem, live stream, gift note…',
  fields: [{ key: 'items', label: 'Add anything else — a poem, travel plan, live stream, gift note…', type: 'list', maxItems: 8, itemLabel: 'Section', itemFields: [
    t('title', 'Heading', 80, { required: true }), ta('text', 'Text', 1500), { key: 'photo', label: 'Photo (optional)', type: 'image' },
    t('linkLabel', 'Button text (optional)', 40, { placeholder: 'e.g. Watch live' }), { key: 'linkUrl', label: 'Button link (optional)', type: 'link', placeholder: 'https://…' }] }] };

/** The default reading order for a wedding invitation (designs may reorder). */
export const WEDDING_ORDER = ['cover', 'invite', 'countdown', 'story', 'couple', 'roots', 'family', 'events', 'venue', 'stay', 'info', 'gallery', 'faq', 'contacts', 'custom', 'rsvp', 'closing'];

/**
 * Build a design's schema from the library. Every wedding design gets ALL sections (so switching design never
 * loses content); a design only decides defaults here and which sections it shows via config.sectionOrder.
 *   defaults: { 'events.title': 'Schedule of events', 'events.layout': 'timeline', 'countdown.style': 'flip', ... }
 */
export function weddingSchema({ defaults = {} } = {}) {
  const sections = [...WEDDING_SECTIONS, ...DETAIL_SECTIONS, CUSTOM_SECTION, PAGE_SECTION].map(s => ({
    key: s.key, label: s.label, toggleable: s.toggleable, library: 'wedding', n: s.n, ...(s.optional ? { optional: true } : {}), ...(s.internal ? { internal: true } : {}),
    fields: s.fields.map(f => { const d = defaults[`${s.key}.${f.key}`]; return d === undefined ? f : { ...f, default: d }; })
  }));
  return { library: 'wedding', libraryVersion: LIBRARY_VERSION, sections };
}
