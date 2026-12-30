// The look this design had until 2026-12-30T11:09:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Baptism, Roman Catholic, in Goa. One touch lifts the silver shell; it tips, the water runs into the font and rings out, and the
// baptismal candle is lit. Wording follows the Catholic Order of Baptism of Children: reception at the door, the Word, water,
// chrism, white garment, lighted candle. Demo date: Sunday 11 April 2027, Third Sunday of Easter (Easter is 28 March 2027, so
// this is outside Lent). Art: scripts/art/d_baptism.py.
const ev = (name, start, end, venue, description, dressCode = '') => ({ name, date: '2027-04-11', start, end, venue, description, style: 'classic', tone: 'auto', dressCode });
export const config = design({
  id: 'baptism-001', name: 'Silver Shell', occasion: 'baby-shower', for: ['baptism'], titleSuffix: 'Baptism invitation',
  words: { name: 'Child’s name', sub: 'Line below the name', date: 'Baptism date', time: 'Church time' },
  card: { opens: 'Touch the still water', style: 'Minimal', palette: 'pastel',
    summary: 'A Catholic baptism invitation: still water in a stone font, seen from above. Your guest touches it three times, the light of a dove window comes up on it, and the child’s name appears.',
    features: ['Still water to touch', 'Window light that moves on it', 'Letter on the lace gown', 'Days on a hymn board', 'Church doors for every hour', 'Photos behind oyster-shell shutters', 'A dove that finds the church', 'Blue Goan tiles to turn', 'A guest book that writes the name', 'Nana’s bebinca, layer by layer'] },
  fonts: ['Libre Caslon Display', 'Mulish:wght@400;600;700'],
  palette: { mist: '#F4FAFB', water: '#9AD3E6', deep: '#1E5B75', silver: '#9FB3BF', gold: '#C9A24B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T02:51:00Z',
  opening: { kickerHi: '', kicker: 'Three touches of water', sayKick: 'The Baptism of', prompt: 'Touch the water', label: 'Invitation: a baptism' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the day', events: 'The morning', venue: 'Our parish church', info: 'Before you come', rsvp: 'Will you pray with us?', closing: 'With love and thanks' },
  demo: {
    cover: { partnerA: 'Elena Maria', subtitle: 'will receive the Sacrament of Baptism', heading: 'With thanks to God', message: 'Please join us as our daughter is welcomed into the Church.', date: '2027-04-11', time: '11:00', city: 'Margao, Goa' },
    invite: { greeting: 'Dear family and friends', hosts: 'Carol & Dylan Fernandes', request: 'invite you to the Baptism of their daughter', message: 'Her godparents are Melissa D’Souza and Kevin Pereira. She will wear the gown her grandmother stitched in 1991.' },
    events: { show: true, title: 'The morning', layout: 'spotlight', timer: 'none', items: [
      ev('Holy Baptism', '11:00', '11:45', 'St Anne’s Church', 'Father Agnelo welcomes Elena at the church door. After the readings come the water, the holy chrism, the white garment and the lighted candle.', 'Sunday best, light colours'),
      ev('Family photographs', '11:45', '12:15', 'St Anne’s Church', 'By the font first, then on the church steps with everyone.'),
      ev('Lunch at home', '12:45', '15:30', 'Fernandes home, Borda', 'Goan lunch on the verandah, and Nana’s bebinca to finish.')] },
    venue: ['St Anne’s Church', 'Margao, Goa', 'Side entrance near the old well'],
    info: [['clock', 'Please come by 10:50', 'The rite begins at the church door, so gather there with us first.'], ['camera', 'Photographs', 'Our photographer is at the font. Please keep phones away until the blessing.'], ['food', 'Lunch', 'Fish, meat and vegetarian dishes are labelled. Our house is five minutes away.'], ['gift', 'Gifts', 'A prayer for Elena in our guest book is all we ask.']],
    rsvp: 'Please tell us how many of you will join us for lunch.', deadline: '2027-04-04', closing: ['With love and thanks', 'Please keep Elena in your prayers. We look forward to seeing you in church.', 'Carol, Dylan & Elena']
  }
});
config.demo.gallery = { show: true, title: 'Those who will hold her hand', items: [{ photo: 'asset:bless', caption: 'Her godmother' }, { photo: 'asset:photo', caption: 'All of us, last Easter' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  bless: { src: `${LIB}family-mother-blessing.webp`, alt: 'A sample photograph of a mother and child' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
