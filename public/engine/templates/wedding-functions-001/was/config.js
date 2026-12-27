// The look this design had until 2026-12-27T23:10:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Wedding functions: one invitation for the whole wedding. A white lake palace in Udaipur (an imagined façade, not a real hotel)
// has five jharokhas; the guest opens each one: haldi, mehendi, sangeet, pheras and reception, each in its own colour, and the
// windows shine on the lake. Art: scripts/art/d_wedding_functions.py.
// Demo dates: Friday 19 to Sunday 21 November 2027, after Dev Uthani Ekadashi (10 November); 21 November is on published 2027 vivah lists.
const ev = (name, date, start, end, venue, description, dressCode, tone) => ({ name, date, start, end, venue, description, dressCode, tone, style: 'classic' });
export const config = design({
  id: 'wedding-functions-001', name: 'Paanch Jharokhe', occasion: 'wedding', wedding: true, price: 999, for: ['wedding-functions'], titleSuffix: 'Wedding functions invitation',
  card: { opens: 'Open the five palace windows', style: 'Luxury', palette: 'royal',
    summary: 'One invitation for every function: guests open five palace windows, for haldi, mehendi, sangeet, pheras and reception, and the lake lights up below.',
    features: ['Five-windows opening', 'Original Udaipur lake palace art', 'Each function in its own colour', 'Time, venue and dress code for every function', 'Two venues with Google Maps', 'Families, stay and travel notes', 'Guest RSVP and music'] },
  fonts: ['Marcellus', 'Nunito Sans:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { dusk: '#4A3C82', lake: '#2F3268', peach: '#F2A28A', marble: '#F6F3FA', gold: '#C99A4A' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'tiles', info: 'notes', side: 'right' },
  live: true, acts: { leave: [200, 540, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'each', kickerHi: 'पधारो म्हारे देस', kicker: 'Five windows, five functions', sayKick: 'The wedding of', prompt: 'Open all five windows', label: 'Invitation: wedding functions', eachWait: 1000,
    steps: [[50, 'lamps'], [500, 'boat']], nameAt: 1300, leaveAt: 5000, bits: { n: 18, cls: 'wfPetals' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the pheras', events: 'Five functions', venue: 'Two addresses', family: 'With our families', info: 'For your trip', rsvp: 'Which functions will you join?' },
  demo: {
    cover: { partnerA: 'Devika', partnerB: 'Samar', heading: 'Together with their families', message: 'Three days by the lake. Come for one function or stay for all five.', date: '2027-11-21', time: '17:15', city: 'Udaipur, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'Rekha & Mahendra Bhandari (demo)', request: 'invite you to the wedding celebrations of their daughter', message: 'Every function has its own colour, its own place and its own menu. All the details are below.', connector: 'weds' },
    events: { show: true, title: 'Five functions', layout: 'spotlight', timer: 'none', items: [
      ev('Haldi', '2027-11-19', '10:00', '12:00', 'Bhandari Bagh (demo)', 'Fresh haldi, flower petals and a nashta of kachori and jalebi.', 'Yellow, and nothing precious', 'haldi'),
      ev('Mehendi', '2027-11-19', '16:00', '19:00', 'Bhandari Bagh (demo)', 'Four mehendi artists, chaat counters and folk songs in the garden.', 'Shades of green', 'mehendi'),
      ev('Sangeet', '2027-11-20', '19:30', '23:30', 'Lake terrace (demo)', 'Both families dance first. Then the floor is yours.', 'Violet, mirror work, dancing shoes', 'sangeet'),
      ev('Pheras', '2027-11-21', '17:15', '19:15', 'Lake terrace (demo)', 'The baraat arrives by boat at quarter past four, and the varmala follows. The pheras begin at dusk.', 'Red, pink and safas', 'wedding'),
      ev('Reception', '2027-11-21', '20:30', '23:30', 'Durbar lawn (demo)', 'Dinner under the chandeliers, and a toast with warm kesar doodh.', 'Formal, midnight blue or silver', 'reception')] },
    venue: { show: true, title: 'Two addresses', showMap: true, locations: [{ label: 'Haldi and mehendi', name: 'Bhandari Bagh (demo)', address: 'Fatehpura, Udaipur, Rajasthan', landmark: 'Near the Fateh Sagar gate (demo)', mapsUrl: '' }, { label: 'Other functions', name: 'Paanch Jharokha Palace (demo)', address: 'Lake Pichola, Udaipur, Rajasthan', landmark: 'Boats leave from our own jetty (demo)', mapsUrl: '' }], note: 'The addresses in this demo are illustrative.' },
    family: { title: 'With our families', brideTitle: 'Devika’s family', brideFamily: 'Rekha & Mahendra Bhandari, Udaipur (demo)', groomTitle: 'Samar’s family', groomFamily: 'Alka & Sunil Kothari, Indore (demo)' },
    info: [['stay', 'Stay', 'Rooms are kept for you from 18 to 22 November.'], ['transport', 'Boats and cars', 'Boats leave the jetty every twenty minutes.'], ['weather', 'November nights', 'Days are warm. Bring a shawl for the lake after sunset.'], ['food', 'Food', 'All meals are vegetarian, with a Jain counter.']],
    rsvp: 'Tell us how many of you are coming, so that nobody misses a boat.', deadline: '2027-10-25', closing: ['See you by the lake', 'Five windows are open and there is a place for you at every one.', 'The Bhandaris & the Kotharis']
  }
});
export default config;
