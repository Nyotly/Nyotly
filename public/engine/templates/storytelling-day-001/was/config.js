// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// World Storytelling Day, 20 March every year: a small tent put up in the school library, zipped shut. The guest pulls the zip up; warm light comes out, and two shadows (own.js). The first story is a
// real Panchatantra tale: the rabbit who outwits the elephant king. Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 20 March 2027.
export const config = design({
  id: 'storytelling-day-001', name: 'Torchlight Tales', occasion: 'education', for: ['storytelling-day'], titleSuffix: 'Storytelling Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Storytelling Day date', time: 'Start time' },
  card: { opens: 'Unzip the tent', style: 'Playful', palette: 'dark',
    summary: 'A Storytelling Day invitation: a small tent in the school library, zipped shut, and something moving inside. Your guest pulls the zip up, warm light falls out, and the elephant king looks round.',
    features: ['A tent to unzip', 'Shadow animals to make', 'Letter that was a paper boat', 'A firefly for every night left', 'Stories told by animals', 'Photos found by torch', 'The elephant king on the path', 'Quilt patches for your notes', 'A cushion with the guest’s name', 'A story that grows by one line'] },
  fonts: ['Chelsea Market', 'Andika:wght@400;700'],
  palette: { night: '#26327C', torch: '#FFD98A', coral: '#E8574A', lagoon: '#2E9C95', violet: '#7A5BC4' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'Shh. Somebody is in there', sayKick: 'Come and listen at', prompt: 'Pull the zip up', label: 'Invitation: Storytelling Day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Lights out in', events: 'Tonight’s stories', venue: 'Where the tent is', info: 'Bring with you', rsvp: 'Save us a cushion?' },
  demo: {
    cover: { partnerA: 'Storytelling Day', subtitle: 'Moonflower Lane School', heading: 'An evening of torches and tales', message: 'We are putting up a blanket tent in the library. Parents and grandparents sit on the floor too.', date: '2027-03-20', time: '17:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear families', hosts: 'Meher Wadia, Librarian', request: 'and the children of Classes 1 to 4 invite you to', message: 'On World Storytelling Day we close the books, switch off the lights and tell stories aloud, the way our grandparents did.' },
    events: [['The rabbit and the elephant king', '17:30', '18:00', 'A Panchatantra tale in shadow play, told in English and Marathi.'],
      ['Grandparents’ corner', '18:00', '18:40', 'Three grandparents tell a story from their own childhood.', 'Pyjamas are welcome'],
      ['The whale who lost her song', '18:50', '19:20', 'A new story written and voiced by Class 4.']],
    venue: ['Moonflower Lane School Library', 'Aundh, Pune, Maharashtra', 'First floor, above the art room'],
    info: [['essentials', 'A cushion', 'We sit on the floor. Chairs are kept for grandparents.'], ['kids', 'A small torch', 'With your child’s name on it, please.'], ['food', 'Warm milk and biscuits', 'Served at 6:40, with a no-milk choice.'], ['camera', 'No flash, please', 'It scares the shadows away.']],
    rsvp: 'Tell us how many listeners will come, and if a grandparent has a story to tell.', deadline: '2027-03-16', closing: ['And then what happened?', 'Come on the twentieth and find out.', 'Meher and the storytellers']
  }
});
config.demo.gallery = { show: true, title: 'Two of the tellers', items: [{ photo: 'asset:meher', caption: 'Meher ma’am, who does all the voices' }, { photo: 'asset:dada', caption: 'Kabir’s uncle, who knows one good ghost' }] };
config.assets = {
  meher: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
  dada: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
