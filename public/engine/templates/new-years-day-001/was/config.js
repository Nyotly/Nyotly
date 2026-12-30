// The look this design had until 2026-12-30T10:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// New Year's Day: the quiet morning after. The guest tears 31 December off the wall calendar; on 1 January the sun rises over
// frosty hills and a path nobody has walked yet. Demo date: Saturday, 1 January 2028. Art: scripts/art/d_new_years_day.py.
export const config = design({
  id: 'new-years-day-001', name: 'First Page', occasion: 'seasonal', for: ['new-years-day'], titleSuffix: 'New Year’s Day invitation',
  words: { name: 'Family or host name', sub: 'Line below the name', date: 'Date of the gathering', time: 'Start time' },
  card: { opens: 'Tear off 31 December', style: 'Minimal', palette: 'light',
    summary: 'A New Year’s Day invitation: guests tear 31 December off the calendar, the sun rises on 1 January and your name appears in the morning light.',
    features: ['Tear-the-page opening', 'Original sunrise and pine hills', 'Morning programme', 'Calendar-page countdown', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Red Hat Display:wght@600;800', 'Red Hat Text:wght@400;500;600;700'],
  palette: { snow: '#FFFFFF', coral: '#F2553F', dawn: '#FFD6C4', frost: '#BFE3EA', ink: '#1F3A57' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'full', cards: 'list', count: 'tiles', info: 'chips' },
  live: true, acts: { leave: [200, 420, 2.4], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 180, dir: 1 }, kicker: 'One page left', sayKick: 'Start the year with', prompt: 'Tear off the last page', label: 'Invitation: New Year’s Day',
    steps: [[50, 'torn'], [450, 'dawn'], [1100, 'fly']], nameAt: 1700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Pages still to turn', events: 'A slow first morning', venue: 'The first address of the year', info: 'What to bring', rsvp: 'Will you walk with us?' },
  demo: {
    cover: { partnerA: 'The Lyngdoh Family', subtitle: 'a walk and a brunch on 1 January', heading: 'New Year’s Day', message: 'No countdown and no loud music. Just clean air, good shoes and a big pot of tea.', date: '2028-01-01', time: '09:00', city: 'Shillong, Meghalaya' },
    invite: { blessing: '', greeting: 'Dear friends and neighbours', hosts: 'Banri & Kyrmen Lyngdoh', request: 'invite you to spend the first morning of the year with', message: 'Sleep a little, then join us. We walk up through the pines while the path is still empty, and come home to a warm kitchen.' },
    events: [['Walk through the pines', '09:00', '10:30', 'About three kilometres at an easy pace, with a stop for the view.', 'Warm layers, shoes with grip'], ['Brunch by the fire', '10:45', '12:30', 'Jadoh, a vegetable stew, pancakes with honey and Khasi oranges.'], ['One line for the year', '12:30', '13:00', 'Write one thing you want to do. We post it back to you in December.']],
    venue: ['Lyngdoh home', 'Laitumkhrah, Shillong, Meghalaya', 'White gate below the pine slope'],
    info: [['weather', 'It will be cold', 'Bring gloves and a cap. Mornings are near 5 °C.'], ['kids', 'Children and dogs', 'Both are welcome. Children hold a hand, dogs stay on a lead.'], ['diet', 'Food', 'Tell us if you are vegetarian or have an allergy.'], ['clock', 'Not a morning person', 'Skip the walk and come at a quarter to eleven.']],
    rsvp: 'Tell us how many cups to put out.', deadline: '2027-12-29', closing: ['See you on page one', 'Come as you are, a little sleepy is fine.', 'The Lyngdohs']
  }
});
export default config;
