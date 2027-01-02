// The look this design had until 2026-12-30T11:38:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Team building: a boat seen from above, six oars on flat water. The guest pulls the oars back and lifts, and each pull sends the boat up the screen to the beach with the flag (own.js). The sail on
// the cover is a true tangram, all seven pieces. Artwork: original NYOTLY drawings, in own.js. Demo date: Saturday 20 March 2027 (after Ramzan, because the day includes a shared lunch).
export const config = design({
  id: 'team-building-001', name: 'Seven Pieces', occasion: 'corporate', for: ['team-building'], titleSuffix: 'Team building invitation',
  words: { name: 'Event or company name', sub: 'Line below (e.g. which team)', date: 'Date of the outing', time: 'Start time' },
  card: { opens: 'Row them ashore', style: 'Playful', palette: 'festive',
    summary: 'A team building invitation: one orange boat, six oars and flat water. Your guest pulls, lifts and pulls again, the boat slides past the buoy, and the crew jumps up as it reaches the beach.',
    features: ['Oars to pull', 'A crew that leans when told', 'A sail made of seven pieces', 'Letter in a bottle', 'Days in a life ring', 'Signal flags for every hour', 'Photos behind portholes', 'A crab who walks sideways', 'Knots to pull tight', 'A life jacket with the guest’s name'] },
  fonts: ['Lilita One', 'Lexend:wght@400;600;700'],
  palette: { sea: '#0F6E9B', orange: '#F26A1B', sun: '#FFC765', coral: '#F7595F', foam: '#E8F6F8' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-30T04:21:00Z',
  opening: { kicker: 'Everybody has an oar', sayKick: 'Come aboard for', prompt: 'Pull the oars back', label: 'Invitation to a team building day' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  titles: { countdown: 'We set off in', events: 'The day’s plan', venue: 'Where the boats are', info: 'Pack light', rsvp: 'Are you in the boat?' },
  demo: {
    cover: { partnerA: 'All in One Boat', subtitle: 'The design and support teams’ day out', heading: 'Team building day', message: 'No slides, no targets. One beach, six boats and a lunch we cook together.', date: '2027-03-20', time: '09:30', city: 'Alibag, Maharashtra' },
    invite: { blessing: '', greeting: 'Hello, crew', hosts: 'Blue Kettle Software', request: 'is taking you out of the office for a day', message: 'You will be in a boat with people you do not usually work with. That is the whole idea.' },
    events: [['Poha, chai and crews', '09:30', '10:00', 'The office bus leaves at six. Here you find out who is in your boat.'], ['Build and row', '10:00', '12:30', 'Six crews, six boats, one lap around the buoy. Guides are with every crew.', 'Clothes that can get wet'], ['Cook lunch together', '13:00', '15:00', 'Each crew makes one dish. The dishwashing is decided by the race.'], ['Beach games, then home', '15:30', '17:30', 'Lagori, a long walk or a nap under a tree. All three count.']],
    venue: ['Casuarina Beach Camp', 'Nagaon Beach, Alibag, Maharashtra', 'Follow the orange flags from the road'],
    info: [['essentials', 'Bring', 'Towel, spare clothes, cap and sunscreen.'], ['medical', 'Safety', 'Life jackets for all. No need to swim.'], ['food', 'Food', 'Vegetarian and fish. Tell us your allergies.'], ['accessible', 'Not rowing?', 'We need timekeepers and a loud cheering crew.']],
    rsvp: 'Please reply in time so that we can make fair crews.', deadline: '2027-03-15', closing: ['See you on deck', 'Seven pieces look like nothing much until someone puts them together.', 'Farhan, Lisa and the outing committee']
  }
});
config.demo.gallery = { show: true, title: 'Seen from the cabin', items: [{ photo: 'asset:lisa', caption: 'Lisa, who will shout the timing' }, { photo: 'asset:farhan', caption: 'Farhan, who cannot swim, and is coming' }] };
config.assets = {
  lisa: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
  farhan: { src: '/assets/nyotly-birthday/04-adults/man-denim-shirt-c.webp', alt: 'A sample photograph of a man laughing' }
};
export default config;
