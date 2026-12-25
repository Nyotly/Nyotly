// NYOTLY Invitation Engine — content schema + validation.
// Shared by the browser editor and the Cloudflare Worker (server is authoritative).
// Pure functions only: no DOM, no network.

import { cleanDoc, syncContent } from './studio/model.js';
import { youtubeId } from './music/library.js';

const MAPS_HOSTS = ['google.com', 'www.google.com', 'maps.google.com', 'maps.app.goo.gl', 'goo.gl', 'g.co'];
const IMAGE_REF = /^(media:[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}|asset:[a-z0-9-]{1,40})$/;

/** Short random id (a–z, 0–9) for list items. */
export function newId() { const a = crypto.getRandomValues(new Uint8Array(10)); return [...a].map(x => (x % 36).toString(36)).join(''); }

/** Remove control characters (keep newlines in textareas) and trim. */
function cleanText(v, multiline) {
  if (typeof v !== 'string') return '';
  const re = multiline ? /[\u0000-\u0009\u000B-\u001F\u007F]/g : /[\u0000-\u001F\u007F]/g;
  return v.replace(re, '').replace(/\r\n?/g, '\n').trim();
}

export function isSafeMapsUrl(v) {
  if (!v) return true;
  try {
    const u = new URL(v);
    if (u.protocol !== 'https:') return false;
    return MAPS_HOSTS.includes(u.hostname) && (u.hostname !== 'google.com' && u.hostname !== 'www.google.com' || u.pathname.startsWith('/maps'));
  } catch { return false; }
}

function checkField(f, raw, path, out) {
  const err = m => out.errors.push({ path, message: m });
  switch (f.type) {
    case 'text':
    case 'textarea': {
      const v = cleanText(raw, f.type === 'textarea');
      if (f.required && !v) err(`${f.label} is required.`);
      if (v.length > (f.max || 120)) err(`${f.label} must be ${f.max || 120} characters or fewer.`);
      return v.slice(0, f.max || 120);
    }
    case 'date': {
      const v = cleanText(raw);
      if (f.required && !v) { err(`${f.label} is required.`); return ''; }
      if (v && !/^\d{4}-\d{2}-\d{2}$/.test(v)) err(`${f.label} must be a valid date.`);
      else if (v && isNaN(Date.parse(v + 'T00:00:00Z'))) err(`${f.label} must be a valid date.`);
      return v;
    }
    case 'time': {
      const v = cleanText(raw);
      if (f.required && !v) { err(`${f.label} is required.`); return ''; }
      if (v && !/^([01]\d|2[0-3]):[0-5]\d$/.test(v)) err(`${f.label} must be a valid time.`);
      return v;
    }
    case 'url': {
      const v = cleanText(raw);
      if (v.length > 500) err(`${f.label} is too long.`);
      else if (v && !isSafeMapsUrl(v)) err(`${f.label} must be a Google Maps link (https://maps.app.goo.gl/… or https://www.google.com/maps/…).`);
      return v;
    }
    case 'link': {   // any secure web link (custom sections, live stream, registry…)
      const v = cleanText(raw);
      if (v.length > 500) err(`${f.label} is too long.`);
      else if (v) { let u = null; try { u = new URL(v); } catch {} if (!u || u.protocol !== 'https:') err(`${f.label} must be a secure link starting with https://`); }
      return v;
    }
    case 'youtube': {   // the owner's own song: a YouTube video link, played from YouTube only when a guest taps it
      const v = cleanText(raw);
      if (v.length > 500) err(`${f.label} is too long.`);
      else if (v && !youtubeId(v)) err(`${f.label} must be a YouTube video link, e.g. https://www.youtube.com/watch?v=… or https://youtu.be/…`);
      return v.slice(0, 500);
    }
    case 'phone': {
      const v = cleanText(raw).slice(0, 20);
      const digits = v.replace(/\D/g, '');
      if (v && (!/^[+\d][\d\s-]*$/.test(v) || digits.length < 7 || digits.length > 15)) err(`${f.label} must be a phone number, e.g. +91 98765 43210.`);
      return v;
    }
    case 'id':   // stable identifier for list items (e.g. functions → function-wise RSVP); generated when missing
      return typeof raw === 'string' && /^[a-z0-9]{6,16}$/.test(raw) ? raw : newId();
    case 'toggle':
      return raw === undefined ? !!f.default : raw === true;
    case 'select': {
      const ok = (f.options || []).some(([v]) => v === raw);
      if (raw !== undefined && raw !== '' && !ok) err(`${f.label}: please choose one of the options.`);
      return ok ? raw : (f.default ?? (f.options?.[0]?.[0] ?? ''));
    }
    case 'number': {
      const n = Number(raw);
      if (!Number.isInteger(n) || n < f.min || n > f.max) { err(`${f.label} must be a whole number from ${f.min} to ${f.max}.`); return f.default ?? f.min; }
      return n;
    }
    case 'image': {
      if (raw === '' || raw == null) { if (f.required) err(`${f.label} is required.`); return ''; }
      if (typeof raw !== 'string' || !IMAGE_REF.test(raw)) { err(`${f.label} is not a valid image.`); return ''; }
      out.imageRefs.add(raw);
      return raw;
    }
    case 'list': {
      const arr = Array.isArray(raw) ? raw : [];
      if (arr.length > f.maxItems) err(`${f.label}: at most ${f.maxItems} allowed.`);
      if (f.minItems && arr.length < f.minItems) err(`${f.label}: add at least ${f.minItems}.`);
      return arr.slice(0, f.maxItems).map((item, i) => checkGroup(f.itemFields, item && typeof item === 'object' ? item : {}, `${path}.${i}`, out));
    }
    case 'keys':   // section keys, in the order the owner chose
      return Array.isArray(raw) ? [...new Set(raw.filter(k => typeof k === 'string' && /^[a-z]{2,20}$/.test(k)))].slice(0, f.max || 40) : [];
    case 'look':   // a rebuilt design: the look the owner picked; empty = the one the invitation was made with
      return raw === 'new' || raw === 'was' ? raw : '';
    case 'studio':   // a from-scratch design (NYOTLY Studio): rebuilt from known keys and values only
      return cleanDoc(raw, out);
    default:
      err(`Unknown field type for ${f.label}.`);
      return null;
  }
}

