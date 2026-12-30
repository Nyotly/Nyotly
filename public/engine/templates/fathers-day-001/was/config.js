// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Father's Day: a close look at his denim shirt pocket. The guest puts in the pen, the glasses and the scooter key he always
// carries, and a child's drawing he has kept there comes up. Third Sunday of June: 20 June 2027. Art: scripts/art/d_fathers_day.py.
export const config = design({
  id: 'fathers-day-001', name: 'Papa’s Shirt Pocket', occasion: 'seasonal', for: ['fathers-day'], titleSuffix: 'Father’s Day invitation',
  words: { name: 'Father’s name', sub: 'Line below the name', date: 'Date of the breakfast', time: 'Arrival time' },
  card: { opens: 'Fill his shirt pocket', style: 'Playful', palette: 'light',
    summary: 'A Father’s Day invitation: guests drop his pen, glasses and scooter key into a denim shirt pocket, and a child’s drawing pops out.',
    features: ['Three-things pocket opening', 'Original denim and scooter artwork', 'Breakfast and ride programme', 'Countdown to Father’s Day', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Zilla Slab:wght@500;600;700', 'Karla:wght@400;500;700'],
  palette: { sand: '#F6E7CF', denim: '#2B4F74', tan: '#C98548', stitch: '#F0A24A', brick: '#D8452F' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'strip', info: 'notes', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'each', kicker: 'Pen, glasses, scooter key', sayKick: 'This Father’s Day is for', prompt: 'Fill his shirt pocket', label: 'Invitation: a Father’s Day breakfast', eachWait: 1100,
    steps: [[50, 'note'], [500, 'love']], nameAt: 1100 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Till Papa’s Sunday', events: 'The plan', venue: 'Where to park the scooter', info: 'He would remind you', rsvp: 'Are you riding with us?' },
  demo: {
    cover: { partnerA: 'Girish Rawat', subtitle: 'our Papa, on his day off', heading: 'Father’s Day breakfast for', message: 'He taught us to ride, to check the tyres twice and to be early. So please be early.', date: '2027-06-20', time: '08:30', city: 'Dehradun, Uttarakhand' },
    invite: { blessing: '', greeting: 'Dear family and old friends', hosts: 'Naina & Kartik Rawat (demo)', request: 'invite you to a Father’s Day breakfast for', message: 'Thirty years, one scooter and a shirt pocket that always had what we needed. Come and have chai with him before he starts fixing something.' },
    events: [['Chai on the porch', '08:30', '09:15', 'Ginger chai and the morning paper, read aloud with comments.'], ['A big breakfast', '09:15', '10:30', 'Aloo parathas, white butter, aloo ke gutke and hot jalebi.', 'His kind of dressy: a clean shirt'], ['A short scooter ride', '10:30', '11:30', 'A slow loop through the sal trees and back. Helmets for everyone.']],
    venue: ['Rawat home (demo)', 'Rajpur Road, Dehradun, Uttarakhand', 'Blue door, opposite the bakery (demo)'],
    info: [['essentials', 'Wear a helmet', 'Two wheels or not, he will ask to see it.'], ['weather', 'Rain is likely', 'If it pours we skip the ride and play carrom.'], ['gift', 'No new shirts', 'He has eleven. Bring an old photo instead.'], ['food', 'Food', 'Everything is vegetarian. Tell us about allergies.']],
    rsvp: 'Tell us how many parathas to roll.', deadline: '2027-06-16', closing: ['Be on time. He will be', 'Come for the chai and stay for the same three jokes.', 'Naina & Kartik']
  }
});
export default config;
