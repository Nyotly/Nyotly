import { design } from '../../kit.js';
// 30th birthday: the papers have it. The guest pulls the press three times and the front page comes out; every edition after that has a new headline (own.js).
// Demo date: Saturday 17 July 2027.
export const config = design({
  id: '30th-birthday-001', name: 'Front Page', occasion: 'birthday', for: ['30th-birthday'], titleSuffix: '30th birthday invitation',
  words: { name: 'Birthday person’s name', sub: 'Line below the name (e.g. turns 30)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Pull the lever, print the paper', style: 'Modern', palette: 'festive',
    summary: 'A 30th birthday invitation as a newspaper: guests pull the press, print one funny headline after another, solve a small crossword and cut out the coupon to reply.',
    features: ['A printing press worked by hand', 'New headlines at every print', 'A picture of ink dots that swell', 'The evening as a comic strip', 'A crossword that knows the city', 'Small ads with strips to tear', 'A picture supplement that turns', 'A weather report counting down', 'A coupon to cut for the reply', 'A paper plane to throw'] },
  fonts: ['League Gothic', 'Libre Franklin:wght@500;600;700;800', 'UnifrakturCook:wght@700'],
  palette: { newsprint: '#F6F1E6', ink: '#1A1718', red: '#C4122A', yellow: '#F7C32E', grey: '#565051' },
  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' }, own: true, since: '2026-12-28T11:14:00Z', first: '2026-12-25T21:08:00Z',
  live: true,
  opening: { type: 'own', kicker: 'The Daily Birthday', sayKick: 'Special edition', plate: 'Hot off the press', prompt: 'Pull the lever down', label: 'Invitation: a 30th birthday party' },
  music: { mood: 'cheerful', optIn: true },
  order: ['cover', 'invite', 'star', 'events', 'countdown', 'gallery', 'venue', 'info', 'family', 'stay', 'faq', 'contacts', 'custom', 'rsvp', 'closing'],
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
Object.assign(config.demo, {
  star: { show: true, title: 'Five minutes with Tanvi', photo: 'asset:tanvi', line: 'Tanvi Kulkarni, photographed before coffee', text: '', facts: [{ k: 'Best decision of your twenties', v: 'The haircut' }, { k: 'Worst', v: 'The other haircut' }, { k: 'Plans for thirty', v: 'Dance first, plan later' }] },
  gallery: { show: true, title: 'In pictures', items: [{ photo: 'asset:gang', caption: 'The flat, all four of them, 2022' }, { photo: 'asset:cake', caption: 'Rehearsal cake, eaten the same night' }, { photo: 'asset:gift', caption: 'Mitali with a box that ticks' }] }
});
const LIB = '/assets/nyotly-birthday/';
config.assets = {
  tanvi: { src: `${LIB}04-adults/woman-pink-offshoulder-b.webp`, alt: 'A sample portrait' },
  gang: { src: `${LIB}23-birthday-moments/moment-group-selfie.webp`, alt: 'Friends taking a picture together' },
  cake: { src: `${LIB}23-birthday-moments/moment-cake-cutting.webp`, alt: 'A cake being cut' },
  gift: { src: `${LIB}23-birthday-moments/moment-surprise-gift.webp`, alt: 'A present being given' }
};
export default config;
