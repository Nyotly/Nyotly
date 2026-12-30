import { design } from '../../kit.js';
// Children’s Day: a playground swing seen from the seat. The guest swings their legs up three times, the school drops away and at the top there is only sky, paper planes and the name (own.js).
// Artwork: lit children, roundabout, kulfis, crayon and tyre made by scripts/art/lit/baal.py. Children’s Day (Bal Diwas): 14 November; in 2027 a Sunday. The school is invented.
export const config = design({
  id: 'childrens-day-001', name: 'Paper Planes', occasion: 'education', for: ['childrens-day'], titleSuffix: 'Children’s Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. Children’s Day fair)', date: 'Children’s Day date', time: 'Gates open at' },
  card: { opens: 'Swing your legs up, three times', style: 'Playful', palette: 'light',
    summary: 'A Children’s Day invitation: a playground swing, seen from the seat. Your guest swings their legs up three times, the school drops away, and at the top there is nothing but sky and paper planes.',
    features: ['A swing to fly on', 'A roundabout with five children', 'Your words in the sandpit', 'Sleeps on a see-saw', 'Puppets, lemon and spoon, and kulfi', 'Photos in tyre swings', 'A paper plane to the green gate', 'Pinwheels for your notes', 'A crayon with the guest’s name', 'One last slide'] },
  fonts: ['Sniglet:wght@400;800', 'Mulish:wght@400;600;700;800'],
  palette: { sky: '#D9F1FE', blue: '#1660A0', red: '#E8432E', sun: '#FFD21F', grass: '#49AE4B', ink: '#23355E' }, coverWide: 'wide.svg',
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kicker: 'No bells today', sayKick: 'Come and play at', prompt: 'Swing your legs up', label: 'Invitation: Children’s Day at school' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Sleeps to go', events: 'The plan for the day', venue: 'Where the fun is', info: 'Before you come', rsvp: 'Who is coming to play?' },
  demo: {
    cover: { partnerA: 'Neem Tree School', subtitle: 'Children’s Day fair', heading: 'Bal Diwas · Nursery to Class 5', message: 'One morning with no bells and no homework. The teachers perform, the children clap.', date: '2027-11-14', time: '09:30', city: 'Jaipur, Rajasthan' },
    invite: { greeting: 'Dear parents and grandparents', hosts: 'The teachers of Neem Tree School (demo)', request: 'invite you and your child to the Children’s Day fair at', message: 'Children’s Day falls on a Sunday this year, so the whole family can come. We keep it on 14 November, the birthday of Jawaharlal Nehru, whom children called Chacha Nehru.' },
    events: [['The teachers’ show', '09:30', '10:15', 'A short play, two songs and a dance the staff have practised in secret.'], ['Games on the big field', '10:15', '12:00', 'Paper plane contest, lemon and spoon, sack race and a drawing corner.', 'Sports shoes and a cap'], ['Lunch under the neem', '12:00', '13:00', 'Pav bhaji, idli, fruit and kulfi. Every child takes home a box of crayons.']],
    venue: ['Neem Tree School (demo)', 'Malviya Nagar, Jaipur, Rajasthan', 'Green gate beside the park (demo)'],
    info: [['dress', 'Wear', 'Coloured clothes. No uniform today.'], ['gift', 'Bring', 'A water bottle and one old newspaper for planes.'], ['food', 'Food', 'All vegetarian. Tell us about any allergy.'], ['kids', 'Pick-up', 'Children leave only with a parent or guardian.']],
    rsvp: 'Tell us how many of you are coming, so there is enough kulfi.', deadline: '2027-11-10', closing: ['See you on the swings', 'Practise your best paper plane. The longest flight wins a prize.', 'Everyone at Neem Tree School']
  }
});
config.demo.gallery = { show: true, title: 'Prize for the longest swing', items: [{ photo: 'asset:ira', caption: 'Ira, Class 2, went round eleven times' }, { photo: 'asset:vihaan', caption: 'Vihaan, Class 3, still up there' }] };
config.assets = {
  ira: { src: '/assets/nyotly-birthday/02-children/girl-pink-floral-b.webp', alt: 'A sample photograph of a smiling girl' },
  vihaan: { src: '/assets/nyotly-birthday/02-children/boy-football-c.webp', alt: 'A sample photograph of a boy with a football' }
};
export default config;
