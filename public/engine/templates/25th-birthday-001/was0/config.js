// The look this design had until 2026-12-25T20:35:15Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// 25th birthday: a matchbox-label poster. The guest strikes one long match along the box and twenty-five matches catch in a wave, column by column.
// Art: scripts/art/d_25th_birthday.py. Demo date: Saturday 20 November 2027.
export const config = design({
  id: '25th-birthday-001', name: 'Twenty-Five Matches', occasion: 'birthday', for: ['25th-birthday'], titleSuffix: '25th birthday invitation',
  words: { name: 'Birthday name', sub: 'Line below (e.g. is a quarter of a century old)', date: 'Party date', time: 'Party time' },
  card: { opens: 'Strike the match, light all 25', style: 'Modern', palette: 'festive',
    summary: 'A 25th birthday invitation: guests strike a long match along the box, twenty-five matches catch fire in a wave, and a giant 25 appears behind them.',
    features: ['Strike-a-match opening', 'Bold matchbox-label poster art', 'Big day counter', 'Evening programme', 'Practical notes for guests', 'Venue with Google Maps', 'Guest RSVP'] },
  fonts: ['Anton', 'Archivo:wght@400;600;700;800'],
  palette: { orange: '#FF6A1A', cream: '#FFF1D6', red: '#D3281C', yellow: '#FFC02E', plum: '#7A1F0A' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'big', info: 'list', head: 'left', side: 'left' },
  live: true, acts: { leave: [200, 440, 2.4], rsvp: { cam: [200, 440, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 230, dir: 1 }, kicker: 'One match. Twenty-five to go.', sayKick: 'Twenty-five lights for', prompt: 'Strike the match across', label: 'Invitation: a 25th birthday party',
    steps: [[250, 'big']], nameAt: 1100, leaveAt: 4600, bits: { n: 26, cls: 'mt-emb' } },
  music: { mood: 'festive' },
  titles: { countdown: 'Days on the clock', events: 'How it burns down', venue: 'Where the fire is', info: 'Before you come', rsvp: 'Coming?' },
  demo: {
    cover: { partnerA: 'Karthik', subtitle: 'is a quarter of a century old', heading: 'Twenty-five, all at once', message: 'He asked for a quiet dinner. We heard “everyone he has ever met, a dosa counter and karaoke”.', date: '2027-11-20', time: '19:00', city: 'Chennai, Tamil Nadu' },
    invite: { greeting: 'Dear friends, old and new', hosts: 'Divya, Farhan & Preethi (demo)', request: 'his flatmates of four years, invite you to the 25th birthday of', message: 'Come if you knew him at five, fifteen or last Friday. There will be a photo from each.' },
    events: [['Doors and dosas', '19:00', '20:15', 'Podi dosa, mini idli and filter coffee from a live counter.'], ['Twenty-five photos', '20:15', '20:45', 'One from every year. He has not seen the list.'], ['Cake, then karaoke', '20:45', '23:00', 'Twenty-five candles, one breath. After that, the microphone is open.']],
    venue: ['The Print Shed (demo)', 'Alwarpet, Chennai, Tamil Nadu', 'Behind the old press building (demo)'],
    info: [['gift', 'Bring', 'One printed photo of you with Karthik.'], ['weather', 'Rain plan', 'It is November. The hall is fully covered.'], ['parking', 'Parking', 'Two-wheelers inside, cars on the next street.'], ['dress', 'Wear', 'Anything orange, red or loud.']],
    rsvp: 'Say yes, and tell us which year you met him.', deadline: '2027-11-14', closing: ['Bring your own spark', 'We will bring the cake, the extinguisher and the bad singing.', 'Divya, Farhan & Preethi']
  }
});
export default config;
