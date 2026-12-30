import { design } from '../../kit.js';
// Client appreciation: a studio's table with eight sample cards in one tidy stack. The guest fans them out; every swatch is a house they worked on together (own.js). Company, people and venue are invented.
// Artwork: lit samples, samovar, santoor and door knobs made by scripts/art/lit/jalsa.py. Sample date: Friday, 3 December 2027.
export const config = design({
  id: 'client-appreciation-001', name: 'Tied in Copper', occasion: 'corporate', for: ['client-appreciation'], titleSuffix: 'Client appreciation invitation',
  words: { name: 'Evening or company name', sub: 'Company or line below the name', date: 'Evening date', time: 'Guests arrive at' },
  card: { opens: 'Fan out the samples', style: 'Luxury', palette: 'pastel',
    summary: 'A client appreciation invitation: eight sample cards in one tidy stack. Your guest fans them out across the table, and in between the colours is an evening of thanks.',
    features: ['Sample cards to fan out', 'A room that changes its wall colour', 'Your words on a drawing sheet', 'Days on a brass door number', 'Kahwa, a few words, santoor and a keepsake', 'Photos on a mood board', 'A pencil walk across the town plan', 'Door knobs for your notes', 'A paint colour named after the guest', 'Cushions to plump at the end'] },
  fonts: ['Gilda Display', 'Karla:wght@400;600;700'],
  palette: { mist: '#F0F4F7', blue: '#7F9BB1', slate: '#2F4A5F', copper: '#C27A4C', cotton: '#FBF7F1' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Eight samples, one table', sayKick: 'With our thanks, come to', prompt: 'Fan out the samples', label: 'Invitation: client appreciation evening' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The table is laid in', events: 'The evening', venue: 'Where we meet', info: 'A few notes', rsvp: 'May we expect you?', closing: 'Thank you, truly' },
  demo: {
    cover: { partnerA: 'An Evening of Thanks', subtitle: 'from Marwaha & Sethi Interiors', heading: 'For our clients', message: 'You trusted us with your homes and offices. Let us cook you dinner for once, with no drawings on the table.', date: '2027-12-03', time: '19:00', city: 'Chandigarh' },
    invite: { greeting: 'Dear client, dear friend', hosts: 'Harleen Marwaha & Rohan Sethi', request: 'would be delighted to have you at', message: 'This is not a presentation. There is good food, live santoor, and a chance to meet the other people whose homes we love.' },
    events: [['Welcome drinks', '19:00', '19:45', 'Kahwa, fresh juices and small plates on the terrace.'], ['A few words', '19:45', '20:00', 'Ten minutes, we promise. Only to say thank you.'], ['Santoor & dinner', '20:00', '22:00', 'A long table, a slow dinner and a santoor player by the window.'], ['Your keepsake', '22:00', '22:30', 'A small gift made in our workshop. Please do not leave without it.']],
    venue: ['The Glass Courtyard', 'Sector 9, Chandigarh', 'Behind the rose garden lane'],
    info: [['dress', 'Dress', 'Smart and comfortable. Carry a shawl for the terrace.'], ['diet', 'Food', 'Vegetarian and non-vegetarian. Tell us about any allergy.'], ['parking', 'Parking', 'Valet at the gate from 6:45 PM.'], ['kids', 'Family', 'Your partner and children are welcome too.']],
    rsvp: 'Tell us how many are coming, so we can lay the table.', deadline: '2027-11-24', closing: ['Thank you, truly', 'Good work needs good clients. We have been lucky with ours.', 'Harleen, Rohan & the studio']
  }
});
config.demo.gallery = { show: true, title: 'From the studio', items: [{ photo: 'asset:harleen', caption: 'Harleen, who remembers every door handle' }, { photo: 'asset:rohan', caption: 'Rohan, who will not talk about drawings tonight' }] };
config.assets = {
  harleen: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' },
  rohan: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man in a waistcoat' }
};
export default config;
