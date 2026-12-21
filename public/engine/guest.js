// NYOTLY Invitation Engine — GuestInvitationPage.
// /i/<slug>            → live, published invitation (read-only for guests)
// /preview/<template>  → template preview with demo content (nothing is saved)
import { getTemplate } from './templates/registry.js';
import { renderInvitation, longDate, h, nameSpan, namesText } from './render.js';
import { rsvpSection } from './rsvp.js';
import { mountEnvelope } from './envelope.js';
import { mountDoor } from './openings/door.js';
import { mountGlitter } from './openings/glitter.js';
import { mountFlaps } from './openings/flaps.js';
import { mountGatefold } from './openings/gatefold.js';
import { mountHeirloom, dressHeirloomCover } from './openings/heirloom.js';
import { mountAangan } from './openings/aangan.js';
import { mountSafar } from './openings/safar.js';
import { mountKitaab } from './openings/kitaab.js';
import { mountFestive } from './openings/festive.js';
import { mountRitual } from './openings/ritual.js';
import { mountGhanti } from './openings/ghanti.js';
import { mountKantha } from './openings/kantha.js';
import { mountPothi } from './openings/pothi.js';
import { mountVinyl } from './openings/vinyl.js';
import { mountUbaal } from './openings/ubaal.js';
import { mountAkshar } from './openings/akshar.js';
import { mountMehndi } from './openings/mehndi.js';
import { mountKalash } from './openings/kalash.js';
import { mountPatang } from './openings/patang.js';
import { mountGath } from './openings/gath.js';
import { mountKhidki } from './openings/khidki.js';
import { mountJhoola } from './openings/jhoola.js';
import { mountDeepdaan } from './openings/deepdaan.js';
import { mountThapa } from './openings/thapa.js';
import { mountInaam } from './openings/inaam.js';
import { mountSaamaan } from './openings/saamaan.js';
import { mountKhilona } from './openings/khilona.js';
import { mountHavan } from './openings/havan.js';
import { mountMandap } from './openings/mandap.js';
import { mountTasveer } from './openings/tasveer.js';
import { mountDehleez } from './openings/dehleez.js';
import { mountBulbule } from './openings/bulbule.js';
import { mountTulsi } from './openings/tulsi.js';
import { makeBook } from './book.js';
import { eventInstant } from './schema.js';
import { createMusic, mountMusicControls } from './music.js';
import { mountExtras } from './guest-extras.js';

const app = document.getElementById('app');

function fail(title, text) {
  app.replaceChildren(h('div', { class: 'boot' }, h('div', {},
    h('img', { class: 'boot-seal', src: '/seal.webp', alt: '', width: '72', height: '72', style: 'animation:none' }),
    h('h1', { text: title }), h('p', { text }), h('p', {}, h('a', { href: '/' }, 'Go to NYOTLY')))));
}

