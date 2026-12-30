// The look this design had until 2026-12-30T05:23:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Mother's Day: her rosewood dressing table. The guest pulls the drawer and the letters she kept rise out of it, with one
// crayon drawing among them. Carnations are the flower of the day. Second Sunday of May: 9 May 2027.
// Art: scripts/art/d_mothers_day.py.
export const config = design({
  id: 'mothers-day-001', name: 'Every Letter She Kept', occasion: 'seasonal', for: ['mothers-day'], titleSuffix: 'Mother’s Day invitation',
  words: { name: 'Mother’s name', sub: 'Line below the name', date: 'Date of the lunch', time: 'Arrival time' },
  card: { opens: 'Pull open her drawer', style: 'Floral', palette: 'pastel',
    summary: 'A Mother’s Day invitation: guests pull open her dressing table drawer, the letters she kept rise up, and her name appears above the mirror.',
    features: ['Pull-the-drawer opening', 'Original dressing table and carnations', 'Lunch programme', 'Countdown to Mother’s Day', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Rufina:wght@400;700', 'Nunito Sans:wght@400;600;700'],
  palette: { peach: '#FBCDB6', cream: '#FFEFE4', rosewood: '#7C3530', carnation: '#C8485F', leaf: '#6E9163' },
  look: { foot: 'scene', cover: 'poster', cards: 'plain', count: 'line', info: 'grid' },
  live: true, acts: { leave: [200, 360, 2.4], rsvp: { cam: [200, 430, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 170, dir: 1 }, kicker: 'She keeps everything', sayKick: 'This Mother’s Day is for', prompt: 'Pull the drawer open', label: 'Invitation: a Mother’s Day lunch',
    steps: [[150, 'rise'], [900, 'shine']], nameAt: 1500 },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until her Sunday', events: 'How the day goes', venue: 'At home, as she likes it', info: 'Small requests', rsvp: 'Will you be at her table?' },
  demo: {
    cover: { partnerA: 'Sharmila Sengupta', subtitle: 'our mother, and yours for the afternoon', heading: 'A Mother’s Day lunch for', message: 'She has cooked for every one of us. This Sunday we cook, and she sits down first.', date: '2027-05-09', time: '12:00', city: 'Kolkata, West Bengal' },
    invite: { blessing: '', greeting: 'Dear aunts, cousins and neighbours', hosts: 'Shreya, Tathagata & Mitali (demo)', request: 'invite you to a Mother’s Day lunch for', message: 'We found our old school letters in her drawer, all of them. Please bring one for her to keep: a page, a card or two lines.' },
    events: [['Tea & her favourite chair', '12:00', '13:00', 'Darjeeling tea, nimki and a garland of stories.', 'Soft cottons, it will be warm'], ['Lunch, cooked by us', '13:00', '14:30', 'Shukto, dal, kosha mangsho and mishti doi. We are practising.'], ['Letters & old songs', '14:30', '16:00', 'We read a few letters aloud. It is Pochishe Boishakh too, so she picks the Tagore songs.']],
    venue: ['Sengupta home (demo)', 'Jodhpur Park, Kolkata, West Bengal', 'Second floor, green gate (demo)'],
    info: [['gift', 'Bring a letter', 'No presents, please. Your handwriting is enough.'], ['kids', 'Little ones', 'Crayons and paper are on the balcony.'], ['food', 'Food', 'A vegetarian lunch is ready as well.'], ['accessible', 'Lift', 'The lift works, and we will meet you at the gate.']],
    rsvp: 'Tell us how many plates to set. She will ask.', deadline: '2027-05-04', closing: ['Come hungry, bring a letter', 'She will say you should not have. Then she will keep it for ever.', 'Shreya, Tathagata & Mitali']
  }
});
export default config;
