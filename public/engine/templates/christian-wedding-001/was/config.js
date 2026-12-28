// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Christian wedding: a white church by the Kerala backwater. One touch rings its two bells; white roses open over the front and the
// green doors stand open. The demo family is Syro-Malabar Catholic: the evening of madhuramveppu, then the wedding within the Holy
// Qurbana with the minnu and the manthrakodi. The artwork itself suits any church. Art: scripts/art/d_christian_wedding.py.
// Demo date: Saturday 24 April 2027, in Eastertide (Easter is 28 March 2027; Lent and Advent are avoided).
// Verse: Song of Solomon 8:7, King James Version (public domain), opening words quoted exactly.
export const config = design({
  id: 'christian-wedding-001', name: 'Two Bells', occasion: 'wedding', wedding: true, price: 999, for: ['christian-wedding'], titleSuffix: 'Christian wedding invitation',
  card: { opens: 'Ring the two bells', style: 'Floral', palette: 'pastel',
    summary: 'A Christian wedding invitation: one touch rings the two bells of a white church by the water, white roses open over its front and the doors stand open.',
    features: ['Two bells opening', 'Original church, rose and lace artwork', 'Church service and reception timings', 'Bible verse', 'Both families named', 'Countdown to the bells', 'Venue with Google Maps', 'Guest RSVP', 'Romantic music'] },
  fonts: ['Pinyon Script', 'EB Garamond:ital,wght@0,400;0,500;0,600;1,400', 'Lato:wght@400;700'],
  palette: { white: '#FFFFFF', mist: '#F1F8F5', seagreen: '#17544D', aqua: '#9CCFC2', bronze: '#C39A4B' },
  look: { foot: 'scene', cover: 'split', cards: 'tag', count: 'tiles', info: 'grid' }, blessingLang: 'en',
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Two families, two bells', sayKick: 'The wedding of', prompt: 'Tap to ring the bells', label: 'Invitation: a church wedding',
    steps: [[30, 'ring'], [700, 'bloom'], [1500, 'doors']], nameAt: 2300, leaveAt: 6000, bits: { n: 22, cls: 'cwPetal' } },
  music: { mood: 'romantic' },
  titles: { countdown: 'Until the bells ring', events: 'The wedding days', family: 'With our parents', venue: 'The church', info: 'Good to know', rsvp: 'Will you be with us?', closing: 'See you by the water' },
  demo: {
    cover: { partnerA: 'Annmary', partnerB: 'Jithin', heading: 'Together with their parents', message: '', date: '2027-04-24', time: '10:30', city: 'Alappuzha, Kerala' },
    invite: { blessing: '“Many waters cannot quench love …” Song of Solomon 8:7', greeting: 'Dear family and friends', hosts: 'Lissy & Kurian Pulickal (demo)', request: 'With joy and thanks to God, we invite you to the wedding of our daughter', message: 'Come early if you can. The church is at its loveliest when the morning boats go by.', connector: 'and' },
    events: [['Madhuramveppu', '18:30', '21:00', 'The evening before: elders and family give the bride a taste of something sweet, then supper. The Tharayil home keeps the same evening for the groom in Thrissur.', 'Bright and easy', '2027-04-23'], ['Holy Matrimony', '10:30', '12:00', 'Within the Holy Qurbana the couple give their consent, the minnu is tied and the manthrakodi is given.', 'Formal, light colours'], ['Lunch & cake', '12:30', '15:00', 'Appam and stew, fish molee, a vegetarian table, and a plum cake cut by the water.']],
    family: { brideTitle: 'Daughter of', brideFamily: 'Lissy & Kurian Pulickal, Alappuzha', groomTitle: 'Son of', groomFamily: 'Mercy & Babu Tharayil, Thrissur', message: '' },
    venue: ['St Mary’s Lakeside Church (demo)', 'Punnamada, Alappuzha, Kerala', 'Next to the ferry steps (demo)'],
    info: [['transport', 'By boat or road', 'A boat leaves the town jetty at 9:45 AM.'], ['weather', 'April mornings', 'It is warm by noon. Fans and lime water are ready.'], ['camera', 'In church', 'Please leave photographs to our photographer.'], ['parking', 'Parking', 'In the parish school ground, across the road.']],
    rsvp: 'Please tell us how many will join us for lunch.', deadline: '2027-04-10', closing: ['See you by the water', 'Please keep us in your prayers until the day. We cannot wait to see you at the church door.', 'Annmary & Jithin']
  }
});
config.demo.events.items[0].venue = 'Pulickal home (demo)';   // the evening before is at the bride's home
export default config;
