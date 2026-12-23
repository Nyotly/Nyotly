// NYOTLY Guides — practical, honest articles for people planning an invitation (approved by the founder, 2 Dec 2026).
// Served at /guides and /guides/<slug> (Article + BreadcrumbList structured data). No invented statistics or claims.
import { SITE, cardHTML, esc, type Design } from './seo';
import { PLANS } from './plans';

export interface Guide { slug: string; title: string; h1: string; description: string; lede: string; published: string; body: string; links: [string, string][]; topic?: string; occ?: string[] }

const PUBLISHED = '2026-12-02';

const WORDING: Guide[] = [
  {
    slug: 'how-to-create-digital-wedding-invitation',
    title: 'How to Create a Digital Wedding Invitation (Step by Step) · NYOTLY',
    h1: 'How to Create a Digital Wedding Invitation',
    description: 'A step-by-step guide to making a digital wedding invitation for an Indian wedding: details to gather, choosing a design, functions, maps, RSVP and sharing one link.',
    lede: 'A digital wedding invitation is a link your guests open on their phone. A good one does three jobs: it feels like an invitation, it answers every practical question, and it lets guests reply.',
    published: PUBLISHED,
    body: `<ol class="gd-steps">
<li><h2>Gather the details first</h2><p>The names of the bride and groom exactly as you want them shown, the families who are inviting, and a list of every function — Tilak, Haldi, Mehendi, Sangeet, the wedding, the reception — with the date, start time and venue for each.</p></li>
<li><h2>Choose a design that matches the wedding</h2><p>Royal, traditional, regional (for example Mithila Madhubani) or cinematic. Preview it on your phone, because that is where guests will see it.</p></li>
<li><h2>Fill in one section at a time</h2><p>On NYOTLY, a guided builder asks for the names and date first, then family, functions, venues, photos, message, music and RSVP — and shows the real invitation as you type.</p></li>
<li><h2>Add directions that work</h2><p>Paste the Google Maps link for each venue so guests can tap once to navigate.</p></li>
<li><h2>Decide what to ask guests</h2><p>Attendance and headcount are standard. You can also ask which functions they will attend and about food preferences.</p></li>
<li><h2>Check it as a guest would</h2><p>Open the preview, read every date aloud, and tap every map link.</p></li>
<li><h2>Publish and share one link</h2><p>Send it on WhatsApp or by SMS. If a time changes, edit it — everyone sees the update on the same link.</p></li>
</ol>`,
    links: [['/occasions/wedding', 'Browse wedding invitation designs'], ['/guides/what-to-include-indian-wedding-invitation', 'What to include in an Indian wedding invitation'], ['/pricing', 'Pricing']]
  },
  {
    slug: 'digital-vs-printed-wedding-invitation',
    title: 'Digital vs Printed Wedding Invitations: Which Is Right for You? · NYOTLY',
    h1: 'Digital vs Printed Wedding Invitations',
    description: 'Printed card or digital invitation website? A side-by-side comparison for Indian weddings — delivery, changes, directions, RSVP, many functions — and why many families use both.',
    lede: 'Both have a place. Here is how a printed card and a digital invitation website compare for a typical Indian wedding with several functions.',
    published: PUBLISHED,
    body: `<div class="gd-table" role="region" aria-label="Comparison table" tabindex="0"><table>
<thead><tr><th scope="col"></th><th scope="col">Printed card</th><th scope="col">Digital invitation website</th></tr></thead>
<tbody>
<tr><th scope="row">Reaches guests</th><td>By hand or post, over days</td><td>Instantly, by WhatsApp or SMS</td></tr>
<tr><th scope="row">Changes after sending</th><td>Reprint</td><td>Edit once; the same link updates</td></tr>
<tr><th scope="row">Directions</th><td>A written address</td><td>One-tap Google Maps</td></tr>
<tr><th scope="row">Replies</th><td>Phone calls</td><td>RSVP with headcount</td></tr>
<tr><th scope="row">Many functions</th><td>Extra inserts</td><td>One page with every function</td></tr>
<tr><th scope="row">Keepsake</th><td>A physical card</td><td>A link and screenshots</td></tr>
</tbody></table></div>
<h2>Many families do both</h2>
<p>A printed card for elders and close relatives, and a digital invitation for everyone else — and for the practical details such as timings, venues and directions.</p>`,
    links: [['/guides/how-to-create-digital-wedding-invitation', 'How to create a digital wedding invitation'], ['/occasions/wedding', 'Wedding invitation designs']]
  },
  {
    slug: 'what-to-include-indian-wedding-invitation',
    title: 'What to Include in an Indian Wedding Invitation (Checklist) · NYOTLY',
    h1: 'What to Include in an Indian Wedding Invitation',
    description: 'A simple checklist for Indian wedding invitation wording: blessing, inviting families, names, every function with date and venue, dress code, directions, RSVP and a contact person.',
    lede: 'Use this checklist before you send anything — printed or digital.',
    published: PUBLISHED,
    body: `<ul class="gd-check">
<li>An opening blessing, if your family uses one — for example <span lang="hi">॥ श्री गणेशाय नमः ॥</span></li>
<li>The inviting families — “Mr. &amp; Mrs. … request the pleasure of your company…”</li>
<li>The names of the bride and groom and, if you wish, their parents</li>
<li>Each function with its date, time and venue, with the main muhurat clearly highlighted</li>
<li>A dress code where it matters — yellow for Haldi, green for Mehendi</li>
<li>Venue directions and parking; for out-of-town guests, stay and travel notes</li>
<li>An RSVP request with a date to reply by</li>
<li>A contact person for questions</li>
</ul>`,
    links: [['/guides/how-to-create-digital-wedding-invitation', 'How to create a digital wedding invitation'], ['/occasions/wedding', 'Wedding invitation designs']]
  },
  {
    slug: 'griha-pravesh-invitation-wording',
    title: 'Griha Pravesh Invitation Wording in English and Hindi · NYOTLY',
    h1: 'How to Write a Griha Pravesh Invitation',
    description: 'Griha Pravesh invitation wording with English and Hindi examples, plus what to add: the muhurat, the address with a map link and landmark, the programme and food notes.',
    lede: 'Keep it warm and simple: who is inviting, what is happening, and the muhurat.',
    published: PUBLISHED,
    body: `<h2>Example in English</h2>
<blockquote class="gd-ex">“With the blessings of Lord Ganesha, the Sharma family invites you to the Griha Pravesh of our new home on Sunday, 24 January, at 9:30 am. Your presence will make our home complete.”</blockquote>
<h2>Example in Hindi</h2>
<blockquote class="gd-ex" lang="hi">“श्री गणेश जी के आशीर्वाद से हमारे नए घर के गृह प्रवेश में आप सादर आमंत्रित हैं। दिनांक: रविवार, 24 जनवरी, समय: प्रातः 9:30 बजे।”</blockquote>
<h2>What else to add</h2>
<ul><li>The full address with a map link and a landmark — guests have never been there before</li><li>The programme: puja, havan, prasad or lunch, with times</li><li>Any food notes, such as a satvik meal</li></ul>`,
    links: [['/occasions/housewarming', 'Griha Pravesh invitation designs']]
  },
  {
    slug: 'birthday-invitation-wording',
    title: 'Birthday Invitation Wording: Messages with Examples · NYOTLY',
    h1: 'Birthday Invitation Wording, with Examples',
    description: 'Birthday invitation messages you can use for a first birthday, a milestone, a surprise party or a parent’s 60th — and the details every birthday invitation needs.',
    lede: 'A few lines in your own voice, and the practical details. Here are examples to start from.',
    published: PUBLISHED,
    body: `<dl class="gd-ex-list">
<dt>First birthday</dt><dd>“Our little one turns one! Join us for cake, games and a lot of love.”</dd>
<dt>Milestone</dt><dd>“Aanya turns 30 — and we would love you to celebrate with us under the lanterns.”</dd>
<dt>Surprise party</dt><dd>“Shh — it’s a surprise! Please arrive by 7:15 pm and keep it secret.”</dd>
<dt>A parent’s 60th</dt><dd>“Celebrating sixty years of Papa — with the people who have shared the journey.”</dd>
</dl>
<h2>Always include</h2>
<p>The date, time, venue with a map link, a dress code if any, and an RSVP date.</p>`,
    links: [['/occasions/birthday', 'Birthday invitation designs']]
  },
  {
    slug: 'puja-invitation-messages',
    title: 'Puja Invitation Messages in Hindi and English · NYOTLY',
    h1: 'Puja Invitation Messages in Hindi and English',
    description: 'Puja invitation wording in Hindi and English for Satyanarayan Katha, Mata ki Chowki and Jagran, with the details to add: muhurat, programme, venue and prasad.',
    lede: 'A puja invitation is short and respectful. These examples can be adapted for most ceremonies at home or at a temple.',
    published: PUBLISHED,
    body: `<h2>Satyanarayan Katha</h2>
<blockquote class="gd-ex">“We are performing Satyanarayan Katha at our home on … at … and request you to join us for the katha and prasad.”</blockquote>
<blockquote class="gd-ex" lang="hi">“हमारे निवास पर श्री सत्यनारायण कथा का आयोजन … को … बजे है। कथा एवं प्रसाद ग्रहण करने हेतु आप सपरिवार सादर आमंत्रित हैं।”</blockquote>
<h2>Mata ki Chowki or Jagran</h2>
<blockquote class="gd-ex">“With the blessings of Mata Rani, we invite you to the Chowki on …, followed by bhandara.”</blockquote>
<h2>What else to add</h2>
<ul><li>The muhurat and the programme — sankalp, katha or path, aarti, prasad</li><li>The venue with a map link and a landmark</li><li>Notes such as dress, seating on the floor or a satvik meal</li></ul>`,
    links: [['/occasions/puja', 'Puja invitation designs']]
  },
  {
    slug: 'share-digital-invitation-whatsapp',
    title: 'How to Share a Digital Invitation on WhatsApp · NYOTLY',
    h1: 'How to Share a Digital Invitation on WhatsApp',
    description: 'How to send a digital invitation on WhatsApp the right way: a personal line, broadcast lists, reminders on the same link, and keeping your private editing link private.',
    lede: 'Five simple habits that get your invitation opened — and keep it up to date.',
    published: PUBLISHED,
    body: `<ol class="gd-steps">
<li><h2>Copy your guest link</h2><p>On NYOTLY, use “Copy link” or “Share on WhatsApp” on your invitation in My Invites.</p></li>
<li><h2>Add a personal line</h2><p>Write a short line before the link — “Namaste Chachaji, here is our wedding invitation 🙏”. A personal message reads better than a forward.</p></li>
<li><h2>Use a broadcast list for large lists</h2><p>A WhatsApp Broadcast list sends the message to each person individually. They must have your number saved to receive it.</p></li>
<li><h2>Remind on the same link</h2><p>Send a reminder a week before and the day before. Any changes you have made are already in the link.</p></li>
<li><h2>Keep your editing link private</h2><p>Only ever share the guest link — never your private editing link.</p></li>
</ol>`,
    links: [['/my-invites', 'My Invites'], ['/help', 'FAQs & help']]
  }
];

