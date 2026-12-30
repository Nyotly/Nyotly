// The look this design had until 2026-12-30T02:51:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// Choroonu, the Kerala first rice. One touch lights the nilavilakku; the vilakkumadam (the lattice of tiny lamps round the shrine)
// lights row by row, and rice arcs from the uruli on to the banana leaf.
// Art: scripts/art/d_first_rice.py. No fixed calendar day: the demo uses Saturday 8 May 2027 (Medam, waxing moon, Rohini star; a plain demo day, not a listed muhurtham)
// for a baby in her sixth month. Families confirm the muhurtham and the temple slot. The temple in the demo is not a real one.
export const config = design({
  id: 'first-rice-001', name: 'Choroonu Lamp', occasion: 'baby-shower', for: ['first-rice'], titleSuffix: 'First Rice Ceremony invitation',
  words: { name: 'Baby’s name', sub: 'Line below (e.g. choroonu, first rice)', date: 'Ceremony date', time: 'Muhurtham time' },
  card: { opens: 'Light the lamp, rice pours', style: 'Traditional', palette: 'royal',
    summary: 'A Kerala choroonu invitation: guests light the nilavilakku, a wall of small temple lamps glows row by row, and rice falls on to a banana leaf.',
    features: ['Lamp-lighting opening', 'Original uruli, leaf and temple lamp artwork', 'Malayalam heading', 'Temple reporting time and dress', 'Countdown', 'Venue with Google Maps', 'Guest RSVP', 'Background music'] },
  fonts: ['Baloo Chettan 2:wght@500;600;700', 'Manjari:wght@400;700'],
  palette: { mundu: '#F6F3E4', leaf: '#1D6B3C', forest: '#0E3A25', zari: '#C9992C', ink: '#16301F' },
  look: { foot: 'scene', cover: 'split', cards: 'path', count: 'strip', info: 'grid', head: 'left', side: 'right' },
  live: true, acts: { leave: [200, 640, 2.4], rsvp: { cam: [200, 640, 400], ar: 1 } },
  opening: { act: 'tap', kickerHi: 'ചോറൂണ്', kickerLang: 'ml', kicker: 'The first taste of rice', sayKick: 'Bless the first rice of', prompt: 'Light the lamp', label: 'Invitation: First Rice Ceremony',
    steps: [[60, 'lamp'], [650, 'wall'], [1300, 'rice']], nameAt: 2100, leaveAt: 5400 },
  blessingLang: 'ml',
  music: { mood: 'devotional' },
  titles: { countdown: 'The first bite in', events: 'The morning', venue: 'Temple and lunch', info: 'Please note', rsvp: 'Will you come and bless her?' },
  demo: {
    cover: { partnerA: 'Nila', subtitle: 'Choroonu · first rice ceremony', heading: 'Rice, ghee and a doubtful face', message: 'Our little girl has watched us eat for months. Now it is her turn.', date: '2027-05-08', time: '08:30', city: 'Thrissur, Kerala' },
    invite: { blessing: 'സ്നേഹപൂർവ്വം ക്ഷണിക്കുന്നു', greeting: 'Dear family and friends', hosts: 'Athira & Vishnu Menon (demo)', request: 'invite you to the choroonu of their daughter', message: 'She will sit on her grandfather’s lap and taste rice from a banana leaf. Please come and bless her.' },
    events: [['Meet at the temple', '08:00', '08:25', 'Gather at the east entrance. Please leave footwear and phones at the counter.', 'Mundu, saree or set mundu'], ['Choroonu', '08:30', '09:00', 'Prayers first, then a little rice with ghee and payasam from the elders.'], ['Sadya', '11:30', '13:30', 'A vegetarian sadya on the leaf with two payasams, at the hall next door.']],
    venue: { show: true, title: 'Temple and lunch', showMap: true, note: 'The addresses in this demo are illustrative.', locations: [{ label: 'Temple', name: 'Sree Krishna Temple (demo)', address: 'Ollur, Thrissur, Kerala', landmark: 'East entrance (demo)', mapsUrl: '' }, { label: 'Sadya', name: 'Nandanam Hall (demo)', address: 'Temple Road, Ollur, Thrissur, Kerala', landmark: 'Beside the temple tank (demo)', mapsUrl: '' }] },
    info: [['dress', 'Temple dress', 'Men: mundu, no shirt inside. Women: saree, set mundu or churidar.'], ['clock', 'Be early', 'The temple gives each family a short slot.'], ['camera', 'Photos', 'Not inside the temple. We will take many at the hall.'], ['info', 'New to this?', 'Choroonu is a baby’s first rice, usually in the sixth month.']],
    rsvp: 'Tell us how many leaves to lay for the sadya.', deadline: '2027-05-02', closing: ['Come with your blessings', 'One grain at a time, she will grow.', 'Athira, Vishnu & Nila']
  }
});
export default config;
