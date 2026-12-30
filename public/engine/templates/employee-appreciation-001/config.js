import { design } from '../../kit.js';
// Employee appreciation: an ordinary office at half past three, everybody behind a screen. The guest claps; with every clap more people get to their feet (own.js). The day falls in Ramzan 2027,
// so the food note offers an iftar table. Artwork: original NYOTLY drawings, in own.js. Demo date: Friday 5 March 2027 (the first Friday of March, kept by many offices as Employee Appreciation Day).
export const config = design({
  id: 'employee-appreciation-001', name: 'Wall of Thanks', occasion: 'corporate', for: ['employee-appreciation'], titleSuffix: 'Employee appreciation invitation',
  words: { name: 'Event or company name', sub: 'Line below (who it is for)', date: 'Event date', time: 'Start time' },
  card: { opens: 'Start the applause', style: 'Playful', palette: 'festive',
    summary: 'An employee appreciation invitation: an ordinary office on an ordinary afternoon. Your guest claps once, somebody looks up, and clap by clap the whole floor gets to its feet.',
    features: ['An applause to start', 'A wall of thank-you notes', 'Letter in an office envelope', 'Days on a punch clock', 'A medal for every hour', 'Photos in lit frames', 'A race on an office chair', 'Rubber stamps for your notes', 'A desk plate with the guest’s name', 'A laptop to shut'] },
  fonts: ['Grandstander:wght@600;700;800', 'Nunito Sans:wght@400;600;700'],
  palette: { sunshine: '#FFD34D', teal: '#0B5B5E', white: '#FFFFFF', orange: '#F47E40', mint: '#C9F0E4' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'Somebody should start clapping', sayKick: 'This one is for you', prompt: 'Clap your hands', label: 'Invitation to an employee appreciation event' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Until we say it aloud', events: 'An easy afternoon', venue: 'Same place, better food', info: 'Small things', rsvp: 'Will you be there?' },
  demo: {
    cover: { partnerA: 'Thank You, Team', subtitle: 'An afternoon for all 84 of us', heading: 'Employee appreciation day', message: 'For the late dispatches, the kind phone calls and the person who always refills the printer.', date: '2027-03-05', time: '15:30', city: 'Indore, Madhya Pradesh' },
    invite: { blessing: '', greeting: 'Dear colleagues', hosts: 'Paper Lantern Logistics (demo)', request: 'invites you to stop work early and be thanked properly', message: 'We asked everyone to write one note about someone who helped them this year. Come and read yours.' },
    events: [['Read the wall', '15:30', '16:15', 'Find the notes with your name on them. Take them home.'], ['Thank-yous, out loud', '16:15', '17:00', 'Short stories from each team, told by the people who were helped.'], ['Chaat and music', '17:00', '19:00', 'Live chaat counters, filter coffee and our own office band.', 'Anything comfortable']],
    venue: ['The Terrace, Head Office (demo)', 'Vijay Nagar, Indore, Madhya Pradesh', 'Lift to the sixth floor (demo)'],
    info: [['kids', 'Family', 'Bring up to two people from home.'], ['clock', 'Work', 'All shifts end at three that day.'], ['food', 'Food', 'Vegetarian, a Jain counter and an iftar table at sunset.'], ['transport', 'Going home', 'Office cabs leave at 7:15.']],
    rsvp: 'Tell us who is coming with you so that there is enough chaat.', deadline: '2027-03-01', closing: ['You did this', 'It was a good year because of how you treated each other. See you on the terrace.', 'Devika Malviya and the people team']
  }
});
config.demo.gallery = { show: true, title: 'People of the month, every month', items: [{ photo: 'asset:devika', caption: 'Devika, who refills the printer' }, { photo: 'asset:imran', caption: 'Imran, late dispatch, never late' }] };
config.assets = {
  devika: { src: '/assets/nyotly-birthday/04-adults/woman-lilac-dress-d.webp', alt: 'A sample photograph of a woman smiling' },
  imran: { src: '/assets/nyotly-birthday/04-adults/man-ivory-waistcoat-b.webp', alt: 'A sample photograph of a man with folded arms' }
};
export default config;
