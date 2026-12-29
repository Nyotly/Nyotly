// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Dahi Handi: the first thar already stands in the street. Each touch sends up the next one; the climber at the top (helmet and harness on)
// breaks the pot and the curd flies. Art: scripts/art/d_dahi_handi.py.
// Dahi Handi 2027: Thursday 26 August, the day after Krishna Janmashtami (Drik Panchang, Mumbai; vrindavanmathuratourism.com).
export const config = design({
  id: 'dahi-handi-001', name: 'Govinda Aala Re', occasion: 'festivals', for: ['dahi-handi'], titleSuffix: 'Dahi Handi invitation',
  words: { name: 'Mandal or host name', sub: 'Line below (e.g. invites you to the Dahi Handi)', date: 'Dahi Handi date', time: 'Start time' },
  card: { opens: 'Raise the pyramid, break the pot', style: 'Playful', palette: 'festive',
    summary: 'Each touch sends up another level of the Govinda pyramid. The climber at the top breaks the handi and the curd splashes over the street.',
    features: ['Build-the-pyramid opening', 'Original street poster artwork', 'Utsav timings and rounds', 'Countdown to the first salaami', 'Venue with Google Maps', 'Guest RSVP', 'Festive music'] },
  fonts: ['Shrikhand', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { yellow: '#FFCF33', magenta: '#E0186C', cobalt: '#2438B8', teal: '#00998A', curd: '#FFFFFF' },
  look: { foot: 'scene', cover: 'poster', cards: 'ticket', count: 'big', info: 'grid', head: 'badge' },
  live: true, acts: { leave: [200, 340, 2.6], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 650, kickerLang: 'mr', kickerHi: 'गोविंदा आला रे आला', kicker: 'Four thar to the handi', sayKick: 'Break the handi with', prompt: 'Touch to raise each thar', label: 'Invitation: Dahi Handi utsav',
    steps: [[60, 'reach'], [340, 'break'], [420, 'fly']], nameAt: 1200, leaveAt: 4400, bits: { n: 34, cls: 'dh-bits' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Days to the handi', events: 'On the street', venue: 'Where the pot hangs', info: 'Safety first', rsvp: 'Is your pathak coming?', closing: 'Govinda aala re aala!' },
  demo: {
    cover: { partnerA: 'Jai Malhar Mitra Mandal', subtitle: 'invites you to its Dahi Handi utsav', heading: 'Dahi Handi 2027', message: 'One street, nine pathaks and a pot of curd hung between two chawls. Come and shout.', date: '2027-08-26', time: '15:00', city: 'Girgaon, Mumbai' },
    invite: { blessing: 'श्रीकृष्ण गोविंद हरे मुरारी', greeting: 'Dear neighbours and Govindas', hosts: 'Jai Malhar Mitra Mandal (demo)', request: 'invites every pathak, family and friend to Dahi Handi', message: 'This is our 34th year. Men’s and women’s pathaks climb in turn, and each one that gives a salaami gets a trophy and a hot vada pav.' },
    events: [['Handi puja', '15:00', '15:45', 'Shri Krishna puja, then the pot is filled with curd and raised.', 'White or yellow'], ['Salaami rounds', '16:00', '19:00', 'Pathaks climb in turn: four thar, five thar, then six.'], ['The handi is broken', '19:00', '19:45', 'The last round, with dhol tasha and water from the balconies.'], ['Gopalkala prasad', '19:45', '21:00', 'Poha, curd and pomegranate for everyone in the street.']],
    venue: ['Chawl no. 7 chowk (demo)', 'Mugbhat Lane, Girgaon, Mumbai', 'Five minutes from Charni Road station (demo)'],
    info: [['medical', 'Climbers', 'Helmets for all, a harness for the top climber, mats below and a doctor on site. No one under 14 climbs.'], ['dress', 'Clothes', 'You will get wet. Wear shoes that grip.'], ['transport', 'Getting here', 'Come by train. The lane is closed to cars from noon.'], ['kids', 'Families', 'There is a roped area with a clear view for children and elders.']],
    rsvp: 'Tell us how many are coming. Pathaks, please add your team name in the message.', deadline: '2027-08-20', closing: ['Govinda aala re aala!', 'Eat well, tie your bandana and be there by three.', 'Jai Malhar Mitra Mandal']
  }
});
export default config;
