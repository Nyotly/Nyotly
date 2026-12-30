// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Vow renewal: a shore from above. An old letter with half a heart lies on the sand beside an open bottle. One tap: the tide comes
// in and leaves a second letter; the two edges meet, the heart is whole, and a wax seal holds them. Art: scripts/art/d_vow_renewal.py.
// Demo date: Saturday 13 November 2027 (free choice; after the monsoon and before Advent, which begins on 28 November).
export const config = design({
  id: 'vow-renewal-001', name: 'Second Letter', occasion: 'anniversary', for: ['vow-renewal'], titleSuffix: 'Vow renewal invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Ceremony date', time: 'Ceremony time' },
  card: { opens: 'Tap to bring the tide', style: 'Modern', palette: 'pastel',
    summary: 'A vow renewal invitation: guests tap, the tide brings in a second letter, and it joins the first so that two half hearts become one.',
    features: ['Tide opening with two love letters', 'Original seashore artwork', 'Ceremony and dinner timings', 'Countdown to sunset', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['La Belle Aurore', 'Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400', 'Karla:wght@400;600;700'],
  palette: { seaglass: '#DCEDE7', deep: '#17545C', sand: '#EADBBE', coral: '#B0483E', paper: '#FFFDF6' },
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'line', info: 'grid' },
  live: true, acts: { leave: [200, 500, 2.4], rsvp: { cam: [200, 530, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'A letter, many years later', sayKick: 'Saying yes again', prompt: 'Tap to bring the tide', label: 'Invitation: a renewal of vows',
    steps: [[20, 'tide'], [1080, 'bring'], [2250, 'join'], [2750, 'seal']], nameAt: 2700, leaveAt: 6200, bits: { n: 14, cls: 'vrGlint' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until we say it again', events: 'By the water', venue: 'Our stretch of beach', info: 'For your bag', rsvp: 'Will you stand with us?' },
  demo: {
    cover: { partnerA: 'Marilyn', partnerB: 'Savio', subtitle: 'are renewing their vows', heading: 'Fifteen years, one more promise', message: 'We wrote new letters to each other. We would like to read them aloud, with you beside us.', date: '2027-11-13', time: '16:45', city: 'Benaulim, Goa' },
    invite: { greeting: 'Dear friends and family', hosts: 'Marilyn & Savio Fernandes (demo)', request: 'With grateful hearts, we invite you to the renewal of vows of', message: 'The first time we were nervous and twenty-six. This time we know exactly what we are promising.', connector: '&' },
    events: [['The vows', '16:45', '17:30', 'Two letters, one short blessing and the sea behind us.', 'Linen, bare feet welcome'], ['Sunset toast', '17:45', '18:45', 'Kokum and lime coolers, and a glass for the grown-ups.'], ['Dinner in the garden', '19:00', '22:30', 'Goan fish curry, vegetable caldin, bebinca and a slow dance.']],
    venue: ['Casa Fernandes (demo)', 'Benaulim Beach Road, Benaulim, Goa', 'Blue gate where the lane meets the sand (demo)'],
    info: [['dress', 'Shoes', 'We stand on the sand. Leave heels at home.'], ['weather', 'Evening breeze', 'Bring a light shawl for after sunset.'], ['gift', 'A letter', 'No gifts. Write us two lines about your year.'], ['transport', 'Getting there', 'A shuttle leaves Madgaon station at 3:30 PM.']],
    rsvp: 'We are placing chairs on the sand, so please tell us how many.', deadline: '2027-11-01', closing: ['Come and hear the letters', 'You were there for the first promise, or for the years after it. Please be there for this one.', 'Marilyn & Savio']
  }
});
export default config;
