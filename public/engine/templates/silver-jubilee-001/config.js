import { design } from '../../kit.js';
// Silver jubilee in Cuttack: a filigree peacock that has gone dark in its box. The guest rubs it with a soft cloth and the silver comes up wherever the finger goes (own.js). Family and place are invented.
// Artwork: lit silver filigree peacock, boat and dish made by scripts/art/lit/tarkasi.py. No fixed day; sample date Saturday, 11 December 2027.
export const config = design({
  id: 'silver-jubilee-001', name: 'Tarkasi Peacock', occasion: 'anniversary', for: ['silver-jubilee'], titleSuffix: 'Silver jubilee invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Celebration date', time: 'Start time' },
  card: { opens: 'Polish the silver peacock', style: 'Luxury', palette: 'dark',
    summary: 'A silver jubilee invitation: a filigree peacock from Cuttack, gone dark in its box. Your guest rubs it with a soft cloth, and the silver comes up wherever the finger goes.',
    features: ['Silver to polish by hand', 'One umbrella for two', 'Your words in a silver wire frame', 'Days on the good silver dish', 'A wedding photograph, Odissi and chhena poda', 'Photos in a locket', 'A filigree boat on the river', 'Silver spoons for your notes', 'The guest’s name in an ikat border', 'One newspaper to share'] },
  fonts: ['Bellefair', 'Mulish:wght@400;600;700', 'Noto Serif Oriya:wght@500'],
  palette: { aubergine: '#2B1A33', silver: '#DDE4EE', steel: '#7C95BF', plum: '#4A3358', white: '#F4F6FA' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:37:00Z',
  opening: { kicker: 'It has been in its box', sayKick: 'Twenty-five years of', prompt: 'Rub it with the cloth', label: 'Invitation: a silver jubilee' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'The evening begins in', events: 'The evening', venue: 'Where we meet', info: 'Good to know', rsvp: 'Will you join us?' },
  demo: {
    cover: { partnerA: 'Sasmita', partnerB: 'Debashish', subtitle: 'celebrate twenty-five years of marriage', heading: 'Silver jubilee', message: 'Married in Cuttack in 2002. Still sharing one newspaper and one umbrella.', date: '2027-12-11', time: '18:30', city: 'Cuttack, Odisha' },
    invite: { blessing: 'ରଜତ ଜୟନ୍ତୀ', greeting: 'Dear family and friends', hosts: 'Ankita & Soumya Mohanty', request: 'invite you to the silver jubilee of our parents', message: 'They will tell you not to make a fuss. Please come and help us make one.', connector: '&' },
    events: [['Welcome & photographs', '18:30', '19:15', 'Their wedding album is on the first table. Find yourself in it.', 'Silver, grey or deep blue'], ['Odissi recital', '19:30', '20:10', 'Three short pieces by Bou’s own students.'], ['Garlands & dinner', '20:15', '22:30', 'They exchange garlands once more, then dinner: dahi bara, dalma, chhena poda and more.']],
    venue: ['Mahanadi Hall', 'Ring Road, Cuttack, Odisha', 'Facing the river, near the old fort gate'],
    info: [['gift', 'Gifts', 'Your blessings are enough. No boxed gifts, please.'], ['food', 'Food', 'Separate vegetarian counters without onion and garlic.'], ['parking', 'Parking', 'Inside the compound, from the river side gate.'], ['accessible', 'Elders', 'A ramp and front seats are kept for grandparents.']],
    rsvp: 'Please tell us how many of you will come, so that nobody eats late.', deadline: '2027-12-01', closing: ['Come, sit with us', 'You have been part of these twenty-five years. The evening is for you too.', 'Ankita & Soumya']
  }
});
config.demo.gallery = { show: true, title: 'Kept in a locket', items: [{ photo: 'asset:then', caption: '2002, before the umbrella' }, { photo: 'asset:now', caption: 'Now, still the same umbrella' }] };
config.assets = {
  then: { src: '/assets/nyotly-birthday/05-couples/couple-thirties-maroon-e.webp', alt: 'A sample photograph of a young couple in maroon' },
  now: { src: '/assets/nyotly-birthday/05-couples/couple-fifties-b.webp', alt: 'A sample photograph of a couple in their fifties' }
};
export default config;
