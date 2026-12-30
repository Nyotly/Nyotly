// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// International Women's Day, 8 March (a Monday in 2027): six cut-paper women, each different, slide apart and a mimosa blooms
// between them. Mimosa is the flower of the day in Italy and beyond; violet has long been one of its colours. The page is about
// work and respect. Art: scripts/art/d_international_womens_day.py.
export const config = design({
  id: 'international-womens-day-001', name: 'Mimosa & Paper', occasion: 'seasonal', for: ['international-womens-day'], titleSuffix: 'International Women’s Day invitation',
  words: { name: 'Name of the host or organisation', sub: 'Line below the name', date: 'Event date', time: 'Start time' },
  card: { opens: 'Slide the paper profiles apart', style: 'Modern', palette: 'pastel',
    summary: 'An International Women’s Day invitation: guests slide six cut-paper profiles apart, a mimosa blooms between them and the evening is announced.',
    features: ['Sliding paper opening', 'Original cut-paper portraits', 'Honours and talks programme', 'Countdown to 8 March', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Syne:wght@600;700;800', 'Work Sans:wght@400;500;600;700'],
  palette: { lilac: '#E6D9FA', violet: '#5A2A8F', aubergine: '#2B1050', mimosa: '#F5BE1B', leaf: '#5E8773' }, coverWide: 'wide.svg',
  look: { foot: 'wide', cover: 'frame', cards: 'panel', count: 'big', info: 'list', head: 'center' },
  live: true, acts: { leave: [200, 400, 2.6], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 190, dir: 1 }, kicker: 'International Women’s Day', sayKick: 'You are invited by', prompt: 'Slide the paper apart', label: 'Invitation: International Women’s Day',
    steps: [[50, 'part'], [350, 'bloom']], nameAt: 1400, leaveAt: 5000, bits: { n: 18, cls: 'pollen' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Days to go', events: 'The evening', venue: 'Find the hall', info: 'Plan your visit', rsvp: 'Save your place' },
  demo: {
    cover: { partnerA: 'Kaveri Women’s Circle', subtitle: 'An evening for the work women do', heading: '8 March, International Women’s Day', message: 'Six women from our city tell us how they built what they built. Come and listen, ask and applaud.', date: '2027-03-08', time: '17:30', city: 'Bengaluru, Karnataka' },
    invite: { blessing: '', greeting: 'Dear colleagues, neighbours and friends', hosts: 'The organising team (demo)', request: 'invite you to an evening of talks and honours with', message: 'A bus driver, a seed keeper, a surgeon, a welder, a football coach and a coder. Different work, the same steady effort. Everyone is welcome, men and children too.' },
    events: [['Coffee & the wall of names', '17:30', '18:15', 'Write the name of a woman who taught you something and add it to the wall.'], ['Six short talks', '18:15', '19:30', 'Ten minutes each, with sign language interpretation.'], ['Honours & open floor', '19:30', '20:30', 'We thank our speakers, then discuss fair pay and safer travel home.', 'Work clothes are perfect']],
    venue: ['Gulmohar Community Hall (demo)', 'Indiranagar, Bengaluru, Karnataka', 'Five minutes from the metro (demo)'],
    info: [['accessible', 'Step-free hall', 'Ramp, front-row spaces and an accessible washroom.'], ['kids', 'Children’s corner', 'Two trained carers, books and snacks until nine.'], ['transport', 'Going home', 'A shared shuttle runs to the metro after the event.'], ['gift', 'No bouquets', 'Bring a book for the girls’ library shelf instead.']],
    rsvp: 'Entry is free. Tell us how many seats you need.', deadline: '2027-03-04', closing: ['Come for the stories', 'Bring a daughter, a son, a mother or the colleague who never takes credit.', 'Kaveri Women’s Circle']
  }
});
export default config;
