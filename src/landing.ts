// Three pages of the site made on the server: how to design your own invitation, how online RSVP works, and /pricing.md.
// Every statement here is something the product does today (docs/STUDIO.md, public/features.html). Numbers come from the code or the live catalogue.
import { breadcrumbs, graph, ORG, SITE, type Design } from './seo';
import { FONTS } from '../public/engine/studio/fonts.js';
import { PALETTES } from '../public/engine/studio/ideas.js';
import library from '../public/engine/studio/library.json';

const art = Math.floor((library as any).art.length / 10) * 10, tex = (library as any).tex.length + (library as any).pat.length;
interface Landing { path: string; title: string; h1: string; eyebrow: string; description: string; lede: string; cta: [string, string][]; shot: { src: string; w: number; h: number; alt: string }; service?: { name: string; price: number; of: string }; body: string }
const table = (head: string[], rows: string[][]) => `<div class="gd-table"><table><thead><tr>${head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(([a, ...r]) => `<tr><th scope="row">${a}</th>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;

export const LANDINGS: Landing[] = [
  {
    path: 'create-your-own-invitation', eyebrow: 'NYOTLY Studio',
    title: 'Create Your Own Invitation Online and Make It Live · NYOTLY',
    h1: 'Create your own invitation, from a blank page to a live link',
    description: 'Design your own invitation website: colours, lettering, artwork, photos, music, functions, map and RSVP. Free to design; pay once to publish: from ₹499.',
    lede: 'NYOTLY Studio is an online invitation maker. You design every page yourself, see it exactly as a guest will, and publish it as a website with its own link, map, countdown and RSVP. Designing is free; you pay once, when you publish.',
    cta: [['/studio', 'Start designing free'], ['/invitations', 'Or choose a ready design']],
    shot: { src: '/img/landing/studio', w: 1280, h: 800, alt: 'NYOTLY Studio: an invitation being designed, with sections and artwork beside it' },
    body: `<h2>How do I make my own invitation and make it live?</h2>
<ol class="gd-steps">
<li><h3>Choose the celebration and a start</h3><p>Begin with an empty page, one of the simple layouts, or your own picture as the cover.</p></li>
<li><h3>Design it</h3><p>Pick a palette and lettering, then drag in text, photos, frames and artwork. Set how the invitation opens and how things move.</p></li>
<li><h3>Add the useful parts</h3><p>Functions, venue with Google Maps, countdown, gallery, travel notes and RSVP. You fill in the details; they are laid out for you.</p></li>
<li><h3>Preview it</h3><p>See the whole invitation as guests will, on a phone or a computer.</p></li>
<li><h3>Publish and share</h3><p>Pay once. Your invitation goes live on its own link, ready for WhatsApp.</p></li>
</ol>
<h2>What can I use in my design?</h2>
${table(['In the Studio', 'What you get'], [['Artwork', `More than ${art} pieces: flowers, frames, lamps, festive and Indian motifs`], ['Lettering', `${FONTS.length} font families, including Indian scripts`], ['Colours', `${PALETTES.length} palettes, and any colour you choose`], ['Textures and patterns', `${tex} to put behind a page`], ['Openings', 'Envelope, wax seal, stage curtain, doors or scroll'], ['Movement', 'Petals, marigolds, sparkles, lanterns, confetti and more'], ['Working sections', 'Functions, map, countdown, gallery, story, travel, questions, RSVP'], ['Your own', 'Photos, logo and pictures you upload']])}
<h2>Ready design or your own: which should I choose?</h2>
${table(['', 'Ready design', 'Your own design'], [['Best if you', 'Want it finished today', 'Have a clear idea or a family style'], ['You change', 'Words, dates, photos, venues, music', 'Everything, on every page'], ['Price, paid once', 'By the event: ₹299 to ₹1999', 'By photos: ₹499, ₹999 or ₹1999'], ['RSVP and dashboard', 'Included', 'Included']])}
<h2>Common questions</h2>
<h3>Do I need design experience?</h3><p>No. Start from a layout, change the colours and the words, and stop when you like it. Every step can be undone, and earlier versions are kept.</p>
<h3>Is it free?</h3><p>Designing and previewing are free. You pay once, when you publish, for any occasion: ₹499 with photos on the card only, ₹999 with your own photos anywhere, ₹1999 when guests can add photos too. If you add photos later, you pay only the difference. There is no subscription.</p>
<h3>Can I change it after it is live?</h3><p>Yes. Edit it and save; guests see the new version on the same link.</p>
<h3>What do I get after publishing?</h3><p>The guest link and a private dashboard, My Invitations, with guests, <a href="/online-rsvp">RSVP replies</a>, WhatsApp reminders and event-day check-in.</p>`
  },
  {
    path: 'online-rsvp', eyebrow: 'RSVP & dashboard',
    title: 'Online RSVP and Guest List for Indian Events · NYOTLY',
    h1: 'Online RSVP that counts your guests for you',
    description: 'Collect RSVPs online for weddings, birthdays, school and office events: replies for each function, headcount, meals, personal links, reminders and QR check-in.',
    lede: 'Guests open your invitation, tap RSVP and reply without an app or a login. You see who is coming, how many people, for which function and what they eat, in one private dashboard. It is included with every NYOTLY invitation.',
    cta: [['/invitations', 'Choose an invitation'], ['/features', 'See every dashboard feature']],
    shot: { src: '/img/landing/rsvp', w: 780, h: 1260, alt: 'The RSVP form inside a NYOTLY invitation on a phone' },
    body: `<h2>How does online RSVP work?</h2>
<ol class="gd-steps">
<li><h3>Share the invitation</h3><p>Send one link to everyone, or give each family a personal link that greets them by name.</p></li>
<li><h3>Guests reply on it</h3><p>Coming or not, the number of people, and answers to anything else you ask.</p></li>
<li><h3>You see the totals</h3><p>Open My Invitations with your mobile number and Order ID. Counts are ready for each function.</p></li>
<li><h3>Remind those who have not replied</h3><p>Reminders are written for you. WhatsApp opens with the text ready and you press send.</p></li>
<li><h3>Welcome them on the day</h3><p>Scan a QR pass or search a name at the entrance and see who has arrived.</p></li>
</ol>
<h2>What can I ask guests?</h2>
<ul class="gd-check"><li>Coming, not coming or not sure yet, with the number of people</li><li>Each function separately, such as Haldi, Sangeet, wedding and reception</li><li>Vegetarian, non-vegetarian, vegan or Jain food</li><li>Diet, access, stay and transport needs</li><li>Up to eight questions of your own: a short answer, yes or no, or choose one</li></ul>
<h2>RSVP by phone calls, a form or NYOTLY</h2>
${table(['', 'Calls and chat', 'A general online form', 'NYOTLY'], [['Where the guest replies', 'Your phone', 'A separate page', 'On the invitation'], ['Headcount', 'You add it up', 'In a spreadsheet', 'Counted for each function'], ['Knows the guest’s name', 'Yes', 'They type it', 'Yes, with a personal link'], ['Limit on people per family', 'You have to ask', 'No', 'You set it'], ['Changing a reply', 'Another call', 'Often a second entry', 'Same link, with history'], ['Entry on the day', 'Paper list', 'Paper list', 'QR pass or name search'], ['Cost', 'Your time', 'Often free', 'Included with the invitation']])}
<p>For a small party where a list of names is all you need, a chat group or a free form is enough. NYOTLY is useful when there are several functions, a caterer to inform or more guests than you can remember.</p>
<h2>What is in the dashboard?</h2>
<p>Overview, Guests, RSVP, Messages, Analytics, Event day, Memories, Editor and Settings. You can import a list from Excel or Google Sheets, print QR passes, download a catering report, plan tables and give family members their own access. <a href="/features">Every tab is explained here</a>.</p>
<h2>Common questions</h2>
<h3>Do guests need an app or an account?</h3><p>No. The invitation opens in the phone’s browser and the reply is sent from there.</p>
<h3>Does NYOTLY message my guests?</h3><p>No. It prepares the message; you send it from your own WhatsApp. NYOTLY cannot see whether a message was delivered or read.</p>
<h3>Can I add a reply that came by phone?</h3><p>Yes. Add or correct any reply yourself, so that the count is complete.</p>
<h3>Can I use the RSVP without a NYOTLY invitation?</h3><p>No. RSVP is a part of the invitation. It works with every ready design and with <a href="/create-your-own-invitation">one you design yourself</a>.</p>`
  },
  {
    path: 'wedding-card-designer', eyebrow: 'Wedding card designers',
    title: 'Wedding Card Designers Online in India, ₹4999 · NYOTLY',
    h1: 'Wedding card designers who start with your story',
    description: 'Online wedding card designers for a digital invitation made only for you: artwork, animation and a link for each guest. ₹4999, with 3 rounds of changes.',
    lede: 'NYOTLY’s team designs digital wedding cards from a blank page for families anywhere in India. Tell us your idea on WhatsApp, Instagram or email. A custom design is ₹4999 and is ready in as little as 48 hours after we have all your details. We make digital cards, not printed ones.',
    cta: [['/signature', 'Tell us your idea'], ['/occasions/wedding', 'See ready wedding designs']],
    shot: { src: '/img/landing/wedding-card-designer', w: 1280, h: 800, alt: 'One digital wedding card at three moments: the pencil sketch, the opening and the finished design' },
    service: { name: 'Nyota Signature: custom digital wedding card design', price: 4999, of: '/signature#service' },
    body: `<h2>What does a wedding card designer do?</h2>
<p>A wedding card designer turns your names, functions, families and taste into one invitation. For a digital card, that also means deciding how it opens, how each page moves and how it reads on a phone. With NYOTLY you get all of it from one team, and your guests get a link instead of a file.</p>
<ul class="gd-check"><li>Colours, lettering and artwork made around your idea</li><li>An opening made for you, and animation on the pages</li><li>Your families, in the names and order you want</li><li>Haldi, Mehendi, Sangeet, wedding and reception, each with its time and map</li><li>Your message, in the language your family speaks</li><li>A personal link for each guest</li></ul>
<h2>How much does a wedding card designer charge in India?</h2>
<p>At NYOTLY a wedding card designed from scratch costs <b>₹4999</b>, paid once. Ready designs that you fill in yourself cost ₹999. Prices elsewhere vary widely: in a <a href="https://www.weddingwire.in/wedding-tips/e-wedding-cards--c1547" rel="noopener" target="_blank">WeddingWire India article from October 2018</a>, one studio quoted ₹3,000 to ₹5,000 for a digital card made from scratch and ₹5,000 to ₹7,000 as a GIF, and an illustrator quoted ₹9,000 to ₹15,000. Those are older prices, so ask each designer for today’s.</p>
${table(['', 'Ready design', 'Design it yourself', 'Our designers'], [['Best if you', 'Found one you love', 'Enjoy designing', 'Want something nobody else has'], ['Who designs', 'Already done', 'You, in our Studio', 'Our team, only for you'], ['Ready in', 'The same day', 'Your own time', '48 hours or more after your details'], ['Price, paid once', '₹999, or ₹2100 for Nyota Wedding', '₹499 to ₹1999', '₹4999'], ['Start here', '<a href="/occasions/wedding">Wedding designs</a>', '<a href="/create-your-own-invitation">Studio</a>', '<a href="/signature">Nyota Signature</a>']])}
<h2>How do I get a custom wedding card designed online?</h2>
<ol class="gd-steps">
<li><h3>Send your idea</h3><p>A theme, a colour, a memory or a photo of something you like. Use WhatsApp, Instagram or email.</p></li>
<li><h3>Agree the plan</h3><p>We tell you what we will make and when it will be ready. Then you pay the full ₹4999.</p></li>
<li><h3>Give us the details</h3><p>Names, families, functions, venues, photos and guest list. Our 48 hours start when we have everything.</p></li>
<li><h3>Check it and ask for changes</h3><p>You see it before any guest does. Three rounds of changes are included.</p></li>
<li><h3>Share it</h3><p>Send each guest their own link on WhatsApp.</p></li>
</ol>
<h2>See wedding cards our team has designed</h2>
<p>Each of these is a finished NYOTLY design. Open one and go through it as a guest would.</p>
<ul class="gd-gal">${([['royal-burgundy-wedding-001', 'Royal Burgundy', 'Palace doors and candlelight'], ['mithila-wedding-001', 'Mithila Wedding', 'Madhubani art that paints itself'], ['ivory-floral-wedding-001', 'Ivory Floral', 'A satin bow and a 3D rose'], ['patrika-wedding-001', 'Patrika', 'A pop-up book in red brocade'], ['nikah-001', 'Marble & Rose', 'A Nikah in a Mughal garden'], ['christian-wedding-001', 'Two Bells', 'A church wedding cut from paper']] as string[][]).map(([id, n, t]) => `<li><a href="/invitations/${id}"><img src="/img/designs/${id}-phone-400.webp" width="400" height="866" alt="${n.replace('&', '&amp;')} digital wedding card on a phone" loading="lazy" decoding="async"><b>${n.replace('&', '&amp;')}</b><span>${t}</span></a></li>`).join('')}</ul>
<h2>How do I choose a wedding card designer?</h2>
<p>Ask these questions before you pay anyone, including us.</p>
${table(['Ask', 'Our answer'], [['Is the design original?', 'Yes. We draw it for you and do not copy another designer’s card.'], ['What is the full price?', '₹4999. No subscription and no extra charge for your occasion.'], ['How many changes are included?', 'Three rounds. Correcting our own mistakes is always free and is not counted.'], ['When will it be ready?', 'At least 48 hours after we have all your details. We agree the date before you pay.'], ['Can I get a refund?', 'A full refund before design work starts. None after it starts. If something goes wrong on our side, our <a href="/refund-policy#problems">refund promise</a> applies.'], ['Will older guests manage it?', 'They tap a link on WhatsApp. There is no app and no login.']])}
<h2>Wedding card designer near me: does the city matter?</h2>
<p>Not for a digital card. Everything happens on WhatsApp, Instagram or email, so the process is the same whether you live in Mumbai, Delhi, Bengaluru, Patna, Jaipur or a small town. If you want printed cards that you can touch before ordering, a local printer is the better choice. Many families do both: <a href="/blog/digital-vs-traditional-wedding-cards">digital and printed cards compared</a>.</p>
<h2 lang="hi">शादी का डिजिटल कार्ड किससे बनवाएँ?</h2>
<p lang="hi">NYOTLY की टीम आपकी पसंद से शादी का डिजिटल कार्ड शुरू से बनाती है: आपके रंग, आपका परिवार, आपकी भाषा और हर मेहमान के लिए अलग लिंक। कीमत ₹4999 है। सारी जानकारी मिलने के बाद कम से कम 48 घंटे लगते हैं और तीन बार बदलाव शामिल हैं। अपनी बात WhatsApp पर लिखकर भेजिए।</p>
<h2>Common questions</h2>
<h3>Do you design cards for other occasions?</h3><p>Yes, for any occasion: birthdays, Griha Pravesh, baby celebrations, pujas, anniversaries and office events. The price and the rules are the same. <a href="/signature">See Nyota Signature</a>.</p>
<h3>Do you print wedding cards?</h3><p>No. NYOTLY makes digital invitations only, and nothing is shipped.</p>
<h3>Can you design the bride’s side and the groom’s side separately?</h3><p>Tell us at the start. We will agree with you what each family needs, and the price, before you pay.</p>
<h3>Can you make it from a design I found online?</h3><p>Send it so that we understand your taste. We will then draw something original for you.</p>
<h3>What does one round of changes mean?</h3><p>One list of changes, sent together. Collect what the family says, send it in one message, and that is one round.</p>
<h3>What should I keep ready?</h3><p>Names, date, venues with times, family members, your message, photos you have the right to use, and the guest list. This guide helps: <a href="/guides/what-to-include-indian-wedding-invitation">what to include in an Indian wedding invitation</a>.</p>`
  }
];

