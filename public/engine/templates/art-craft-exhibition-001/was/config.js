// The look this design had until 2026-12-25T20:50:00Z. Invitations made before then open with it (templates/setup.js). Do not edit.
import { design } from '../../../kit.js';
// School art and craft exhibition: a white gallery wall with an empty dashed place for a picture. The guest squeezes four paint
// tubes; each one lays down one side of the frame, then a cut-paper still life pops up inside and the picture lamps come on.
// Art: scripts/art/d_art_craft_exhibition.py. No fixed date in the year; the demo uses Saturday, 21 August 2027.
export const config = design({
  id: 'art-craft-exhibition-001', name: 'Four Tubes of Paint', occasion: 'education', for: ['art-craft-exhibition'], titleSuffix: 'Art and Craft Exhibition invitation',
  words: { name: 'Exhibition or school name', sub: 'Line below (e.g. your school’s name)', date: 'Exhibition date', time: 'Gallery opens at' },
  card: { opens: 'Squeeze four tubes of paint', style: 'Playful', palette: 'light',
    summary: 'An art and craft exhibition invitation: guests squeeze four paint tubes, each lays one side of a picture frame, and a paper cut-out still life pops up inside.',
    features: ['Squeeze-the-tube opening', 'Original paper cut-out artwork', 'Gallery, workshop and craft table timings', 'Notes for visitors', 'Countdown to the opening', 'Venue with Google Maps', 'Guest RSVP', 'Cheerful music'] },
  fonts: ['Syne:wght@700;800', 'Figtree:wght@400;500;600;700'],
  palette: { white: '#FFFFFF', red: '#F0413C', blue: '#2B5BE8', yellow: '#FFC61A', green: '#17A673' },
  look: { foot: 'wide', cover: 'frame', cards: 'plain', count: 'big', info: 'notes' }, coverWide: 'wide.svg',
  live: 'wide', acts: { leave: [200, 368, 2.4], rsvp: { cam: [200, 368, 340], ar: 1.1 } },
  opening: { act: 'each', eachWait: 1350, kicker: 'A picture is missing', sayKick: 'Now on the wall', prompt: 'Squeeze all four tubes', label: 'Invitation: school art and craft exhibition',
    steps: [[60, 'pic'], [600, 'lit']], nameAt: 1100, leaveAt: 4700 },
  music: { mood: 'cheerful' },
  titles: { countdown: 'The paint dries in', events: 'In the gallery', venue: 'Where it hangs', info: 'Small notes', rsvp: 'Coming to look?' },
  demo: {
    cover: { partnerA: 'Wet Paint', subtitle: 'Gulmohar Bay School (demo)', heading: 'Art and craft exhibition', message: 'Two hundred pictures, pots and paper birds made by children from Nursery to Class 8.', date: '2027-08-21', time: '10:00', city: 'Panaji, Goa' },
    invite: { greeting: 'Dear families', hosts: 'Lourdes Pinto, art teacher, and 214 artists (demo)', request: 'invite you to our art and craft exhibition', message: 'Every child in school has one work on the wall. Ask your child to be your guide. They know the story behind each colour.' },
    events: [['Gallery opens', '10:00', '13:00', 'Paintings, clay, block prints and a paper garden you can walk through.'], ['Make one with us', '11:00', '12:15', 'Parents and children print a cotton bag together. All colours are provided.', 'Old clothes'], ['Craft table', '10:30', '13:00', 'Cards, pots and bookmarks by the children. The money buys paints for the art room.']],
    venue: ['Gulmohar Bay School, Art Block (demo)', 'Miramar, Panaji, Goa', 'First floor, follow the painted footprints (demo)'],
    info: [['etiquette', 'Look, don’t lean', 'Some of the paint really is wet.'], ['kids', 'Find your artist', 'Works are hung by class. Lists are at the door.'], ['camera', 'Photographs', 'Yes, but without flash, please.'], ['gift', 'Take it home', 'Each child carries their work home after 1 PM.']],
    rsvp: 'Tell us how many are coming, so we can cut enough cotton bags.', deadline: '2027-08-16', closing: ['Mind the wet paint', 'And please ask them about it. That is their favourite part.', 'The art room, Gulmohar Bay School']
  }
});
export default config;
