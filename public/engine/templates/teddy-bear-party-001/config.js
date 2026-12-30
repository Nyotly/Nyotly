import { design } from '../../kit.js';
// Teddy bear party: the big bear has lost an eye. The guest carries the button back to his face; it is stitched on, he blinks and everybody waves (own.js). Our own bears, no known character.
// Artwork: lit bears, honey pot, dipper and wagon made by scripts/art/lit/mela.py. Sample date: Sunday 21 November 2027.
export const config = design({
  id: 'teddy-bear-party-001', name: 'Button and Zip', occasion: 'parties', for: ['teddy-bear-party'], titleSuffix: 'Teddy bear party invitation', single: true,
  words: { name: 'Child and teddy', sub: 'Line below the names', date: 'Party date', time: 'Start time' },
  card: { opens: 'Give the bear his button back', style: 'Playful', palette: 'pastel',
    summary: 'A teddy bear picnic invitation: the big bear has lost an eye. Your guest carries the button back to his face, it is stitched on, he blinks, and every bear in the room waves.',
    features: ['A button to put back', 'A picnic blanket seen from above', 'Your words on a patchwork quilt', 'Days knitted into a jumper', 'A name tag, a honey jar and a hospital bed', 'Photos in a bear hug', 'A red wagon following paw prints', 'Peek-a-boo bears for your notes', 'A tag for the guest’s own bear', 'A tummy to tickle'] },
  fonts: ['Chelsea Market', 'Nunito Sans:wght@400;600;700;800'],
  palette: { honey: '#FFD985', caramel: '#EBA03C', gingham: '#2F62B8', sky: '#BFE0FF', strawberry: '#E8465A' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Bholu has lost an eye', sayKick: 'Bring your bear to', prompt: 'Give him his button', label: 'Invitation: a teddy bear party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Hugs in', events: 'A day for bears', venue: 'Bear country', info: 'For you and your bear', rsvp: 'How many paws?' },
  demo: {
    cover: { partnerA: 'Jasleen & Bholu', subtitle: 'are having a teddy bear picnic', heading: 'One girl, one bear, one very big blanket', message: 'Please come with your favourite teddy. Old ones, patched ones and ones with one eye are the best ones.', date: '2027-11-21', time: '11:00', city: 'Chandigarh' },
    invite: { greeting: 'Dear children and dear bears', hosts: 'Gurleen & Harpreet Bedi', request: 'invite you and your teddy to a picnic with', message: 'Bholu is five, the same as Jasleen. He was washed specially for this.' },
    events: [['Bear check-in', '11:00', '11:30', 'Every teddy gets a name tag, a ribbon and a place on the blanket.', 'Something blue, something you can sit in'], ['Honey picnic', '11:30', '12:45', 'Honey sandwiches, aloo patties, strawberries and cake.'], ['Teddy hospital and march', '12:45', '14:00', 'Grown-ups sew loose buttons, children bandage sore paws, then march around the garden.']],
    venue: ['Bedi home garden', 'Sector 8, Chandigarh', 'Follow the paw prints from the gate'],
    info: [['gift', 'Bring one teddy', 'Write its name on a label so nobody goes home with the wrong bear.'], ['medical', 'Allergies', 'No nuts in our food. There is honey, so none for babies under one. Tell us about others.'], ['kids', 'Grown-ups', 'Stay for the picnic. There is a bench and hot chai.'], ['weather', 'If it is cold', 'The blanket moves indoors, bears first.']],
    rsvp: 'Tell us how many children. Every child may bring one bear.', deadline: '2027-11-17', closing: ['Bear hugs until Sunday', 'We will keep a sunny corner of the blanket for you both.', 'Jasleen, Bholu and family']
  }
});
config.demo.gallery = { show: true, title: 'The two hosts', items: [{ photo: 'asset:jasleen', caption: 'Jasleen, five, has the honey' }, { photo: 'asset:cousin', caption: 'Cousin Simran, bringing a rabbit. It is allowed' }] };
config.assets = {
  jasleen: { src: '/assets/nyotly-birthday/02-children/girl-teddy-hug-a.webp', alt: 'A sample photograph of a girl hugging her teddy' },
  cousin: { src: '/assets/nyotly-birthday/02-children/girl-bunny-hug-d.webp', alt: 'A sample photograph of a girl holding a soft toy' }
};
export default config;
