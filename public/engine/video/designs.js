// Video invitation designs. Each is a list of parts played one after another; the soundtrack (sound.v1.m4a) runs the
// whole length. clip = a piece of the design's film; scroll = our paper scroll with the customer's details over a still;
// tv = the customer's details on the screen of a still room; card = the NYOTLY closing card.
export const DESIGNS = [
  { id: 'shiv-vivah', cats: ['wedding', 'religious'], name: 'Shiv Vivah', about: 'An eagle and Nandi carry the scroll to Kailash', parts: [['clip', 'intro.v1.mp4', 44.4], ['scroll', 8, { bg: 'scroll-bg.v1.jpg' }], ['clip', 'ending.v1.mp4', 2.9], ['card', 2.9]] },
  { id: 'ganesh-swing', cats: ['wedding', 'religious'], name: 'Bal Ganesh', about: 'Mushak brings the invitation to little Ganesh', parts: [['clip', 'intro.v1.mp4', 21.5], ['scroll', 8, { bg: 'scroll-bg.v1.jpg', topRod: true }], ['card', 2.9]] },
  { id: 'ganesh-kailash', cats: ['wedding', 'religious'], name: 'Kailash Ganesh', about: 'Mushak races down from Kailash to Ganesh and Parvati', parts: [['clip', 'intro.v1.mp4', 28.0], ['scroll', 8, { bg: 'scroll-bg.v1.jpg', topRod: true }], ['card', 2.9]] },
  { id: 'retro-tv', cats: ['wedding', 'save-the-date'], name: 'Retro TV', about: 'Your invitation plays on an old family television', parts: [['tv', 15, { plate: 'room.v1.jpg' }], ['card', 2.9]] },
  { id: 'train-journey', cats: ['wedding', 'save-the-date'], name: 'Train Journey', about: 'Your invitation passes by the train window', parts: [['train', 15, { plate: 'carriage.v1.jpg', people: 'people.v1.webp' }], ['card', 2.9]] },
];
// Categories for the picker. One with no designs yet shows as "Soon" and cannot be chosen.
export const CATS = [['all', 'All'], ['wedding', 'Wedding'], ['save-the-date', 'Save the Date'], ['religious', 'Religious'], ['birthday', 'Birthday']];
export const lengthOf = d => d.parts.reduce((s, p) => s + (p[0] === 'clip' ? p[2] : p[1]), 0);
