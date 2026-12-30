// The look this design had until 2026-12-30T04:21:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Storytelling Day: a blanket tent at night. One tap switches the torch on; the sheet glows and a whale, an elephant and a rabbit
// cross it as shadows. Art: scripts/art/d_storytelling_day.py. Demo date: Saturday 20 March 2027, World Storytelling Day
// (20 March every year, near the equinox). The first story is a real Panchatantra tale: the rabbit who outwits the elephant king.
export const config = design({
  id: 'storytelling-day-001', name: 'Torchlight Tales', occasion: 'education', for: ['storytelling-day'], titleSuffix: 'Storytelling Day invitation',
  words: { name: 'Event or school name', sub: 'School name or class', date: 'Storytelling Day date', time: 'Start time' },
  card: { opens: 'Switch on the torch', style: 'Playful', palette: 'dark',
    summary: 'A Storytelling Day invitation: guests switch on a torch, a blanket tent lights up, and a whale, an elephant and a rabbit cross it as shadows.',
    features: ['Torch and shadow-play opening', 'Original shadow animals', 'Story sessions with timings', 'Bring-a-cushion notes', 'Countdown', 'School location with Google Maps', 'RSVP for families'] },
  fonts: ['Chelsea Market', 'Andika:wght@400;700'],
  palette: { night: '#26327C', torch: '#FFD98A', coral: '#E8574A', lagoon: '#2E9C95', violet: '#7A5BC4' },
  look: { foot: 'scene', cover: 'card', cards: 'panel', count: 'round', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 520, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Shh. Someone is in the tent', sayKick: 'Come and listen at', prompt: 'Switch on the torch', label: 'Invitation: Storytelling Day',
    steps: [[60, 'lit'], [420, 'walk']], nameAt: 2100, leaveAt: 5600, bits: { n: 16, cls: 'stSpark' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Lights out in', events: 'Tonight’s stories', venue: 'Where the tent is', info: 'Bring with you', rsvp: 'Save us a cushion?' },
  demo: {
    cover: { partnerA: 'Storytelling Day', subtitle: 'Moonflower Lane School (demo)', heading: 'An evening of torches and tales', message: 'We are putting up a blanket tent in the library. Parents and grandparents sit on the floor too.', date: '2027-03-20', time: '17:30', city: 'Pune, Maharashtra' },
    invite: { blessing: '', greeting: 'Dear families', hosts: 'Meher Wadia, Librarian (demo)', request: 'and the children of Classes 1 to 4 invite you to', message: 'On World Storytelling Day we close the books, switch off the lights and tell stories aloud, the way our grandparents did.' },
    events: [['The rabbit and the elephant king', '17:30', '18:00', 'A Panchatantra tale in shadow play, told in English and Marathi.'],
      ['Grandparents’ corner', '18:00', '18:40', 'Three grandparents tell a story from their own childhood.', 'Pyjamas are welcome'],
      ['The whale who lost her song', '18:50', '19:20', 'A new story written and voiced by Class 4.']],
    venue: ['Moonflower Lane School Library (demo)', 'Aundh, Pune, Maharashtra', 'First floor, above the art room'],
    info: [['essentials', 'A cushion', 'We sit on the floor. Chairs are kept for grandparents.'], ['kids', 'A small torch', 'With your child’s name on it, please.'], ['food', 'Warm milk and biscuits', 'Served at 6:40, with a no-milk choice.'], ['camera', 'No flash, please', 'It scares the shadows away.']],
    rsvp: 'Tell us how many listeners will come, and if a grandparent has a story to tell.', deadline: '2027-03-16', closing: ['And then what happened?', 'Come on the twentieth and find out.', 'Meher and the storytellers']
  }
});
export default config;
