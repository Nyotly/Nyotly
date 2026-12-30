import { celebrationSchema } from '../../library/celebration.js';
// Template: A Night of Sparkle (sparkle-nye-001) — New Year’s Eve collection, Dec 2026.
// Opening: a mirror ball at the top of a mast; the guest brings it down while it counts from ten to nought, and the sky goes up (own.js). Artwork: original NYOTLY drawings, in own.js.

export const config = {
  id: 'sparkle-nye-001',
  name: "A Night of Sparkle",
  occasion: 'new-years-eve',
  version: 1,
  timezoneOffset: '+05:30',
  layout: 'classic',
  singleName: true, slugWord: 'new-years-eve', titleSuffix: 'New Year’s Eve invitation',

  catalogue: {
    opening: 'moment', opens: 'Bring the mirror ball down', palette: 'festive', style: "Contemporary",
    cover: '/img/designs/sparkle-nye',
    summary: "A bold New Year’s Eve party: a mirror ball at the top of a mast and a very big ten. Your guest brings it down, it counts all the way to nought, and fireworks go up over the city.",
    formats: ['Invitation website'],
    features: ["A mirror ball that counts down", "Rockets to send up", "Letter under confetti", "Days on a light wall", "Glow sticks to crack for every hour", "Photos found by disco light", "A drone that knows the roof", "Sequin patches for your notes", "A wristband with the guest’s name", "Confetti to sweep up"],
    price: 499
  },

  theme: {
    stylesheet: '/engine/templates/sparkle-nye-001/theme.css',
    fonts: 'https://fonts.googleapis.com/css2?family=Syne:wght@500;600;700;800&family=DM+Sans:opsz,wght@9..40,300;9..40,400;9..40,500;9..40,600&display=swap'
  },

  look: { cover: 'full', cards: 'own', count: 'own', info: 'own' },
  decor: { cover: [] }, own: true, since: '2026-12-25T20:50:00Z',   // own.js: the opening and the page
  opening: { type: 'own', kicker: 'Ten, nine, eight', sayKick: 'You are invited to', prompt: 'Bring the ball down', label: 'Invitation: bring in the new year' },
  music: { mood: 'festive', volume: .35, fadeInMs: 2500, optIn: true },

  sectionOrder: ['cover', 'invite', 'countdown', 'events', 'custom', 'gallery', 'venue', 'info', 'family', 'stay', 'contacts', 'faq', 'rsvp', 'closing'],
  eyebrows: {"countdown": "T-minus", "events": "The night", "venue": "Where", "info": "Good to know", "rsvp": "RSVP"},
  assets: {
    zoya: { src: '/assets/nyotly-birthday/04-adults/woman-floral-top-c.webp', alt: 'A sample photograph of a woman smiling' },
    aryan: { src: '/assets/nyotly-birthday/04-adults/man-cream-shirt-d.webp', alt: 'A sample photograph of a man laughing' }
  },

  schema: celebrationSchema({
    cover: { nameLabel: "Party title (e.g. Into the New Year)", subtitleLabel: "Line below (e.g. a rooftop party with Aryan & Zoya)", dateLabel: 'Date', timeLabel: 'Start time' },
    defaults: {"cover.heading": "New Year’s Eve", "countdown.title": "Until the year turns", "events.title": "The night", "events.layout": "spotlight", "events.timer": "none", "venue.title": "Skyline Rooftop", "info.title": "Good to know", "rsvp.title": "Are you in?", "closing.title": "Happy New Year!", "invite.blessing": ""} }),

  demo: {
  "cover": {
    "partnerA": "Into the New Year",
    "partnerB": "",
    "subtitle": "a rooftop party with Aryan & Zoya",
    "heading": "New Year’s Eve",
    "message": "Music, fireworks over the sea and a very big countdown.",
    "date": "2027-12-31",
    "time": "21:30",
    "city": "Worli, Mumbai"
  },
  "invite": {
    "show": true,
    "blessing": "",
    "greeting": "Hey you",
    "hosts": "Aryan & Zoya (demo)",
    "request": "are throwing a New Year’s Eve party",
    "message": "Rooftop · DJ · fireworks over the sea"
  },
  "countdown": {
    "show": true,
    "title": "Until the year turns",
    "style": "classic"
  },
  "events": {
    "show": true,
    "title": "The night",
    "layout": "spotlight",
    "timer": "none",
    "items": [
      {
        "name": "Doors open",
        "date": "2027-12-31",
        "start": "21:30",
        "end": "",
        "venue": "The rooftop (demo)",
        "description": "DJ, sparklers and a view of the whole city.",
        "style": "classic",
        "tone": "auto",
        "dressCode": "Sparkle"
      },
      {
        "name": "Countdown",
        "date": "2027-12-31",
        "start": "23:58",
        "end": "",
        "venue": "The rooftop (demo)",
        "description": "Ten, nine, eight…",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      },
      {
        "name": "Fireworks & after-party",
        "date": "2028-01-01",
        "start": "00:00",
        "end": "02:30",
        "venue": "The rooftop (demo)",
        "description": "Fireworks over the sea, then we dance.",
        "style": "classic",
        "tone": "auto",
        "dressCode": ""
      }
    ]
  },
  "venue": {
    "show": true,
    "title": "Skyline Rooftop",
    "showMap": true,
    "locations": [
      {
        "label": "Party",
        "name": "Skyline Rooftop (demo venue)",
        "address": "Annie Besant Road, Worli, Mumbai",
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
  "gallery": { "show": true, "title": "Caught by the light", "items": [{ "photo": "asset:zoya", "caption": "Zoya, already dancing" }, { "photo": "asset:aryan", "caption": "Aryan, who is in charge of confetti" }] },
  "info": {
    "show": true,
    "title": "Good to know",
    "intro": "",
    "items": [
      {
        "icon": "dress",
        "title": "Dress code",
        "text": "Sequins, metallics, sparkle — the shinier the better."
      },
      {
        "icon": "parking",
        "title": "Parking",
        "text": "Valet at the lobby; the lift goes straight to the roof."
      },
      {
        "icon": "gift",
        "title": "Bring",
        "text": "Just your best dance moves."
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
    "title": "Are you in?",
    "note": "Please let us know by 30 December.",
    "deadline": "2027-12-28",
    "allowGuestCount": true,
    "maxGuests": 4
  },
  "closing": {
    "show": true,
    "title": "Happy New Year!",
    "message": "See you on the rooftop.",
    "signature": "Aryan & Zoya"
  }
}
};

export default config;
