import { design } from '../../kit.js';
// Nikah: a white marble arch with rose and emerald stone inlay. A curtain of roses and jasmine hangs in it, as it hangs between
// bride and groom at many South Asian nikahs. One touch: it parts on a Mughal garden and two pens sign the nikahnama. No figures.
// Art: scripts/art/d_nikah.py. Demo date: Friday 12 November 2027 (Jumada al-thani 1449; clear of Ramzan, 8 Feb to 9 Mar 2027,
// and of Muharram, which begins about 6 June 2027).
export const config = design({
  id: 'nikah-001', name: 'Marble & Rose', occasion: 'wedding', wedding: true, price: 999, for: ['nikah'], titleSuffix: 'Nikah invitation',
  card: { opens: 'Sweep the rose petals aside', style: 'Luxury', palette: 'light',
    summary: 'A Nikah invitation: guests sweep rose petals off a garden pool and find the names in the water. The page is a Mughal garden seen from above, with one channel of water running through it.',
    features: ['A pool of petals guests sweep with a finger', 'Water that runs the length of the page', 'Marble platforms, each its own shape', 'Bismillah in Arabic', 'Nikah, dinner and rukhsati timings', 'Both families named', 'Countdown to the nikah', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Bellefair', 'Hanken Grotesk:wght@400;600;700', 'Amiri:wght@400;700'],
  palette: { marble: '#FBF8F5', emerald: '#1B5E49', rose: '#C9536E', blush: '#FAE3DD', ink: '#12392F' },
  look: { foot: 'wide', cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:35:15Z', coverWide: 'wide.svg', blessingLang: 'ar',
  live: true,
  opening: { kickerHi: 'بِسْمِ ٱللَّٰهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ', kickerLang: 'ar', sayKick: 'The nikah of', prompt: 'Sweep the petals aside', label: 'Invitation: a nikah' },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until we say qubool hai', events: 'The evening of the nikah', family: 'Two families', venue: 'The garden', info: 'For our guests', rsvp: 'Shall we keep your place?', closing: 'Remember us in your duas' },
  demo: {
    cover: { partnerA: 'Mehreen', partnerB: 'Faizan', heading: 'The nikah of', message: '', date: '2027-11-12', time: '16:15', city: 'New Delhi' },
    invite: { blessing: 'بِسْمِ ٱللَّٰهِ ٱلرَّحْمَٰنِ ٱلرَّحِيمِ', greeting: 'Assalamu alaikum', hosts: 'Nasreen & Javed Kidwai (demo)', request: 'With gratitude to Allah, we request the honour of your presence at the nikah of our daughter', message: 'Please join us after Asr on Friday. Your company and your duas will make the evening complete.', connector: '&' },
    events: [['Nikah', '16:15', '17:15', 'The khutbah, the mehr, the ijab and qubool, and the signing of the nikahnama. We make dua together, then share dry dates and mishri.', 'Formal, ivory and pastels'], ['Maghrib & sherbet', '17:30', '18:30', 'Prayer space is ready for men and women. Rose sherbet is served on the lawn.'], ['Dinner', '19:00', '21:30', 'Old Delhi korma, biryani, a full vegetarian table and shahi tukda.'], ['Rukhsati', '21:45', '22:15', 'We send Mehreen off with flowers and prayers.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Nasreen & Javed Kidwai, New Delhi', groomTitle: 'Son of', groomFamily: 'Shaheen & Arif Beg, Agra', message: '' },
    venue: ['Bagh-e-Gulab (demo)', 'Mehrauli, New Delhi', 'White gate on the garden road (demo)'],
    info: [['clock', 'On time, please', 'The nikah begins at 4:15 PM, soon after Asr.'], ['essentials', 'Seating', 'There is family seating, and a separate area for ladies who prefer it.'], ['food', 'Food', 'All meat is halal. Vegetarian food has its own counter.'], ['gift', 'Gifts', 'Your duas are the only gift we ask for.']],
    rsvp: 'Kindly tell us how many of your family will come.', deadline: '2027-11-01', closing: ['Remember us in your duas', 'May Allah bless every home that joins us. We look forward to welcoming you.', 'The Kidwai and Beg families']
  }
});
export default config;
