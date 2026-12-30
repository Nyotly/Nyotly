// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Teddy bear party: a child and the child's bear invite other children and their bears. The guest pulls the zip in the big teddy's tummy; a small
// bear looks out and the picnic teddies come to wave. Our own bears, no known character. Art: scripts/art/d_teddy_bear_party.py. Demo date: Sunday 21 November 2027.
export const config = design({
  id: 'teddy-bear-party-001', name: 'Button and Zip', occasion: 'parties', for: ['teddy-bear-party'], titleSuffix: 'Teddy bear party invitation', single: true,
  words: { name: 'Child and teddy', sub: 'Line below the names', date: 'Party date', time: 'Start time' },
  card: { opens: 'Pull the teddy’s zip', style: 'Playful', palette: 'light',
    summary: 'A teddy bear party invitation: guests pull the zip on a big honey teddy, a baby bear looks out, and five little teddies wave from a picnic.',
    features: ['Pull-the-zip opening', 'Original hand-stitched teddies', 'Picnic and teddy games plan', 'What each bear should bring', 'Countdown to the picnic', 'Google Maps venue', 'Guest RSVP for bears too'] },
  fonts: ['Chelsea Market', 'Nunito Sans:wght@400;600;700;800'],
  palette: { honey: '#FFD985', caramel: '#EBA03C', gingham: '#2F62B8', sky: '#BFE0FF', strawberry: '#E8465A' },
  look: { foot: 'scene', cover: 'poster', cards: 'plain', count: 'tiles', info: 'list', side: 'right' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 190, dir: 1 }, kicker: 'Something is wriggling', sayKick: 'Bring your bear to', prompt: 'Pull the zip down', label: 'Invitation: a teddy bear party',
    steps: [[60, 'kid'], [450, 'pals']], nameAt: 1300, leaveAt: 4900 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Hugs in', events: 'A day for bears', venue: 'Bear country', info: 'For you and your bear', rsvp: 'How many paws?' },
  demo: {
    cover: { partnerA: 'Jasleen & Bholu', subtitle: 'are having a teddy bear picnic', heading: 'One girl, one bear, one very big blanket', message: 'Please come with your favourite teddy. Old ones, patched ones and ones with one eye are the best ones.', date: '2027-11-21', time: '11:00', city: 'Chandigarh' },
    invite: { greeting: 'Dear children and dear bears', hosts: 'Gurleen & Harpreet Bedi', request: 'invite you and your teddy to a picnic with', message: 'Bholu is five, the same as Jasleen. He was washed specially for this.' },
    events: [['Bear check-in', '11:00', '11:30', 'Every teddy gets a name tag, a ribbon and a place on the blanket.', 'Something blue, something you can sit in'], ['Honey picnic', '11:30', '12:45', 'Honey sandwiches, aloo patties, strawberries and cake.'], ['Teddy hospital and march', '12:45', '14:00', 'Grown-ups sew loose buttons, children bandage sore paws, then march around the garden.']],
    venue: ['Bedi home garden', 'Sector 8, Chandigarh', 'Follow the paw prints from the gate'],
    info: [['gift', 'Bring one teddy', 'Write its name on a label so nobody goes home with the wrong bear.'], ['medical', 'Allergies', 'No nuts in our food. There is honey, so none for babies under one. Tell us about others.'], ['kids', 'Grown-ups', 'Stay for the picnic. There is a bench and hot chai.'], ['weather', 'If it is cold', 'The blanket moves indoors, bears first.']],
    rsvp: 'Tell us how many children. Every child may bring one bear.', deadline: '2027-11-17', closing: ['Bear hugs until Sunday', 'We will keep a sunny corner of the blanket for you both.', 'Jasleen, Bholu and family']
  }
});
export default config;
