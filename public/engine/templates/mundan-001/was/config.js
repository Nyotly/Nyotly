// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Mundan (chudakarana) at a Ganga ghat. The guest draws a haldi-yellow cloth off a brass thali; the first curl, tied with mauli on a
// peepal leaf, floats out on the river, the sun comes up and the temple bell swings.
// Art: scripts/art/d_mundan.py. No fixed calendar day: the demo uses Wednesday 12 May 2027 (Vaishakh Shukla Saptami, Pushya
// star; also Ganga Saptami, so the ghats are busy) for a boy in his third year. Families confirm the muhurat with their pandit.
export const config = design({
  id: 'mundan-001', name: 'Pehli Lat', occasion: 'baby-shower', for: ['mundan'], titleSuffix: 'Mundan ceremony invitation',
  words: { name: 'Child’s name', sub: 'Line below (e.g. mundan sanskar)', date: 'Mundan date', time: 'Muhurat time' },
  card: { opens: 'Draw the yellow cloth aside', style: 'Traditional', palette: 'light',
    summary: 'A mundan invitation by the Ganga: guests draw a yellow cloth off a brass thali, and the first curl floats away on a peepal leaf as the sun rises.',
    features: ['Draw-the-cloth opening', 'Original Ganga ghat artwork', 'Hindi heading', 'Muhurat, puja and lunch timings', 'Travel notes for family', 'Countdown', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Yatra One', 'Hind:wght@400;600;700', 'Tiro Devanagari Hindi'],
  palette: { mist: '#EAF5F6', river: '#125A75', haldi: '#F2B01E', mauli: '#B8261F', ink: '#12323F' },
  look: { foot: 'wide', cover: 'full', cards: 'ticket', count: 'tiles', info: 'list' }, coverWide: 'wide.svg',
  live: true, acts: { leave: [200, 330, 2.2], rsvp: { cam: [200, 470, 400], ar: 1 } },
  opening: { act: 'pull', pull: { axis: 'x', by: 200, dir: 1 }, kickerHi: 'मुंडन संस्कार', kicker: 'The first curl goes to Ganga ji', sayKick: 'Come and bless', prompt: 'Draw the cloth aside', label: 'Invitation: Mundan ceremony',
    steps: [[80, 'open'], [700, 'dawn'], [1300, 'float']], nameAt: 2300, leaveAt: 5700 },
  music: { mood: 'devotional' },
  titles: { countdown: 'His last few days of curls', events: 'By the river', venue: 'Meet us at the ghat', info: 'For your journey', rsvp: 'Will you be with us?' },
  demo: {
    cover: { partnerA: 'Rudransh', subtitle: 'Mundan sanskar', heading: 'A small head, a big day', message: 'Two years of curls, one brave little boy. Please come and bless him by the Ganga.', date: '2027-05-12', time: '08:15', city: 'Haridwar, Uttarakhand' },
    invite: { blessing: '॥ श्री गणेशाय नमः ॥', greeting: 'Dear family and friends', hosts: 'Pooja & Deepak Rawat (demo)', request: 'invite you to the mundan of their son', message: 'With the blessings of his dada, dadi, nana and nani, Rudransh will give his first hair to Ganga ji.' },
    events: [['Puja and mundan', '08:15', '09:30', 'Ganesh puja first. His bua will hold the cloth for the curls.', 'Light cotton, yellow if you like'], ['Ganga snan and haldi', '09:30', '10:15', 'A gentle wash, then cool haldi and chandan on his head.'], ['Lunch together', '12:00', '14:00', 'Poori, aloo, kaddu, boondi raita and kheer. No onion or garlic.']],
    venue: ['Family ghat, Kankhal (demo)', 'Kankhal, Haridwar, Uttarakhand', 'Beside the old peepal tree (demo)'],
    info: [['stay', 'Rooms', 'We have kept rooms at a dharamshala nearby for the night of 11 May.'], ['transport', 'Getting there', 'E-rickshaws run from Haridwar Junction to Kankhal. It is Ganga Saptami, so the roads will be busy. Start early.'], ['essentials', 'Please bring', 'A cap, a towel and slippers that can get wet.'], ['kids', 'Near the water', 'Hold children’s hands on the steps. The river is fast.']],
    rsvp: 'Tell us your train or car timing in the message.', deadline: '2027-05-03', closing: ['See you by the river', 'The hair will grow back. The blessings will stay.', 'The Rawat family']
  }
});
export default config;
