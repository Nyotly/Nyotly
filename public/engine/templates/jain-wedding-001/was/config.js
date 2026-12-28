// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Jain wedding: a carved marble ceiling rose on a vermilion wall. The guest presses and holds; the light passes from the centre
// lotus outward, ring by ring (petals, elephants, niches, garland). No Tirthankara image is drawn.
// Order of a Gujarati Jain wedding as printed in "Jain Marriage Ceremony" (jainqq.org/booktext/Jain_Marriage_Ceremony/290008):
// ponkhnu, garlands, chhedabandhan (tying the knot), hasta melap, four mangal pheras, saptapadi, ashirwad.
// Demo date: Thursday 2 December 2027, after Chaturmas and in published 2027 wedding date lists (not 9 December: that is Magshar sud 11,
// Maun Ekadashi, a day of fasting and silence); sunset in Ahmedabad is about
// 5:55 PM, so dinner closes at 5:30 PM. Art: scripts/art/d_jain_wedding.py.
export const config = design({
  id: 'jain-wedding-001', name: 'Marble Lotus', occasion: 'wedding', wedding: true, price: 999, for: ['jain-wedding'], titleSuffix: 'Jain wedding invitation',
  card: { opens: 'Hold to light the marble', style: 'Luxury', palette: 'royal',
    summary: 'A Jain wedding invitation carved in white marble: guests hold the centre lotus, light spreads ring by ring past the elephants, and the names appear.',
    features: ['Press-and-hold marble opening', 'Original carved lotus and elephant artwork', 'Ponkhnu, hasta melap and phera timings', 'Jain meals before sunset', 'Both families named', 'Countdown to the wedding', 'Venue with Google Maps', 'Guest RSVP', 'Elegant music'] },
  fonts: ['Bellefair', 'Commissioner:wght@400;500;600;700', 'Tiro Devanagari Hindi'],
  palette: { marble: '#F8F5F3', vermilion: '#A8321F', deep: '#6E170F', leaf: '#23602F', brass: '#D9A45A' },
  look: { foot: 'wide', cover: 'full', cards: 'panel', count: 'tiles', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 440, 2.6], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'hold', holdMs: 2000, kickerHi: 'जय जिनेन्द्र', kicker: 'A blessing in marble', sayKick: 'The wedding of', prompt: 'Press and hold the lotus', label: 'Invitation: a Jain wedding',
    steps: [[60, 'glow'], [500, 'lamps']], nameAt: 1100, leaveAt: 4700, bits: { n: 20, cls: 'jwPet' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Until the mangal pheras', events: 'The wedding day', family: 'With the blessings of', venue: 'The marble hall', info: 'For our guests', rsvp: 'Will you bless them?', closing: 'Jai Jinendra' },
  demo: {
    cover: { partnerA: 'Hetvi', partnerB: 'Moksh', heading: 'With the blessings of our elders', message: '', date: '2027-12-02', time: '13:30', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '॥ श्री महावीराय नमः ॥', greeting: 'Jai Jinendra', hosts: 'Falguni & Paresh Shah (demo)', request: 'request your presence at the wedding of their daughter', message: 'Two families who share one derasar and many friends will now share a daughter and a son. Please come early and stay until dinner.', connector: 'weds' },
    events: [['Baraat and ponkhnu', '12:30', '13:15', 'The groom’s family arrives, and the bride’s mother welcomes him at the door.', 'Silk and bandhani, no leather please'], ['The wedding', '13:30', '16:00', 'Garlands, the tying of the knot, hasta melap, four mangal pheras and the saptapadi.'], ['Ashirwad and dinner', '16:00', '17:30', 'Bless the couple, then sit down to dinner. The last plate is served before sunset.']],
    family: { brideTitle: 'Hetvi’s family', brideFamily: 'Falguni & Paresh Shah\nGrandparents: Kanta & Jayantilal Shah', groomTitle: 'Moksh’s family', groomFamily: 'Rupal & Nimesh Sanghvi\nGrandparents: Vimla & Hasmukh Sanghvi' },
    venue: ['Shwet Kamal Hall (demo)', 'Bopal, Ahmedabad, Gujarat', 'Beside the lake garden (demo)'],
    info: [['food', 'Jain food only', 'No onion, garlic, potato or other root vegetables. Boiled water is served all day.'], ['clock', 'Dinner before sunset', 'Dinner opens at 4 PM and closes at 5:30 PM.'], ['diet', 'Fasting or ayambil', 'Tell us in your reply. A separate counter is ready for you.'], ['parking', 'Parking', 'Valets wait at the east gate from noon.']],
    rsvp: 'Please reply so that the kitchen cooks just enough and wastes nothing.', deadline: '2027-11-22', closing: ['Jai Jinendra', 'Your blessings are the best gift. We look forward to seeing you with your family.', 'The Shah and Sanghvi families']
  }
});
export default config;
