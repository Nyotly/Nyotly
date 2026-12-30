// The look this design had until 2026-12-30T10:06:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Winter camp: two cranberry mittens hold a misted snow globe. One tap shakes it: snow swirls, the mist clears, and a camp in the
// Himachal hills appears, with a stone-and-timber house, deodars and a bonfire. Then the snow falls outside the globe too.
// Art: scripts/art/d_winter_camp.py. No fixed date; the demo runs Monday 27 to Thursday 30 December 2027, in the winter break.
export const config = design({
  id: 'winter-camp-001', name: 'Snow Globe Camp', occasion: 'education', for: ['winter-camp'], titleSuffix: 'Winter camp invitation',
  words: { name: 'Camp name', sub: 'Line below (e.g. ages and days)', date: 'First day', time: 'Reporting time' },
  card: { opens: 'Shake the snow globe', style: 'Playful', palette: 'light',
    summary: 'A winter camp invitation: guests shake a snow globe held in two mittens, the mist clears, and a hill camp with deodars and a bonfire appears.',
    features: ['Snow-globe opening', 'Original Himachal camp artwork', 'Day-by-day camp plan', 'Warm-clothes packing list', 'Countdown to camp', 'Meeting point with Google Maps', 'Sign-up reply for parents', 'Cheerful music'] },
  fonts: ['Sansita:wght@700;800', 'Nunito Sans:wght@400;600;700;800'],
  palette: { frost: '#D5EAF8', cranberry: '#A8183C', navy: '#1D3F63', deodar: '#2F6E6A', ember: '#FFB347' },
  look: { foot: 'scene', cover: 'poster', cards: 'panel', count: 'big', info: 'chips', head: 'center' },
  live: true, acts: { leave: [200, 460, 2.4], rsvp: { cam: [200, 460, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'Mittens on, hold tight', sayKick: 'It is time for', prompt: 'Tap to shake the globe', label: 'Invitation: winter camp',
    steps: [[20, 'shake'], [900, 'clear'], [1500, 'fire'], [1700, 'out']], nameAt: 1900, leaveAt: 5800, bits: { n: 34, cls: 'wcflakes' } },
  music: { mood: 'cheerful' },
  titles: { countdown: 'Days until the hills', events: 'Four days up there', venue: 'Where we meet', info: 'Keeping them warm', rsvp: 'Is your child coming?' },
  demo: {
    cover: { partnerA: 'Deodar Winter Camp', subtitle: 'Four days in Chail for ages 10 to 14', heading: 'Winter camp 2027', message: 'Cold noses, hot soup, a bonfire every night, and snow if the sky agrees.', date: '2027-12-27', time: '06:30', city: 'Chandigarh to Chail' },
    invite: { greeting: 'Dear parents', hosts: 'Tenzin Negi and Harpreet Gill, camp leads', request: 'invite your child to four winter days in the hills', message: 'Thirty children stay in a warm stone house among the deodars. Eight adults are with them day and night.' },
    events: { show: true, title: 'Four days up there', layout: 'spotlight', timer: 'none', items: [
      ['First bonfire', '2027-12-27', '18:30', '20:30', 'Tomato soup, rajma chawal, and a round of names and songs.'],
      ['Deodar forest walk', '2027-12-28', '10:00', '13:00', 'Bird calls, animal tracks, and tea from a flask at the top.'],
      ['Wool workshop', '2027-12-29', '15:00', '17:00', 'Everyone knits a small square and makes one pom-pom.'],
      ['Nati night', '2027-12-29', '18:30', '20:30', 'A Himachali folk dance in one big circle, then hot siddu with ghee.']
    ].map(([name, date, start, end, description]) => ({ name, date, start, end, description, venue: 'Deodar Camp House, Chail', style: 'classic', tone: 'auto', dressCode: '' })) },
    venue: ['Bus point, Sector 17', 'Chandigarh', 'Bus leaves 6:45 AM Monday, back by 6 PM Thursday'],
    info: [['dress', 'Layers', 'Two sweaters, one thick jacket, thermals, cap and gloves.'], ['essentials', 'Feet', 'Four pairs of woollen socks and shoes that keep water out.'], ['medical', 'Health', 'A nurse stays with us. Please send medicines in a named pouch.'], ['stay', 'Rooms', 'Heated dormitories, separate for girls and boys, with quilts.']],
    rsvp: 'Thirty places. Reply with your child’s name and age and we will send the form.', deadline: '2027-12-05', closing: ['We will send them back rosy', 'With one pom-pom, a new song, and possibly somebody else’s left glove.', 'The Deodar Camp team']
  }
});
export default config;