export function landingHTML(l: Landing): string {
  return `<article class="gd gd-land" aria-labelledby="gd-h1">
<header class="gd-head"><p class="gd-eyebrow">${l.eyebrow}</p><h1 id="gd-h1">${l.h1}</h1><p class="gd-lede">${l.lede}</p>
<p class="gd-acts"><a class="btn btn-wine" href="${l.cta[0][0]}">${l.cta[0][1]}</a><a class="btn btn-outline" href="${l.cta[1][0]}">${l.cta[1][1]}</a></p></header>
<figure class="gd-shot"><img src="${l.shot.src}.webp" width="${l.shot.w}" height="${l.shot.h}" alt="${l.shot.alt}" fetchpriority="high"></figure>
<div class="gd-body">${l.body}</div>
<p class="gd-acts"><a class="btn btn-wine" href="${l.cta[0][0]}">${l.cta[0][1]}</a><a class="btn btn-outline" href="/pricing">See prices</a></p>
</article>`;
}
export function landingLD(l: Landing): string {
  const url = `${SITE}/${l.path}`;
  return graph(ORG, { '@type': 'WebPage', '@id': `${url}#page`, name: l.h1, description: l.description, url, inLanguage: 'en-IN', isPartOf: { '@id': `${SITE}/#website` }, primaryImageOfPage: `${SITE}${l.shot.src}.webp`, ...(l.service ? { mainEntity: { '@id': `${SITE}${l.service.of}` } } : {}) }, ...(l.service ? [{ '@type': 'Service', '@id': `${SITE}${l.service.of}`, name: l.service.name, serviceType: 'Digital wedding card design', provider: { '@id': ORG['@id'] }, areaServed: { '@type': 'Country', name: 'India' }, availableLanguage: ['en', 'hi'], offers: { '@type': 'Offer', price: String(l.service.price), priceCurrency: 'INR', url: `${SITE}/signature` } }] : []), breadcrumbs([['Home', '/'], [l.eyebrow, `/${l.path}`]]));
}

