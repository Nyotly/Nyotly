import { design } from '../../kit.js';
// New Year's Day: the sun is still in bed under a patchwork quilt. The guest pulls the quilt off and it wakes (own.js). Family and place are invented.
// Artwork: lit sun, quilt, sleeping dog, alarm clock and pines made by scripts/art/lit/savera.py. Sample date Saturday, 1 January 2028.
export const config = design({
  id: 'new-years-day-001', name: 'First Page', occasion: 'seasonal', for: ['new-years-day'], titleSuffix: 'New Year’s Day invitation',
  words: { name: 'Family or host name', sub: 'Line below the name', date: 'Date of the gathering', time: 'Start time' },
  card: { opens: 'Pull the quilt off the sun', style: 'Playful', palette: 'light',
    summary: 'A New Year’s Day invitation: the sun is still in bed, under a patchwork quilt. Your guest pulls the quilt off, it asks for five more minutes, and the first morning begins.',
    features: ['A sleeping sun to wake', 'A dog who may want a walk', 'Your words in a frosted window', 'Days on an alarm clock nobody set', 'Gumboots, a pancake and a letter to next year', 'Photos as postage stamps', 'A taxi up through the pines', 'Pine cones for your notes', 'The guest’s name on a tea bag tag', 'A resolution that gets smaller'] },
  fonts: ['Red Hat Display:wght@600;800', 'Red Hat Text:wght@400;500;600;700'],
  palette: { snow: '#FFFFFF', coral: '#F2553F', dawn: '#FFD6C4', frost: '#BFE3EA', ink: '#1F3A57' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T10:23:00Z',
  opening: { kicker: 'It is only nine', sayKick: 'Start the year with', prompt: 'Pull the quilt off', label: 'Invitation: New Year’s Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Pages still to turn', events: 'A slow first morning', venue: 'The first address of the year', info: 'What to bring', rsvp: 'Will you walk with us?' },
  demo: {
    cover: { partnerA: 'The Lyngdoh Family', subtitle: 'a walk and a brunch on 1 January', heading: 'New Year’s Day', message: 'No countdown and no loud music. Just clean air, good shoes and a big pot of tea.', date: '2028-01-01', time: '09:00', city: 'Shillong, Meghalaya' },
    invite: { blessing: '', greeting: 'Dear friends and neighbours', hosts: 'Banri & Kyrmen Lyngdoh', request: 'invite you to spend the first morning of the year with', message: 'Sleep a little, then join us. We walk up through the pines while the path is still empty, and come home to a warm kitchen.' },
    events: [['Walk through the pines', '09:00', '10:30', 'About three kilometres at an easy pace, with a stop for the view.', 'Warm layers, shoes with grip'], ['Brunch by the fire', '10:45', '12:30', 'Jadoh, a vegetable stew, pancakes with honey and Khasi oranges.'], ['One line for the year', '12:30', '13:00', 'Write one thing you want to do. We post it back to you in December.']],
    venue: ['Lyngdoh home', 'Laitumkhrah, Shillong, Meghalaya', 'White gate below the pine slope'],
    info: [['weather', 'It will be cold', 'Bring gloves and a cap. Mornings are near 5 °C.'], ['kids', 'Children and dogs', 'Both are welcome. Children hold a hand, dogs stay on a lead.'], ['diet', 'Food', 'Tell us if you are vegetarian or have an allergy.'], ['clock', 'Not a morning person', 'Skip the walk and come at a quarter to eleven.']],
    rsvp: 'Tell us how many cups to put out.', deadline: '2027-12-29', closing: ['See you on page one', 'Come as you are, a little sleepy is fine.', 'The Lyngdohs']
  }
});
config.demo.gallery = { show: true, title: 'First post of the year', items: [{ photo: 'asset:banri', caption: 'Banri, who made the marmalade' }, { photo: 'asset:kyrmen', caption: 'Kyrmen, who will carry the flask' }] };
config.assets = {
  banri: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  kyrmen: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
