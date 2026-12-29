import { design } from '../../kit.js';
// Holika Dahan: raw cotton thread is wound round the holi three times and the fire is lit under the full moon of Phalgun (own.js).
// Art: scripts/art/d_holika_dahan.py and puja_pieces.py.
// Holika Dahan 2027: Sunday 21 March, Purnima evening; Jaipur muhurat 6:38 pm to 9:00 pm (drikpanchang.com). Colours follow on
// Monday 22 March. A few regional calendars print 22 March for the fire, and the muhurat changes with the city: the host edits both.
export const config = design({
  id: 'holika-dahan-001', name: 'Phalgun Fire', occasion: 'festivals', for: ['holika-dahan'], titleSuffix: 'Holika Dahan invitation',
  words: { name: 'Host, society or family name', sub: 'Line below (e.g. invites you to Holika Dahan)', date: 'Holika Dahan date', time: 'Puja time' },
  card: { opens: 'Wind the thread round the holi', style: 'Traditional', palette: 'dark',
    summary: 'A Holika Dahan invitation: guests wind cotton thread round the holi three times and it takes flame. Then Prahlad’s story plays in shadows and the moon counts the nights.',
    features: ['Thread-winding opening', 'New grain to roast in the fire', 'Prahlad’s story as a shadow play', 'Walk round the fire to see each part of the evening', 'Countdown by the real moon', 'Photos on a line, waiting for colour', 'Fire safety notes', 'Venue with Google Maps', 'Guest RSVP with a garland'] },
  fonts: ['Inknut Antiqua:wght@500;600;700', 'Mukta:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { charcoal: '#171116', wood: '#6E4630', ember: '#E8431A', flame: '#FFB13C', moon: '#FBE9C2' },
  look: { foot: 'scene', cover: 'poster', cards: 'list', count: 'strip', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'होलिका दहन', kicker: 'Wind the thread three times', sayKick: 'Holika Dahan with', prompt: 'Swipe round the holi', label: 'Invitation: Holika Dahan' },
  order: ['cover', 'invite', 'custom', 'events', 'countdown', 'venue', 'info', 'family', 'gallery', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the fire is lit', events: 'The evening, by the clock', venue: 'Where the holi stands', info: 'Before the fire', rsvp: 'Will you stand with us?' },
  demo: {
    cover: { partnerA: 'Shanti Kunj Residents', subtitle: 'invite you to Holika Dahan', heading: 'Sunday, under the full moon', message: 'Bring the children and the grandparents. We do the puja together, light the holi, and walk round it as neighbours.', date: '2027-03-21', time: '18:15', city: 'Jaipur, Rajasthan' },
    invite: { blessing: 'होली की शुभकामनाएँ', greeting: 'Dear neighbours', hosts: 'Rekha Shekhawat & the Holi committee (demo)', request: 'invite you to our Holika Dahan, hosted by', message: 'Little Prahlad kept his faith and the fire did not touch him. Every year we light the holi, and then we tell the children his story.' },
    events: [['Puja at the holi', '18:15', '18:50', 'Water, roli, raw cotton thread, gulal and new grain. Come with your thali or share ours.', 'Cotton, please'], ['The fire is lit', '18:55', '19:45', 'Within the evening muhurat. We walk round it, then roast the new barley.'], ['Gujiya & Prahlad’s story', '19:45', '21:00', 'Hot milk, gujiya and mathri on the lawn.']],
    venue: ['Shanti Kunj central ground (demo)', 'Vaishali Nagar, Jaipur, Rajasthan', 'Enter by the park side gate (demo)'],
    info: [['info', 'Keep back', 'Stay outside the white chalk ring, always.'], ['kids', 'Children', 'Each child stays with one grown-up near the fire.'], ['dress', 'Clothes', 'Cotton only. Tie up long hair and dupattas.'], ['gift', 'Bring', 'A coconut or a few ears of barley. No plastic, no green wood.']],
    rsvp: 'A count helps us with the gujiya and the chairs.', deadline: '2027-03-18', closing: ['See you by the fire', 'Colours begin the next morning, Monday 22 March. Wear something old.', 'Shanti Kunj Holi committee']
  }
});
Object.assign(config.demo, {
  custom: { show: true, items: [{ title: 'Prahlad’s story', text: 'A proud king wanted everyone to pray to him alone. His own son, little Prahlad, would pray only to Vishnu.\nThe king’s sister Holika had a shawl that no fire could burn. She took the boy in her lap and sat down in the flames.\nThe wind rose. The shawl left Holika and wrapped itself round the child.\nWhen the fire went out, Prahlad was sitting there without a mark, his hands still folded.' }] },
  gallery: { show: true, title: 'Last year, before the colours', items: [{ photo: 'asset:family', caption: 'Clean clothes, for one more hour' }, { photo: 'asset:kids', caption: 'The wood committee' }, { photo: 'asset:elders', caption: 'First tilak of the evening' }] }
});
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  family: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  elders: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of grandparents blessing a child' }
};
export default config;
