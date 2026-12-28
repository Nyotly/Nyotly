// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// 30th birthday: a folded newspaper in a paper band. The guest pulls the band down, the front page unfolds and the birthday
// person's name is the headline. Art: scripts/art/d_30th_birthday.py. Demo date: Saturday 17 July 2027.
export const config = design({
  id: '30th-birthday-001', name: 'Front Page', occasion: 'birthday', for: ['30th-birthday'], titleSuffix: '30th birthday invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. turns 30)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Pull the lever, print the paper', style: 'Modern', palette: 'festive',
    summary: 'A 30th birthday invitation as a newspaper: guests pull the lever of the press three times and the front page rolls out with the name as its headline. Inside, every part unfolds along its crease.',
    features: ['A printing press guests work by hand', 'Pages that unfold as you scroll', 'Name as the front-page headline', 'Party plan in newspaper columns', 'Countdown to the party', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['League Gothic', 'Newsreader:opsz,wght@6..72,400;6..72,600;6..72,700', 'UnifrakturCook:wght@700'],
  palette: { newsprint: '#F6F1E6', ink: '#1A1718', red: '#C4122A', yellow: '#F7C32E', grey: '#565051' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-25T21:08:00Z', coverWide: 'wide.svg',
  live: true,
  opening: { kicker: 'The Daily Birthday', sayKick: 'Special edition', plate: 'Hot off the press', prompt: 'Pull the lever down', label: 'Invitation: a 30th birthday party' },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Going to press in', events: 'The evening’s programme', venue: 'On location', info: 'Small notices', rsvp: 'Letters to the editor', closing: 'Stop press' },
  demo: {
    cover: { partnerA: 'Tanvi', subtitle: 'turns 30', heading: 'The Daily Birthday', message: 'After ten years of late trains, good friends and one brave haircut, she is throwing a party.', date: '2027-07-17', time: '19:30', city: 'Indiranagar, Bengaluru' },
    invite: { blessing: '', greeting: 'From our own correspondents', hosts: 'Rohan & Mitali Kulkarni (demo)', request: 'invite you to our sister’s thirtieth birthday', message: 'Sources close to the family confirm chaat, a long playlist and a chocolate cake. Tanvi has asked for no speeches. We have planned three.' },
    events: [['Doors open', '19:30', '20:30', 'Pani puri at the live counter and a drink of your choice.', 'Black, white, a little red'], ['Three short speeches', '20:30', '21:00', 'One school friend, one flatmate and Aai. Two minutes each.'], ['Cake, then the dance floor', '21:00', '23:30', 'Songs from 1997 to now. Dinner stays open until eleven.']],
    venue: ['The Terrace Room (demo)', '12th Main, Indiranagar, Bengaluru', 'Third floor, take the lift beside the bookshop (demo)'],
    info: [['dress', 'What to wear', 'Newspaper colours: black, white and one red thing.'], ['camera', 'One old photo', 'Bring a print from her twenties for the photo wall.'], ['kids', 'Children and partners', 'Both are welcome. There is a quiet room for little ones.'], ['transport', 'Getting there', 'The metro is a ten-minute walk. Parking on the lane is limited.']],
    rsvp: 'Write back so that we can count chairs and plates.', deadline: '2027-07-10', closing: ['Hold the front page', 'The story is better with you in it. See you on Saturday.', 'Rohan, Mitali and Aai']
  }
});
export default config;
