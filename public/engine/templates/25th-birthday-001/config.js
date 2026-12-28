import { design } from '../../kit.js';
// 25th birthday: out of a matchbox. The guest strikes one match and twenty-five catch; the age lies on the table in matches, and one may be moved (own.js).
// Demo date: Saturday 20 November 2027.
export const config = design({
  id: '25th-birthday-001', name: 'Twenty-Five Matches', occasion: 'birthday', for: ['25th-birthday'], titleSuffix: '25th birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. is a quarter of a century old)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Strike the match, light all 25', style: 'Modern', palette: 'festive',
    summary: 'A 25th birthday invitation out of a matchbox: strike one match and twenty-five catch, then move a single match on the table and make him ten years older.',
    features: ['A match you strike at real speed', 'A matchstick puzzle on the first page', 'The evening in books of matches', 'Matches that light when touched', 'Photographs in their own boxes', 'One match burning every minute', 'A fuse that runs to the venue', 'Small print in big pictures', 'A reply that pushes a box open', 'Twenty-five flames at the end'] },
  fonts: ['Anton', 'Archivo:wght@400;500;600;700;800'],
  palette: { orange: '#FF6A1A', cream: '#FFF1D6', red: '#D3281C', yellow: '#FFC02E', plum: '#7A1F0A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T11:14:00Z', first: '2026-12-25T20:35:15Z',
  live: true,
  opening: { type: 'own', kicker: 'One match. Twenty-⁠five to go.', prompt: 'Strike the match, fast', label: 'Invitation: a 25th birthday party' },
  music: { mood: 'festive', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  titles: { countdown: 'Days on the clock', events: 'How it burns down', venue: 'Where the fire is', info: 'Before you come', rsvp: 'Coming?' },
  demo: {
    cover: { partnerA: 'Karthik', subtitle: 'is a quarter of a century old', heading: 'Twenty-five, all at once', message: 'He asked for a quiet dinner. We heard “everyone he has ever met, a dosa counter and karaoke”.', date: '2027-11-20', time: '19:00', city: 'Chennai, Tamil Nadu' },
    invite: { greeting: 'Dear friends, old and new', hosts: 'Divya, Farhan & Preethi (demo)', request: 'his flatmates of four years, invite you to the 25th birthday of', message: 'Come if you knew him at five, fifteen or last Friday. There will be a photo from each.' },
    events: [['Doors and dosas', '19:00', '20:15', 'Podi dosa, mini idli and filter coffee from a live counter.'], ['Twenty-five photos', '20:15', '20:45', 'One from every year. He has not seen the list.'], ['Cake, then karaoke', '20:45', '23:00', 'Twenty-five candles, one breath. After that, the microphone is open.']],
    venue: ['The Print Shed (demo)', 'Alwarpet, Chennai, Tamil Nadu', 'Behind the old press building (demo)'],
    info: [['gift', 'Bring', 'One printed photo of you with Karthik.'], ['weather', 'Rain plan', 'It is November. The hall is fully covered.'], ['parking', 'Parking', 'Two-wheelers inside, cars on the next street.'], ['dress', 'Wear', 'Anything orange, red or loud.']],
    rsvp: 'Say yes, and tell us which year you met him.', deadline: '2027-11-14', closing: ['Bring your own spark', 'We will bring the cake, the extinguisher and the bad singing.', 'Divya, Farhan & Preethi']
  }
});
Object.assign(config.demo, {
  star: { show: true, title: 'Karthik brand', photo: 'asset:karthik', line: 'Lights up any room. Often by accident.', text: '', facts: [{ k: 'Made in', v: 'Chennai, November 2002' }, { k: 'Contents', v: 'One opinion on every dosa' }, { k: 'Caution', v: 'Do not hand him a microphone' }] },
  gallery: { show: true, title: 'Twenty-five years, boxed', items: [{ photo: 'asset:boy', caption: 'Year six. The bow tie was his idea' }, { photo: 'asset:friends', caption: 'Year nineteen, flat number two' }, { photo: 'asset:poppers', caption: 'Year twenty-four, and the neighbours' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  karthik: { src: `${LIB}04-adults/man-denim-shirt-c.webp`, alt: 'A sample portrait' },
  boy: { src: `${LIB}02-children/boy-suspenders-laughing-a.webp`, alt: 'A laughing boy' },
  friends: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a picture together' },
  poppers: { src: `${LIB}23-birthday-moments/moment-confetti-poppers.webp`, alt: 'Friends with confetti' }
};
export default config;
