// NYOTLY Invitation Engine — GuestInvitationPage.
// /i/<slug>            → live, published invitation (read-only for guests)
// /preview/<template>  → template preview with demo content (nothing is saved)
import { loadTemplate } from './templates/setup.js';
import { renderInvitation, longDate, h, nameSpan, namesText } from './render.js';
import { forHost } from './library/host.js';
import { rsvpSection } from './rsvp.js';
import { OPENINGS } from './openings/list.js';
import { makeBook } from './book.js';
import { eventInstant } from './schema.js';
import { createMusic, mountMusicControls } from './music.js';
import { mountExtras } from './guest-extras.js';

const app = document.getElementById('app');
const FONT_WAIT = 2500;   // lettering comes from another company's server; a slow or blocked one must never hold the invitation back

function fail(title, text) {
  app.replaceChildren(h('div', { class: 'boot' }, h('div', {},
    h('img', { class: 'boot-seal', src: '/seal.webp', alt: '', width: '72', height: '72', style: 'animation:none' }),
    h('h1', { text: title }), h('p', { text }), h('p', {}, h('a', { href: '/' }, 'Go to NYOTLY')))));
}

/** `wait`: go on after this many ms even if the file has not answered (it still applies when it arrives). */
function loadCss(href, wait = 0) {
  if (!href) return Promise.resolve();
  return new Promise(res => {
    if (wait) setTimeout(res, wait);
    if (document.querySelector(`link[rel="stylesheet"][href="${href}"]`)) return res();   // a rel=preload hint for the same file is not a loaded stylesheet
    const l = h('link', { rel: 'stylesheet', href }); l.onload = l.onerror = () => res(); document.head.append(l);
  });
}

/* ───── Invitations made from scratch (NYOTLY Studio) ───── */
/** The Studio's preview: the editor (same site, the page that frames this one) hands over the unsaved design. */
function fromStudio() {
  if (parent === window) return Promise.resolve(null);
  return new Promise(res => {
    const t = setTimeout(() => res(null), 15000);
    addEventListener('message', e => { if (e.origin === location.origin && e.source === parent && e.data?.type === 'nyotly:studio') { clearTimeout(t); res(e.data); } });
    parent.postMessage('nyotly:studio-ready', location.origin);
  });
}
async function studioPage({ config, content, slug = null, mode, guest = null, settings = null, isDemo = false, media = null, play = true }) {
  document.body.dataset.theme = config.id;
  const [{ renderStudio, animate, fontsUrl }, { mountStudioOpening }, { cleanDoc }] = await Promise.all([import('./studio/render.js'), import('./studio/opening.js'), import('./studio/model.js')]);
  content = { ...content, studio: { ...content.studio, doc: cleanDoc(content.studio?.doc) } };
  const doc = content.studio.doc; await Promise.all([loadCss(config.theme.stylesheet), loadCss(fontsUrl(doc, content), FONT_WAIT)]);
  document.title = `${namesText(content.cover) || 'Invitation'} · ${config.titleSuffix || 'Invitation'}`; document.querySelector('meta[name=theme-color]')?.setAttribute('content', doc.pal[0]);
  const image = media ? ref => ref?.startsWith('media:') ? (media[ref.slice(6)] ? { src: media[ref.slice(6)], alt: '' } : null) : null : undefined;
  const view = renderStudio({ config, content, image, isDemo, shareUrl: slug ? `${location.origin}/i/${slug}` : location.href, rsvp: rsvpSection({ slug, mode, guest, settings }) });
  app.replaceChildren(view.el);
  if (mode === 'live') mountExtras({ root: view.el, slug, guest, settings, isDemo });
  const music = createMusic(config, content), warm = () => (window.requestIdleCallback || setTimeout)(() => music.prepare(), { timeout: 2500 });
  document.readyState === 'complete' ? warm() : addEventListener('load', warm, { once: true });
  document.addEventListener('nyotly:video', () => { if (music.state === 'playing') music.pause(); });
  if (play && !new URLSearchParams(location.search).has('open')) await mountStudioOpening({ music, content });
  animate(view.el); document.dispatchEvent(new CustomEvent('nyotly:opened')); mountMusicControls(music);
}