function loadCss(href) {
  return new Promise(res => {
    if (document.querySelector(`link[rel="stylesheet"][href="${href}"]`)) return res();   // a rel=preload hint for the same file is not a loaded stylesheet
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

async function main() {
  const parts = location.pathname.split('/').filter(Boolean);
  let config, content, slug = null, isDemo = true, mode, guest = null, settings = null;
  if (parts[0] === 'preview') {
    config = getTemplate(parts[1] || '');
    if (!config) return fail('Design not found', 'This invitation design does not exist.');
    content = config.demo; mode = 'preview';
    // "See every design with your names": a preview can show a visitor's names (from the link, or live from the NYOTLY page
    // that frames it). Nothing is saved — this only changes what this browser tab shows.
    const qs = new URLSearchParams(location.search), clean = v => String(v || '').replace(/[<>]/g, '').trim().slice(0, 30);
    if (clean(qs.get('a')) || clean(qs.get('b'))) content = { ...content, cover: { ...content.cover, partnerA: clean(qs.get('a')) || content.cover.partnerA, partnerB: clean(qs.get('b')) || content.cover.partnerB } };
    // the Heirloom seal shows the demo monogram; with a visitor's names it takes their initials instead
    if ((clean(qs.get('a')) || clean(qs.get('b'))) && config.opening?.type === 'heirloom') content = { ...content, closing: { ...content.closing, monogram: '' } };
  } else if (parts[0] === 'i' && parts[1]) {
    slug = parts[1].toLowerCase();
    const inline = document.getElementById('inv-data');
    if (inline) {
      try {
        const data = JSON.parse(inline.textContent);
        config = getTemplate(data.templateId); content = data.content; isDemo = data.isDemo; mode = 'live'; guest = data.guest || null; settings = data.settings || null;
      } catch { /* fall back to the API */ }
    }
    let r;
    if (!config) try { r = await fetch(`/api/i/${encodeURIComponent(slug)}`, { headers: { Accept: 'application/json' } }); }
    catch { return fail('Connection problem', 'Please check your internet connection and try again.'); }
    if (!config) {
    if (r.status === 404) return fail('Invitation not found', 'Please check the link you were sent.');
    if (r.status === 403) return fail('This invitation is almost ready', 'The hosts are still preparing it. Please check back soon — the same link will work once it is published.');
    if (!r.ok) return fail('Something went wrong', 'Please try again in a moment.');
    const data = await r.json();
    config = getTemplate(data.templateId);
    if (!config) return fail('Design unavailable', 'Please try again later.');
    content = data.content; isDemo = data.isDemo; mode = 'live';
    }
  } else return fail('Invitation not found', 'Please check the link you were sent.');

  document.body.dataset.theme = config.id;
  await Promise.all([loadCss(config.theme.stylesheet), loadCss(config.theme.fonts)]);

  const c = content.cover;
  document.title = `${namesText(c)} · ${config.titleSuffix || 'Wedding invitation'}`;
  const when = eventInstant(c.date, c.time, config.timezoneOffset);

  const shareUrl = slug ? `${location.origin}/i/${slug}` : location.href;
  const view = renderInvitation({ config, content, isDemo, shareUrl, rsvp: rsvpSection({ slug, mode, guest, settings }) });
  app.replaceChildren(view.el);
  if (config.layout === 'book') makeBook(view.el, config);   // pages turned sideways (book designs)
  dressHeirloomCover(view.el, config, content);   // no-op unless the design opens with the Heirloom card
  if (mode === 'live') mountExtras({ root: view.el, slug, guest, settings, isDemo });

  // Reveal sections as they scroll in
  if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.documentElement.classList.add('js-reveal');
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }), { threshold: .12 });
    // children enter one after another (timeline items, photos, countdown cells…)
    if (config.layout !== 'story') view.el.querySelectorAll('.sec').forEach(s => s.querySelectorAll('.ev, .evs, .gal-item, .cd-cell, .info-item, .fam-col, .cp-person, .vn-tab').forEach((el, i) => { el.classList.add('stg'); el.style.setProperty('--i', String(Math.min(i, 8))); }));
    view.el.querySelectorAll('.sec').forEach(s => io.observe(s));
  }

  // Background music: standard for every template; starts only from the guest's tap.
  const music = createMusic(config, content);
  const warm = () => (window.requestIdleCallback || setTimeout)(() => music.prepare(), { timeout: 2500 });
  document.readyState === 'complete' ? warm() : addEventListener('load', warm, { once: true });

  const skipEnvelope = new URLSearchParams(location.search).has('open');
  // Story layout: scroll-driven scenes (loaded lazily; reduced motion keeps static backdrops)
  // ?still (used by the 'your names' thumbnails): no scroll-driven story, so the cover is always what shows first
  const still = mode === 'preview' && new URLSearchParams(location.search).has('still');
  if (still) view.el.querySelector('.demo-badge')?.remove();
  if (config.layout === 'story' && !still && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
    document.documentElement.classList.add('story-js');
    import('/js/dist/story.js').then(m => m.playStory(view.el, config)).catch(() => document.documentElement.classList.remove('story-js'));
  }
  // GSAP motion layer (owner-approved): loads in the background; never for reduced motion, ?open screenshots or ?still
  // thumbnails, and not for story layouts (they run their own GSAP scenes). If it fails, the CSS versions run.
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let motionMod = null, namesHeld = false, openingDone = skipEnvelope;
  if (!reduced && !still) import('/js/dist/invite-motion.js').then(m => {
    motionMod = m;
    if (config.layout !== 'story') {
      if (!openingDone && config.opening?.type !== 'heirloom') namesHeld = m.prepNames(view.el);   // Heirloom writes the names on its own card
      m.coverDepth(view.el);
    }
  }).catch(() => {});
  const opening = { door: mountDoor, glitter: mountGlitter, envelope: mountEnvelope, flaps: mountFlaps, gatefold: mountGatefold, heirloom: mountHeirloom, aangan: mountAangan, safar: mountSafar, kitaab: mountKitaab, festive: mountFestive, ritual: mountRitual, kantha: mountKantha, pothi: mountPothi, ghanti: mountGhanti, vinyl: mountVinyl, ubaal: mountUbaal, akshar: mountAkshar, mehndi: mountMehndi, kalash: mountKalash, patang: mountPatang, gath: mountGath, khidki: mountKhidki, jhoola: mountJhoola, deepdaan: mountDeepdaan, thapa: mountThapa, inaam: mountInaam, saamaan: mountSaamaan, khilona: mountKhilona, havan: mountHavan, mandap: mountMandap, tasveer: mountTasveer, dehleez: mountDehleez, bulbule: mountBulbule, tulsi: mountTulsi }[config.opening?.type || 'envelope'] || mountEnvelope;
  if (!skipEnvelope) await opening({ config, music, names: [c.partnerA, c.partnerB || ''], dateText: when ? longDate(when) : '', content, motion: () => motionMod });
  openingDone = true;
  if (namesHeld) motionMod.namesArrival(view.el);
  document.dispatchEvent(new CustomEvent('nyotly:opened'));
  if (!still) mountMusicControls(music);
  // when shown inside the NYOTLY homepage demo, the page can pause the music when the visitor scrolls away
  addEventListener('message', e => { if (e.origin === location.origin && e.data === 'nyotly:pause' && music.state === 'playing') music.pause(); });
  if (mode === 'preview') addEventListener('message', e => {
    if (e.origin !== location.origin || e.data?.type !== 'nyotly:names') return;
    const clean = v => String(v || '').replace(/[<>]/g, '').trim().slice(0, 30);
    const nm = { a: clean(e.data.a) || config.demo.cover.partnerA, b: clean(e.data.b) || config.demo.cover.partnerB };
    document.querySelectorAll('[data-nm]').forEach(el => el.replaceWith(nameSpan(nm[el.dataset.nm], el.dataset.nmX || null, el.dataset.nm)));
    dressHeirloomCover(view.el, config, { ...content, cover: { ...content.cover, partnerA: nm.a, partnerB: nm.b }, closing: { ...content.closing, monogram: '' } });
    document.title = `${nm.a} & ${nm.b} · ${config.titleSuffix || 'Wedding invitation'}`;
  });
  view.el.querySelector('.cover-names')?.setAttribute('tabindex', '-1');
  view.el.querySelector('.cover-names')?.focus({ preventScroll: true });
}

main().catch(() => fail('Something went wrong', 'Please refresh the page.'));
