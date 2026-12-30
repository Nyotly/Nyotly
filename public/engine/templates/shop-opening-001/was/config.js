// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Shop Opening: a bazaar shopfront with a hand-painted board. The guest rolls up the painted shutter, the bulbs come on, a coconut
// is broken on the counter and the shop's name is painted on the board. The first bill goes into the red cloth-bound account book.
// Art: scripts/art/d_shop_opening.py. Demo date: Sunday 28 February 2027 (no muhurat is claimed; the family sets its own time).
export const config = design({
  id: 'shop-opening-001', name: 'Shutter Up', occasion: 'housewarming', for: ['shop-opening'], titleSuffix: 'Shop Opening invitation',
  words: { name: 'Shop name', sub: 'What you sell, in one line', date: 'Opening date', time: 'Opening time' },
  card: { opens: 'Roll up the painted shutter', summary: 'Roll up a painted shutter: the bulbs come on, a coconut is broken and the shop name appears on its hand-painted board. Below: opening puja, first sale, map and replies.', style: 'Traditional', palette: 'festive' },
  fonts: ['Shrikhand', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'], palette: ['#C62A1E', '#FFCF3A', '#14506B', '#7CC5AE'],
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'tiles', info: 'chips', head: 'badge' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 480, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 240, dir: -1 }, kickerHi: 'शुभ लाभ', kicker: 'A new shop in the bazaar', sayKick: 'Now open for you', prompt: 'Push the shutter up', label: 'Invitation: Shop Opening',
    steps: [[80, 'bulbs'], [650, 'nut']], nameAt: 1400 },
  music: { mood: 'festive' },
  titles: { countdown: 'Opening day begins in', events: 'Opening day', venue: 'Find the shop', rsvp: 'Coming on opening day?' },
  demo: {
    cover: { partnerA: 'Bansal & Daughters', subtitle: 'Spices, dry fruit and good tea', heading: 'Shop Opening', message: 'Thirty years behind other people’s counters, and now one of our own. Come and be among our first customers.', date: '2027-02-28', time: '10:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family, neighbours and customers', hosts: 'Mahesh Bansal with Kavya & Charu (demo)', request: 'invite you to the opening of our shop', message: 'We begin with a small puja and break the coconut. Then the first bill of the day is written in our new account book.' },
    events: [['Puja & coconut', '10:30', '11:15', 'A short puja with family and the neighbouring shopkeepers.'], ['Shutter up, first sale', '11:15', '12:00', 'The first bill goes to our oldest neighbour, Shanti ji.'], ['Open to everyone', '12:00', '20:00', 'Taste the roasted almonds, the masala chai and the fresh garam masala.']],
    venue: ['Bansal & Daughters (demo)', 'Shop 14, near Chandpole Bazar, Jaipur, Rajasthan', 'Yellow board, opposite the bangle shop (demo)'],
    info: [['gift', 'Sweets for all', 'A box of besan laddoos with every visit on opening day.'], ['parking', 'Parking', 'Use the public parking and walk three minutes.'], ['clock', 'Daily hours', '10 AM to 8:30 PM. Closed on Tuesday.'], ['contact', 'Home delivery', 'Ask at the counter for our phone order list.']],
    rsvp: 'A quick yes helps us order enough laddoos.', deadline: '2027-02-25', closing: ['The kettle is on', 'Your good wishes are our best opening. Please come, even if only for chai.', 'The Bansal family']
  }
});
export default config;
