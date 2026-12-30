// Extra search content for a signature design's own page: what people search for, answered in plain words. Only true statements about
// what the design and the builder really do; prices always come from the catalogue ({price} is filled in). One entry per design, optional.
import { esc, type Design } from './seo';
interface Extra { title: string; description: string; kind: string; alt: string; line: string; body: string; faq: [string, string][]; images: string[] }
export const DESIGN_SEO: Record<string, Extra> = {
  'nyota-wedding-001': {
    title: 'Nyota Wedding: Indian Wedding Website with RSVP · NYOTLY',
    description: 'A complete Indian wedding invitation website: Haldi to Reception, both families, photos, maps and RSVP, with each guest’s name. Free preview, ₹{price}.',
    kind: 'Indian Wedding Invitation Website',
    alt: 'Nyota Wedding, an Indian wedding invitation website: bride and groom greeting guests in front of a palace under a flower toran',
    line: 'Nyota Wedding: a complete wedding website with a page each for the functions, families, gallery, venue and RSVP, and a letter to each guest by name. One card for the bride’s side, the groom’s side or both.',
    images: ['/img/og/nyota-wedding-001.jpg'],
    body: `<h2>A complete Indian wedding website, shared as one link</h2>
<p>Nyota Wedding is an Indian wedding invitation website by NYOTLY. It gives a wedding its own small website instead of a single card: a home page with your names and a live countdown, then separate pages for the functions, the families, your photos, the venue and RSVP. You share one link on WhatsApp, and guests open it on their phone without installing anything. It costs ₹{price} per invitation, paid once.</p>
<h2>What guests find inside</h2>
<table><caption class="sr-only">Pages of the Nyota Wedding website</caption><thead><tr><th scope="col">Page</th><th scope="col">What it does</th></tr></thead><tbody>
<tr><th scope="row">Opening</th><td>The guest rings a temple bell. Ganesh ji appears in gold light and two garlands tie over your names.</td></tr>
<tr><th scope="row">Events</th><td>A card for each function, from Haldi and Mehendi to Sangeet, Baraat, Pheras, Vidaai and Reception, with its own date, time, address, map and calendar button.</td></tr>
<tr><th scope="row">Families</th><td>The bride’s and groom’s families, with photos if you add them.</td></tr>
<tr><th scope="row">Gallery</th><td>Your photos in gold frames, grouped into albums, with full-screen viewing.</td></tr>
<tr><th scope="row">RSVP</th><td>A letter that greets the guest, then the reply form. You see each reply and the headcount in your dashboard.</td></tr>
<tr><th scope="row">Venue and guest guide</th><td>Directions in one tap, and notes on dress code, travel, stay, food and gifts.</td></tr>
</tbody></table>
<p>You can switch off any part you do not need.</p>
<h2>For the bride’s side, the groom’s side or both</h2>
<p>In many Indian weddings each family sends its own invitation. The builder first asks who is making the card. A bride’s side card puts her name first and shows her functions, such as Mehendi and Vidaai. A groom’s side card puts his name first and shows functions such as Baraat and Reception. A combined card carries both families and all the functions.</p>
<h2>Each guest sees their own name</h2>
<p>Add your guest list and each guest gets a personal link. On that link the RSVP page opens with a letter to them, for example “Dear Rahul Sharma,”. You can write different words for anyone you choose, and invite a guest to some functions only. Read more about <a href="/blog/personalised-guest-invitation-links">personal guest links</a> and <a href="/online-rsvp">online RSVP</a>.</p>
<h2>How to make your wedding website</h2>
<ol><li><a href="/preview/nyota-wedding-001">Open the free preview</a> and look through each page.</li><li>Choose bride’s side, groom’s side or both, then enter your names and wedding date.</li><li>Pay ₹{price} once, then add functions, families, photos and your message.</li><li>Publish, and share your link on WhatsApp. You can keep editing after it is live.</li></ol>`,
    faq: [
      ['How much does the Nyota Wedding website cost?', '₹{price} per invitation, paid once, including applicable taxes. There is no subscription. NYOTLY’s other wedding designs are listed with their own prices on the <a href="/occasions/wedding">wedding invitations page</a>.'],
      ['Can we see it before paying?', 'Yes. The <a href="/preview/nyota-wedding-001">full preview</a> is free and needs no sign-up. Please look through it first, because digital invitations are not refundable once paid (see the <a href="/refund-policy">refund policy</a>).'],
      ['Can the bride’s and groom’s families have separate cards?', 'Yes. Each family can make its own card with its own functions and guest list. Two separate cards are two invitations, each paid for once. One combined card is also possible.'],
      ['Can we change details after sharing the link?', 'Yes. Edit the timings, venue, photos or wording and publish again. The link stays the same, so guests see the new details.'],
      ['Does it have music?', 'Yes. It has its own soft instrumental music in the style of bansuri, santoor and strings. Music plays only after the guest taps, and you can choose another NYOTLY track or switch it off.'],
      ['How long does the wedding website stay online?', 'For at least 6 months after your event date. You can download your guest list and replies before then.'],
    ],
  },
};
const fill = (s: string, d: Design) => s.replace(/\{price\}/g, String(d.price));
export const extraOf = (d: Design): Extra | null => Object.hasOwn(DESIGN_SEO, d.id) ? DESIGN_SEO[d.id] : null;
export const extraMeta = (d: Design) => { const x = extraOf(d); return x ? { title: x.title, description: fill(x.description, d) } : null; };
export function extraHTML(d: Design): string {
  const x = extraOf(d); if (!x) return '';
  return `<section class="occ-seo prose dseo" aria-label="${esc(`About ${d.name}`)}">${fill(x.body, d)}
<h2>Questions couples ask</h2>${x.faq.map(([q, a]) => `<h3>${esc(q)}</h3><p>${fill(a, d)}</p>`).join('')}
<p class="cta-row"><a class="btn btn-wine" href="${esc(d.buyUrl)}">Start with your names</a><a class="btn btn-outline" href="${esc(d.previewUrl)}">Open the free preview</a></p></section>`;
}
