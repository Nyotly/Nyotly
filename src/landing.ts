// Three pages of the site made on the server: how to design your own invitation, how online RSVP works, and /pricing.md.
// Every statement here is something the product does today (docs/STUDIO.md, public/features.html). Numbers come from the code or the live catalogue.
import { breadcrumbs, graph, ORG, SITE, type Design } from './seo';
import { FONTS } from '../public/engine/studio/fonts.js';
import { PALETTES } from '../public/engine/studio/ideas.js';
import library from '../public/engine/studio/library.json';

const art = Math.floor((library as any).art.length / 10) * 10, tex = (library as any).tex.length + (library as any).pat.length;
interface Landing { path: string; title: string; h1: string; eyebrow: string; description: string; lede: string; cta: [string, string][]; shot: { src: string; w: number; h: number; alt: string }; service?: { name: string; type: string; price: number }; body: string }
const table = (head: string[], rows: string[][]) => `<div class="gd-table"><table><thead><tr>${head.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.map(([a, ...r]) => `<tr><th scope="row">${a}</th>${r.map(c => `<td>${c}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`;
/** Finished designs as phones: [design id, name, one line]. */
const gal = (items: string[][], what: string) => `<ul class="gd-gal">${items.map(([id, n, t]) => `<li><a href="/invitations/${id}"><img src="/img/designs/${id}-phone-400.webp" width="400" height="866" alt="${n}, ${what} on a phone" loading="lazy" decoding="async"><b>${n}</b><span>${t}</span></a></li>`).join('')}</ul>`;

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
    service: { name: 'Nyota Signature: custom digital wedding card design', type: 'Digital wedding card design', price: 4999 },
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
${gal([['royal-burgundy-wedding-001', 'Royal Burgundy', 'Palace doors and candlelight'], ['mithila-wedding-001', 'Mithila Wedding', 'Madhubani art that paints itself'], ['ivory-floral-wedding-001', 'Ivory Floral', 'A satin bow and a 3D rose'], ['patrika-wedding-001', 'Patrika', 'A pop-up book in red brocade'], ['nikah-001', 'Marble &amp; Rose', 'A Nikah in a Mughal garden'], ['christian-wedding-001', 'Two Bells', 'A church wedding cut from paper']], 'digital wedding card')}
<h2>How do I choose a wedding card designer?</h2>
<p>Ask these questions before you pay anyone, including us.</p>
${table(['Ask', 'Our answer'], [['Is the design original?', 'Yes. We draw it for you and do not copy another designer’s card.'], ['What is the full price?', '₹4999. No subscription and no extra charge for your occasion.'], ['How many changes are included?', 'Three rounds. Correcting our own mistakes is always free and is not counted.'], ['When will it be ready?', 'At least 48 hours after we have all your details. We agree the date before you pay.'], ['Can I get a refund?', 'A full refund before design work starts. None after it starts. If something goes wrong on our side, our <a href="/refund-policy#problems">refund promise</a> applies.'], ['Will older guests manage it?', 'They tap a link on WhatsApp. There is no app and no login.']])}
<h2>Wedding card designer near me: does the city matter?</h2>
<p>Not for a digital card. Everything happens on WhatsApp, Instagram or email, so the process is the same whether you live in Mumbai, Delhi, Bengaluru, Patna, Jaipur or a small town. If you want printed cards that you can touch before ordering, a local printer is the better choice. Many families do both: <a href="/blog/digital-vs-traditional-wedding-cards">digital and printed cards compared</a>.</p>
<h2 lang="hi">शादी का डिजिटल कार्ड किससे बनवाएँ?</h2>
<p lang="hi">NYOTLY की टीम आपकी पसंद से शादी का डिजिटल कार्ड शुरू से बनाती है: आपके रंग, आपका परिवार, आपकी भाषा और हर मेहमान के लिए अलग लिंक। कीमत ₹4999 है। सारी जानकारी मिलने के बाद कम से कम 48 घंटे लगते हैं और तीन बार बदलाव शामिल हैं। अपनी बात WhatsApp पर लिखकर भेजिए।</p>
<h2>Common questions</h2>
<h3>Do you design cards for other occasions?</h3><p>Yes, for any occasion: <a href="/birthday-card-designer">birthdays</a>, <a href="/housewarming-card-designer">Griha Pravesh and housewarming</a>, baby celebrations, pujas, anniversaries and office events. The price and the rules are the same. <a href="/signature">See Nyota Signature</a>.</p>
<h3>Do you print wedding cards?</h3><p>No. NYOTLY makes digital invitations only, and nothing is shipped.</p>
<h3>Can you design the bride’s side and the groom’s side separately?</h3><p>Tell us at the start. We will agree with you what each family needs, and the price, before you pay.</p>
<h3>Can you make it from a design I found online?</h3><p>Send it so that we understand your taste. We will then draw something original for you.</p>
<h3>What does one round of changes mean?</h3><p>One list of changes, sent together. Collect what the family says, send it in one message, and that is one round.</p>
<h3>What should I keep ready?</h3><p>Names, date, venues with times, family members, your message, photos you have the right to use, and the guest list. This guide helps: <a href="/blog/what-to-include-in-wedding-invitation">what to include in an Indian wedding invitation</a>.</p>`
  },
  {
    path: 'birthday-card-designer', eyebrow: 'Birthday card designers',
    title: 'Birthday Invitation Card Designers Online, ₹4999 · NYOTLY',
    h1: 'Birthday invitation card designers, from first birthday to sixtieth',
    description: 'Online birthday invitation card designers: a digital card built around the birthday person, with animation and guest links. ₹4999, ready designs ₹499.',
    lede: 'Tell NYOTLY’s designers who the birthday is for, and they build a digital invitation around that one person: the toys, the songs, the family jokes. A custom card is ₹4999 and is ready in as little as 48 hours after we have all your details. If you need something today, ready birthday designs are ₹499.',
    cta: [['/signature', 'Tell us about the birthday'], ['/occasions/birthday', 'See ready birthday designs']],
    shot: { src: '/img/landing/birthday-card-designer', w: 1280, h: 800, alt: 'One digital birthday invitation at three moments: the pencil sketch, the opening and the finished design' },
    service: { name: 'Nyota Signature: custom digital birthday invitation design', type: 'Digital birthday invitation design', price: 4999 },
    body: `<h2>What can a designer do that a template cannot?</h2>
<p>A template changes the name. A designer changes the idea. If your daughter only talks about dinosaurs, the whole card can happen in her dinosaur park. If your father has kept every train ticket since 1984, his sixtieth can open like a ticket window.</p>
<ul class="gd-check"><li>One idea taken from the person’s life, carried through every page</li><li>An opening that guests touch, pull or play</li><li>Baby photos, then-and-now pictures or a small timeline</li><li>A message in the child’s words, or from the grandchildren</li><li>Party plan, venue map, dress code and food notes</li><li>A personal link that greets each guest by name</li></ul>
<h2>Which birthday invitation suits which age?</h2>
<p>These ready designs cost ₹499 and show what each age can look like. Use one as it is, or tell our designers what you liked about it.</p>
${table(['Birthday', 'What usually matters', 'A ready design to look at'], [['First birthday', 'Photos, nap time, grandparents who need the map', '<a href="/invitations/first-birthday-001">Safari Toy Parade</a>'], ['Children', 'A game to play and a clear pick-up time', '<a href="/invitations/inaam-birthday-001">Inaam</a>, a toy arcade'], ['Teenagers', 'Nothing that looks childish', '<a href="/invitations/teen-birthday-001">Group Chat</a>'], ['18th and 21st', 'Dress code, music and the time it ends', '<a href="/invitations/18th-birthday-001">Rooftop Neon</a>'], ['30th to 50th', 'Humour, old friends and old photos', '<a href="/invitations/50th-birthday-001">Half Century</a>, a cricket match'], ['60th and above', 'Large, readable text and the family’s names', '<a href="/invitations/60th-birthday-001">Sixty Lanterns</a>'], ['Surprise party', 'A clear request to keep the secret', '<a href="/invitations/surprise-birthday-001">Lights Off, Shh</a>']])}
<h2>How much does a custom birthday invitation cost?</h2>
<p>A birthday invitation designed from scratch by NYOTLY costs <b>₹4999</b>, paid once, for any age. A ready birthday design costs ₹499, and one you design yourself in our Studio costs ₹499 to ₹1999 depending on photos. For a small party at home, a ready design or our <a href="/free-pdf-invitation">free PDF invitation</a> is usually enough. Choose a designer when the person, or the milestone, deserves its own idea.</p>
<h2>Birthday designs our team has made</h2>
${gal([['make-a-wish-birthday-001', 'Make a Wish', 'Blow out the candles, ice the cake'], ['patang-birthday-001', 'Patang', 'A kite you fly with one finger'], ['side-a-birthday-001', 'Side A', 'A milestone on a vinyl record'], ['safar-birthday-001', 'Safar', 'A night on the sleeper train'], ['tasveer-birthday-001', 'Tasveer', 'Photos that develop in a darkroom'], ['midnight-lanterns-birthday-001', 'Midnight Lanterns', 'One lantern over a lake palace']], 'digital birthday invitation')}
<h2>What should I tell the designer?</h2>
<p>You do not need a design idea. Answer these and we will find it.</p>
<ol class="gd-steps">
<li><h3>Who is it for?</h3><p>Name, age, and three things they love just now.</p></li>
<li><h3>Is there a story?</h3><p>A nickname, a hobby, a place, or something the family always laughs about.</p></li>
<li><h3>What is the plan?</h3><p>Date, time, venue, cake cutting, games, dinner, and when children should be collected.</p></li>
<li><h3>Who is coming?</h3><p>The guest list, so that each guest gets their own link.</p></li>
</ol>
<p>Send it on WhatsApp, Instagram or email. We agree the idea and the date with you, then you pay in full, and our 48 hours start when we have everything.</p>
<h2>When should I book a birthday card designer?</h2>
<p>Two to three weeks before the party is comfortable: a few days to design and correct it, and time for guests to plan. If your date is closer, message us first and we will tell you honestly whether we can make it.</p>
<h2 lang="hi">जन्मदिन का कार्ड किससे बनवाएँ?</h2>
<p lang="hi">जिसका जन्मदिन है, उसके बारे में हमें बताइए। NYOTLY की टीम उसी के हिसाब से डिजिटल कार्ड शुरू से बनाती है। कीमत ₹4999 है और सारी जानकारी मिलने के बाद कम से कम 48 घंटे लगते हैं। तैयार डिज़ाइन ₹499 में मिलते हैं।</p>
<h2>Common questions</h2>
<h3>Can you use a cartoon or film character?</h3><p>We cannot copy characters that belong to someone else. We can draw an original world in the same mood, such as our own jungle, space station or superhero with your child’s name.</p>
<h3>How many changes can I ask for?</h3><p>Three rounds are included. One round is one list of changes, sent together. Correcting our own mistakes is free and is not counted.</p>
<h3>Can I cancel?</h3><p>You get a full refund if you cancel before design work starts, and none after it starts. The full rules are in our <a href="/refund-policy#signature">refund policy</a>.</p>
<h3>Is it safe to share my child’s photo?</h3><p>Send only photos you are happy for your guests to see. Anyone who has the link can open the invitation, so many parents leave out the school’s name and the child’s full name.</p>
<h3>Do you print birthday cards?</h3><p>No. We make digital invitations only.</p>
<h3>What should the invitation say?</h3><p>Start with our <a href="/guides/birthday-invitation-wording">birthday invitation wording</a>, or let us write it with you.</p>`
  },
  {
    path: 'housewarming-card-designer', eyebrow: 'Housewarming card designers',
    title: 'Housewarming & Griha Pravesh Card Designers · NYOTLY',
    h1: 'Housewarming card designers who draw your new home',
    description: 'Griha Pravesh and housewarming invitation card designers: a digital card made around your new home, with muhurat, map and a link for each guest. ₹4999.',
    lede: 'NYOTLY’s designers make digital Griha Pravesh and housewarming invitations from a blank page. Your own door, balcony or nameplate can become the design. A custom card is ₹4999 and is ready in as little as 48 hours after we have all your details. Ready designs are ₹499.',
    cta: [['/signature', 'Tell us about your home'], ['/occasions/housewarming', 'See ready housewarming designs']],
    shot: { src: '/img/landing/housewarming-card-designer', w: 1280, h: 800, alt: 'One digital Griha Pravesh invitation at three moments: the pencil sketch, the opening and the finished design' },
    service: { name: 'Nyota Signature: custom digital Griha Pravesh and housewarming invitation design', type: 'Digital housewarming invitation design', price: 4999 },
    body: `<h2>What makes a housewarming invitation different?</h2>
<p>Most guests have never been to the address. So the card has two jobs: to carry the blessing, and to bring everyone to the right gate. We design for both.</p>
<ul class="gd-check"><li>Your home as the artwork: send a photo of the door, the building or the view</li><li>The muhurat, large and easy to find</li><li>A map to the exact gate, with tower, floor, flat number and landmark</li><li>Parking, lift and entry notes for a new building</li><li>The puja and the lunch or evening party, each with its own time</li><li>Names of the elders who are inviting, in the order your family wants</li></ul>
<h2>Puja invitation or housewarming party: which card do I need?</h2>
${table(['', 'Griha Pravesh puja', 'Housewarming party'], [['Mood', 'A blessing, with a shlok or Ganesh ji', 'Relaxed, warm, often playful'], ['The most important line', 'The muhurat', 'The time to arrive'], ['Usually includes', 'Kalash, Vastu puja, havan, prasad, lunch', 'Snacks, dinner, a tour of the house'], ['Good to mention', 'Satvik food, shoes, seating for elders', 'Children welcome, parking, no gifts if you prefer'], ['Doing both?', 'One link can show both, each with its time', 'Each guest can have their own link']])}
<h2>What is it called in your language?</h2>
<p>The ceremony has many names: Griha Pravesh in Hindi, Gruhapravesam in Telugu, Puthumanai Puguvizha in Tamil, Gruhapravesha in Kannada and Vastu Shanti in many Marathi homes. Tell us the name your family uses and the language of the message, and we will design the card around it. Your family checks every word before guests see it.</p>
<h2>How much does a housewarming card designer charge?</h2>
<p>A Griha Pravesh or housewarming invitation designed from scratch by NYOTLY costs <b>₹4999</b>, paid once. A ready design costs <b>₹499</b>, and our <a href="/free-pdf-invitation">PDF invitation</a> is free. If you only need the muhurat and the address for close family, the free one will do the job.</p>
${table(['You want', 'Choose', 'Price', 'Ready in'], [['A simple file to send today', '<a href="/free-pdf-invitation">Free PDF</a>', '₹0', 'Minutes'], ['A finished design with map and RSVP', '<a href="/occasions/housewarming">Ready design</a>', '₹499', 'The same day'], ['Your own home drawn into the card', '<a href="/signature">Our designers</a>', '₹4999', '48 hours or more after your details']])}
<h2>Housewarming designs our team has made</h2>
${gal([['pehli-chaabi-housewarming-001', 'Pehli Chaabi', 'The first key turns in a brass lock'], ['khidki-housewarming-001', 'Khidki', 'One window lights up across the road'], ['barkat-housewarming-001', 'Barkat', 'The first milk boils over'], ['green-threshold-housewarming-001', 'Green Threshold', 'A floor plan rises into a house'], ['neel-housewarming-001', 'Neel', 'Block print in an indigo vat'], ['dehleez-housewarming-001', 'Dehleez', 'Shoes off, and the door opens']], 'digital housewarming invitation')}
<h2>How do we make your card?</h2>
<ol class="gd-steps">
<li><h3>Show us the house</h3><p>Send two or three photos on WhatsApp, Instagram or email. A house that is still being painted is fine.</p></li>
<li><h3>Agree the idea and the date</h3><p>We tell you what we will make and when it will be ready. Then you pay in full.</p></li>
<li><h3>Send the details</h3><p>Muhurat, address, family names, programme and guest list. Our 48 hours start here.</p></li>
<li><h3>Check it with your family</h3><p>Three rounds of changes are included.</p></li>
<li><h3>Share the links</h3><p>One for each guest, ready for WhatsApp.</p></li>
</ol>
<h2 lang="hi">गृह प्रवेश का कार्ड किससे बनवाएँ?</h2>
<p lang="hi">अपने नए घर की एक तस्वीर भेजिए। NYOTLY की टीम उसी से आपका डिजिटल गृह प्रवेश कार्ड बनाती है, जिसमें मुहूर्त, पूजा का कार्यक्रम, घर पहुँचने का नक्शा और परिवार के नाम होते हैं। कीमत ₹4999 है और सारी जानकारी मिलने के बाद कम से कम 48 घंटे लगते हैं। तैयार डिज़ाइन ₹499 में मिलते हैं।</p>
<h2>Common questions</h2>
<h3>The muhurat may change. Can the card change too?</h3><p>Yes. The guest links stay the same when the time is corrected. Tell us as soon as you know, and message the guests you have already invited.</p>
<h3>Our building is not on Google Maps yet. What can we do?</h3><p>Send us a dropped pin from the gate. We use that exact point and add a landmark in words.</p>
<h3>Can you find the muhurat for us?</h3><p>No. Please take the date and time from your family priest. We design the card around it.</p>
<h3>Can I cancel?</h3><p>You get a full refund if you cancel before design work starts, and none after it starts. The full rules are in our <a href="/refund-policy#signature">refund policy</a>.</p>
<h3>Do you print Griha Pravesh cards?</h3><p>No. We make digital invitations only, so there is nothing to courier.</p>
<h3>What should I write in it?</h3><p>See our <a href="/blog/griha-pravesh-invitation-wording-hindi-english">Griha Pravesh invitation wording in English and Hindi</a>.</p>`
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
  return graph(ORG, { '@type': 'WebPage', '@id': `${url}#page`, name: l.h1, description: l.description, url, inLanguage: 'en-IN', isPartOf: { '@id': `${SITE}/#website` }, primaryImageOfPage: `${SITE}${l.shot.src}.webp`, ...(l.service ? { mainEntity: { '@id': `${url}#service` } } : {}) }, ...(l.service ? [{ '@type': 'Service', '@id': `${url}#service`, name: l.service.name, serviceType: l.service.type, provider: { '@id': ORG['@id'] }, areaServed: { '@type': 'Country', name: 'India' }, availableLanguage: ['en', 'hi'], offers: { '@type': 'Offer', price: String(l.service.price), priceCurrency: 'INR', url: `${SITE}/signature` } }] : []), breadcrumbs([['Home', '/'], [l.eyebrow, `/${l.path}`]]));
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
- Start on WhatsApp, Instagram or email: ${SITE}/signature · for weddings: ${SITE}/wedding-card-designer · birthdays: ${SITE}/birthday-card-designer · housewarming and Griha Pravesh: ${SITE}/housewarming-card-designer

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
