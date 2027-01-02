// The look this design had until 2026-12-30T03:40:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Business inauguration: a red cloth bahi-khata (the traditional account book) lies open at its first page. A carved wooden block,
// dipped in kumkum, comes down and prints the first mark: shubh, swastik, labh. Then the lamp lights and the name appears.
// Art: scripts/art/d_business_inauguration.py. Demo date: Akshaya Tritiya (Akha Teej), Sunday 9 May 2027. The tithi ends about 9:03 AM and the Jaipur puja muhurat is 5:43 to 9:03 AM (Drik Panchang), so the puja is at 7:30.
export const config = design({
  id: 'business-inauguration-001', name: 'Shubh Labh', occasion: 'housewarming', for: ['business-inauguration'], titleSuffix: 'Business inauguration invitation',
  words: { name: 'Business or brand name', sub: 'Line below (e.g. opens its first ledger)', date: 'Inauguration date', time: 'Start time' },
  card: { opens: 'Press the kumkum block', style: 'Traditional', palette: 'royal',
    summary: 'A business inauguration invitation: guests press a carved block onto a new red ledger, and it prints shubh, swastik and labh in kumkum.',
    features: ['Kumkum block print opening', 'Original red bahi-khata artwork', 'Room for your brand name', 'Puja and welcome timings', 'Countdown to the opening', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Anek Latin:wght@500;600;700;800', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { ledger: '#A5161D', page: '#FFFBEF', teal: '#12383A', brass: '#F0B94A', ink: '#2B1512' },
  look: { foot: 'scene', cover: 'card', cards: 'list', count: 'strip', info: 'list', head: 'left' },
  live: true, acts: { leave: [200, 560, 2.4], rsvp: { cam: [200, 540, 390], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'श्री गणेशाय नमः', kicker: 'The first page of a new business', sayKick: 'Now opening', prompt: 'Press the kumkum block', label: 'Invitation: a new business opens',
    steps: [[330, 'print'], [650, 'lift'], [1050, 'lit']], nameAt: 1800, bits: { n: 18, cls: 'blkbits' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'We open in', events: 'The opening day', venue: 'Our address', info: 'Before you come', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'Khandelwal & Daughters', subtitle: 'Block prints and home linen', heading: 'Business inauguration', message: 'Our father kept his accounts in a red book. On Akshaya Tritiya we open a new one, in our own names.', date: '2027-05-09', time: '07:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '॥ शुभ लाभ ॥', greeting: 'Dear friends & well-wishers', hosts: 'Ritu & Kavya Khandelwal (demo)', request: 'request your presence at the opening of our business', message: 'Come for the puja, stay for breakfast and see the workshop. Your good wishes are the first entry we want in the book.' },
    events: [['Ganesh and Lakshmi puja', '07:30', '08:30', 'Our family priest leads the puja and we mark the first page of the ledger.', 'Traditional or smart'], ['Breakfast together', '08:30', '09:30', 'Pyaaz kachori, poha, jalebi and chai in the courtyard.'], ['Doors open', '09:30', '12:00', 'See the printing tables, meet the printers and try a block yourself.']],
    venue: ['Khandelwal & Daughters (demo)', 'Sanganer, Jaipur, Rajasthan', 'Lane beside the old dye yard (demo)'],
    info: [['parking', 'Parking', 'Leave the car at the lane’s end. A helper will guide you.'], ['gift', 'Gifts', 'Your blessings are enough. Please bring no gifts.'], ['accessible', 'Step-free entry', 'The workshop and courtyard are on the ground floor.'], ['contact', 'Trade visitors', 'Tell us in your reply and we will set aside time to talk.']],
    rsvp: 'Please reply so that we can plan breakfast and seating.', deadline: '2027-05-02', closing: ['Be part of our first page', 'Thank you for the trust that brought us here.', 'Ritu & Kavya']
  }
});
export default config;
