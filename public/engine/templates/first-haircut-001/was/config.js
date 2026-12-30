// The look this design had until 2026-12-30T10:01:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// First haircut: a retro children's barber shop. Teddy goes first. One tap, the scissors close, and the ribboned curl drifts down
// into its keepsake envelope while the mirror lights up. A secular family party, not a mundan. Art: scripts/art/d_first_haircut.py.
// Demo date: Sunday 11 April 2027 (chosen freely).
export const config = design({
  id: 'first-haircut-001', name: 'First Curl', occasion: 'baby-shower', for: ['first-haircut'], titleSuffix: 'First haircut invitation',
  words: { name: 'Child’s name', sub: 'Line below (e.g. is getting a first haircut)', date: 'Haircut date', time: 'Party time' },
  card: { opens: 'Pump the chair up', style: 'Playful', palette: 'pastel',
    summary: 'A first haircut invitation in a children’s barber shop: teddy goes first. Your guest works the lever until he can see himself, the bulbs come on, and one curl drops.',
    features: ['A barber chair to pump up', 'Six haircuts for one teddy', 'Letter between two barber poles', 'Days on a queue ticket', 'Slips the scissors cut free', 'Photos in a mirror with bulbs', 'A curl that rolls home', 'Lollipops to unwrap', 'A keepsake envelope to sign', 'A floor to sweep'] },
  fonts: ['Shrikhand', 'Figtree:wght@400;600;700'],
  palette: { mint: '#BFE5D3', red: '#B9281C', cream: '#FFF5E3', green: '#1B5347', honey: '#F2B84B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: '', kicker: 'Teddy goes first', sayKick: 'A little trim for', prompt: 'Pump the lever down', label: 'Invitation: a first haircut party' },
  eyebrows: { events: 'Your ticket' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the first snip', events: 'In the big red chair', venue: 'Find the striped pole', info: 'Before the snip', rsvp: 'Shall we save you a lollipop?' },
  demo: {
    cover: { partnerA: 'Ruhaan', subtitle: 'is getting his very first haircut', heading: 'One small snip', message: 'The curls have reached his eyes. Come and hold his hand, or at least his teddy.', date: '2027-04-11', time: '10:30', city: 'Mangaluru, Karnataka' },
    invite: { blessing: 'One curl to keep', greeting: 'Dear aunties, uncles and cousins', hosts: 'Priscilla & Nelson Sequeira', request: 'invite you to the first haircut of their son', message: 'He is fourteen months old and very fond of these curls. So are we. One will go into an envelope for his memory box.' },
    events: [['The first snip', '10:30', '11:15', 'Grandpa makes the first cut. The barber does the careful part.'], ['Photos in the chair', '11:15', '11:45', 'Every child gets a turn in the chair and a striped cape.', 'Mint, red or stripes'], ['Brunch and cake', '11:45', '13:30', 'Neer dosa, chicken sukka, veg stew and a barber pole cake.']],
    venue: ['The Little Chair Salon', 'Kadri, Mangaluru, Karnataka', 'Lane beside the park'],
    info: [['info', 'Just a trim', 'A few curls only. This is a family party, not a mundan.'], ['kids', 'Little guests', 'Toys, books and a quiet corner are ready. Lollipops and balloons are for over-fours only.'], ['camera', 'Photos', 'Please keep the flash off near his eyes.'], ['gift', 'Gifts', 'A note for his memory box is plenty.']],
    rsvp: 'Tell us how many children are coming, so there are enough lollipops.', deadline: '2027-04-05', closing: ['See you by the red chair', 'He may cry, he may laugh. Either way there will be cake.', 'Priscilla, Nelson & Ruhaan']
  },
  blessingLang: 'en'
});
config.demo.gallery = { show: true, title: 'The before pictures', items: [{ photo: 'asset:kids', caption: 'The curls, last month' }, { photo: 'asset:elder', caption: 'Grandpa, who will do the honours' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' },
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' }
};
export default config;
