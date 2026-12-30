// The look this design had until 2026-12-30T09:26:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Golden jubilee: the old wedding album. The guest pulls the page to the left: first the glassine sheet, then the sepia page turns,
// and the same photograph lies underneath in full colour. Art: scripts/art/d_golden_jubilee.py.
// स्वर्ण जयंती = golden jubilee. Demo date: Saturday 20 November 2027 (free choice).
export const config = design({
  id: 'golden-jubilee-001', name: 'The Wedding Album', occasion: 'anniversary', for: ['golden-jubilee'], titleSuffix: 'Golden jubilee invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Celebration date', time: 'Start time' },
  card: { opens: 'Turn the album page', style: 'Luxury', palette: 'dark',
    summary: 'A golden jubilee invitation: guests turn the page of an old wedding album and the sepia wedding photograph comes back in full colour.',
    features: ['Page-turn opening, sepia to colour', 'Original wedding-day picture', 'Programme of the day', 'Countdown to the celebration', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Rozha One', 'Hind:wght@400;600;700'],
  palette: { green: '#0E3A2E', gold: '#F0C766', burgundy: '#7C2630', page: '#F6ECD4', rose: '#D4317A' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'big', info: 'list', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 230, dir: -1 }, kickerHi: 'स्वर्ण जयंती', kicker: 'Golden jubilee', sayKick: 'Fifty years of', prompt: 'Pull the page to the left', label: 'Invitation: a golden jubilee',
    steps: [[150, 'colour'], [500, 'glint']], nameAt: 1100, leaveAt: 4900, bits: { n: 20, cls: 'gjPetals' } },
  music: { mood: 'romantic' },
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
export default config;
