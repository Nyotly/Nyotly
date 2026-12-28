import { design } from '../../kit.js';
// Nikah: a Mughal garden from above, white marble with rose and emerald stone inlay. A star pool lies under rose petals; one sweep and the names
// are in the water. No figures. Art: 3D, scripts/art/bagh3d. Demo date: Friday 12 November 2027 (Jumada al-thani 1449; clear of Ramzan, 8 Feb to 9 Mar 2027,
// and of Muharram, which begins about 6 June 2027).
export const config = design({
  id: 'nikah-001', name: 'Marble & Rose', occasion: 'wedding', wedding: true, price: 999, for: ['nikah'], titleSuffix: 'Nikah invitation',
  card: { opens: 'Sweep the rose petals aside', style: 'Luxury', palette: 'light',
    summary: 'A nikah invitation in a Mughal garden, modelled in 3D and seen from above. Guests part the rose petals on a star pool and find your names in the water.',
    features: ['Rose petals guests part with a finger', 'A 3D garden of marble inlay and roses, with no figures', 'Bismillah in Arabic', 'A letter that unrolls', 'The evening, read by drawing the sun across the sky', 'A brass astrolabe for the days', 'Your story, written by a reed pen', 'Photographs as star tiles', 'Two family trees in cut stone', 'A book that writes every guest’s name', 'Romantic music'] },
  fonts: ['Bellefair', 'Hanken Grotesk:wght@400;500;600;700', 'Amiri:wght@400;700'],
  palette: { marble: '#FBF8F5', emerald: '#1B5E49', rose: '#C9536E', blush: '#FAE3DD', ink: '#12392F' },
  look: { foot: 'wide', cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T00:40:00Z', blessingLang: 'ar',
  live: true,
  order: ['cover', 'invite', 'events', 'couple', 'story', 'countdown', 'family', 'gallery', 'venue', 'stay', 'info', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
  opening: { type: 'own', kickerHi: 'بِسْمِ ٱللَّٰهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ', kickerLang: 'ar', sayKick: 'The nikah of', prompt: 'Sweep the petals aside', label: 'Invitation: a nikah' },
  music: { mood: 'romantic', optIn: true },
  titles: { countdown: 'Until we say qubool hai', events: 'The evening of the nikah', family: 'Two families', venue: 'The garden', info: 'For our guests', rsvp: 'Shall we keep your place?', closing: 'Remember us in your duas' },
  demo: {
    cover: { partnerA: 'Mehreen', partnerB: 'Faizan', heading: 'The nikah of', message: '', date: '2027-11-12', time: '16:15', city: 'New Delhi' },
    invite: { blessing: 'بِسْمِ ٱللَّٰهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ', greeting: 'Assalamu alaikum', hosts: 'Nasreen & Javed Kidwai', request: 'With gratitude to Allah, we request the honour of your presence at the nikah of our daughter', message: 'Please join us after Asr on Friday. Your company and your duas will make the evening complete.', connector: '&' },
    events: [['Nikah', '16:15', '17:15', 'The khutbah, the mehr, the ijab and qubool, and the signing of the nikahnama. We make dua together, then share dry dates and mishri.', 'Formal, ivory and pastels'], ['Maghrib & sherbet', '17:30', '18:30', 'Prayer space is ready for men and women. Rose sherbet is served on the lawn.'], ['Dinner', '19:00', '21:30', 'Old Delhi korma, biryani, a full vegetarian table and shahi tukda.'], ['Rukhsati', '21:45', '22:15', 'We send Mehreen off with flowers and prayers.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Nasreen & Javed Kidwai, New Delhi', groomTitle: 'Son of', groomFamily: 'Shaheen & Arif Beg, Agra', message: '' },
    venue: ['Bagh-e-Gulab', 'Mehrauli, New Delhi', 'White gate on the garden road'],
    info: [['clock', 'On time, please', 'The nikah begins at 4:15 PM, soon after Asr.'], ['essentials', 'Seating', 'There is family seating, and a separate area for ladies who prefer it.'], ['food', 'Food', 'All meat is halal. Vegetarian food has its own counter.'], ['gift', 'Gifts', 'Your duas are the only gift we ask for.']],
    rsvp: 'Kindly tell us how many of your family will come.', deadline: '2027-11-01', closing: ['Remember us in your duas', 'May Allah bless every home that joins us. We look forward to welcoming you.', 'The Kidwai and Beg families']
  }
});
// the parts of a wedding that the short form above has no words for
Object.assign(config.demo, {
  couple: { show: true, title: 'Mehreen and Faizan', nameA: 'Mehreen', bioA: 'Binds books, and can tell you the year of a page from its smell.', workA: 'Paper conservator', nameB: 'Faizan', bioB: 'Restores old gardens. Late to everything except planting season.', workB: 'Landscape architect' },
  story: { show: true, title: 'As it was written', intro: '', milestones: [
    { title: 'A torn map', when: 'Autumn 2023', text: 'He brought her a garden plan in eleven pieces. She asked for three weeks.', photo: '' },
    { title: 'Three weeks', when: 'And then three more', text: 'He came every Thursday to see how the map was doing.', photo: '' },
    { title: 'Two mothers, one tea', when: 'Spring 2026', text: 'It was meant to last an hour. They were still talking at Maghrib.', photo: '' },
    { title: 'Said yes', when: 'Eid, 2027', text: 'Both families were in the room. So was the map, framed.', photo: '' } ], coupleMessage: 'The next page is yours too.' },
  gallery: { show: true, title: 'From our album', items: [{ photo: 'asset:photo-pool', caption: 'The star pool' }, { photo: 'asset:photo-roses', caption: 'Roses along the water' }, { photo: 'asset:photo-inlay', caption: 'Four hundred years of patience' }] },
  contacts: { show: true, title: 'Ask us', items: [{ name: 'Sameer', role: 'Travel and stay', phone: '+91 98765 43210' }] },
  faq: { show: true, title: 'Questions', items: [{ q: 'Is there a prayer space?', a: 'Yes, for men and for women, beside the east lawn.' }, { q: 'May I bring my children?', a: 'Please do. Add them to your count when you reply.' }] }
});
config.demo.family.members = [{ name: 'Rukhsana Begum', relation: 'Grandmother of the bride', side: 'bride' }, { name: 'Sameer', relation: 'Brother of the bride', side: 'bride' }, { name: 'Zoya', relation: 'Sister of the groom', side: 'groom' }, { name: 'Imran Beg', relation: 'Uncle of the groom', side: 'groom' }];
config.assets = { 'photo-pool': { alt: 'A star shaped pool in a garden, seen from above', w: 1200, h: 1200 }, 'photo-roses': { alt: 'Rose beds beside a water channel', w: 1200, h: 900 }, 'photo-inlay': { alt: 'Flowers of coloured stone set in white marble', w: 1200, h: 900 } };
export default config;
