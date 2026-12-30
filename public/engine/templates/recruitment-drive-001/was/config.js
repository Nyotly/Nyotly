// The look this design had until 2026-12-30T11:20:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Recruitment drive: a glass revolving door on a bright corridor. The guest pushes it round and every quarter turn somebody from a different team steps out (own.js). Careful wording: no
// promise of a job, no fee, what to bring. Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 20 February 2027 (free choice; no fixed observance).
export const config = design({
  id: 'recruitment-drive-001', name: 'Open Doors', occasion: 'corporate', for: ['recruitment-drive'], titleSuffix: 'Recruitment drive invitation',
  words: { name: 'Event or company name', sub: 'Line below (roles or teams)', date: 'Date of the drive', time: 'Doors open at' },
  card: { opens: 'Push the revolving door', style: 'Modern', palette: 'light',
    summary: 'A recruitment drive invitation: a tall glass revolving door. Your guest pushes it round, and at every turn somebody from a different team steps out to say good morning.',
    features: ['A revolving door to push', 'A corridor of doors to knock on', 'Letter pushed out under a door', 'Days on a token machine', 'A hat for every hour', 'Passport photos in a strip', 'An auto in the lanes', 'A tick list of what to bring', 'A locker with the guest’s name', 'A handshake to finish'] },
  fonts: ['Familjen Grotesk:wght@500;600;700', 'Figtree:wght@400;600;700'],
  palette: { mint: '#D3F3E3', green: '#0B6346', navy: '#14305C', yellow: '#FFC845', coral: '#FF7A59' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'Four teams behind one door', sayKick: 'Come and meet', prompt: 'Push the door round', label: 'Invitation to a recruitment drive' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'Doors open in', events: 'How the day goes', venue: 'Where to come', info: 'Please bring', rsvp: 'Save your place', closing: 'See you there' },
  demo: {
    cover: { partnerA: 'Kopai Kitchens', subtitle: 'Cooks, planners, store staff and food testers', heading: 'Walk-in recruitment drive', message: 'We are opening a second kitchen in June and looking for 40 people to run it with us.', date: '2027-02-20', time: '09:30', city: 'Bhubaneswar, Odisha' },
    invite: { blessing: '', greeting: 'Dear applicant', hosts: 'The people team, Kopai Kitchens', request: 'invites you to a day of short, friendly interviews at', message: 'Freshers are welcome. You will meet the person you would work with, see the kitchen and get an answer by email within ten days.' },
    events: [['Register', '09:30', '14:00', 'Collect a token at the front desk. Tea is on the left.'], ['See the kitchen', '10:00', '15:00', 'A short walk with the head cook, every half hour.', 'Closed shoes, please'], ['Meet your team', '10:30', '16:00', 'One conversation of about 20 minutes, in Odia, Hindi or English.']],
    venue: ['Kopai Kitchens, Unit 1', 'Mancheswar Industrial Estate, Bhubaneswar, Odisha', 'Green gate, next to the water tank'],
    info: [['essentials', 'Your papers', 'Two copies of your résumé and one photo ID.'], ['clock', 'About two hours', 'Come at any time before two o’clock.'], ['accessible', 'Step-free entry', 'Tell us if you need help on the day.'], ['info', 'No fee, ever', 'We never ask for money. Attending does not guarantee a job.']],
    rsvp: 'Register now for a shorter wait. You can also just walk in.', deadline: '2027-02-18', closing: ['Come as you are', 'Bring your questions too. We like people who ask them.', 'The people team, Kopai Kitchens']
  }
});
config.demo.gallery = { show: true, title: 'Two copies, blue background', items: [{ photo: 'asset:imran', caption: 'The one who reads every résumé' }, { photo: 'asset:sravani', caption: 'The one who will show you round' }] };
config.assets = {
  imran: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' },
  sravani: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' }
};
export default config;
