// The look this design had until 2026-12-30T07:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Thank-you gathering (family and friends, not business): three brown-paper parcels on a plum check cloth. Each string is untied,
// the paper folds away and shows a jar of marmalade, a flower card and a basket of marigolds. Art: scripts/art/d_thank_you_gathering.py.
// Demo date: Saturday 21 August 2027 (Raksha Bandhan is 17 August, Janmashtami 25 August).
export const config = design({
  id: 'thank-you-gathering-001', name: 'Brown Paper & String', occasion: 'personal', for: ['thank-you-gathering'], titleSuffix: 'Thank-you gathering invitation',
  words: { name: 'Title (e.g. Thank You, All)', sub: 'Line below (e.g. who is saying thank you)', date: 'Date', time: 'Start time' },
  card: { opens: 'Untie three paper parcels', style: 'Traditional', palette: 'pastel',
    summary: 'A thank-you lunch invitation: guests untie three brown-paper parcels, and a card, a jar of marmalade and a basket of marigolds appear with your thanks.',
    features: ['Three parcels to untie', 'Original kraft-paper artwork', 'Room for your thank-you note', 'Programme for the day', 'Venue with Google Maps', 'Guest RSVP', 'Warm music'] },
  fonts: ['Young Serif', 'Karla:wght@400;500;600;700'],
  palette: { kraft: '#C99A66', cream: '#FBF5EA', sage: '#A9BB9A', plum: '#5B2A48', marigold: '#F08A14' },
  look: { foot: 'scene', cover: 'split', cards: 'plain', count: 'strip', info: 'notes', head: 'left' },
  live: true, acts: { leave: [200, 560, 2.4], rsvp: { cam: [200, 560, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Something small for you', sayKick: 'From our home to yours', prompt: 'Untie the three parcels', label: 'Invitation: a thank-you gathering',
    eachWait: 700, steps: [[50, 'glow']], nameAt: 700, leaveAt: 4300 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Lunch is in', events: 'A slow afternoon', venue: 'Come home', info: 'Little notes', rsvp: 'Can you come?' },
  demo: {
    cover: { partnerA: 'Thank You, All of You', subtitle: 'from Lata, Vinod and little Tara', heading: 'A lunch to say thanks', message: 'You sat with us in hospital, fed our dog and sent dinner for weeks. Now it is our turn to cook.', date: '2027-08-21', time: '12:30', city: 'Nashik, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear neighbours, cousins and friends', hosts: 'Lata & Vinod Kulkarni (demo)', request: 'are cooking lunch for you, and we call it', message: 'Lata is well again, and we counted forty-one people who helped us get here. This lunch is for every one of you. There are no speeches, only food and a very full heart.' },
    events: [['Welcome and kokum sherbet', '12:30', '13:15', 'Find your name on a parcel by the door. It is yours to take home.'], ['Lunch under the mango tree', '13:15', '15:00', 'Puran poli, katachi amti, masale bhaat and mattha.', 'Cotton and easy'], ['Chai, songs and stories', '15:00', '17:00', 'Vinod has promised to sing only two songs.']],
    venue: ['Kulkarni home (demo)', 'Gangapur Road, Nashik, Maharashtra', 'The house with the blue gate (demo)'],
    info: [['gift', 'No gifts, please', 'You have already given us plenty.'], ['food', 'Food', 'A vegetarian lunch. Tell us about allergies.'], ['kids', 'Children', 'A swing, a hose pipe and no rules.'], ['weather', 'If it rains', 'We move to the veranda and carry on.']],
    rsvp: 'Tell us how many are coming, so there is a parcel for each of you.', deadline: '2027-08-14', closing: ['With all our hearts', 'We could not have managed without you. Come hungry.', 'Lata, Vinod and Tara']
  }
});
export default config;
