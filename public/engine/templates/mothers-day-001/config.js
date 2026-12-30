import { design } from '../../kit.js';
// Mother's Day: her steel cupboard and the bunch of keys she wears at her waist. The guest turns the key and the door opens on the sarees and the letters she kept (own.js). Artwork: lit pieces
// made by scripts/art/lit/maa.py. Second Sunday of May: 9 May 2027, which is also Pochishe Boishakh.
export const config = design({
  id: 'mothers-day-001', name: 'Every Letter She Kept', occasion: 'seasonal', for: ['mothers-day'], titleSuffix: 'Mother’s Day invitation',
  words: { name: 'Mother’s name', sub: 'Line below the name', date: 'Date of the lunch', time: 'Arrival time' },
  card: { opens: 'Turn the key to her cupboard', style: 'Floral', palette: 'pastel',
    summary: 'A Mother’s Day invitation: her steel cupboard and the bunch of keys she wears at her waist. Your guest turns the key, and the door opens on the sarees and the letters she kept.',
    features: ['A key to turn in her cupboard', 'Her sewing machine to run', 'Letter folded in three', 'Days on the pressure cooker', 'Something from her kitchen for every hour', 'Photos in her mirror', 'The way home in crayon', 'Buttons to sew on for your notes', 'A hoop with the guest’s name', 'A chair she is to sit in'] },
  fonts: ['Rufina:wght@400;700', 'Nunito Sans:wght@400;600;700'],
  palette: { peach: '#FBCDB6', cream: '#FFEFE4', rosewood: '#7C3530', carnation: '#C8485F', leaf: '#6E9163' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T05:23:00Z',
  opening: { kicker: 'She keeps everything', sayKick: 'This Mother’s Day is for', prompt: 'Turn her key', label: 'Invitation: a Mother’s Day lunch' },
  music: { mood: 'romantic', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until her Sunday', events: 'How the day goes', venue: 'At home, as she likes it', info: 'Small requests', rsvp: 'Will you be at her table?' },
  demo: {
    cover: { partnerA: 'Sharmila Sengupta', subtitle: 'our mother, and yours for the afternoon', heading: 'A Mother’s Day lunch for', message: 'She has cooked for every one of us. This Sunday we cook, and she sits down first.', date: '2027-05-09', time: '12:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear aunts, cousins and neighbours', hosts: 'Shreya, Tathagata & Mitali (demo)', request: 'invite you to a Mother’s Day lunch for', message: 'We found our old school letters in her drawer, all of them. Please bring one for her to keep: a page, a card or two lines.' },
    events: [['Tea & her favourite chair', '12:00', '13:00', 'Darjeeling tea, nimki and a garland of stories.', 'Soft cottons, it will be warm'], ['Lunch, cooked by us', '13:00', '14:30', 'Shukto, dal, kosha mangsho and mishti doi. We are practising.'], ['Letters & old songs', '14:30', '16:00', 'We read a few letters aloud. It is Pochishe Boishakh too, so she picks the Tagore songs.']],
    venue: ['Sengupta home (demo)', 'Jodhpur Park, Kolkata, West Bengal', 'Second floor, green gate (demo)'],
    info: [['gift', 'Bring a letter', 'No presents, please. Your handwriting is enough.'], ['kids', 'Little ones', 'Crayons and paper are on the balcony.'], ['food', 'Food', 'A vegetarian lunch is ready as well.'], ['accessible', 'Lift', 'The lift works, and we will meet you at the gate.']],
    rsvp: 'Tell us how many plates to set. She will ask.', deadline: '2027-05-04', closing: ['Come hungry, bring a letter', 'She will say you should not have. Then she will keep it for ever.', 'Shreya, Tathagata & Mitali']
  }
});
config.demo.gallery = { show: true, title: 'In her mirror', items: [{ photo: 'asset:sharmila', caption: 'Ma, told not to smile' }, { photo: 'asset:shreya', caption: 'Shreya, who has the same smile' }] };
config.assets = {
  sharmila: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' },
  shreya: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
