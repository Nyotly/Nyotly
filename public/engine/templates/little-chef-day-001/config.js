import { design } from '../../kit.js';
// Little Chef Day: a ball of dough and a rolling pin. The guest rolls it flat, four biscuits hop out of the sheet and put their hats on (own.js). The school and its cooks are invented; no fire, no nuts and no egg.
// Artwork: lit biscuits, chef's hat and rolling pin made by scripts/art/lit/kartik.py. Demo date: Wednesday, 20 October 2027, International Chefs Day.
export const config = design({
  id: 'little-chef-day-001', name: 'Stir, Little Chef', occasion: 'education', for: ['little-chef-day'], titleSuffix: 'Little Chef Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Little Chef Day date', time: 'Start time' },
  card: { opens: 'Roll the dough flat', style: 'Playful', palette: 'festive',
    summary: 'A Little Chef Day invitation for schools: a ball of dough and a rolling pin. Your guest rolls it flat, four smiling biscuits hop out and put on their chef hats.',
    features: ['Dough your guest rolls out', 'Four biscuits with chef hats', 'An apron with your words on it', 'Days on a kitchen timer', 'Soap bubbles, a big bowl and the tasting table', 'Photos on plates, with hats on', 'A biscuit that runs to school', 'Cookie cutters for your notes', 'The guest’s name in icing', 'A jar whose lid will not stay on'] },
  fonts: ['Titan One', 'Nunito Sans:wght@400;600;700'],
  palette: { butter: '#FFE98F', gingham: '#2F6FC4', tomato: '#E4502E', leaf: '#3AA66B', navy: '#12305E' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'Something needs rolling', sayKick: 'Aprons on for', prompt: 'Roll it up and down', label: 'Invitation: Little Chef Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Ready to serve in', events: 'On the menu', venue: 'Find our kitchen', info: 'Before you pack the apron', rsvp: 'Shall we set a plate?' },
  demo: {
    cover: { partnerA: 'Little Chef Day', subtitle: 'Neem Tree Primary School (demo)', heading: 'Nursery to Class 2', message: 'Our youngest cooks will mix, roll and decorate without any fire, and then serve you a plate they made themselves.', date: '2027-10-20', time: '09:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: '', greeting: 'Dear parents', hosts: 'Kavita Rathore, Primary Coordinator (demo)', request: 'and sixty small cooks invite you to', message: 'We chose International Chefs Day for it. Come hungry, say yes to seconds, and ask your child for the recipe.' },
    events: [['Hands, hats and aprons', '09:30', '10:00', 'Everyone washes hands, puts on a paper chef hat and meets the helpers.', 'Uniform and apron'],
      ['Cooking without fire', '10:00', '11:15', 'Fruit chaat, cucumber sandwiches and bhel at three low tables. Teachers do all the cutting with knives.'],
      ['The tasting table', '11:15', '12:15', 'Parents taste, children explain. Each child takes home a recipe card.']],
    venue: ['Neem Tree Primary School (demo)', 'Bapu Nagar, Jaipur, Rajasthan', 'Activity hall, ground floor'],
    info: [['info', 'Allergies', 'Tell us about any food allergy when you reply.'], ['dress', 'Please send', 'An apron with a name tag and a small towel.'], ['food', 'All vegetarian', 'No nuts and no egg at any table.'], ['parking', 'Drop-off', 'Use the side gate from nine o’clock.']],
    rsvp: 'Tell us who is coming, so our cooks can count the plates.', deadline: '2027-10-15', closing: ['See you at the tasting table', 'Come a little hungry.', 'The Little Chefs']
  }
});
config.demo.gallery = { show: true, title: 'Two of our cooks', items: [{ photo: 'asset:kabir', caption: 'Kabir, head of cucumbers' }, { photo: 'asset:ziya', caption: 'Ziya, tasted everything first' }] };
config.assets = {
  kabir: { src: '/assets/nyotly-birthday/02-children/boy-green-shirt-d.webp', alt: 'A sample photograph of a smiling boy' },
  ziya: { src: '/assets/nyotly-birthday/02-children/girl-floral-dress-e.webp', alt: 'A sample photograph of a smiling girl' }
};
export default config;
