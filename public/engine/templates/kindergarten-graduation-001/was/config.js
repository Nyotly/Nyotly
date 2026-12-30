// The look this design had until 2026-12-30T11:52:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Kindergarten graduation: a wooden shape sorter and three blocks, A, B and C. The guest pushes each through its own hole; at the third the lid flies up and out comes a small cap (own.js).
// Indian preschools hold it at the end of the school year in March; the demo uses Saturday, 13 March 2027 (after Eid al-Fitr, before Holi on 22 March). Artwork: original NYOTLY drawings, in own.js.
export const config = design({
  id: 'kindergarten-graduation-001', name: 'A B Cap', occasion: 'education', for: ['kindergarten-graduation'], titleSuffix: 'Kindergarten Graduation invitation',
  words: { name: 'Event, child or school name', sub: 'Line below (e.g. class and school)', date: 'Graduation date', time: 'Start time' },
  card: { opens: 'Post the A, B and C', style: 'Playful', palette: 'festive',
    summary: 'A kindergarten graduation invitation: a wooden shape sorter and three blocks. Your guest posts A, B and C through the right holes, the lid flies up and out comes a tiny graduation cap.',
    features: ['A shape sorter to solve', 'A drawing that is never finished', 'Letter on four-line paper', 'A bear to tuck in for the sleeps', 'A school bag for every hour', 'Photos under crayon scribbles', 'A tricycle on its way', 'Peg puzzles for your notes', 'A coat peg with the guest’s name', 'One shoe to tie'] },
  fonts: ['Mali:wght@600;700', 'Andika:wght@400;700'],
  palette: { paper: '#FFFFFF', blue: '#1C5FB3', red: '#E8402F', yellow: '#FFC61A', green: '#35A64B', ink: '#22356B' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'Somebody small has big news', sayKick: 'Hip hip hooray for', prompt: 'Put each block in its hole', label: 'Invitation: Kindergarten Graduation' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Sleeps until cap day', events: 'Our big morning', venue: 'Where we play', info: 'For our families', rsvp: 'Will you clap for us?' },
  demo: {
    cover: { partnerA: 'Our Little Graduates', subtitle: 'UKG 2027, Gulmohar Nest Preschool', heading: 'We finished kindergarten', message: 'We can write our names, tie one shoe and count to a hundred. Come and see.', date: '2027-03-13', time: '10:00', city: 'Kochi, Kerala' },
    invite: { greeting: 'Dear families', hosts: 'Teacher Anju Mathew and Teacher Rekha Nair', request: 'invite you to celebrate', message: 'Thirty-two children are moving up to Class 1. They will sing, tell you what they want to be, and collect their very first scroll.' },
    events: [['Caps on', '09:30', '09:55', 'Leave your child with the class teacher. We help with gowns and caps.', 'School uniform'], ['Songs & little speeches', '10:00', '10:45', 'Two action songs, then each child says one line at the mike.'], ['Scrolls & the cap toss', '10:45', '11:20', 'Every name is called. Then all the caps go up together.'], ['Snacks & photo corner', '11:20', '12:00', 'Idli, banana chips, juice and a rainbow wall for your photographs.']],
    venue: ['Gulmohar Nest Preschool', 'Panampilly Nagar, Kochi, Kerala', 'The green gate beside the park'],
    info: [['kids', 'What to bring', 'A water bottle and one favourite book. We have the caps.'], ['camera', 'Photographs', 'Please photograph only your own child while on stage.'], ['food', 'Allergies', 'Tell us when you reply. All snacks are nut-free.'], ['parking', 'Parking', 'Along the park road. Please keep the gate clear.']],
    rsvp: 'Tell us your child’s name and how many of you will come.', deadline: '2027-03-09', closing: ['Next stop, Class 1', 'Thank you for every packed snack box and every bedtime story.', 'All of us at Gulmohar Nest']
  }
});
config.demo.gallery = { show: true, title: 'Who drew on these?', items: [{ photo: 'asset:anju', caption: 'Teacher Anju, who knows every name' }, { photo: 'asset:rekha', caption: 'Teacher Rekha, who finds every lost shoe' }] };
config.assets = {
  anju: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  rekha: { src: '/assets/nyotly-birthday/04-adults/woman-magenta-saree-d.webp', alt: 'A sample photograph of a woman in a saree' }
};
export default config;
