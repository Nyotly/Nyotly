import { design } from '../../kit.js';
// Sundarkand & Hanuman Chalisa: Sundarkand begins with the leap across the sea, and the guest draws it (own.js); Hanuman ji himself is not drawn. The Chalisa has
// forty chaupais, so forty lamps ring the gada on the first screen. Sindoor, boondi laddoos and aak flowers are what people offer to Hanuman ji.
// Art: scripts/art/d_hanuman_chalisa.py, puja_pieces.py and ghat_setu_pieces.py. Demo date: the first Bada Mangal (Tuesday of Jyeshtha) in Lucknow, 25 May 2027
// (bhaktibharat.com; Jyeshtha 2027 starts after Buddha Purnima on 20 May).
export const config = design({
  id: 'hanuman-chalisa-001', name: 'Chalis Deep', occasion: 'puja', for: ['hanuman-chalisa'], titleSuffix: 'Sundarkand & Hanuman Chalisa invitation',
  words: { name: 'Family, group or host name', sub: 'Line below (e.g. Hanuman Chalisa path)', date: 'Date of the path', time: 'Path begins at' },
  card: { opens: 'Draw the leap across the sea', style: 'Modern', palette: 'festive',
    summary: 'A Sundarkand and Hanuman Chalisa invitation: your guest draws one leap from the hill to the golden shore and a line of saffron fire follows. Then forty lamps, one for each chaupai.',
    features: ['The leap the guest draws', 'Forty lamps to light', 'Letter on a temple flag', 'Days on a floating stone', 'Programme on pieces of the mountain', 'Photos under garlands of aak', 'A langur over the rooftops', 'Sharbat to pour', 'Guest’s name on the red Chalisa', 'A mala for eleven readings'] },
  fonts: ['Khand:wght@500;600;700', 'Khula:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { green: '#0E3324', sindoor: '#EE4F14', flame: '#FFB03A', brass: '#F9DE8C', cream: '#FFF1DC' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: '॥ श्री हनुमते नमः ॥', kicker: 'One leap across the sea', sayKick: 'Sundarkand & Hanuman Chalisa with', prompt: 'Draw the leap to the golden shore', label: 'Invitation: Sundarkand and Hanuman Chalisa' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We begin in', events: 'The programme', venue: 'Where to come', info: 'Please note', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'The Awasthi Family', subtitle: 'invites you to Sundarkand & Hanuman Chalisa', heading: 'First Bada Mangal', message: 'One Sundarkand, eleven Hanuman Chalisas and a bhandara for the whole mohalla.', date: '2027-05-25', time: '17:30', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: 'जय बजरंगबली', greeting: 'Dear neighbours and friends', hosts: 'Sadhana & Vinay Awasthi (demo)', request: 'invite you to a Sundarkand Path and Hanuman Chalisa', message: 'Our family has put up a sharbat stall every Bada Mangal since 1984. This year we also read together in the evening.' },
    events: [['Bhandara', '11:00', '15:00', 'Puri, aloo sabzi, boondi and cold sharbat for everyone who passes by.'], ['Sundarkand Path', '17:30', '19:45', 'Sung with dholak and manjira. Gutkas are on every seat.', 'Red, orange or yellow'], ['Hanuman Chalisa, 11 times', '19:45', '21:00', 'You will know it by heart by the end.'], ['Aarti & prasad', '21:00', '21:30', 'Boondi laddoo and tulsi for each family.']],
    venue: ['Awasthi house (demo)', 'Aliganj, Lucknow, Uttar Pradesh', 'Two lanes from the Hanuman mandir (demo)'],
    info: [['info', 'It is hot in May', 'The hall is cooled. Water and sharbat are always out.'], ['etiquette', 'Shoes', 'Please leave them on the racks at the gate.'], ['food', 'Food', 'Vegetarian, without onion or garlic.'], ['parking', 'Parking', 'On the ground behind the school (demo).']],
    rsvp: 'Tell us how many of you will sit for the path.', deadline: '2027-05-22', closing: ['Jai Bajrangbali!', 'Come hungry, sing loudly, and take a laddoo home.', 'The Awasthis']
  }
});
config.demo.gallery = { show: true, title: 'Last Bada Mangal', items: [{ photo: 'asset:photo', caption: 'Front row, every year' }, { photo: 'asset:kids', caption: 'Sharbat duty' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
