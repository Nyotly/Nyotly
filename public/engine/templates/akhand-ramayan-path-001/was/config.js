// The look this design had until 2026-12-30T01:07:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Akhand Ramayan Path: the Ramcharitmanas read aloud for 24 hours without a break. The picture is a page of an old red and black
// manuscript: while the guest holds, the wheel of 24 hours goes once round, its 24 flames are lit, the sun gives way to the night
// and returns, and the pages turn from Balkand to Uttarkand. The lamp beside the book burns from the first moment to the last.
// Art: scripts/art/d_akhand_ramayan_path.py. Demo: noon on Wednesday 14 April to noon on Ram Navami, Thursday 15 April 2027
// (Ram Navami: drikpanchang.com, publicholidays.in).
export const config = design({
  id: 'akhand-ramayan-path-001', name: 'Twenty-Four Hours', occasion: 'puja', for: ['akhand-ramayan-path'], titleSuffix: 'Akhand Ramayan Path invitation',
  words: { name: 'Family or host name', sub: 'Line below (e.g. invites you for Akhand Ramayan Path)', date: 'Date the path begins', time: 'Time the path begins' },
  card: { opens: 'Hold while the pages turn', style: 'Traditional', palette: 'royal',
    summary: 'An Akhand Ramayan Path invitation: guests hold the screen while a wheel of 24 hours turns, its flames light and the pages of the Manas are read.',
    features: ['24-hour wheel opening', 'Red and black manuscript artwork', 'Path, aarti, havan and bhandara timings', 'Reading turns for guests', 'Venue with Google Maps', 'Guest RSVP', 'Devotional music'] },
  fonts: ['Eczar:wght@500;600;700', 'Hind:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { straw: '#EED9A6', vermilion: '#A8261A', ink: '#1E1410', ochre: '#D98B22', night: '#22305E' },
  look: { foot: 'scene', cover: 'frame', cards: 'list', count: 'big', info: 'chips' },
  live: true, acts: { leave: [200, 570, 2.4], rsvp: { cam: [200, 500, 380], ar: 1 } },
  opening: { act: 'hold', holdMs: 3400, kickerHi: '॥ श्री गणेशाय नमः ॥', kicker: 'One day, one night, one book', sayKick: 'Akhand Ramayan Path', prompt: 'Press and hold to read', label: 'Invitation: Akhand Ramayan Path',
    steps: [[100, 'full']], nameAt: 900, leaveAt: 5000 },
  music: { mood: 'devotional' },
  titles: { countdown: 'Until the first doha', events: 'From noon to noon', venue: 'Where we read', info: 'Kindly note', rsvp: 'Will you read with us?' },
  demo: {
    cover: { partnerA: 'The Dwivedi Family', subtitle: 'invites you to the Akhand Path', heading: 'जय श्री राम', message: 'From noon on Wednesday to noon on Ram Navami, the Manas will be read in our home without a pause.', date: '2027-04-14', time: '12:00', city: 'Prayagraj, Uttar Pradesh' },
    invite: { blessing: '॥ श्री सीतारामाभ्यां नमः ॥', greeting: 'Dear family, neighbours & mandali', hosts: 'Smt. Shakuntala & Shri Rameshwar Dwivedi (demo)', request: 'invite you to the Akhand Path of Shri Ramcharitmanas', message: 'Come at any hour, even at three in the night. Read one doha or ten pages. There is always tea for the reader and a place beside them.' },
    events: [['Kalash sthapana & sankalp', '10:30', '11:45', 'Ganesh puja, the lamp is lit and the Manas is placed on the chowki.'], ['The path begins', '12:00', '', 'Balkand first. Readers change every hour, the voice never stops.'], ['Night reading', '22:00', '04:00', 'The mandali sits with dholak and manjira. Blankets and tea are ready.'], ['Completion, havan & aarti', '12:00', '13:30', 'The last lines of Uttarkand, then the Ram Janm aarti.', '', '2027-04-15'], ['Bhandara', '13:30', '16:00', 'Puri, kaddu, chana, kheer and panjiri for everyone.', '', '2027-04-15']],
    venue: ['Dwivedi Niwas (demo)', 'Daraganj, Prayagraj, Uttar Pradesh', 'Second lane from the Ganga ghat (demo)'],
    info: [['info', 'Your reading hour', 'Write the hour you like in your reply.'], ['gift', 'Your own Manas', 'Bring your copy if you have one. We have twelve.'], ['food', 'Food', 'Satvik, no onion or garlic, day and night.'], ['stay', 'Rest', 'Two rooms upstairs for elders and children.']],
    rsvp: 'Tell us when you will come, and the hour you would like to read.', deadline: '2027-04-10', closing: ['सियावर रामचन्द्र की जय', 'May the sound of these words stay in your home long after the last page.', 'The Dwivedi family']
  }
});
export default config;
