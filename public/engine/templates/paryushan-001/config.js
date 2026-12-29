import { design } from '../../kit.js';
// Paryushan: the guest draws a circle and a marble lotus opens its eight petals, one for each day; the hand of ahimsa is at its heart (own.js).
// Below are the things people take to samayik and pratikraman: charvalo, muhapatti, mala, sand clock, and the Kalpa Sutra.
// Art: scripts/art/d_paryushan.py and puja_pieces.py. Shvetambar Paryushan 2027: 28 August to 4 September (Samvatsari). A sangh's own panchang decides.
export const config = design({
  id: 'paryushan-001', name: 'Ashta Pankhudi', occasion: 'puja', for: ['paryushan'], titleSuffix: 'Paryushan invitation',
  words: { name: 'Sangh or family name', sub: 'Line below (e.g. invites you to Paryushan)', date: 'First day of Paryushan', time: 'Pravachan time' },
  card: { opens: 'Open the lotus of eight days', style: 'Traditional', palette: 'light',
    summary: 'A Paryushan invitation: your guest draws one slow circle, eight marble petals open for the eight days, and the hand of ahimsa is at the heart.',
    features: ['Lotus that opens day by day', 'A breath to keep with the lotus', 'Manuscript folio', 'Sand clock to turn', 'Eight days, petal by petal', 'Photos in a marble niche', 'Soft broom that clears the way', 'Notes in folded cloth', 'Guest’s name cut in marble', 'Five knots to untie'] },
  fonts: ['Marcellus', 'Alegreya Sans:wght@400;500;700', 'Tiro Devanagari Hindi'],
  palette: { marble: '#FBFAF6', sandal: '#84501F', gold: '#C79A4B', kesar: '#F5DDB0', ink: '#3A2A1D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'जय जिनेन्द्र', kicker: 'Eight days for the soul', sayKick: 'Paryushan Parva with', prompt: 'Draw a slow circle round the lotus', label: 'Invitation: Paryushan Parva' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Paryushan begins in', events: 'Our eight days', venue: 'At the upashray', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Shree Shantinath Jain Sangh', subtitle: 'invites you to eight days of Paryushan', heading: 'Paryushan Parva 2027', message: 'Eight days to slow down, listen, fast as far as we are able, and forgive.', date: '2027-08-28', time: '09:00', city: 'Paldi, Ahmedabad' },
    invite: { blessing: 'णमो अरिहंताणं', greeting: 'Jai Jinendra', hosts: 'Trustees and families of the sangh (demo)', request: 'invite you and your whole family to Paryushan with', message: 'Come for the whole eight days or for one quiet hour. Whatever tapasya you choose, small or large, we will be glad beside you.' },
    events: [['Daily pravachan', '09:00', '10:30', 'Every morning in the main hall. The Kalpa Sutra reading begins on the fourth day.', 'White or simple cotton', '2027-08-28'], ['Mahavir Janma Vanchan', '14:30', '17:00', 'We hear of the birth of Bhagwan Mahavir and Mata Trishala’s fourteen dreams.', '', '2027-09-01'], ['Samvatsari Pratikraman', '16:00', '19:15', 'We look back on the year and ask forgiveness of every living being.', '', '2027-09-04'], ['Parna', '07:30', '10:00', 'We serve those who fasted. Please come and honour them.', '', '2027-09-05']],
    venue: ['Shantinath Jain Upashray (demo)', 'Near Paldi cross roads, Ahmedabad, Gujarat', 'Behind the derasar (demo)'],
    info: [['etiquette', 'Please bring', 'Your katasanu, charvalo and muhapatti. We keep a few spare sets.'], ['diet', 'Food', 'Jain meals before sunset, no root or green vegetables. Boiled water all day.'], ['kids', 'Children', 'A pathshala corner each morning, with stories.'], ['info', 'Quiet hall', 'Phones off, and shoes outside, please.']],
    rsvp: 'Please tell us which days you will come, and if you are taking up a fast.', deadline: '2027-08-22', closing: ['Micchami Dukkadam', 'If we have hurt you in thought, word or deed, knowingly or unknowingly, we ask your forgiveness.', 'Shree Shantinath Jain Sangh']
  }
});
config.demo.gallery = { show: true, title: 'The sangh, last year', items: [{ photo: 'asset:elder', caption: 'Dada and Dadi’s first aththai' }, { photo: 'asset:photo', caption: 'Parna morning' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  elder: { src: `${LIB}family-grandparents-blessing.webp`, alt: 'A sample photograph of a family with grandparents' },
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' }
};
export default config;
