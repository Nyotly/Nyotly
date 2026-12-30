import { design } from '../../kit.js';
// Vow renewal: a closed shell on wet sand. The guest lifts the lid; two rings are inside, a wave comes up to the edge and two people are saying yes again (own.js). The couple is invented.
// Artwork: lit shell, rings, starfish, crab and boat made by scripts/art/lit/baal.py. Demo date: Saturday 13 November 2027 (free choice; after the monsoon and before Advent).
export const config = design({
  id: 'vow-renewal-001', name: 'Second Letter', occasion: 'anniversary', for: ['vow-renewal'], titleSuffix: 'Vow renewal invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Ceremony date', time: 'Ceremony time' },
  card: { opens: 'Lift the lid of the shell', style: 'Modern', palette: 'pastel',
    summary: 'A vow renewal invitation: a closed shell on wet sand. Your guest lifts the lid, two gold rings are waiting inside, and a wave comes up to hear two people say yes again.',
    features: ['A shell to open', 'Two chairs and what the tide brings', 'A letter whose heart comes together', 'Days written in the sand', 'Rings, a toast and a long table', 'Photos in driftwood', 'A crab who knows the way', 'Lifebuoys for your notes', 'A boat with the guest’s name', 'Two pairs of footprints'] },
  fonts: ['Gilda Display', 'Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,600;1,6..72,400', 'Karla:wght@400;600;700'],
  palette: { seaglass: '#DCEDE7', deep: '#17545C', sand: '#EADBBE', coral: '#B0483E', paper: '#FFFDF6' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Many years later', sayKick: 'Saying yes again', prompt: 'Lift the lid', label: 'Invitation: a renewal of vows' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Our witnesses', items: [{ photo: 'asset:anita', caption: 'Anita and Paul, who carry the rings' }, { photo: 'asset:rosa', caption: 'Rosa and Denzil, who danced till two' }] };
config.assets = {
  anita: { src: '/assets/nyotly-birthday/05-couples/couple-young-laughing-a.webp', alt: 'A sample photograph of two people laughing' },
  rosa: { src: '/assets/nyotly-birthday/05-couples/couple-forties-pink-saree-a.webp', alt: 'A sample photograph of two people smiling' }
};
export default config;
