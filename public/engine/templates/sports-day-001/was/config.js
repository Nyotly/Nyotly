// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Sports day: a lemon on a spoon and ten metres to go. The guest carries it up the lane; keep it steady or it rolls off (own.js). School and staff are invented.
// Artwork: lit spoon, lemon, field flags and torch made by scripts/art/lit/mela.py. No fixed date in the year; sample date Saturday, 27 November 2027.
export const config = design({
  id: 'sports-day-001', name: 'Four Lanes', occasion: 'education', for: ['sports-day'], titleSuffix: 'Sports Day invitation',
  words: { name: 'Event or school name', sub: 'Line below (e.g. your school’s name)', date: 'Sports day date', time: 'Start time' },
  card: { opens: 'Carry the lemon home', style: 'Playful', palette: 'light',
    summary: 'A school Sports Day invitation: a lemon on a spoon and ten metres to go. Your guest carries it up the lane, the ribbon breaks, and the class goes wild.',
    features: ['A lemon and spoon race', 'A tug of war to win', 'Your words on a march-past banner', 'Days on a running number', 'A march, hoops, a relay and a flying slipper', 'Photos as gold medals', 'The torch on its way to the ground', 'Field flags for your notes', 'A cup for the guest’s loud cheering', 'A wave in the stand'] },
  fonts: ['Big Shoulders Display:wght@800;900', 'Barlow:wght@400;500;600;700'],
  palette: { sky: '#EAF6FE', tartan: '#DA4C37', turf: '#2B8039', royal: '#1D5FC2', ink: '#13233F' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T09:26:00Z',
  opening: { kicker: 'Do not drop it', sayKick: 'Come and cheer at', prompt: 'Carry the lemon', label: 'Invitation: School Sports Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Days of practice left', events: 'Order of events', venue: 'The ground', info: 'Pack for the sun', rsvp: 'Coming to cheer?' },
  demo: {
    cover: { partnerA: 'Sports Day 2027', subtitle: 'Saptaparni Valley School', heading: 'On your marks, parents', message: 'Four houses, one track and a lot of shouting. Come and cheer for every child.', date: '2027-11-27', time: '08:00', city: 'Dehradun, Uttarakhand' },
    invite: { greeting: 'Dear parents', hosts: 'Coach Harpreet Gill and the sports team', request: 'invite you to our Sports Day', message: 'Every child from Nursery to Class 8 will run, jump or balance a lemon. The march past begins at eight sharp.' },
    events: [['March past & oath', '08:00', '08:30', 'Children report by 7:30. The four houses march in with the school band, and the captains take the oath.', 'House T-shirt'], ['Little ones first', '08:40', '09:40', 'Nursery to Class 2: frog jump, lemon and spoon, and a sack race.'], ['Track races', '09:50', '11:20', 'Classes 3 to 8: 50 m, 100 m and the 4 × 100 m house relay.'], ['Parents’ race & medals', '11:30', '12:15', 'Wear shoes you can run in. Then we give the medals and the house trophy.']],
    venue: ['Saptaparni Valley School Ground', 'Rajpur Road, Dehradun, Uttarakhand', 'Enter by the pavilion gate'],
    info: [['weather', 'Sun and shade', 'Bring a cap. Tents are set up along the home straight.'], ['food', 'Water and fruit', 'Water points on both sides. Oranges and bananas for all runners.'], ['medical', 'First aid', 'A doctor and nurse will be at the red tent all morning.'], ['kids', 'Going home', 'Take your child from the class tent after the medals.']],
    rsvp: 'Tell us how many will come, and if you will run the parents’ race.', deadline: '2027-11-22', closing: ['See you at the finish line', 'Bring your loudest voice.', 'Team Saptaparni']
  }
});
config.demo.gallery = { show: true, title: 'On the podium', items: [{ photo: 'asset:runner', caption: 'Kabir, Class 6, fastest in blue house' }, { photo: 'asset:spoon', caption: 'Tara, Class 2, has never dropped a lemon' }] };
config.assets = {
  runner: { src: '/assets/nyotly-birthday/02-children/boy-football-c.webp', alt: 'A sample photograph of a boy with a football' },
  spoon: { src: '/assets/nyotly-birthday/02-children/girl-sunflowers-hat-d.webp', alt: 'A sample photograph of a girl in a hat' }
};
export default config;