/** Planning guides first, then the wording and sharing guides. */
export const GUIDES: Guide[] = [...PLANS, ...WORDING];
/** Guides that help with one occasion: linked from its page. */
export const guidesFor = (occ: string) => PLANS.filter(g => g.occ?.includes(occ));

export const guideBySlug = (slug: string) => GUIDES.find(g => g.slug === slug) || null;
export const guideUrl = (g: Guide) => `${SITE}/guides/${g.slug}`;

const longDate = (iso: string) => new Date(iso + 'T12:00:00Z').toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });

export function guideHTML(g: Guide, designs: Design[] = [], gone = new Map<string, string>()): string {
  const at = GUIDES.indexOf(g), more = [...GUIDES.slice(at + 1), ...GUIDES.slice(0, at)].filter(x => !gone.has(`/guides/${x.slug}`)).sort((a, b) => Number(b.topic === g.topic) - Number(a.topic === g.topic)).slice(0, 3);
  return `<article class="gd" aria-labelledby="gd-h1">
<header class="gd-head"><p class="gd-eyebrow"><a href="/guides">Guides</a></p><h1 id="gd-h1">${esc(g.h1)}</h1><p class="gd-lede">${esc(g.lede)}</p>
<p class="gd-meta">By NYOTLY · <time datetime="${g.published}">${longDate(g.published)}</time></p></header>
<div class="gd-body">${g.body}</div>
${designs.length ? `<section class="gd-picks" aria-labelledby="gd-picks-h"><h2 id="gd-picks-h">Invitations made for this</h2><div class="lb-grid occ-ssr">${designs.map((d, i) => cardHTML(d, i + 6)).join('')}</div></section>` : ''}
<aside class="gd-next" aria-label="Next steps"><h2>Next steps</h2><ul>${g.links.map(([h, t]) => `<li><a href="${esc(h)}">${esc(t)}</a></li>`).join('')}</ul>
<a class="gd-cta" href="/create">Create your invitation</a></aside>
<nav class="gd-more" aria-label="More guides"><h2>More guides</h2><ul>${more.map(x => `<li><a href="/guides/${x.slug}">${esc(x.h1)}</a></li>`).join('')}</ul></nav>
</article>`;
}

