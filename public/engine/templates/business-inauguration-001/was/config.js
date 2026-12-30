// The look this design had until 2026-12-30T11:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Business inauguration: a red cloth bahi-khata lies open at its first page. The guest carries a carved block from the kumkum dish and prints shubh, swastik and labh wherever they
// like (own.js). Below is a Sanganer block printer's workshop. Artwork: original NYOTLY drawings, in own.js.
// Demo date: Akshaya Tritiya (Akha Teej), Sunday 9 May 2027. The tithi ends about 9:03 AM and the Jaipur puja muhurat is 5:43 to 9:03 AM (Drik Panchang), so the puja is at 7:30.
export const config = design({
  id: 'business-inauguration-001', name: 'Shubh Labh', occasion: 'housewarming', for: ['business-inauguration'], titleSuffix: 'Business inauguration invitation',
  words: { name: 'Business or brand name', sub: 'Line below (e.g. opens its first ledger)', date: 'Inauguration date', time: 'Start time' },
  card: { opens: 'Print shubh labh in the red book', style: 'Traditional', palette: 'royal',
    summary: 'A business inauguration invitation: a red account book is open at its first page. Your guest carries a carved block from the kumkum and prints shubh, swastik and labh with it.',
    features: ['Kumkum block to print by hand', 'A cloth to print, flower by flower', 'Letter on a bolt that rolls out', 'Days lifted from an indigo vat', 'Printed cloth on the line for every hour', 'Photos under heavy blocks', 'A bicycle loaded with bales', 'Swatches with your notes', 'Guest’s name as the first entry', 'A red thread to tie the book'] },
  fonts: ['Anek Latin:wght@500;600;700;800', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { ledger: '#A5161D', page: '#FFFBEF', teal: '#12383A', brass: '#F0B94A', ink: '#2B1512' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T03:40:00Z',
  opening: { kickerHi: 'श्री गणेशाय नमः', kicker: 'The first page of a new business', sayKick: 'Now opening', prompt: 'Bring the block to the page', label: 'Invitation: a new business opens' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We open in', events: 'The opening day', venue: 'Our address', info: 'Before you come', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'Khandelwal & Daughters', subtitle: 'Block prints and home linen', heading: 'Business inauguration', message: 'Our father kept his accounts in a red book. On Akshaya Tritiya we open a new one, in our own names.', date: '2027-05-09', time: '07:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '॥ शुभ लाभ ॥', greeting: 'Dear friends & well-wishers', hosts: 'Ritu & Kavya Khandelwal', request: 'request your presence at the opening of our business', message: 'Come for the puja, stay for breakfast and see the workshop. Your good wishes are the first entry we want in the book.' },
    events: [['Ganesh and Lakshmi puja', '07:30', '08:30', 'Our family priest leads the puja and we mark the first page of the ledger.', 'Traditional or smart'], ['Breakfast together', '08:30', '09:30', 'Pyaaz kachori, poha, jalebi and chai in the courtyard.'], ['Doors open', '09:30', '12:00', 'See the printing tables, meet the printers and try a block yourself.']],
    venue: ['Khandelwal & Daughters', 'Sanganer, Jaipur, Rajasthan', 'Lane beside the old dye yard'],
    info: [['parking', 'Parking', 'Leave the car at the lane’s end. A helper will guide you.'], ['gift', 'Gifts', 'Your blessings are enough. Please bring no gifts.'], ['accessible', 'Step-free entry', 'The workshop and courtyard are on the ground floor.'], ['contact', 'Trade visitors', 'Tell us in your reply and we will set aside time to talk.']],
    rsvp: 'Please reply so that we can plan breakfast and seating.', deadline: '2027-05-02', closing: ['Be part of our first page', 'Thank you for the trust that brought us here.', 'Ritu & Kavya']
  }
});
config.demo.gallery = { show: true, title: 'The hands behind it', items: [{ photo: 'asset:ritu', caption: 'Ritu, who keeps the book' }, { photo: 'asset:kavya', caption: 'Kavya, who keeps the colours' }] };
config.assets = {
  ritu: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' },
  kavya: { src: '/assets/nyotly-birthday/04-adults/woman-gold-saree-laughing-a.webp', alt: 'A sample photograph of a woman in a saree' }
};
export default config;
