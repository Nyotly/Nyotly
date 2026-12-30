import { design } from '../../kit.js';
// International Women's Day, 8 March (a Monday in 2027): a folded sheet of violet paper with half a woman drawn along the fold. The guest cuts round the line and it opens into six women holding
// hands (own.js). Mimosa is the flower of the day in Italy and beyond; violet has long been one of its colours. The page is about work and respect. Artwork: original NYOTLY drawings, in own.js.
export const config = design({
  id: 'international-womens-day-001', name: 'Mimosa & Paper', occasion: 'seasonal', for: ['international-womens-day'], titleSuffix: 'International Women’s Day invitation',
  words: { name: 'Name of the host or organisation', sub: 'Line below the name', date: 'Event date', time: 'Start time' },
  card: { opens: 'Cut the paper, open the chain', style: 'Modern', palette: 'pastel',
    summary: 'An International Women’s Day invitation: a folded sheet of violet paper and a pair of scissors. Your guest cuts along the line, and it opens into six women holding hands.',
    features: ['Scissors to guide by hand', 'Six women, six kinds of work', 'Letter from a typewriter', 'Days cross-stitched in a hoop', 'A book for every hour', 'Photos behind a paper-cut', 'A city bus and its driver', 'Seed packets for your notes', 'A bookplate with the guest’s name', 'A branch of mimosa'] },
  fonts: ['Syne:wght@600;700;800', 'Work Sans:wght@400;500;600;700'],
  palette: { lilac: '#E6D9FA', violet: '#5A2A8F', aubergine: '#2B1050', mimosa: '#F5BE1B', leaf: '#5E8773' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'International Women’s Day', sayKick: 'You are invited by', prompt: 'Cut along the line', label: 'Invitation: International Women’s Day' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days to go', events: 'The evening', venue: 'Find the hall', info: 'Plan your visit', rsvp: 'Save your place' },
  demo: {
    cover: { partnerA: 'Kaveri Women’s Circle', subtitle: 'An evening for the work women do', heading: '8 March, International Women’s Day', message: 'Six women from our city tell us how they built what they built. Come and listen, ask and applaud.', date: '2027-03-08', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear colleagues, neighbours and friends', hosts: 'The organising team (demo)', request: 'invite you to an evening of talks and honours with', message: 'A bus driver, a seed keeper, a surgeon, a welder, a football coach and a coder. Different work, the same steady effort. Everyone is welcome, men and children too.' },
    events: [['Coffee & the wall of names', '17:30', '18:15', 'Write the name of a woman who taught you something and add it to the wall.'], ['Six short talks', '18:15', '19:30', 'Ten minutes each, with sign language interpretation.'], ['Honours & open floor', '19:30', '20:30', 'We thank our speakers, then discuss fair pay and safer travel home.', 'Work clothes are perfect']],
    venue: ['Gulmohar Community Hall (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Five minutes from the metro (demo)'],
    info: [['accessible', 'Step-free hall', 'Ramp, front-row spaces and an accessible washroom.'], ['kids', 'Children’s corner', 'Two trained carers, books and snacks until nine.'], ['transport', 'Going home', 'A shared shuttle runs to the metro after the event.'], ['gift', 'No bouquets', 'Bring a book for the girls’ library shelf instead.']],
    rsvp: 'Entry is free. Tell us how many seats you need.', deadline: '2027-03-04', closing: ['Come for the stories', 'Bring a daughter, a son, a mother or the colleague who never takes credit.', 'Kaveri Women’s Circle']
  }
});
config.demo.gallery = { show: true, title: 'Two of the six', items: [{ photo: 'asset:kavya', caption: 'The coder, before coffee' }, { photo: 'asset:ritu', caption: 'The surgeon, off duty' }] };
config.assets = {
  kavya: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  ritu: { src: '/assets/nyotly-birthday/04-adults/woman-maroon-saree-b.webp', alt: 'A sample photograph of a woman in a saree' }
};
export default config;
