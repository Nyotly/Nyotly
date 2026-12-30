import { design } from '../../kit.js';
// Golden jubilee: an old white car at the gate with a garland on the bonnet and its engine asleep. The guest gives it a push; it coughs, starts, and petals fly (own.js). The family is invented.
// Artwork: lit marigold made by scripts/art/lit/genda.py; car, scooter and garlands by scripts/art/lit. स्वर्ण जयंती = golden jubilee. Sample date Saturday 20 November 2027 (free choice).
export const config = design({
  id: 'golden-jubilee-001', name: 'The Wedding Album', occasion: 'anniversary', for: ['golden-jubilee'], titleSuffix: 'Golden jubilee invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Celebration date', time: 'Start time' },
  card: { opens: 'Push the old white car', style: 'Heritage', palette: 'festive',
    summary: 'A golden jubilee invitation: the old white car is back at the gate with a garland on its bonnet, and it will not start. Your guest gives it a push, it coughs, it starts, and the whole lane throws petals.',
    features: ['A car that needs a push', 'Fifty marigolds, ten years at a time', 'Your words on an album page', 'Days on a gold coin', 'The car, two garlands and a long lunch', 'Photos that find their colour', 'A scooter to the white gate', 'Film slides for your notes', 'A chair with the guest’s name', 'One big family photograph'] },
  fonts: ['Rozha One', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { green: '#0E3A2E', gold: '#F0C766', burgundy: '#7C2630', page: '#F6ECD4', rose: '#D4317A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'It will not start', sayKick: 'Fifty years of', prompt: 'Give it a push', label: 'Invitation: a golden jubilee' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days to the golden day', events: 'The day, page by page', venue: 'The old house', info: 'A few notes', rsvp: 'Will you be in the picture?' },
  demo: {
    cover: { partnerA: 'Usha', partnerB: 'Mohan', subtitle: 'celebrate fifty years of marriage', heading: 'Golden jubilee', message: 'They left this house in 1977 in a borrowed white car. We are bringing them back to the same gate.', date: '2027-11-20', time: '11:00', city: 'Lucknow, Uttar Pradesh' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'With the love of three generations', hosts: 'Alok, Ritu, Neeraj & all the grandchildren', request: 'invite you to the golden jubilee of our parents', message: 'Fifty years, three children, five grandchildren and one recipe book. Please come and bless them, and be blessed by them.', connector: '&' },
    events: [['The car arrives', '11:00', '11:30', 'The old white car is back for one morning. Bring petals to throw.', 'Colours you wore in the seventies'], ['Garlands & blessings', '11:45', '12:45', 'A short puja, a fresh pair of garlands and their favourite songs.'], ['Family lunch', '13:00', '15:30', 'Tehri, dum aloo, kachori and shahi tukda. Then one big group photograph.']],
    venue: ['The Saxena home', 'Mahanagar, Lucknow, Uttar Pradesh', 'White gate with the bougainvillea'],
    info: [['camera', 'Bring an old photo', 'Any picture with them in it. We will copy it and give it back.'], ['gift', 'No gifts', 'Please bring only your blessings.'], ['accessible', 'Seating', 'Chairs in the shade and a ramp at the side door.'], ['stay', 'From out of town', 'Tell us your train or flight. A cousin will meet you.']],
    rsvp: 'The group photograph needs everyone. Please tell us how many are coming.', deadline: '2027-11-08', closing: ['Come and fill the last page', 'We have kept one empty page in the album. It is for this day, and for you.', 'The Saxena family']
  }
});
config.demo.gallery = { show: true, title: 'From the old album', items: [{ photo: 'asset:young', caption: 'The first picnic, and the only photograph of it' }, { photo: 'asset:now', caption: 'Last winter, same joke' }] };
config.assets = {
  young: { src: '/assets/nyotly-birthday/05-couples/couple-young-olive-c.webp', alt: 'A sample photograph of two people smiling' },
  now: { src: '/assets/nyotly-birthday/06-seniors/couple-sixties-laughing-a.webp', alt: 'A sample photograph of two people laughing' }
};
export default config;
