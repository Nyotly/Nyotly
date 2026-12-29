// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Mahavir Jayanti (Mahavir Janma Kalyanak): the guest takes the rope and pulls the silver rath into the street of a white marble
// temple; the five-colour Jain flags drop open. No idol is shown: the lotus seat carries the swastik, three jewels and siddhashila.
// Art: scripts/art/d_mahavir_jayanti.py. 2027: Monday 19 April (Chaitra Shukla 13; the tithi ends just after sunrise in Delhi and
// Jaipur). The Government of India list also says 19 April; a few holiday sites say Sunday 18 April: check the local sangh.
export const config = design({
  id: 'mahavir-jayanti-001', name: 'Rath Yatra', occasion: 'puja', for: ['mahavir-jayanti'], titleSuffix: 'Mahavir Jayanti invitation',
  words: { name: 'Sangh, samaj or family name', sub: 'Line below (e.g. invites you to the rath yatra)', date: 'Janma Kalyanak date', time: 'Rath yatra time' },
  card: { opens: 'Pull the rope of the rath', style: 'Traditional', palette: 'festive',
    summary: 'A Mahavir Jayanti invitation: guests pull the rope, the silver rath rolls up to a marble temple, the five-colour flags open, and your samaj invites them.',
    features: ['Pull-the-rath opening', 'Original marble temple and silver rath', 'Procession route and timings', 'Countdown to Janma Kalyanak', 'Venue with Google Maps', 'Guest RSVP', 'Festive devotional music'] },
  fonts: ['Suez One', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { marble: '#FFFFFF', red: '#B92B2B', yellow: '#F5B325', green: '#237A41', blue: '#1F3A73' },
  look: { foot: 'scene', cover: 'split', cards: 'ticket', count: 'strip', info: 'grid', side: 'right' },
  live: true, acts: { leave: [200, 520, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 230, dir: 1 }, kickerHi: 'अहिंसा परमो धर्मः', kicker: 'Mahavir Janma Kalyanak', sayKick: 'Walk with the rath of', prompt: 'Pull the rope to the right', label: 'Invitation: Mahavir Jayanti rath yatra',
    steps: [[150, 'flags'], [500, 'rain']], nameAt: 1300, bits: { n: 24, cls: 'mj-petals' } },
  music: { mood: 'festive' },
  titles: { countdown: 'The rath sets out in', events: 'The day together', venue: 'Where we gather', rsvp: 'Will you walk with us?' },
  demo: {
    cover: { partnerA: 'Sakal Jain Samaj, Jaipur', subtitle: 'invites you to the Mahavir Jayanti rath yatra', heading: 'Mahavir Janma Kalyanak 2027', message: 'We celebrate the birth of Bhagwan Mahavir with bhajans, a silver rath and a meal shared by the whole samaj.', date: '2027-04-19', time: '07:30', city: 'Jaipur, Rajasthan' },
    invite: { blessing: 'णमो अरिहंताणं', greeting: 'Jai Jinendra', hosts: 'Vimala Kothyari, Naresh Sethia & the utsav committee (demo)', request: 'invite you and your family to walk with', message: 'Come in white or kesariya. The children carry the flags, and everyone gets a turn at the rope.' },
    events: [['Rath yatra', '07:30', '10:30', 'From the Bada Mandir through the old bazaar and back, with bhajan mandalis.', 'White or kesariya', '2027-04-19'], ['Abhishek & puja', '10:45', '12:15', 'Janma abhishek, followed by Shanti Path.', '', '2027-04-19'], ['Vatsalya bhoj', '12:30', '14:30', 'We sit and eat together, one samaj.', '', '2027-04-19'], ['Palna & bhajans', '16:30', '18:15', 'We rock the silver palna. Children present Mata Trishala’s dreams.', '', '2027-04-19']],
    venue: ['Bada Jain Mandir (demo)', 'Johari Bazaar, Jaipur, Rajasthan', 'Opposite the old haveli gate (demo)'],
    info: [['food', 'Food', 'Pure Jain food, served before sunset.'], ['etiquette', 'Kindness first', 'No leather in the temple or the procession, please.'], ['weather', 'April sun', 'Water and shade at every turn of the route.'], ['gift', 'Daan', 'Grain and medicines for the jivdaya and seva drive are welcome.']],
    rsvp: 'Tell us how many will walk and how many will stay for bhoj.', deadline: '2027-04-14', closing: ['Jai Jinendra', 'Live and let live. We look forward to walking beside you.', 'Sakal Jain Samaj, Jaipur']
  }
});
export default config;
