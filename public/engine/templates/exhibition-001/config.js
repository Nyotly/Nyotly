import { design } from '../../kit.js';
// Exhibition of useful things: a kettle on a striped plinth with its handle lying beside it. The guest puts the handle back, it clicks home and the lights come up (own.js). The design house and its people are invented.
// Artwork: lit kettle, lota, moodha and hand fan made by scripts/art/lit/kartik.py. Demo date: Saturday, 16 October 2027.
export const config = design({
  id: 'exhibition-001', name: 'Behind the Lines', occasion: 'corporate', for: ['exhibition'], titleSuffix: 'Exhibition invitation',
  words: { name: 'Exhibition title or company name', sub: 'What is on show', date: 'Opening date', time: 'Doors open at' },
  card: { opens: 'Put the handle back', style: 'Modern', palette: 'light',
    summary: 'An exhibition invitation: a steel kettle on a striped plinth, its handle lying beside it. Your guest puts the handle back, it clicks home, the lights come up and the title is on the wall.',
    features: ['A kettle your guest mends', 'Five objects on a turntable', 'A museum label for your words', 'Days behind sliding stripes', 'Hand fan, cane stool, brass and a repair table', 'Photos in glass cubes', 'A handcart to the black door', 'Tags on a pegboard for your notes', 'A plinth reserved in the guest’s name', 'A lens that finds the maker’s mark'] },
  fonts: ['Syne:wght@600;700;800', 'Work Sans:wght@400;600;700'],
  palette: { black: '#121212', white: '#F6F6F4', orange: '#FF7A2E', graphite: '#262524' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'One thing is broken', sayKick: 'You are invited to see', prompt: 'Put the handle back', label: 'Invitation to an exhibition' },
  music: { mood: 'elegant', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until the doors open', events: 'Opening day', venue: 'The gallery', info: 'Visitor notes', rsvp: 'Reserve a visit' },
  demo: {
    cover: { partnerA: 'Made to Last', subtitle: 'Sixty useful things from Indian homes', heading: 'Exhibition', message: 'A tiffin carrier, a brass lota, a cane moodha. Objects so good that nobody thought to redesign them.', date: '2027-10-16', time: '11:00', city: 'New Delhi' },
    invite: { blessing: '', greeting: 'Dear guest', hosts: 'Open Shelf Design House (demo)', request: 'invites you to its first public exhibition', message: 'Each object has been lent by a family who still uses it. Their stories are on the labels.' },
    events: [['Preview walk', '11:00', '12:00', 'Curator Rukmini Bhargava opens the hall and walks the first group through.'], ['Meet the makers', '12:30', '14:00', 'A cane weaver, a brass worker and a steel presser, with their tools.'], ['Repair table', '15:00', '18:00', 'Bring one broken thing from home. We will try to mend it with you.']],
    venue: ['Shed No. 4 Gallery (demo)', 'Okhla Industrial Area, New Delhi', 'Black door, orange handle (demo)'],
    info: [['clock', 'Open daily', '11 am to 7 pm until 24 October. Closed on Mondays.'], ['camera', 'Photographs', 'Welcome, without flash.'], ['accessible', 'Access', 'Step-free entrance, wheelchairs at the desk.'], ['kids', 'Children', 'There is a table of things they may touch.']],
    rsvp: 'Opening day is by reservation. Tell us how many of you will come.', deadline: '2027-10-12', closing: ['Look closely', 'You probably have one of these at home. We hope you see it differently.', 'Open Shelf Design House']
  }
});
config.demo.gallery = { show: true, title: 'On loan from', items: [{ photo: 'asset:rukmini', caption: 'Rukmini, two moodhas and a story' }, { photo: 'asset:iqbal', caption: 'Iqbal, the brass lota, on condition' }] };
config.assets = {
  rukmini: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  iqbal: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
