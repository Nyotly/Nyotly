// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Home Blessing: a slate-blue front door with an olive wreath at dusk. The guest knocks; the door swings in, the candles light and
// the family's name appears on the wall above. No emblem of any one faith is drawn, so any family can use it.
// Art: scripts/art/d_home_blessing.py. Demo date: Saturday 6 February 2027.
export const config = design({
  id: 'home-blessing-001', name: 'Knock and Enter', occasion: 'housewarming', for: ['home-blessing'], titleSuffix: 'Home Blessing invitation',
  words: { name: 'Family or host name', sub: 'Line below the name', date: 'Date of the blessing', time: 'Blessing time' },
  card: { opens: 'Knock on the front door', summary: 'Knock once and a slate-blue door with an olive wreath swings open to a candlelit hall. Below: the blessing, tea, the way to the new home and replies.', style: 'Minimal', palette: 'light' },
  fonts: ['Gilda Display', 'Nunito Sans:wght@400;600;700'], palette: ['#466079', '#E9E1D3', '#7F9570', '#B68A3A'],
  look: { foot: 'scene', cover: 'card', cards: 'plain', count: 'line', info: 'list' },
  live: true, acts: { leave: [200, 480, 2.4], rsvp: { cam: [200, 500, 400], ar: 1 } },
  opening: { act: 'tap', kicker: 'A new home, a quiet prayer', sayKick: 'Bless this home with', prompt: 'Knock on the door', label: 'Invitation: Home Blessing',
    steps: [[900, 'open'], [1500, 'lit']], nameAt: 2100 },
  music: { mood: 'elegant' }, blessingLang: 'en',
  titles: { countdown: 'We open the door in', events: 'The evening', venue: 'Our new address', rsvp: 'Will you come and bless our home?' },
  demo: {
    cover: { partnerA: 'The Pinto Family', subtitle: 'at their new home in Kadri Hills', heading: 'Home Blessing', message: 'The walls are painted and the kettle works. One thing is left: a prayer, with the people we love standing in every room.', date: '2027-02-06', time: '17:00', city: 'Mangaluru, Karnataka' },
    invite: { blessing: 'Peace be to this house', greeting: 'Dear family, friends and new neighbours', hosts: 'Joanna & Melwyn Pinto (demo)', request: 'invite you to the blessing of our new home', message: 'We will pray together, walk through the rooms with a lit candle, and then sit down to tea. Friends of every faith are welcome.' },
    events: [['Prayer & blessing', '17:00', '17:40', 'Father Savio (demo) reads from the Bible, leads the prayer and blesses each room with holy water.', 'Smart, comfortable'], ['A candle for each room', '17:40', '18:00', 'The children carry the light. You may add a silent prayer of your own.'], ['Tea on the verandah', '18:00', '20:00', 'Filter coffee, neer dosa, patties and plum cake. Stay as long as you like.']],
    venue: ['The Pinto home (demo)', 'Kadri Hills, Mangaluru, Karnataka', 'Blue gate opposite the park (demo)'],
    info: [['info', 'If this is new to you', 'Simply stand with us. You need not know the words.'], ['etiquette', 'Shoes', 'Please leave them on the rack by the door.'], ['gift', 'Gifts', 'Your blessing is enough. A cutting from your garden is lovely too.'], ['parking', 'Parking', 'Along the lane, on the left side only.']],
    rsvp: 'Tell us how many of you will come, so there is a chair and a cup for each.', deadline: '2027-02-01', closing: ['The door is open', 'Thank you for being part of the first prayer in this house.', 'Joanna, Melwyn, Rhea & Neil']
  }
});
export default config;
