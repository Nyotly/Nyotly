// The way into the free PDF maker with an invitation's details already filled in. The private key travels in this tab's own
// storage, never in the address; the maker then asks the server for the details with it, exactly as the editor does.
export const HAND = 'ny_pdf_from', DRAFT = 'ny_pdf_i:';
/** from: { manage: '/manage#t=…' } (My Hub, the editor) or { inv: 'slug' } (signed in at My Invitations) or { video: true }. */
export function keyOf(from) {
  if (from?.video) return { video: 1 }; const hp = new URLSearchParams(String(from?.manage || '').split('#')[1] || ''), t = hp.get('t') || '', inv = (from?.inv || hp.get('inv') || '').toLowerCase().replace(/[^a-z0-9-]/g, '');
  return /^[A-Za-z0-9_-]{43}$/.test(t) ? { t } : inv ? { inv } : null;
}
export function openPdf(from) { const k = keyOf(from); try { if (k) sessionStorage.setItem(HAND, JSON.stringify(k)); } catch { /* private browsing: the maker opens empty */ } location.href = '/free-pdf-invitation'; }
export const authOf = k => k?.t ? { Authorization: `Bearer ${k.t}` } : { 'X-Nyotly-Invitation': k?.inv || '' };
/** The saved invitation behind a key: { slug, templateId, occasion, content, guestUrl, live }. Guests' version when published, the draft before that. */
export async function detailsOf(k) {
  const r = await fetch('/api/manage', { credentials: 'same-origin', headers: authOf(k) }); if (!r.ok) throw Object.assign(new Error('details'), { status: r.status });
  const d = await r.json(), live = d.paymentStatus !== 'unpaid'; return { slug: d.slug, templateId: d.templateId, occasion: d.content?.studio?.doc?.occ || d.occasion || '', guestUrl: d.guestUrl, live, content: (live ? d.content : d.draft || d.content) || {} };
}
/** Signing out also takes the PDF drafts of this device's invitations away. */
export const forgetPdfs = () => { try { Object.keys(localStorage).filter(k => k.startsWith(DRAFT)).forEach(k => localStorage.removeItem(k)); } catch { /* nothing kept */ } };
