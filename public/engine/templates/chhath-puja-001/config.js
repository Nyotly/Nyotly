import { design } from '../../kit.js';
// Chhath Puja: the guest raises the five sugarcanes of the kosi over its clay elephant and lamp. The cloth ties itself at the top, the lamps
// light and the family's name appears (own.js); the bamboo soop is filled at the end of the page.
// Art: scripts/art/d_chhath_puja.py and puja_pieces.py. Chhath 2027: nahay khay Tue 2 Nov, kharna Wed 3 Nov, sandhya arghya Thu 4 Nov, usha arghya Fri 5 Nov
// (Drik Panchang, Prokerala). Sunset in Patna on 4 Nov is about 5:07 pm, sunrise on 5 Nov about 6:00 am.
export const config = design({
  id: 'chhath-puja-001', name: 'Kosi aur Soop', occasion: 'festivals', for: ['chhath-puja'], titleSuffix: 'Chhath Puja invitation',
  words: { name: 'Family or vrati name', sub: 'Line below (e.g. invites you to Chhath at the ghat)', date: 'Sandhya arghya date', time: 'Time to gather' },
  card: { opens: 'Lift the five canes', style: 'Traditional', palette: 'festive',
    summary: 'A Chhath Puja invitation: your guest lifts five sugarcanes, one stroke each. They meet over the clay elephant, the yellow cloth ties itself, and the lamps of the kosi light.',
    features: ['Five canes to raise', 'Lamps to light round the kosi', 'Letter with painted fish', 'Days in a painted sun', 'Four days up one cane', 'Photos in bamboo soops', 'The walk with the daura', 'Guest’s name on a gamchha', 'A soop to fill'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { geru: '#6E2416', haldi: '#FFC24A', rice: '#FFEBCB', sindoor: '#E2471B', river: '#1C5A60' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'छठ पूजा', kicker: 'Raise the kosi with us', sayKick: 'Join the Chhath vrat of', prompt: 'Lift the first cane', label: 'Invitation: Chhath Puja' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Sandhya arghya in', events: 'Four days of Chhath', venue: 'Where we gather', info: 'Please remember', rsvp: 'Will you come to the ghat?' },
  demo: {
    cover: { partnerA: 'The Sinha Family', subtitle: 'invites you to Chhath at the ghat', heading: 'Chhathi Maiya ki jai', message: 'Our mother keeps the vrat this year. Come and stand with us for the evening and the morning arghya.', date: '2027-11-04', time: '15:30', city: 'Patna, Bihar' },
    invite: { blessing: '॥ जय छठी मइया ॥', greeting: 'Dear family & friends', hosts: 'Vrati: Smt. Usha Sinha (demo)', request: 'and her family request you to join the Chhath of', message: 'We walk to the ghat together with the daura at half past three. Thekua and prasad are shared after the morning arghya.' },
    events: [['Nahay khay', '10:00', '12:30', 'A bath, then arwa rice, chana dal and lauki, cooked pure and simple.', '', '2027-11-02'], ['Kharna', '18:00', '20:00', 'Gur ki kheer and roti in the evening. The long fast begins after this.', '', '2027-11-03'], ['Sandhya arghya', '15:30', '18:00', 'To the setting sun, about 5:07 pm. In the evening we fill the kosi.', '', '2027-11-04'], ['Usha arghya & prasad', '04:45', '07:30', 'To the rising sun, about 6:00 am. Then the vrat is opened.', '', '2027-11-05']],
    venue: ['Family ghat (demo)', 'Digha, Patna, Bihar', 'Meet at the Sinha home first (demo)'],
    info: [['etiquette', 'Shuddhata', 'Please do not touch the daura or soop unless the family asks you.'], ['dress', 'What to wear', 'Clean, simple clothes. It is cool before sunrise.'], ['gift', 'To bring', 'Fruit or sugarcane, if you wish. Nothing else is needed.'], ['kids', 'Children', 'Hold their hands near the water, please.']],
    rsvp: 'Tell us which days you will come, so that we keep prasad for you.', deadline: '2027-10-31', closing: ['Jai Chhathi Maiya', 'May the sun bless your home with health and light.', 'The Sinha Family']
  }
});
config.demo.events.items[0].venue = config.demo.events.items[1].venue = 'Sinha home (demo)';
config.demo.gallery = { show: true, title: 'Last Chhath', items: [{ photo: 'asset:mother', caption: 'Thekua, all afternoon' }, { photo: 'asset:elder', caption: 'At the ghat, before sunrise' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  mother: { src: `${LIB}family-mother-hug.webp`, alt: 'A sample photograph of a mother and child' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
