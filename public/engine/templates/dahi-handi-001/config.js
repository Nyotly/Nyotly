import { design } from '../../kit.js';
// Dahi Handi: the guest drags upward and climbs with the pathak, thar after thar; the climber at the top wears a helmet and harness. A touch
// breaks the pot and the curd fills the screen (own.js). Art: scripts/art/d_dahi_handi.py and puja_pieces.py.
// Dahi Handi 2027: Thursday 26 August, the day after Krishna Janmashtami (Drik Panchang, Mumbai; vrindavanmathuratourism.com).
export const config = design({
  id: 'dahi-handi-001', name: 'Govinda Aala Re', occasion: 'festivals', for: ['dahi-handi'], titleSuffix: 'Dahi Handi invitation',
  words: { name: 'Mandal or host name', sub: 'Line below (e.g. invites you to the Dahi Handi)', date: 'Dahi Handi date', time: 'Start time' },
  card: { opens: 'Climb to the handi, break the pot', style: 'Playful', palette: 'festive',
    summary: 'A Dahi Handi invitation: your guest drags up and climbs with the pathak, thar after thar, to the rope. One touch breaks the pot and the curd fills the screen.',
    features: ['A climb up four thar', 'Pot that guests break', 'Loudspeaker invitation', 'Days on wet jerseys', 'Programme behind chawl windows', 'Photos on a mandal hoarding', 'Pot passed from hand to hand', 'Safety notes under helmets', 'Trophy with the guest’s name', 'Four drums to play'] },
  fonts: ['Shrikhand', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { yellow: '#FFCF33', magenta: '#E0186C', cobalt: '#2438B8', teal: '#00998A', curd: '#FFFFFF' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T20:50:00Z',
  opening: { kickerHi: 'गोविंदा आला रे आला', kickerLang: 'mr', kicker: 'Four thar to the handi', sayKick: 'Break the handi with', prompt: 'Drag up to climb', label: 'Invitation: Dahi Handi utsav' },
  order: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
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
config.demo.gallery = { show: true, title: 'Last year’s crowd', items: [{ photo: 'asset:photo', caption: 'Front row, wet by four' }, { photo: 'asset:kids', caption: 'Future top climbers' }] };
const LIB = '/assets/nyotly-birthday/32-family-moments/';
config.assets = {
  photo: { src: `${LIB}family-photo.webp`, alt: 'A sample photograph of a family' },
  kids: { src: `${LIB}family-siblings-hug.webp`, alt: 'A sample photograph of two children' }
};
export default config;
