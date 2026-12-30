// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Baptism, Roman Catholic, in Goa. One touch lifts the silver shell; it tips, the water runs into the font and rings out, and the
// baptismal candle is lit. Wording follows the Catholic Order of Baptism of Children: reception at the door, the Word, water,
// chrism, white garment, lighted candle. Demo date: Sunday 11 April 2027, Third Sunday of Easter (Easter is 28 March 2027, so
// this is outside Lent). Art: scripts/art/d_baptism.py.
const ev = (name, start, end, venue, description, dressCode = '') => ({ name, date: '2027-04-11', start, end, venue, description, style: 'classic', tone: 'auto', dressCode });
export const config = design({
  id: 'baptism-001', name: 'Silver Shell', occasion: 'baby-shower', for: ['baptism'], titleSuffix: 'Baptism invitation',
  words: { name: 'Child’s name', sub: 'Line below the name', date: 'Baptism date', time: 'Church time' },
  card: { opens: 'Pour water from the shell', style: 'Minimal', palette: 'pastel',
    summary: 'A Catholic baptism invitation: guests touch a silver shell, water pours into the stone font, the baptismal candle is lit and the child’s name appears.',
    features: ['Pouring shell opening', 'Original font, dove window and white garment artwork', 'Church and lunch timings', 'Parents and godparents named', 'Church with Google Maps', 'Guest RSVP', 'Quiet, gentle music'] },
  fonts: ['Libre Caslon Display', 'Mulish:wght@400;600;700'],
  palette: { mist: '#F4FAFB', water: '#9AD3E6', deep: '#1E5B75', silver: '#9FB3BF', gold: '#C9A24B' },
  look: { foot: 'scene', cover: 'poster', cards: 'plain', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Water, light and a name', sayKick: 'The Baptism of', prompt: 'Touch the silver shell', label: 'Invitation: a baptism',
    steps: [[50, 'lift'], [900, 'pour'], [1700, 'light'], [2700, 'calm']], nameAt: 2300, leaveAt: 5900, bits: { n: 14, cls: 'bpBit' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the day', events: 'The morning', venue: 'Our parish church', info: 'Before you come', rsvp: 'Will you pray with us?', closing: 'With love and thanks' },
  demo: {
    cover: { partnerA: 'Elena Maria', subtitle: 'will receive the Sacrament of Baptism', heading: 'With thanks to God', message: 'Please join us as our daughter is welcomed into the Church.', date: '2027-04-11', time: '11:00', city: 'Margao, Goa' },
    invite: { greeting: 'Dear family and friends', hosts: 'Carol & Dylan Fernandes (demo)', request: 'invite you to the Baptism of their daughter', message: 'Her godparents are Melissa D’Souza and Kevin Pereira. She will wear the gown her grandmother stitched in 1991.' },
    events: { show: true, title: 'The morning', layout: 'spotlight', timer: 'none', items: [
      ev('Holy Baptism', '11:00', '11:45', 'St Anne’s Church (demo)', 'Father Agnelo welcomes Elena at the church door. After the readings come the water, the holy chrism, the white garment and the lighted candle.', 'Sunday best, light colours'),
      ev('Family photographs', '11:45', '12:15', 'St Anne’s Church (demo)', 'By the font first, then on the church steps with everyone.'),
      ev('Lunch at home', '12:45', '15:30', 'Fernandes home, Borda (demo)', 'Goan lunch on the verandah, and Nana’s bebinca to finish.')] },
    venue: ['St Anne’s Church (demo)', 'Margao, Goa', 'Side entrance near the old well (demo)'],
    info: [['clock', 'Please come by 10:50', 'The rite begins at the church door, so gather there with us first.'], ['camera', 'Photographs', 'Our photographer is at the font. Please keep phones away until the blessing.'], ['food', 'Lunch', 'Fish, meat and vegetarian dishes are labelled. Our house is five minutes away.'], ['gift', 'Gifts', 'A prayer for Elena in our guest book is all we ask.']],
    rsvp: 'Please tell us how many of you will join us for lunch.', deadline: '2027-04-04', closing: ['With love and thanks', 'Please keep Elena in your prayers. We look forward to seeing you in church.', 'Carol, Dylan & Elena']
  }
});
export default config;
