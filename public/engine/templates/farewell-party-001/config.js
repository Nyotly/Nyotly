import { design } from '../../kit.js';
// Three Luggage Tags: turn the tags on the handle, help to pack twenty-three kilos, then go through the airport in order, from passport to runway.
export const config = design({
  id: 'farewell-party-001', name: 'Three Luggage Tags', occasion: 'birthday', for: ['farewell-party'], titleSuffix: 'Farewell Party invitation',
  words: { name: 'Name of the person leaving', sub: 'Line below (e.g. is moving to Dublin)', date: 'Party date', time: 'Doors open at' },
  card: { opens: 'Turn over three luggage tags', style: 'Playful', palette: 'light',
    summary: 'A farewell party told as one trip through an airport: turn three tags, pack a case the scale will accept, stamp the passport, and clear the plane for take-off.',
    features: ['Three tags guests turn by hand', 'A suitcase to pack on a scale', 'An airmail letter with a postmark', 'A passport guests may stamp', 'Programme on a departures board', 'Days left on the baggage belt', 'Photographs behind window shades', 'A flight map to the party', 'Notes seen by X-ray', 'A case to shut for the reply', 'A plane to clear for take-off'] },
  fonts: ['Caprasimo', 'Public Sans:wght@400;500;600;700;800'],
  palette: { sky: '#CBDFF4', blue: '#24509E', red: '#D5332B', navy: '#14264F', sun: '#FFC94D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  live: true,
  opening: { type: 'own', kicker: 'One bag, three tags', sayKick: 'Come and wave off', prompt: 'Turn over the three tags', label: 'Invitation: farewell party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Boarding begins in', events: 'Before the airport run', venue: 'Departure lounge', info: 'Baggage rules', rsvp: 'Are you on the list?' },
  demo: {
    cover: { partnerA: 'Tanvi', subtitle: 'is moving to Dublin', heading: 'Farewell party', message: 'One suitcase, twenty-three kilos, and far too many people to hug. Come early.', date: '2027-08-28', time: '17:00', city: 'Guwahati, Assam' },
    invite: { greeting: 'Dear friends, cousins and neighbours', hosts: 'Rupam & Mitali Borgohain (demo)', request: 'invite you to spend one more evening with', message: 'Our daughter flies on Tuesday, 31 August, to begin her master’s in food science. The house is about to get very quiet. Please help us keep it loud till then.' },
    events: [['Tea and open house', '17:00', '19:00', 'Drop in when you can. Tanvi will be on the verandah.'], ['Dinner from our kitchen', '19:30', '21:00', 'Joha rice, masor tenga, aloo pitika and a vegetarian table.'], ['One line each', '21:00', '22:00', 'Write her a postcard. She opens them on the plane, not before.']],
    venue: ['Borgohain home (demo)', 'Uzan Bazar, Guwahati, Assam', 'Near the riverside park (demo)'],
    info: [['gift', 'Gifts', 'Nothing over 200 grams, please. The bag is full.'], ['food', 'Pickles', 'Only sealed jars. One each, and yes, we are counting.'], ['camera', 'Photos', 'Bring one old picture for her new wall.'], ['transport', 'Airport', 'We leave home at 6 AM on Tuesday. Waving is welcome.']],
    rsvp: 'Tell us if you are coming, and add a line of advice for her first winter.', deadline: '2027-08-24', closing: ['Not goodbye', 'She will be back for Bihu, with stories and an empty suitcase.', 'Rupam, Mitali and Tanvi']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Holder of this passport', photo: 'asset:tanvi', line: 'Will answer to “beta” in any country', text: '', facts: [{ k: 'Purpose of visit', v: 'Food science' }, { k: 'Length of stay', v: 'Too long' }, { k: 'Anything to declare', v: 'Six jars of pickle' }] },
  gallery: { show: true, title: 'Window seat, please', items: [{ photo: 'asset:gang', caption: 'The verandah committee' }, { photo: 'asset:hug', caption: 'Rehearsing the goodbye' }, { photo: 'asset:elders', caption: 'Three generations of advice' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  tanvi: { src: `${LIB}04-adults/woman-lilac-dress-d.webp`, alt: 'A sample portrait' },
  gang: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a picture together' },
  hug: { src: `${LIB}32-family-moments/family-mother-hug.webp`, alt: 'A mother and daughter hugging' },
  elders: { src: `${LIB}32-family-moments/family-three-generations.webp`, alt: 'Three generations together' }
};
export default config;
