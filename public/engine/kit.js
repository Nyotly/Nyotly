// NYOTLY design kit — a short way to write a design's config. Everything a design does not say gets a sound default;
// sections it does not fill are simply off, and every section can still be switched on in the builder.
// Guide: docs/DESIGN_KIT.md
import { celebrationSchema } from './library/celebration.js';
import { weddingSchema } from './library/wedding.js';
import { priceOf } from './prices.js';

const ORDER = ['cover', 'invite', 'countdown', 'events', 'venue', 'family', 'gallery', 'info', 'stay', 'contacts', 'faq', 'custom', 'rsvp', 'closing'];
const HEAD = { countdown: 'Counting down', events: 'The programme', venue: 'Where', family: 'Our hosts', gallery: 'Moments', info: 'Good to know', stay: 'Your stay', contacts: 'For any help', faq: 'Questions & answers', rsvp: 'Will you join us?', closing: 'See you there' };
const SCENE = { type: 'scene', act: 'tap' };

/**
 * d: { id, name, occasion, for:[occasion slugs], price, titleSuffix, wedding?, single?, words:{name,sub,date,time},
 *      card:{opens,summary,style,palette,features}, fonts, palette, look, opening, music, titles:{section:heading}, eyebrows,
 *      demo:{ cover, invite, events:[[name,start,end,text,dress?,date?]], venue:[name,address,landmark], info:[[icon,title,text]], rsvp, deadline, closing:[title,message,signature], …any full section } }
 */
export function design(d) {
  const A = `/engine/templates/${d.id}/assets/`, art = x => typeof x === 'string' && !x.startsWith('/') ? A + x : x;
  const T = { ...HEAD, ...d.titles }, c = d.demo.cover, w = d.words || {}, single = d.single ?? !c.partnerB;
  const defaults = { 'cover.heading': c.heading || '', 'invite.blessing': d.demo.invite?.blessing || '', 'events.layout': 'spotlight', 'events.timer': 'none' };
  for (const k of ORDER) if (T[k]) defaults[`${k}.title`] = T[k];
  const v = d.demo.venue, ev = d.demo.events, info = d.demo.info, cl = d.demo.closing, off = { show: false };
  const demo = {
    cover: { partnerB: '', subtitle: '', ...c },
    invite: d.demo.invite ? { show: true, ...d.demo.invite } : off,
    countdown: { show: true, title: T.countdown, style: d.look?.timer || 'classic' },
    events: Array.isArray(ev) ? { show: true, title: T.events, layout: 'spotlight', timer: 'none', items: ev.map(([name, start, end, description, dressCode, date]) => ({ name, date: date || c.date, start, end: end || '', venue: Array.isArray(v) ? v[0] : '', description: description || '', style: 'classic', tone: 'auto', dressCode: dressCode || '' })) } : ev || off,
    venue: Array.isArray(v) ? { show: true, title: T.venue, showMap: true, locations: [{ label: 'Venue', name: v[0], address: v[1], landmark: v[2] || '', mapsUrl: '' }], note: 'The address shown here is illustrative.' } : v || off,
    family: { title: T.family, blessing: '', brideTitle: '', brideFamily: '', groomTitle: '', groomFamily: '', message: '', ...(d.demo.family ? { show: true, ...d.demo.family } : off) },
    gallery: { show: false, title: T.gallery, items: [] },
    info: Array.isArray(info) ? { show: true, title: T.info, intro: d.demo.infoIntro || '', items: info.map(([icon, title, text]) => ({ icon, title, text })) } : info || off,
    stay: { show: false, title: T.stay, hotels: [], shuttles: [], contacts: [] },
    contacts: { show: false, title: T.contacts, items: [] },
    faq: { show: false, title: T.faq, items: [] },
    custom: { show: false, items: [] },
    rsvp: { show: true, title: T.rsvp, note: d.demo.rsvp || 'Please let us know if you can come.', deadline: d.demo.deadline || '', allowGuestCount: true, maxGuests: 6 },
    closing: { show: true, title: cl?.[0] || T.closing, message: cl?.[1] || '', signature: cl?.[2] || '' }
  };
  for (const k of ['gallery', 'stay', 'contacts', 'faq', 'custom']) if (d.demo[k]) demo[k] = { ...demo[k], show: true, ...d.demo[k] };
  const schemaDefaults = { ...defaults, 'closing.title': demo.closing.title };
  return {
    id: d.id, name: d.name, occasion: d.occasion, version: 1, timezoneOffset: '+05:30', layout: 'classic',
    singleName: single, slugWord: d.slugWord || d.for[0], titleSuffix: d.titleSuffix,
    catalogue: { for: d.for, opening: 'moment', cover: `/img/designs/${d.id}`, formats: ['Invitation website'], price: d.price ?? priceOf(d.for[0], !!d.wedding), ...d.card },
    theme: { stylesheet: `/engine/templates/${d.id}/theme.css`, fonts: `https://fonts.googleapis.com/css2?${d.fonts.map(f => 'family=' + f.replace(/ /g, '+')).join('&')}&display=swap`, palette: d.palette },
    look: { cover: 'poster', cards: 'plain', head: 'center', count: 'tiles', info: 'grid', ...d.look },
    opening: d.own ? { type: 'own', ...d.opening } : { ...SCENE, ...d.opening, scene: art(d.opening.scene || 'scene.svg') },
    decor: { cover: [{ cls: `k-art${d.coverWide ? ' k-tall' : ''}`, src: art(d.live ? d.lit ? 'stage-lit.webp' : 'stage.svg' : d.coverArt || 'cover.svg') }, ...(d.coverWide ? [{ cls: 'k-art k-wide', src: art(d.live === 'wide' ? d.lit ? 'stage-wide-lit.webp' : 'stage-wide.svg' : d.coverWide) }] : [])], ...d.decor },
    blessingLang: d.blessingLang,
    music: { mood: 'festive', volume: .35, fadeInMs: 2500, ...d.music },
    sectionOrder: d.order || ORDER,
    eyebrows: d.eyebrows || {},
    assets: {},
    ...(d.live ? { live: true } : {}),
    ...(d.own ? { own: true } : {}), ...(d.since ? { since: d.since } : {}), ...(d.first ? { first: d.first } : {}),
    ...(d.parts ? { parts: d.parts } : {}),
    ...(d.acts ? { acts: d.acts } : {}),
    schema: d.wedding ? weddingSchema({ defaults: schemaDefaults }) : celebrationSchema({
      cover: { nameLabel: w.name || 'Name', subtitleLabel: w.sub || 'Line below the name', dateLabel: w.date || 'Date', timeLabel: w.time || 'Time' }, defaults: schemaDefaults }),
    demo
  };
}
