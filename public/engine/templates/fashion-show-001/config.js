import { design } from '../../kit.js';
// Fashion show: a handloom with a little cloth on it. The guest throws the shuttle across, the loom takes over and the cloth grows down the screen (own.js). Studio and people are invented.
// Artwork: lit handloom lengths, shuttle, form and spools made by scripts/art/lit/kapda.py. Demo date: Friday, 20 August 2027.
export const config = design({
  id: 'fashion-show-001', name: 'Front Row', occasion: 'entertainment', for: ['fashion-show'], titleSuffix: 'Fashion show invitation',
  words: { name: 'Show or collection name', sub: 'Line below (e.g. season and label)', date: 'Date of the show', time: 'Show time' },
  card: { opens: 'Throw the shuttle', style: 'Editorial', palette: 'light',
    summary: 'A fashion show invitation: a handloom waits with a little cloth on it. Your guest throws the shuttle across, the loom takes over, the cloth grows down the screen and the name appears.',
    features: ['A loom that weaves', 'Three lengths of cloth that ripple', 'A woven label', 'Days on pattern paper with pins', 'Soda, a tailor’s form and a shuttle', 'Photos as pinned swatches', 'A cycle cart of cloth', 'Spools for your notes', 'The guest’s name woven in a tape', 'A form that changes clothes'] },
  fonts: ['League Gothic', 'Instrument Sans:wght@400;500;600;700'],
  palette: { white: '#FFFFFF', black: '#0B0B0D', acid: '#D6FF2E', grey: '#E9EAED', ink: '#0B0B0D' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'The loom is set', sayKick: 'First look', prompt: 'Slide the shuttle across', label: 'Invitation to a fashion show' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lights up in', events: 'Run of show', venue: 'Location', info: 'Your seat', rsvp: 'Confirm your seat', closing: 'See you at the show' },
  demo: {
    cover: { partnerA: 'Selvedge', subtitle: 'Handloom, cut sharp. Autumn Winter 2027', heading: 'Studio Ekaar runway show', message: 'Twenty-four looks in handwoven cotton and silk, shown in the mill where cloth was once made.', date: '2027-08-20', time: '20:00', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'For you and one guest', hosts: 'Studio Ekaar (demo)', request: 'invites you to the first showing of', message: 'Every metre was woven by nine families of weavers in Bhujodi, Kutch. Four of them will take the last walk with us.' },
    events: [['Doors and welcome', '19:15', '19:50', 'Collect your seat card at the red brick gate. Chilled kokum and jeera soda at the bar.', 'Black, white or handloom'], ['The show', '20:00', '20:25', 'Twenty-four looks, one walk. We start on time and doors close at eight.'], ['Meet the weavers', '20:30', '21:30', 'See the looms, touch the cloth and place early orders.']],
    venue: ['The Old Mill Shed (demo)', 'Asarwa, Ahmedabad, Gujarat', 'Enter from the water tower side (demo)'],
    info: [['info', 'Seating', 'Rows A to C are reserved. Your seat number is on your card.'], ['camera', 'Photos', 'Phones are welcome. Please keep the flash off.'], ['parking', 'Arriving', 'Valet at the north gate from seven.'], ['accessible', 'Step-free', 'Ramp and front row wheelchair spaces.']],
    rsvp: 'Seats are held by name. Please confirm for you and your guest.', deadline: '2027-08-14', closing: ['See you at the show', 'Wear something you will still love in ten years.', 'Studio Ekaar']
  }
});
config.demo.gallery = { show: true, title: 'Swatches', items: [{ photo: 'asset:tara', caption: 'Tara, opens in look one' }, { photo: 'asset:devansh', caption: 'Devansh, madder and black' }] };
config.assets = {
  tara: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  devansh: { src: '/assets/nyotly-birthday/04-adults/man-maroon-suit-b.webp', alt: 'A sample photograph of a man smiling' }
};
export default config;