export function guidesIndexHTML(gone = new Map<string, string>()): string {
  const live = GUIDES.filter(g => !gone.has(`/guides/${g.slug}`)), topics = [...new Set(live.map(g => g.topic || 'Wording & sharing'))];
  return `<section class="gd gd-index" aria-labelledby="gd-h1">
<header class="gd-head"><p class="gd-eyebrow">NYOTLY Guides</p><h1 id="gd-h1">Plan the Celebration, Then Invite</h1>
<p class="gd-lede">Running orders, checklists, ideas and ready wording for school events, office functions, weddings, birthdays and festivals at home.</p></header>
${topics.map(t => `<h2 class="gd-topic">${esc(t)}</h2><ol class="gd-list">${live.filter(g => (g.topic || 'Wording & sharing') === t).map(g => `<li><a href="/guides/${g.slug}"><i aria-hidden="true">→</i><span><b>${esc(g.h1)}</b><small>${esc(g.description)}</small></span></a></li>`).join('')}</ol>`).join('')}
</section>`;
}

const ORG_REF = { '@type': 'Organization', '@id': `${SITE}/#org`, name: 'NYOTLY', url: SITE, logo: `${SITE}/icon-512.png` };
export function guideLD(g: Guide) {
  return { '@type': 'Article', '@id': `${guideUrl(g)}#article`, headline: g.h1, description: g.description, inLanguage: 'en-IN', datePublished: g.published, dateModified: g.published,
    author: ORG_REF, publisher: ORG_REF, mainEntityOfPage: guideUrl(g), image: `${SITE}/img/about/about-og.jpg` };
}