/** Prices as plain text, for people and tools that read files. The amounts come from the live designs. */
export function pricingMd(ds: Design[]): string {
  const names = (p: number) => [...new Set(ds.filter(d => d.price === p).map(d => d.tag))].sort().join(', ');
  return `# NYOTLY prices

NYOTLY makes interactive invitation websites for Indian celebrations. One price for one event, paid once. No subscription. Prices are in Indian rupees and include applicable taxes.

${[...new Set(ds.map(d => d.price))].sort((a, b) => b - a).map(p => `## ₹${p} once per event\n- For: ${names(p)}`).join('\n\n')}

## Design your own (NYOTLY Studio)
- Price: free to design and preview; for any occasion, ₹499 with photos on the card only, ₹999 with your own photos anywhere, ₹1999 when guests can add photos too

## Designed for you from scratch (Nyota Signature)
- Price: ₹4999 per invitation, any occasion, paid in full once the idea and date are agreed
- Ready: at least 48 hours after all details are received; a bigger idea can take longer, and the date is agreed before payment
- Includes: original design, opening and animation, a personal link for each guest, 3 rounds of changes; NYOTLY's own mistakes are corrected free
- Refund: full before design work starts, none after
- Start on WhatsApp, Instagram or email: ${SITE}/signature · about our wedding card designers: ${SITE}/wedding-card-designer

## Included with every ready or self-made invitation
- A guest link that opens in any phone browser; guests need no app and no login
- Functions, venue map, countdown, photos and music, as included in the design
- RSVP with headcount, for each function, and meal choices
- Personal links for guests, WhatsApp reminders you send yourself, QR check-in, guest analytics
- Editing after sharing, on the same link
- Online for at least 6 months after the event

- A free PDF invitation with a small NYOTLY mark on every page: ${SITE}/free-pdf-invitation
- A video invitation (5 film designs, Hindi or English, free preview, ₹499 for the HD video): ${SITE}/video-invitation

## Not offered today
- Printed cards

## Good to know
- Every one of the ${ds.length} live designs can be previewed free before paying
- Refund: invitations are digital products and are not refundable once paid (free demo and preview first); double charges and delivery failures are always refunded. See ${SITE}/refund-policy
- Payment: Razorpay (UPI, cards, net banking, wallets)
- Pages: ${SITE}/pricing · ${SITE}/invitations · ${SITE}/create-your-own-invitation · ${SITE}/online-rsvp
`;
}
