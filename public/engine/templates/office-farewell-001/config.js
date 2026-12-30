import { design } from '../../kit.js';
// Office farewell: a colleague's last afternoon. One drawer is still full; the guest pulls it open and an envelope from everybody comes up between the stapler, the mug and the cactus (own.js).
// Artwork: lit pieces made by scripts/art/lit/vida.py. Demo date: Friday 25 June 2027 (free choice; a last working day).
export const config = design({
  id: 'office-farewell-001', name: 'Last Box, Lots of Love', occasion: 'corporate', for: ['office-farewell'], titleSuffix: 'Office farewell invitation',
  words: { name: 'Name of the colleague', sub: 'Line below the name', date: 'Farewell date', time: 'Start time' },
  card: { opens: 'Open the last drawer', style: 'Playful', palette: 'light',
    summary: 'An office farewell invitation: one drawer is still full. Your guest pulls it open, and between the stapler, the good mug and the cactus there is an envelope from everybody.',
    features: ['One last drawer to open', 'A box that is going home', 'A big card from everyone', 'Days on a tear-off calendar', 'Kettle, sand timer and bun maska', 'Photos on the old office computer', 'An autorickshaw for two bus stops', 'Mugs for your notes', 'A card your guest can sign', 'One more round of tea'] },
  fonts: ['Shantell Sans:wght@500;600;700', 'Karla:wght@400;600;700'],
  palette: { teal: '#11696D', kraft: '#E3B27A', coral: '#E8674A', aqua: '#BFE5E0', white: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T09:00:00Z',
  opening: { kicker: 'One drawer is still full', sayKick: 'One more round of tea with', prompt: 'Pull the drawer open', label: 'Invitation to an office farewell' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Left on the calendar', events: 'The last afternoon', venue: 'Same floor as always', info: 'Before you come', rsvp: 'Will you be there to wave?' },
  demo: {
    cover: { partnerA: 'Nilofar Kazi', subtitle: 'leaves us after nine years at desk 14', heading: 'Office farewell', message: 'Nilofar taught most of us the filing system and all of us how to make proper tea. Come and say thank you.', date: '2027-06-25', time: '16:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear colleagues, past and present', hosts: 'The accounts team, Banyan & Reed (demo)', request: 'invite you to a small farewell for', message: 'Nilofar is starting her own bookkeeping practice in July. This is her last day at the desk by the window.' },
    events: [['Tea by the window', '16:30', '17:00', 'Nilofar makes the first round. After that it is our turn.'], ['Nine years, nine stories', '17:00', '18:00', 'Two minutes each. Embarrassing photographs are allowed.'], ['Bun maska and goodbyes', '18:00', '19:00', 'We walk her box down to the gate together.']],
    venue: ['Third floor, Banyan & Reed (demo)', 'Shivajinagar, Pune, Maharashtra', 'The desk by the big window (demo)'],
    info: [['etiquette', 'Sign the card', 'It is with Rohan at the front desk until noon on Friday.'], ['camera', 'Old photographs', 'Send them to the team by Wednesday.'], ['gift', 'One gift from all', 'Please add to the envelope, only if you like.'], ['contact', 'Working from home', 'Reply here and we will send a video link.']],
    rsvp: 'Former colleagues are very welcome. Just tell us your name for the gate pass.', deadline: '2027-06-23', closing: ['Not far away', 'Her new office is two bus stops from here. The tea will continue.', 'Rohan, Sayali, Imtiaz and the accounts team']
  }
});
config.demo.gallery = { show: true, title: 'Found on the old computer', items: [{ photo: 'asset:sayali', caption: 'Sayali, desk 13' }, { photo: 'asset:imtiaz', caption: 'Imtiaz, who still owes everybody lunch' }] };
config.assets = {
  sayali: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  imtiaz: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
