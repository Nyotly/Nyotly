// "Inside the invitation" on every design page: the design's own demo (functions, wording, notes), so people can read what
// they would get before opening the preview. Everything comes from the design's config; nothing here is written by formula.
import { esc, type Design } from './seo';
import { detailsFor } from '../public/engine/library/details.js';

const PARTS: Record<string, string> = { cover: 'Cover', invite: 'Invitation message', couple: 'The couple', story: 'Our story', roots: 'Family roots', countdown: 'Countdown', events: 'Programme', venue: 'Venue & map', family: 'Hosts & family', gallery: 'Photo gallery', info: 'Good to know', stay: 'Travel & stay', contacts: 'Contacts', faq: 'Questions', custom: 'Your own section', rsvp: 'RSVP', closing: 'Closing note' };
const clean = (s: unknown) => String(s ?? '').replace(/\s*\((?:demo|illustrative)\)/gi, '').replace(/, demo\)/g, ')').replace(/\s+/g, ' ').trim();
const clock = (t: string) => { const [h, m] = String(t || '').split(':').map(Number); return Number.isFinite(h) ? `${h % 12 || 12}:${String(m || 0).padStart(2, '0')} ${h < 12 ? 'AM' : 'PM'}` : ''; };
const isHindi = (s: string) => /[\u0900-\u097F]/.test(s) && !/[A-Za-z]{3}/.test(s);

export function insideHTML(d: Design, cfg: any): string {
  const x = cfg?.demo; if (!x) return '';
  const order: string[] = cfg.sectionOrder || [], shown = order.filter(k => k === 'cover' || x[k]?.show), extra = order.filter(k => !shown.includes(k) && k !== 'custom');
  const more: any[] = detailsFor(cfg).filter((m: any) => !x[m.key]?.show);
  const events: any[] = x.events?.show ? x.events.items || [] : [], notes: any[] = x.info?.show ? x.info.items || [] : [];
  const who = [x.cover?.partnerA, x.cover?.partnerB].map(clean).filter(Boolean).join(' & ');   // “… to the wedding of” reads on into the names
  const ask = `${clean(x.invite?.hosts)} ${clean(x.invite?.request)}`.trim(), words = [/\b(of|for|to|with|at|as)$/.test(ask) && who ? `${ask} ${who}` : ask, x.invite?.message, x.closing?.message].map(clean).filter((v, i, a) => v && a.indexOf(v) === i);
  const list = (ks: string[]) => ks.map(k => PARTS[k]).filter(Boolean).join(', ').toLowerCase().replace('rsvp', 'RSVP');
  return `<section class="din" aria-labelledby="din-h"><h2 class="occ-h2" id="din-h">Inside this invitation</h2>
<p class="din-lead">The free preview shows this sample. ${shown.length ? `It has ${shown.length} parts: ${esc(list(shown))}.` : ''}${extra.length ? ` You can also switch on ${esc(list(extra))}.` : ''}${more.length ? ` ${more.length} more details wait in the builder, such as “${esc(more.slice(0, 3).map((m: any) => m.name).join('”, “'))}”.` : ''} Every name, date, line and photo is yours to change, before and after you share it.</p>
<div class="din-grid">${events.length ? `<div class="din-box"><h3>${esc(clean(x.events.title) || 'Programme')}</h3><ol class="din-prog">${events.map(e => `<li><time>${esc(clock(e.start))}</time><span><b>${esc(clean(e.name) + (e.side && e.side !== 'both' && events.filter(y => clean(y.name) === clean(e.name)).length > 1 ? ` · ${e.side}’s side` : ''))}</b>${e.description ? `<small>${esc(clean(e.description))}</small>` : ''}</span></li>`).join('')}</ol></div>` : ''}
${words.length ? `<div class="din-box"><h3>Sample wording</h3>${words.map(w => `<blockquote${isHindi(w) ? ' lang="hi"' : ''}>${esc(w)}</blockquote>`).join('')}</div>` : ''}
${notes.length ? `<div class="din-box"><h3>${esc(clean(x.info.title) || 'Good to know')}</h3><dl>${notes.map(n => `<div><dt>${esc(clean(n.title))}</dt><dd>${esc(clean(n.text))}</dd></div>`).join('')}</dl></div>` : ''}</div>
<p class="din-links">With every design: <a href="/online-rsvp">RSVP and guest list</a> · <a href="/features">your dashboard</a> · <a href="/create-your-own-invitation">or design your own</a></p></section>`;
}
