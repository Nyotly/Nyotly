import { celebrationSchema } from '../../library/celebration.js';
// Template: Midnight in Gold (midnight-gold-nye-001) — New Year’s Eve collection, Dec 2026.
// Opening: a cold bottle on black; the guest eases the cork up with a thumb until it goes (own.js). Artwork: original NYOTLY drawings, in own.js. The bottle carries no maker's name.

export const config = {
  id: 'midnight-gold-nye-001',
  name: "Midnight in Gold",
  occasion: 'new-years-eve',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'new-years-eve', titleSuffix: 'New Year’s Eve invitation',

  catalogue: {
    opening: 'moment', opens: 'Ease the cork out', palette: 'festive', style: "Black & gold",
    cover: '/img/designs/midnight-gold-nye',
    summary: "A black-and-gold New Year’s Eve invitation: one cold bottle, three minutes to midnight. Your guest eases the cork up; it slips back, it creeps, and then it goes, all over the ceiling in gold.",
    formats: ['Invitation website'],
    features: ["A cork to ease out by hand", "A clock three minutes from midnight", "Letter under gold foil", "Days in an hourglass", "A shaker and a glass for every hour", "Photos behind a mask", "A black and yellow cab", "Bottle caps for your notes", "A label with the guest’s name", "Shoes to kick off at the end"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/midnight-gold-nye-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;0,6..96,700;1,6..96,400&family=Albert+Sans:wght@300;400;500;600&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  decor: { cover: [] }, own: true, since: '2026-12-25T20:50:00Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'Three minutes to midnight', sayKick: 'You are invited to', prompt: 'Ease the cork up', label: 'Invitation: open the bottle at midnight' },
  music: { mood: 'elegant', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: {"countdown": "Until midnight", "events": "The night", "venue": "Where", "info": "Good to know", "rsvp": "RSVP"},
  assets: {
    aisha: { src: '/assets/nyotly-birthday/04-adults/woman-pink-offshoulder-b.webp', alt: 'A sample photograph of a woman smiling' },
    neil: { src: '/assets/nyotly-birthday/04-adults/man-navy-suit-a.webp', alt: 'A sample photograph of a man in a suit' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Party title (e.g. New Year’s Eve)", subtitleLabel: "Line below (e.g. with Neil & Aisha)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "Ring in the new year", "countdown.title": "The countdown", "events.title": "The night", "events.layout": "spotlight", "events.timer": "none", "venue.title": "The Gilded Room", "info.title": "Good to know", "rsvp.title": "Will you be there at midnight?", "closing.title": "Happy New Year", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "New Year’s Eve",
    "partnerB": "",
    "subtitle": "with Neil & Aisha",
    "heading": "Ring in the new year",
    "message": "Black tie, gold bubbles and the last twelve chimes of the year.",
    "date": "2027-12-31",
    "time": "21:00",
    "city": "Gurugram, Haryana"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Dear friends",
    "hosts": "Neil & Aisha (demo)",
    "request": "invite you to see in the new year",
    "message": "Black tie and gold bubbles — the last night of the year, together."
  },
  "countdown": {
    "show": true,
    "title": "The countdown",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "The night",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Cocktails",
        "date": "2027-12-31",
        "start": "21:00",
        "end": "",
        "venue": "The bar (demo)",
        "description": "Gold martinis and a jazz trio.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Black tie"
      },
      {
        "name": "Dinner",
        "date": "2027-12-31",
        "start": "22:00",
        "end": "",
        "venue": "The dining room (demo)",
        "description": "A five-course dinner.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "The countdown",
        "date": "2027-12-31",
        "start": "23:55",
        "end": "01:30",
        "venue": "The rooftop (demo)",
        "description": "Champagne in hand, ten-nine-eight… and dancing till late.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "The Gilded Room",
    "showMap": true,
    "locations": [
      {
        "label": "Party",
        "name": "The Gilded Room (demo venue)",
        "address": "Golf Course Road, Gurugram, Haryana",
        "landmark": "",
        "mapsUrl": ""
      }
    ],
    "parking": "",
    "note": "The venue in this demo is illustrative."
  },
  "family": {
    "show": false,
    "title": "",
    "blessing": "",
    "brideTitle": "",
    "brideFamily": "",
    "groomTitle": "",
    "groomFamily": "",
    "message": ""
  },
  "gallery": { "show": true, "title": "Masks off at twelve", "items": [{ "photo": "asset:aisha", "caption": "Aisha, who chose the playlist" }, { "photo": "asset:neil", "caption": "Neil, who has hidden the good glasses" }] },
  "info": {
    "show": true,
    "title": "Good to know",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Black tie — black, gold or anything that catches the light."
      },
      {
        "icon": "transport",
        "title": "Getting home",
        "text": "Cabs will be waiting from 12:30 am."
      },
      {
        "icon": "clock",
        "title": "Arrive by",
        "text": "9:30 pm, so you don’t miss the toast."
      }
    ]
  },
  "contacts": {
    "show": false,
    "title": "",
    "items": []
  },
  "faq": {
    "show": false,
    "title": "",
    "items": []
  },
  "custom": {
    "show": false,
    "items": []
  },
  "stay": {
    "show": false,
    "title": "Stay",
    "hotels": [],
    "shuttles": [],
    "contacts": []
  },
  "rsvp": {
    "show": true,
    "title": "Will you be there at midnight?",
    "note": "Please let us know by 20 December.",
    "deadline": "2027-12-20",
    "allowGuestCount": true,
    "maxGuests": 4
  },
  "closing": {
    "show": true,
    "title": "Happy New Year",
    "message": "Here’s to everything the new year brings.",
    "signature": "Neil & Aisha"
  }
}
};

export default config;
