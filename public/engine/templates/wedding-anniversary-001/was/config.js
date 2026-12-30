// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Wedding anniversary: wood inlay. Two trees that have grown round each other; while the guest holds, the rings of the slab grow
// outwards one by one and the leaves fill in, then a heart shows in the bark. Art: scripts/art/d_wedding_anniversary.py.
// Works for any number of years. Demo date: Saturday 22 January 2028 (free choice; the dry season in the Nilgiris, November is wet).
export const config = design({
  id: 'wedding-anniversary-001', name: 'Grown Together', occasion: 'anniversary', for: ['wedding-anniversary'], titleSuffix: 'Wedding anniversary invitation',
  words: { name: 'First name', sub: 'Line below the names', date: 'Celebration date', time: 'Start time' },
  card: { opens: 'Hold to grow the rings', style: 'Luxury', palette: 'light',
    summary: 'A wedding anniversary invitation in wood inlay: guests press and hold, the rings of a tree grow outwards and two trees that became one fill with leaves.',
    features: ['Hold-to-grow opening', 'Original wood-inlay trees and carved heart', 'Works for any year', 'Programme of the day', 'Countdown and venue map', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Gloock', 'Nunito Sans:wght@400;600;700'],
  palette: { maple: '#F0DDBB', walnut: '#4A2817', moss: '#55632C', amber: '#C98A2E', cherry: '#8C3A1C' },
  look: { foot: 'scene', cover: 'poster', cards: 'path', count: 'round', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2600, kicker: 'One more ring in the wood', sayKick: 'Still growing together', prompt: 'Press and hold', label: 'Invitation: a wedding anniversary',
    steps: [[150, 'heart'], [600, 'fall']], nameAt: 1300, leaveAt: 4700, bits: { n: 16, cls: 'waLeaves' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until the next ring', events: 'An afternoon outdoors', venue: 'Under these trees', info: 'Before you come', rsvp: 'Will you sit with us?' },
  demo: {
    cover: { partnerA: 'Shalini', partnerB: 'Varun', subtitle: 'are celebrating twelve years', heading: 'Our wedding anniversary', message: 'Twelve monsoons, two cities, one very old dog. Come and spend an afternoon with us in the hills.', date: '2028-01-22', time: '15:30', city: 'Coonoor, Tamil Nadu' },
    invite: { greeting: 'Dear family and friends', hosts: 'With our children, Ved and Tara', request: 'we invite you to the anniversary of', message: 'Many of you danced at our wedding. Some of you have joined our lives since. We would love to have you all at one long table.', connector: '&' },
    events: [['Tea on the lawn', '15:30', '16:45', 'Nilgiri tea, plum cake and banana fritters. Children can hunt for pine cones.', 'Warm, easy clothes'], ['We plant a tree', '17:00', '17:30', 'A young shola tree goes in beside the gate. Everyone adds a handful of soil.'], ['Supper by the fire', '18:30', '21:30', 'Soup, stew and appam, old songs and older photos.']],
    venue: ['Fernhollow Estate', 'Coonoor, Nilgiris, Tamil Nadu', 'Green gate past the tea factory'],
    info: [['weather', 'It gets cold', 'Evenings are near 10 degrees. Bring a shawl or a jacket.'], ['stay', 'Staying the night', 'We have held rooms nearby. Tell us in your reply and we will write to you.'], ['gift', 'No gifts, please', 'If you like, bring a sapling or a story we have forgotten.'], ['transport', 'Getting here', 'A car leaves Coonoor station at 2:45 PM.']],
    rsvp: 'We are laying one long table, so please tell us how many you are.', deadline: '2028-01-10', closing: ['Come and grow old with us', 'Thank you for the rain, the shade and the company of these years.', 'Shalini & Varun']
  }
});
export default config;
