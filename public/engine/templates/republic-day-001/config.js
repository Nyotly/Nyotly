import { design } from '../../kit.js';
// Republic Day: the guest leads three aircraft over a misty parade road with a finger; they leave saffron, white and green smoke (own.js). Smoke only: no flag and no
// State emblem is drawn, so nothing can lie over one. Art: scripts/art/d_republic_day.py and puja_pieces.py.
// 26 January 2027 is a Tuesday: the 78th Republic Day (the 77th was in 2026). The Constitution came into force on 26 January 1950.
export const config = design({
  id: 'republic-day-001', name: 'Hum, Bharat Ke Log', occasion: 'festivals', for: ['republic-day'], titleSuffix: 'Republic Day invitation',
  words: { name: 'School, society or host name', sub: 'Line below (e.g. invites you to the Republic Day function)', date: 'Republic Day date', time: 'Flag unfurling time' },
  card: { opens: 'Lead the fly-past', style: 'Luxury', palette: 'dark',
    summary: 'A Republic Day invitation: guests lead three aircraft across a misty sky and they leave saffron, white and green smoke over the parade road.',
    features: ['Fly-past you lead with a finger', 'Four words of the Preamble, said together', 'Cadets who carry the countdown', 'Programme pinned as medals', 'Photos as floats in the parade', 'School bus up the hill to the venue', 'Loudspeaker notices', 'A chair with the guest’s name', 'Bugle call at the end'] },
  fonts: ['Cinzel:wght@500;600;700', 'Source Sans 3:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { navy: '#0C1D45', mist: '#A98FA6', sandstone: '#F4E3BF', saffron: '#FF7A2A', green: '#1F8F55' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'गणतंत्र दिवस', kicker: 'The sky is clear for the fly-past', sayKick: 'Republic Day at', prompt: 'Lead them across the sky', label: 'Invitation: Republic Day function' },
  order: ['cover', 'invite', 'custom', 'countdown', 'events', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the unfurling', events: 'Order of the day', venue: 'The parade ground', info: 'For our guests', rsvp: 'Will you be with us?', closing: 'Jai Hind' },
  demo: {
    cover: { partnerA: 'Himgiri Public School', subtitle: 'invites parents to the 78th Republic Day', heading: '26 January 2027', message: 'A parade by four houses, the Preamble in one voice, and hot soup after.', date: '2027-01-26', time: '09:00', city: 'Dehradun, Uttarakhand' },
    invite: { blessing: 'हम, भारत के लोग', greeting: 'Dear parents, teachers and old students', hosts: 'The Principal and staff, Himgiri Public School (demo)', request: 'invite you to the Republic Day function', message: 'On this day in 1950 our Constitution came into force. Class 5 will lead us all in reading its first lines.' },
    events: [['Guests take their seats', '08:30', '08:50', 'Tea is served near Gate 1. Please be seated by ten to nine.', 'Warm clothes'], ['Unfurling & anthem', '09:00', '09:15', 'The flag is unfurled by Col. Suresh Negi (Retd., demo), then the National Anthem.'], ['March past', '09:20', '10:00', 'Four houses, the scouts and guides, and the school band.'], ['The Preamble & songs', '10:00', '11:00', 'Class 5 leads the Preamble in Hindi and English. Everyone may join.']],
    venue: ['Main ground, Himgiri Public School (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Entry from Gate 1 (demo)'],
    info: [['weather', 'Cold morning', 'It may be 6°C with mist. Bring a shawl and gloves.'], ['etiquette', 'Anthem', 'Please stand still, and keep phones silent.'], ['food', 'After the parade', 'Tomato soup, samosa and gajar halwa.'], ['parking', 'Parking', 'At the lower field. A school bus brings you up.']],
    rsvp: 'Tell us how many seats to keep for your family.', deadline: '2027-01-22', closing: ['Jai Hind', 'Come early, sit in the sun and cheer for every house.', 'Himgiri Public School']
  }
});
// four words with their lines, as "word · line"; with three to six such lines under a title that names the Preamble the page lets guests say them, any other text shows as plain words
config.demo.custom = { show: true, items: [{ title: 'The Preamble, in one voice', text: 'We, the people of India, promised all our citizens\nJustice · social, economic and political\nLiberty · of thought, expression, belief, faith and worship\nEquality · of status and of opportunity\nFraternity · assuring the dignity of the individual and the unity and integrity of the Nation\nClass 5 will read it on the day. Everyone may join.' }] };
config.demo.gallery = { show: true, title: 'Last year’s parade', items: [{ photo: 'asset:friends', caption: 'The house captains, just after the march past' }, { photo: 'asset:family', caption: 'Three generations of old students' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  friends: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  family: { src: `${LIB}family-three-generations.webp`, alt: 'A sample photograph of three generations of a family' }
};
export default config;
