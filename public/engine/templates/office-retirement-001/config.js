import { design } from '../../kit.js';
// Office retirement: the last page of a ledger, every entry in. The guest draws the line under the total with a fountain pen, the second line follows, and the name is spoken (own.js). Artwork: lit
// pieces made by scripts/art/lit/retire.py. Demo date: Friday 30 April 2027 (last day of the month, the usual last working day at superannuation).
export const config = design({
  id: 'office-retirement-001', name: 'Time Well Kept', occasion: 'corporate', for: ['office-retirement'], titleSuffix: 'Retirement ceremony invitation',
  words: { name: 'Name of the person retiring', sub: 'Post and years of service', date: 'Date of the ceremony', time: 'Start time' },
  card: { opens: 'Draw the line under the total', style: 'Luxury', palette: 'dark',
    summary: 'An office retirement invitation: the last page of a ledger, with every entry in. Your guest draws the line under the total with a fountain pen, and the name is spoken with thanks.',
    features: ['A line to draw with a fountain pen', 'A champa tree over a bench', 'Letter in the service file', 'Days on a gold wristwatch', 'A silver tray for every item', 'Photos in an old album', 'The white office car', 'Glass paperweights for your notes', 'A brass plate with the guest’s name', 'A young champa to water'] },
  fonts: ['Marcellus', 'Mulish:wght@400;600;700'],
  palette: { olive: '#262B14', moss: '#4B5424', gold: '#E6C878', leather: '#6A3D20', ivory: '#F4EFD9' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Every entry is in', sayKick: 'With gratitude to', prompt: 'Draw the last line', label: 'Invitation to an office retirement ceremony' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days until the ceremony', events: 'Order of the evening', venue: 'Where we gather', family: 'With the family', info: 'Kindly note', rsvp: 'Will you honour us?' },
  demo: {
    cover: { partnerA: 'Vasudha Kelkar', subtitle: 'Chief Accounts Officer, retiring after 34 years', heading: 'Retirement ceremony', message: 'You are requested to join us as we thank a colleague whose word and whose figures were always right.', date: '2027-04-30', time: '16:00', city: 'Nagpur, Maharashtra' },
    invite: { blessing: '', greeting: 'Respected colleagues and friends', hosts: 'The Director and staff, Vainganga Seeds Institute (demo)', request: 'request the pleasure of your company at the retirement ceremony of', message: 'Smt. Kelkar joined as a junior clerk in 1993 and trained almost every one of us who followed. Her husband Shrikant and their daughters will be with us.' },
    events: [['Welcome', '16:00', '16:20', 'The Director receives Smt. Kelkar and her family.'], ['Felicitation', '16:20', '17:30', 'Shawl, shriphal and a citation, then words from colleagues and from Smt. Kelkar.', 'Formal or traditional'], ['High tea in the garden', '17:30', '19:00', 'Sabudana vada, orange barfi, tea and cool panha on the lawn.']],
    venue: ['Seminar Hall, Vainganga Seeds Institute (demo)', 'Seminary Hills, Nagpur, Maharashtra', 'Entry from the garden gate (demo)'],
    info: [['accessible', 'Easy seating', 'Front rows are kept for seniors. The hall is step-free.'], ['gift', 'Farewell gift', 'One gift is being given by all departments together.'], ['camera', 'Photographs', 'A group photograph at 5:30 on the front steps.'], ['parking', 'Parking', 'Behind the library, with help at the gate.']],
    rsvp: 'Please reply so that we can keep a seat for you and your family.', deadline: '2027-04-24', closing: ['With respect and thanks', 'The office will open on Monday as it always does. It will feel different.', 'The Director and staff']
  }
});
config.demo.gallery = { show: true, title: 'From the office album', items: [{ photo: 'asset:vasudha', caption: 'Smt. Kelkar, at the annual day' }, { photo: 'asset:director', caption: 'The Director, who learnt his figures from her' }] };
config.assets = {
  vasudha: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' },
  director: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
};
export default config;