async function main() {
  const parts = location.pathname.split('/').filter(Boolean);
  let config, content, slug = null, isDemo = true, mode, guest = null, settings = null;
  if (parts[0] === 'preview') {
    config = await loadTemplate(parts[1] || '');
    if (!config) return fail('Design not found', 'This invitation design does not exist.');
    content = config.demo; mode = 'preview';
    if (config.studio) { const m = await fromStudio(); if (!m) return fail('Design not found', 'This invitation design does not exist.'); return studioPage({ config, content: m.content, mode, media: m.media, play: m.play }); }
    // "See every design with your names": a preview can show a visitor's names (from the link, or live from the NYOTLY page
    // that frames it). Nothing is saved — this only changes what this browser tab shows.
    const qs = new URLSearchParams(location.search), clean = v => String(v || '').replace(/[<>]/g, '').trim().slice(0, 30);
    if (clean(qs.get('a')) || clean(qs.get('b'))) content = { ...content, cover: { ...content.cover, partnerA: clean(qs.get('a')) || content.cover.partnerA, partnerB: clean(qs.get('b')) || content.cover.partnerB } };
    // the Heirloom seal shows the demo monogram; with a visitor's names it takes their initials instead
    if ((clean(qs.get('a')) || clean(qs.get('b'))) && config.opening?.type === 'heirloom') content = { ...content, closing: { ...content.closing, monogram: '' } };
    // try the owner's-own-song option in a preview: ?song=<YouTube link> (only designs that offer it; only real YouTube links play)
    // the three versions of a wedding card: ?from=bride | groom shows the sample as one family would send it
    if (/^(bride|groom)$/.test(qs.get('from') || '') && config.versions) { const from = qs.get('from'), v = config.versions[from] || {}, fam = content.family || {}, off = from === 'groom' ? 'bride' : 'groom';
      content = { ...content, family: { ...fam, members: (fam.members || []).filter(m => m.side !== off), [`${off}Family`]: '' } };
      for (const k of Object.keys(v)) content[k] = { ...content[k], ...v[k] }; content.cover = { ...content.cover, hostSide: from }; }
    if (qs.get('song')) content = { ...content, music: { ...content.music, enabled: true, track: 'youtube', youtube: String(qs.get('song')).slice(0, 500) } };
  } else if (parts[0] === 'i' && parts[1]) {
    slug = parts[1].toLowerCase();
    const inline = document.getElementById('inv-data');
    if (inline) {
      try {
        const data = JSON.parse(inline.textContent);
        config = await loadTemplate(data.templateId, { made: data.made, look: data.content?.page?.look, isDemo: data.isDemo }); content = data.content; isDemo = data.isDemo; mode = 'live'; guest = data.guest || null; settings = data.settings || null;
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
    config = await loadTemplate(data.templateId, { made: data.made, look: data.content?.page?.look, isDemo: data.isDemo });
    if (!config) return fail('Design unavailable', 'Please try again later.');
    content = data.content; isDemo = data.isDemo; mode = 'live';
    }
  } else return fail('Invitation not found', 'Please check the link you were sent.');

  const pdf = mode === 'live' && new URLSearchParams(location.search).has('pdf');
  if (config.studio && !pdf) return studioPage({ config, content, slug, mode, guest, settings, isDemo });
  const from = mode === 'live' && /^(bride|groom)$/.exec(new URLSearchParams(location.search).get('from') || '')?.[0]; content = forHost(content, from);
  if (pdf) return (await import('./pdf/guest.js')).guestPdf({ app, config, content, guest });   // the same details as a PDF, from the second link in the message
  document.body.dataset.theme = config.id;
  // only this design's opening is downloaded; it travels alongside the styles
  const type = Object.hasOwn(OPENINGS, config.opening?.type || '') ? config.opening.type : 'envelope';
  const own = config.own ? import(`/engine/templates/${config.id}/${config.dir ? `${config.dir}/` : ''}own.js`).catch(() => null) : null;   // a design that directs its own opening and page
  const openingMod = own ? own.then(m => m || import(OPENINGS.envelope[0])) : import(OPENINGS[type][0]), heirloom = type === 'heirloom' ? await openingMod : null;
  openingMod.catch(() => {});
  await Promise.all([loadCss(config.theme.stylesheet), loadCss(config.theme.fonts, FONT_WAIT), own]);

  const c = content.cover;
  document.title = `${namesText(c)} · ${config.titleSuffix || 'Wedding invitation'}`;
  const when = eventInstant(c.date, c.time, config.timezoneOffset);

  const shareUrl = slug ? `${location.origin}/i/${slug}${from ? `?from=${from}` : ''}` : location.href;   // shared on as the same side's card
  const view = renderInvitation({ config, content, isDemo, shareUrl, rsvp: rsvpSection({ slug, mode, guest, settings }) });
  app.replaceChildren(view.el);
  if (config.layout === 'book') makeBook(view.el, config);   // pages turned sideways (book designs)
  heirloom?.dressHeirloomCover(view.el, config, content);   // only when the design opens with the Heirloom card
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
  // if the opening cannot load, the guest still gets the invitation
  const opening = skipEnvelope ? null : await openingMod.then(m => own && m.opening || m[OPENINGS[type][1]], () => null);
  if (opening) await opening({ config, music, names: [c.partnerA, c.partnerB || ''], dateText: when ? longDate(when) : '', content, motion: () => motionMod });
  openingDone = true;
  if (namesHeld) motionMod.namesArrival(view.el);
  if (config.acts) import('./acts.js').then(m => m.mountActs(view.el, config)).catch(() => {});
  document.dispatchEvent(new CustomEvent('nyotly:opened'));
  if (!still) mountMusicControls(music);
  // when shown inside the NYOTLY homepage demo, the page can pause the music when the visitor scrolls away
  addEventListener('message', e => { if (e.origin === location.origin && e.data === 'nyotly:pause' && music.state === 'playing') music.pause(); });
  if (mode === 'preview') addEventListener('message', e => {
    if (e.origin !== location.origin || e.data?.type !== 'nyotly:names') return;
    const clean = v => String(v || '').replace(/[<>]/g, '').trim().slice(0, 30);
    const nm = { a: clean(e.data.a) || config.demo.cover.partnerA, b: clean(e.data.b) || config.demo.cover.partnerB };
    document.querySelectorAll('[data-nm]').forEach(el => el.replaceWith(nameSpan(nm[el.dataset.nm], el.dataset.nmX || null, el.dataset.nm)));
    heirloom?.dressHeirloomCover(view.el, config, { ...content, cover: { ...content.cover, partnerA: nm.a, partnerB: nm.b }, closing: { ...content.closing, monogram: '' } });
    document.title = `${nm.a} & ${nm.b} · ${config.titleSuffix || 'Wedding invitation'}`;
  });
  view.el.querySelector('.cover-names')?.setAttribute('tabindex', '-1');
  view.el.querySelector('.cover-names')?.focus({ preventScroll: true });
}

main().catch(() => fail('Something went wrong', 'Please refresh the page.'));
