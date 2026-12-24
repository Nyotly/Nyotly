// Three pages of the site made on the server: how to design your own invitation, how online RSVP works, and /pricing.md.
// Every statement here is something the product does today (docs/STUDIO.md, public/features.html). Numbers come from the code or the live catalogue.
import { breadcrumbs, graph, ORG, SITE, type Design } from './seo';
import { FONTS } from '../public/engine/studio/fonts.js';
import { PALETTES } from '../public/engine/studio/ideas.js';
import library from '../public/engine/studio/library.json';

const art = Math.floor((library as any).art.length / 10) * 10, tex = (library as any).tex.length + (library as any).pat.length;
interface Landing { path: string; title: string; h1: string; eyebrow: string; description: string; lede: string; cta: [string, string][]; shot: { src: string; w: number; h: number; alt: string }; body: string }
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
  return graph(ORG, { '@type': 'WebPage', '@id': `${url}#page`, name: l.h1, description: l.description, url, inLanguage: 'en-IN', isPartOf: { '@id': `${SITE}/#website` }, primaryImageOfPage: `${SITE}${l.shot.src}.webp` }, breadcrumbs([['Home', '/'], [l.eyebrow, `/${l.path}`]]));
}

/** Prices as plain text, for people and tools that read files. The amounts come from the live designs. */
export function pricingMd(ds: Design[]): string {
  const names = (p: number) => [...new Set(ds.filter(d => d.price === p).map(d => d.tag))].sort().join(', ');
  return `# NYOTLY prices

NYOTLY makes interactive invitation websites for Indian celebrations. One price for one event, paid once. No subscription. Prices are in Indian rupees and include applicable taxes.

${[...new Set(ds.map(d => d.price))].sort((a, b) => b - a).map(p => `## ₹${p} once per event\n- For: ${names(p)}`).join('\n\n')}

## Design your own (NYOTLY Studio)
- Price: free to design and preview; for any occasion, ₹499 with photos on the card only, ₹999 with your own photos anywhere, ₹1999 when guests can add photos too

## Included with every invitation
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
