import { design } from '../../kit.js';
// Channel partner meet: two gears and a gap. The guest slides the third one in, the teeth meet and everything turns (own.js). Company and people are invented.
// Artwork: lit gears, spanner and fists made by scripts/art/lit/garari.py, with the owner's painted signpost and lunch. Demo date: Thursday, 19 August 2027.
export const config = design({
  id: 'channel-partner-meet-001', name: 'In Gear', occasion: 'corporate', for: ['channel-partner-meet'], titleSuffix: 'Channel partner meet invitation',
  words: { name: 'Meet or company name', sub: 'Company or theme below the name', date: 'Meet date', time: 'Start time' },
  card: { opens: 'Set the last gear', style: 'Modern', palette: 'light',
    summary: 'A channel partner meet invitation: two gears and a gap between them. Your guest slides the third one into place, the teeth meet, everything turns and the name comes up.',
    features: ['A gear to set in place', 'A gear train that turns', 'An invitation in two halves', 'Days on a turning wheel', 'Coffee, signpost, papers and lunch', 'Photos that close like a clasp', 'Two people on one bicycle', 'Hexagon nuts for your notes', 'A spanner engraved with the guest’s name', 'A fist bump to finish'] },
  fonts: ['Bricolage Grotesque:wght@600;700;800', 'Figtree:wght@400;600;700'],
  palette: { shell: '#FFF3EB', indigo: '#2C2A7C', peach: '#FFD9C4', coral: '#EE8259', lilac: '#8E8AE6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T07:18:00Z',
  opening: { kicker: 'One part is missing', sayKick: 'You are invited to', prompt: 'Slide the gear into the gap', label: 'Invitation: channel partner meet' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We sit down in', events: 'How the day runs', venue: 'Where we meet', info: 'Good to know', rsvp: 'Shall we expect you?', closing: 'Better together' },
  demo: {
    cover: { partnerA: 'Partner Connect 2027', subtitle: 'Nilavu Cloud Systems (demo)', heading: 'Channel partner meet', message: 'You know the customers. We know the product. One day in the same room to plan the next year together.', date: '2027-08-19', time: '10:00', city: 'Chennai, Tamil Nadu' },
    invite: { greeting: 'Dear partner', hosts: 'Revathi Subramanian & the partner team', request: 'invite you to a working day called', message: 'We will share the product plan early, listen to what slowed you down this year, and agree on what each side will do about it.' },
    events: [['Coffee & hellos', '10:00', '10:30', 'Filter coffee, name badges and a seat with your region.'], ['What is coming next', '10:30', '12:00', 'The product plan for the year, with time for hard questions.'], ['One-to-one tables', '12:00', '13:15', 'Fifteen minutes each with pricing, support and marketing.'], ['Lunch & joint plans', '13:15', '16:00', 'Lunch first. Then every region writes its plan and shares it.']],
    venue: ['The Banyan Room (demo)', 'Old Mahabalipuram Road, Chennai, Tamil Nadu', 'Second floor, above the library (demo)'],
    info: [['clock', 'Your slots', 'Pick your one-to-one times when you reply.'], ['essentials', 'Bring', 'Your open deals and one honest complaint.'], ['food', 'Lunch', 'South Indian meals, vegetarian and non-vegetarian.'], ['parking', 'Parking', 'Free in the basement. Show this page.']],
    rsvp: 'Tell us who is coming from your firm, so we can book the right tables.', deadline: '2027-08-09', closing: ['Better together', 'Thank you for building this with us. See you over coffee.', 'The Nilavu partner team']
  }
});
config.demo.gallery = { show: true, title: 'Both sides of the table', items: [{ photo: 'asset:revathi', caption: 'Revathi, reads your e-mails twice' }, { photo: 'asset:faisal', caption: 'Faisal, partner since the first invoice' }] };
config.assets = {
  revathi: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman smiling' },
  faisal: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
