// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Christmas service: a dark stone church on Christmas Eve. The guest lights the four Advent candles (three purple, one rose) and
// the white Christ candle in the middle; then the star window glows and colours the floor. A church invitation, so no Santa, no gifts.
// Art: scripts/art/d_christmas_service.py. Christmas Eve 2027 is Friday 24 December (fixed date).
export const config = design({
  id: 'christmas-service-001', name: 'Star Window', occasion: 'puja', for: ['christmas-service'], titleSuffix: 'Christmas service invitation',
  words: { name: 'Church or parish name', sub: 'Line below (e.g. invites you to the Christmas Eve service)', date: 'Service date', time: 'Doors or carols from' },
  card: { opens: 'Light the five Advent candles', style: 'Traditional', palette: 'royal',
    summary: 'A Christmas church service invitation: guests light the Advent wreath candle by candle, then a stained-glass star window glows and colours the stone floor.',
    features: ['Advent wreath opening', 'Original stained-glass star window', 'Order of the evening on a hymn board', 'Countdown to the first carol', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['IM Fell Double Pica', 'Alegreya Sans:wght@400;700;800'],
  palette: { purple: '#4E2A8C', rose: '#A8386A', glass: '#2B62C6', star: '#F2B84B', lilac: '#F1EEF8' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'tiles', info: 'list' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'each', eachWait: 900, kickerHi: 'O come, let us adore Him', kickerLang: 'en', kicker: 'Christmas Eve in church', sayKick: 'Keep Christmas Eve with', prompt: 'Light the five candles', label: 'Invitation: Christmas Eve service',
    steps: [[150, 'glass'], [900, 'floor']], nameAt: 1700, bits: { n: 16, cls: 'csMotes' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the first carol', events: 'Order of the evening', venue: 'The church', info: 'Before you come', rsvp: 'Shall we keep a seat?' },
  demo: {
    cover: { partnerA: 'St Thomas Parish Church', subtitle: 'invites you to our Christmas Eve service', heading: 'The Nativity of the Lord', message: 'Come in from the busy street. Sit in candlelight, sing the carols you know, and hear the story again.', date: '2027-12-24', time: '21:45', city: 'Fort Kochi, Kerala' },
    invite: { blessing: 'Glory to God in the highest', greeting: 'Dear neighbours and friends', hosts: 'Fr. Joseph Kurian and the parish council (demo)', request: 'invite you to pray and sing with us on Christmas Eve', message: 'You do not have to be a member of our church. Everyone who wants to come is welcome.' },
    events: [['Carols by candlelight', '21:45', '22:20', 'The choir sings in English and Malayalam. Carol sheets are on every pew.'], ['Christmas Eve Mass', '22:30', '', 'Children lay the infant Jesus in the crib before the first reading.', 'Church dress'], ['Plum cake & coffee', '00:15', '01:00', 'In the parish hall, baked by the women’s fellowship.', '', '2027-12-25'], ['Christmas morning Mass', '08:30', '09:30', 'A shorter service in Malayalam, good for grandparents and small children.', '', '2027-12-25']],
    venue: ['St Thomas Parish Church (demo)', 'Church Road, Fort Kochi, Kerala', 'Two lanes from the beach walk (demo)'],
    info: [['clock', 'Seating', 'Doors open at nine. The side aisles fill last.'], ['kids', 'Children', 'The room behind the choir has mats and a speaker.'], ['gift', 'Offering', 'This year it goes to the parish medical fund.'], ['parking', 'Parking', 'The school ground is open from eight at night.']],
    rsvp: 'It helps us set out enough chairs and cut enough cake.', deadline: '2027-12-20', closing: ['Peace be with you', 'We will leave a candle burning by the door. Happy Christmas.', 'St Thomas Parish']
  }
});
export default config;
