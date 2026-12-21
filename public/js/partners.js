// Partner recommendations (NYOTLY × JHAYRA × MITHILA JODI).
//   giftNote(occasion)  · one curated JHAYRA gifting card, only for wedding, birthday, housewarming and anniversary
//   memberNote()        · the Mithila Jodi member offer: 20% off the Mithila Wedding design only. MJ_OFFER_LIVE must match
//                         MJ.live in src/partner.ts, which checks the member and sets the price on the server
// Outbound links go to real, checked pages, carry UTM tags and are marked rel="sponsored noopener". Clicks are counted by
// track.js (event partner_click: partner + placement only — nothing personal). No partner logos are drawn here.
import { h } from './site.js';

export const MJ_OFFER_LIVE = false;
export const MJ_DESIGN = 'mithila-wedding-001';

const utm = (url, source, campaign) => `${url}?utm_source=${source}&utm_medium=brand_collaboration&utm_campaign=${campaign}`;

const JHAYRA = {
  wedding: ['The Perfect Invitation Deserves a Thoughtful Gift.', 'Discover personalised gifts, beautiful photo frames and meaningful keepsakes from Jhayra.', 'Explore Wedding Gifts', 'https://www.jhayra.com/shop/wedding'],
  birthday: ['Make Their Day Even More Special.', 'Find thoughtful personalised gifts that make birthdays unforgettable.', 'Discover Birthday Gifts', 'https://www.jhayra.com/shop/occasions'],
  housewarming: ['Celebrate Their New Beginning.', 'Explore premium wall décor and personalised home gifts from Jhayra.', 'Explore Home Gifts', 'https://www.jhayra.com/shop/home-vastu'],
  anniversary: ['Turn Beautiful Memories Into Art.', 'Discover personalised photo frames and keepsakes that celebrate togetherness.', 'Explore Anniversary Gifts', 'https://www.jhayra.com/shop/love-romance'],
};

// an original line drawing of a framed keepsake tied with a ribbon (not a logo)
const FRAME = '<svg viewBox="0 0 120 120" aria-hidden="true" focusable="false"><g fill="none" stroke-linecap="round" stroke-linejoin="round">'
  + '<rect class="pt-f1" x="22" y="26" width="76" height="80" rx="4" stroke="currentColor" stroke-width="2.2"/>'
  + '<rect x="31" y="35" width="58" height="62" rx="2" stroke="currentColor" stroke-width="1.2" opacity=".55"/>'
  + '<path d="M38 86l13-16 9 10 7-8 15 14" stroke="currentColor" stroke-width="1.4" opacity=".7"/><circle cx="72" cy="50" r="5" stroke="currentColor" stroke-width="1.3" opacity=".7"/>'
  + '<path class="pt-rb" d="M60 26c-9-12-22-10-20-2 2 6 13 4 20 2zm0 0c9-12 22-10 20-2-2 6-13 4-20 2zm0 0l-7 13m7-13l7 13" stroke="var(--wine)" stroke-width="2"/>'
  + '</g></svg>';

// two interlinked rings — a jodi (original drawing, not a logo)
const RINGS = '<svg viewBox="0 0 120 120" aria-hidden="true" focusable="false"><g fill="none" stroke-linecap="round">'
  + '<circle cx="48" cy="66" r="24" stroke="currentColor" stroke-width="2.4"/><circle cx="72" cy="66" r="24" stroke="currentColor" stroke-width="2.4"/>'
  + '<path class="pt-rb" d="M48 42l-6-10h12zM72 42l-6-10h12z" stroke="var(--wine)" stroke-width="1.8" stroke-linejoin="round"/></g></svg>';

function card({ partner, place, kicker, title, body, cta, href, extra, cls, internal }) {
  const art = h('div', { class: 'pt-art', 'aria-hidden': 'true' }); art.innerHTML = partner === 'mithilajodi' ? RINGS : FRAME;
  const link = h('a', { class: 'pt-cta', href, target: internal ? null : '_blank', rel: internal ? null : 'sponsored noopener', 'data-partner': partner, 'data-place': place },
    h('span', { text: cta }), h('span', { class: 'pt-arr', 'aria-hidden': 'true', text: '→' }), internal ? null : h('span', { class: 'sr-only', text: ' (opens in a new tab)' }));
  const el = h('aside', { class: `pt-card ${cls || ''}`, 'aria-label': `Partner recommendation: ${partner === 'jhayra' ? 'Jhayra' : 'Mithila Jodi'}` },
    art,
    h('div', { class: 'pt-copy' },
      h('p', { class: 'pt-k' }, h('span', { text: kicker })),
      h('h2', { class: 'pt-t', text: title }),
      h('p', { class: 'pt-b', text: body }),
      extra || null,
      h('p', { class: 'pt-row' }, link, h('span', { class: 'pt-note', text: partner === 'jhayra' ? 'jhayra.com · a NYOTLY partner' : 'Mithila Jodi · a NYOTLY partner' }))));
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { el.classList.add('is-in'); io.disconnect(); } }), { threshold: .35 });
    io.observe(el);
  } else el.classList.add('is-in');
  return el;
}

/** JHAYRA gifting card for an occasion; null where there is no fitting collection. `place` names the page type for analytics. */
export function giftNote(occasion, place = 'occasion') {
  const j = JHAYRA[occasion]; if (!j) return null;
  return h('div', { class: 'wrap pt-wrap' }, card({ partner: 'jhayra', place: `${place}-${occasion}`, kicker: 'A thoughtful gift · curated with Jhayra',
    title: j[0], body: j[1], cta: j[2], href: utm(j[3], 'nyotly', 'jhayra_gifting') }));
}

/** Mithila Jodi member privilege (20% off the Mithila Wedding design). Returns null while the offer is unpublished. */
export function memberNote(place = 'wedding') {
  const own = place.startsWith('design');
  if (!MJ_OFFER_LIVE) return null;
  return h('div', { class: 'wrap pt-wrap' }, card({ partner: 'mithilajodi', place, cls: 'pt-mj', kicker: 'Member privilege · Mithila Jodi',
    title: '20% Off the Mithila Wedding Invitation.',
    body: 'Met on Mithila Jodi? Your wedding invitation in Mithila art costs 20% less. Your code is the mobile number you created your Mithila Jodi profile with.',
    extra: h('p', { class: 'pt-terms', text: 'Mithila Wedding design only, once per member. Enter the number on the payment step; the new price shows before you pay.' }),
    cta: own ? 'Create My Invitation' : 'See the Mithila Wedding Design', href: own ? `/build#new=${MJ_DESIGN}` : `/invitations/${MJ_DESIGN}`, internal: true }));
}
