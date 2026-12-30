// The look this design had until 2026-12-30T00:56:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Chhath Puja: under the sugarcane canopy of the kosi, with its clay elephant and lamp, the guest fills the bamboo soop: thekua, bananas,
// coconut, daabh nimbu and a diya. Each one settles in the soop, then the lamps of the ghat light and the family's name appears.
// Art: scripts/art/d_chhath_puja.py. Chhath 2027: nahay khay Tue 2 Nov, kharna Wed 3 Nov, sandhya arghya Thu 4 Nov, usha arghya Fri 5 Nov
// (Drik Panchang, Prokerala). Sunset in Patna on 4 Nov is about 5:07 pm, sunrise on 5 Nov about 6:00 am.
export const config = design({
  id: 'chhath-puja-001', name: 'Kosi aur Soop', occasion: 'festivals', for: ['chhath-puja'], titleSuffix: 'Chhath Puja invitation',
  words: { name: 'Family or vrati name', sub: 'Line below (e.g. invites you to Chhath at the ghat)', date: 'Sandhya arghya date', time: 'Time to gather' },
  card: { opens: 'Fill the soop, five offerings', style: 'Traditional', palette: 'festive',
    summary: 'A Chhath Puja invitation: guests place thekua, bananas, coconut, nimbu and a diya in the bamboo soop, and the lamps under the sugarcane light up.',
    features: ['Fill-the-soop opening', 'Original sugarcane kosi and clay elephant art', 'All four days with timings', 'Countdown to sandhya arghya', 'Ghat location with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700'],
  palette: { geru: '#6E2416', haldi: '#FFC24A', rice: '#FFEBCB', sindoor: '#E2471B', river: '#1C5A60' },
  look: { foot: 'wide', cover: 'frame', cards: 'list', count: 'round', info: 'grid' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'छठ पूजा', kicker: 'Fill the soop with us', sayKick: 'Join the Chhath vrat of', prompt: 'Place the five offerings', label: 'Invitation: Chhath Puja',
    steps: [[250, 'lamps'], [700, 'lit']], nameAt: 1700, eachWait: 1000, bits: { n: 18, cls: 'ch-lampbits' } },
  music: { mood: 'devotional' },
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
export default config;