function checkGroup(fields, raw, path, out) {
  const obj = {};
  for (const f of fields) obj[f.key] = checkField(f, raw[f.key], path ? `${path}.${f.key}` : f.key, out);
  return obj;
}

/**
 * Validate and clean invitation content against a template's schema.
 * Unknown keys are dropped. Returns { value, errors, imageRefs }.
 */
export function validateContent(schema, input) {
  const out = { errors: [], imageRefs: new Set() };
  const src = input && typeof input === 'object' ? input : {};
  const value = {};
  for (const s of schema.sections) {
    const raw = src[s.key] && typeof src[s.key] === 'object' ? src[s.key] : {};
    const group = checkGroup(s.fields, raw, s.key, out);
    if (s.toggleable) group.show = raw.show === undefined ? !s.optional : raw.show === true;   // a part that did not exist when this was saved stays off
    value[s.key] = group;
  }
  if (value.studio) syncContent(value);
  return { value, errors: out.errors, imageRefs: [...out.imageRefs] };
}

/** Build an empty-but-valid content object (used for new invitations). */
export function emptyContent(schema) {
  const fill = fields => Object.fromEntries(fields.map(f => [f.key,
    f.type === 'list' || f.type === 'keys' ? [] : f.type === 'select' ? (f.default ?? '') : f.type === 'toggle' ? !!f.default : f.type === 'number' ? (f.default ?? f.min) : (f.default ?? '')]));
  return Object.fromEntries(schema.sections.map(s => [s.key, { ...fill(s.fields), ...(s.toggleable ? { show: !s.optional } : {}) }]));
}

/** Event start as an absolute Date. India has no DST, so a fixed offset is exact. */
export function eventInstant(date, time, offset = '+05:30') {
  if (!date) return null;
  const d = new Date(`${date}T${time || '00:00'}:00${offset}`);
  return isNaN(d) ? null : d;
}
