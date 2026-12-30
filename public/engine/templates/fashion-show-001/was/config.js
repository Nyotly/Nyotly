// The look this design had until 2026-12-30T07:47:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Fashion show: the guest pulls up and walks down the runway; each light frame switches on as they pass, up to a pleated
// handloom gown with a draped pallu. White, black and one acid green. Art: scripts/art/d_fashion_show.py.
// Demo date: Friday 20 August 2027 (after Independence Day, before Janmashtami).
export const config = design({
  id: 'fashion-show-001', name: 'Front Row', occasion: 'entertainment', for: ['fashion-show'], titleSuffix: 'Fashion show invitation',
  words: { name: 'Show or collection name', sub: 'Line below (e.g. season and label)', date: 'Date of the show', time: 'Show time' },
  card: { opens: 'Walk down the lit runway', style: 'Modern', palette: 'light',
    summary: 'A fashion show invitation: guests pull to walk down the runway, light frames switch on one by one, and the first look waits at the end.',
    features: ['Walk-the-runway opening', 'Original gown illustration', 'Run of show with timings', 'Countdown to first look', 'Venue with Google Maps', 'Seat confirmation (RSVP)', 'Elegant music'] },
  fonts: ['League Gothic', 'Instrument Sans:wght@400;500;600;700'],
  palette: { white: '#FFFFFF', black: '#0B0B0D', acid: '#D6FF2E', grey: '#E9EAED', ink: '#0B0B0D' },
  look: { foot: 'scene', cover: 'split', cards: 'panel', count: 'line', info: 'grid', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 400, 2.4], rsvp: { cam: [200, 540, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'y', by: 300, dir: -1 }, kicker: 'The runway is ready', sayKick: 'First look', prompt: 'Swipe up to walk the runway', label: 'Invitation to a fashion show',
    steps: [[150, 'spot'], [500, 'flash']], nameAt: 900, leaveAt: 4700, bits: { n: 8, cls: 'fsflash' } },
  music: { mood: 'elegant' },
  titles: { countdown: 'Lights up in', events: 'Run of show', venue: 'Location', info: 'Your seat', rsvp: 'Confirm your seat', closing: 'See you at the show' },
  demo: {
    cover: { partnerA: 'Selvedge', subtitle: 'Handloom, cut sharp. Autumn Winter 2027', heading: 'Studio Ekaar runway show', message: 'Twenty-four looks in handwoven cotton and silk, shown in the mill where cloth was once made.', date: '2027-08-20', time: '20:00', city: 'Ahmedabad, Gujarat' },
    invite: { blessing: '', greeting: 'For you and one guest', hosts: 'Studio Ekaar (demo)', request: 'invites you to the first showing of', message: 'Every metre was woven by nine families of weavers in Bhujodi, Kutch. Four of them will take the last walk with us.' },
    events: [['Doors and welcome', '19:15', '19:50', 'Collect your seat card at the red brick gate. Chilled kokum and jeera soda at the bar.', 'Black, white or handloom'], ['The show', '20:00', '20:25', 'Twenty-four looks, one walk. We start on time and doors close at eight.'], ['Meet the weavers', '20:30', '21:30', 'See the looms, touch the cloth and place early orders.']],
    venue: ['The Old Mill Shed (demo)', 'Asarwa, Ahmedabad, Gujarat', 'Enter from the water tower side (demo)'],
    info: [['info', 'Seating', 'Rows A to C are reserved. Your seat number is on your card.'], ['camera', 'Photos', 'Phones are welcome. Please keep the flash off.'], ['parking', 'Arriving', 'Valet at the north gate from seven.'], ['accessible', 'Step-free', 'Ramp and front row wheelchair spaces.']],
    rsvp: 'Seats are held by name. Please confirm for you and your guest.', deadline: '2027-08-14', closing: ['See you at the show', 'Wear something you will still love in ten years.', 'Studio Ekaar']
  }
});
export default config;
