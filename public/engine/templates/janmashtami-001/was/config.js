// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Janmashtami: the cell at Mathura, just before midnight. The guest pulls the silk cord of Laddu Gopal's cradle (crown, feather
// and flute stand for him); the clock reaches twelve, the half moon of Ashtami rises and the barred gates open on the Yamuna.
// Art: scripts/art/d_janmashtami.py. Krishna Janmashtami 2027: Wednesday 25 August, midnight puja on the night of 25 to 26 August.
export const config = design({
  id: 'janmashtami-001', name: 'Midnight in Mathura', occasion: 'puja', for: ['janmashtami'], titleSuffix: 'Janmashtami invitation',
  words: { name: 'Family, temple or group name', sub: 'Line below (e.g. invites you for the midnight janm)', date: 'Janmashtami date', time: 'Bhajan start time' },
  card: { opens: 'Pull the cord, rock the cradle', style: 'Traditional', palette: 'royal',
    summary: 'A Janmashtami invitation: guests pull a silk cord to rock Laddu Gopal’s cradle, the clock reaches twelve, and the prison gates open on the Yamuna.',
    features: ['Rock-the-cradle opening', 'A clock that comes to midnight', 'Original peacock jhula and Yamuna night', 'Bhajan, janm and Nandotsav timings', 'Countdown', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Yatra One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { mist: '#E6F4EF', peacock: '#0B5C66', night: '#06303E', pitambar: '#F6B92B', gulabi: '#B0243C' },
  look: { foot: 'scene', cover: 'card', cards: 'ticket', count: 'strip', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 150, dir: 1 }, kickerHi: 'जय कन्हैया लाल की', kicker: 'It is almost midnight', sayKick: 'Janmashtami with', prompt: 'Pull the cord to rock him', label: 'Invitation: Krishna Janmashtami',
    steps: [[100, 'twelve'], [500, 'open'], [1000, 'lit'], [1300, 'feet']], nameAt: 1900, leaveAt: 5600, bits: { n: 20, cls: 'jmp' } },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until the bhajan begins', events: 'The night, hour by hour', venue: 'Where the cradle hangs', info: 'Before you come', rsvp: 'Will you rock the cradle?' },
  demo: {
    cover: { partnerA: 'The Chaturvedi Family', subtitle: 'invites you for the midnight janm', heading: 'Shri Krishna Janmashtami', message: 'Sing with us through the evening, keep the fast if you wish, and take a turn at the cradle when the clock strikes twelve.', date: '2027-08-25', time: '21:00', city: 'Mathura, Uttar Pradesh' },
    invite: { blessing: '॥ श्री कृष्णाय नमः ॥', greeting: 'Dear family, friends and neighbours', hosts: 'Rekha & Brijmohan Chaturvedi (demo)', request: 'invite you to celebrate the birth of Laddu Gopal', message: 'Our jhula is out, the makhan is churned, and every child in the lane wants to be Kanha. Come early and stay past midnight.' },
    events: [['Bhajan & jhanki', '21:00', '23:30', 'Children show scenes from Gokul. Bring a dholak or manjira if you play.', 'Yellow or peacock blue'], ['Janm, abhishek & aarti', '23:45', '00:45', 'Panchamrit abhishek at midnight. Then everyone rocks the cradle in turn.'], ['Nandotsav', '09:00', '11:00', 'Makhan mishri, sweets and small gifts for the children.', '', '2027-08-26']],
    venue: ['Chaturvedi Haveli (demo)', 'Near Vishram Ghat, Mathura, Uttar Pradesh', 'Blue door beside the flower seller (demo)'],
    info: [['food', 'For the fast', 'Phalahar until midnight, then dhania panjiri and makhan mishri.'], ['kids', 'Little Kanhas', 'Come dressed up. We have spare flutes and mukuts.'], ['stay', 'Too late to go home?', 'Mattresses are laid out on the first floor.'], ['parking', 'Parking', 'Lanes are narrow. Leave cars at the ghat road.']],
    rsvp: 'Tell us how many of you will stay for midnight, so there is prasad for all.', deadline: '2027-08-22', closing: ['Nand ke anand bhayo!', 'May Kanha bring music, mischief and butter to your home. See you before twelve.', 'The Chaturvedis']
  }
});
export default config;
