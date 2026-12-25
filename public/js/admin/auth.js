// Command Centre sign-in (owner's choice, Dec 2026: no authenticator for now; sci-fi flow: access code → callsign + access cipher).
//   Usual way:  login ID + password.
//   First time or forgotten password: email sign-in link → choose login ID + password.
//   If an authenticator is linked later, its 6-digit code is asked after the first step (codeView / setupView kept for that).
// The password goes only to our server (/api/admin/signin) and on to Supabase Auth, where it is stored as a one-way hash.
import { $, api, rest, rpc, saveSession, fromTokens, session, reduce } from './core.js';

const seal = () => $('div', { class: 'cc-auth-seal', 'aria-hidden': 'true' }, $('img', { src: '/icon-192.png', alt: '', width: '56', height: '56' }));
const card = (title, sub, ...kids) => $('div', { class: 'cc-auth-card' }, seal(), $('p', { class: 'cc-eyebrow', text: 'NYOTLY Command Centre' }), $('h1', { class: 'cc-auth-h', text: title }), sub ? $('p', { class: 'cc-auth-sub', text: sub }) : null, ...kids);
const field = (id, label, input, hint) => $('div', { class: 'cc-field' }, $('label', { for: id, text: label }), input, hint ? $('small', { class: 'cc-hint', text: hint }) : null);
const status = () => $('p', { class: 'cc-auth-msg', role: 'status', 'aria-live': 'polite' });
const busy = (btn, on, text) => { btn.disabled = on; if (text) btn.textContent = text; };
const show = (stage, el) => { stage.replaceChildren(el); el.querySelector('input')?.focus(); };

let done = () => {};
export function startAuth(stage, onDone, msg) { done = onDone; signinView(stage, msg); }
export const onAuthDone = fn => { done = fn; };

/* ── sci-fi sign-in: 1 access code (PIN) → fingerprint scan → welcome → 2 callsign + access cipher → launch ── */
let pass = null;                                                            // the 5-minute pass earned by the right PIN (memory only)
const wait = ms => new Promise(r => setTimeout(r, reduce ? Math.min(ms, 120) : ms));
const FP = '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">' +
  '<path d="M30 92c-6-12-8-26-4-40 6-20 24-32 44-30 22 2 38 20 38 42"/><path d="M40 98c-6-12-7-26-3-38 4-14 17-24 33-23 17 1 29 15 29 31v8"/>' +
  '<path d="M52 102c-5-10-6-22-3-32 3-10 12-17 22-16 11 1 19 10 19 21 0 10-1 19-4 28"/><path d="M64 104c-4-10-5-20-3-28 1-6 6-9 11-8 6 1 9 6 9 12 0 12-2 22-6 31"/>' +
  '<path d="M74 70c1 14-1 27-7 38"/><path d="M98 88c-1 8-3 15-6 22"/><path d="M22 60c2-8 6-15 12-21"/><path d="M106 50c3 6 5 13 5 20"/></g>';
const fingerprint = () => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('viewBox', '0 0 130 130'); s.setAttribute('aria-hidden', 'true'); s.innerHTML = FP; return s; };
const frame = (cls, ...kids) => $('div', { class: `cc-sf ${cls}` }, $('div', { class: 'cc-sf-grid', 'aria-hidden': 'true' }), $('div', { class: 'cc-sf-in' }, ...kids));
const hud = text => $('p', { class: 'cc-sf-hud' }, $('i', { 'aria-hidden': 'true' }), text);

export function signinView(stage, msg) { pass = null; pinView(stage, msg); }

function pinView(stage, msg) {
  let code = '';
  const cells = $('div', { class: 'cc-pin-cells', 'aria-hidden': 'true' }, [0, 1, 2, 3].map(() => $('span')));
  const input = $('input', { class: 'sr-only', id: 'cc-pin', inputmode: 'numeric', autocomplete: 'off', maxlength: '4', 'aria-label': 'Access code, 4 digits' });
  const st = status(); st.textContent = msg || '';
  const paint = () => [...cells.children].forEach((c, i) => c.classList.toggle('is-on', i < code.length));
  const go = $('button', { class: 'cc-sf-btn', type: 'button', disabled: true, onclick: () => { if (!sent) { sent = true; submit(); } } }, 'Authenticate');
  let sent = false;
  const set = v => { code = v.replace(/\D/g, '').slice(0, 4); input.value = code; paint(); go.disabled = code.length < 4; st.textContent = ''; if (code.length === 4 && !sent) { sent = true; setTimeout(submit, 220); } };
  const keys = $('div', { class: 'cc-keys' }, ['1', '2', '3', '4', '5', '6', '7', '8', '9', 'clr', '0', 'del'].map(k =>
    $('button', { type: 'button', class: `cc-pk${k.length > 1 ? ' is-fn' : ''}`, 'aria-label': k === 'clr' ? 'Clear' : k === 'del' ? 'Delete' : k,
      onclick: () => { set(k === 'clr' ? '' : k === 'del' ? code.slice(0, -1) : code + k); if (navigator.vibrate) navigator.vibrate(8); } }, k === 'clr' ? 'CLR' : k === 'del' ? '⌫' : k)));
  input.addEventListener('input', () => set(input.value));
  input.addEventListener('keydown', e => { if (e.key === 'Enter' && code.length === 4 && !sent) { sent = true; submit(); } });
  async function submit() {
    const el = scanView(stage);
    try {
      const [r] = await Promise.all([fetch('/api/admin/pin', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ pin: code }) }), wait(2100)]);
      const j = await r.json().catch(() => ({}));
      if (r.ok && j.setup) { await el.result(true, 'No access code yet'); return cipherView(stage, 'No access code is set yet. Sign in below — you’ll create one next.'); }
      if (!r.ok) throw new Error(j.error || 'Access code not recognised.');
      pass = j.pass;
      await el.result(true, 'Access granted');
      return welcomeView(stage, j.portrait);
    } catch (e) { await el.result(false, 'Access denied'); pinView(stage, e.message); }
  }
  const view = frame('is-pin',
    $('p', { class: 'cc-eyebrow', text: 'NYOTLY · Command Centre · Secure node' }),
    $('h1', { class: 'cc-sf-h', text: 'Identify yourself' }),
    $('p', { class: 'cc-sf-sub', text: 'Enter your access code to begin.' }),
    $('label', { class: 'cc-pin-box', for: 'cc-pin' }, cells, input), keys, go, st,
    $('button', { type: 'button', class: 'cc-link', onclick: () => emailView(stage) }, 'Lost your access code or cipher? Request a secure uplink by email'));
  stage.replaceChildren(view); paint();
  if (matchMedia('(hover: hover)').matches) input.focus();
}

function scanView(stage) {
  const fp = $('div', { class: 'cc-fp' }, fingerprint(), $('span', { class: 'cc-fp-beam', 'aria-hidden': 'true' }), $('span', { class: 'cc-fp-ring', 'aria-hidden': 'true' }));
  const line = $('p', { class: 'cc-sf-hud is-big', role: 'status', 'aria-live': 'polite', text: 'Scanning identity…' });
  const view = frame('is-scan', fp, line);
  stage.replaceChildren(view);
  const steps = ['Scanning identity…', 'Verifying access code…', 'Cross-checking secure node…'];
  let i = 0; const t = setInterval(() => { i = (i + 1) % steps.length; line.textContent = steps[i]; }, 700);
  view.result = async (ok, text) => { clearInterval(t); view.classList.add(ok ? 'is-ok' : 'is-bad'); line.textContent = text; await wait(ok ? 900 : 1100); };
  return view;
}

async function welcomeView(stage, portrait) {
  const ring = $('div', { class: 'cc-holo' }, $('span', { class: 'cc-holo-r1', 'aria-hidden': 'true' }), $('span', { class: 'cc-holo-r2', 'aria-hidden': 'true' }));
  const name = $('h1', { class: 'cc-sf-h cc-type', text: '' });
  const next = $('button', { class: 'cc-sf-btn', type: 'button', onclick: () => cipherView(stage) }, 'Continue');
  stage.replaceChildren(frame('is-welcome', hud('Identity confirmed'), ring, name, $('p', { class: 'cc-sf-sub', text: 'NYOTLY Command Centre. One final check before systems come online.' }), next));
  if (portrait) {
    try {
      const r = await fetch('/api/admin/portrait', { headers: { 'X-CC-Pass': pass } });
      if (r.ok) ring.prepend($('img', { src: URL.createObjectURL(await r.blob()), alt: 'AJ', width: '180', height: '180' }));
    } catch {}
  }
  if (!ring.querySelector('img')) ring.prepend($('img', { src: '/icon-192.png', alt: '', width: '120', height: '120', class: 'is-mark' }));
  const words = Array.from('Welcome back, AJ 🫶');                          // by character, so the emoji is never split
  if (reduce) name.textContent = words.join(''); else for (let i = 1; i <= words.length; i++) { name.textContent = words.slice(0, i).join(''); await wait(45); }
  next.focus({ preventScroll: true });
}

function cipherView(stage, msg) {
  const login = $('input', { id: 'cc-login', name: 'username', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', required: true, maxlength: '32' });
  const pw = $('input', { id: 'cc-pass', name: 'password', type: 'password', autocomplete: 'current-password', required: true, maxlength: '128' });
  const st = status(); st.textContent = msg || '';
  const btn = $('button', { class: 'cc-sf-btn', type: 'submit' }, 'Engage');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); busy(btn, true, 'Decrypting…'); st.textContent = '';
    try {
      const r = await fetch('/api/admin/signin', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ login: login.value.trim(), password: pw.value, pass }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.error || 'Could not sign in. Please try again.');
      pw.value = '';
      saveSession(fromTokens(j, { signed_at: Date.now() / 1000 }));
      if (!j.pin) return pinCreateView(stage, () => afterFirstStep(stage, 'password'));
      await launch(stage);
      await afterFirstStep(stage, 'password');
    } catch (err) { st.textContent = err.message; busy(btn, false, 'Engage'); }
  } }, field('cc-login', 'Callsign', login), field('cc-pass', 'Access cipher', pw), btn, st,
    $('button', { type: 'button', class: 'cc-link', onclick: () => signinView(stage) }, 'Start again from the access code'));
  stage.replaceChildren(frame('is-cipher', hud(pass ? 'Access code verified' : 'Secure channel open'), $('h1', { class: 'cc-sf-h', text: 'Final verification' }), $('p', { class: 'cc-sf-sub', text: 'Your callsign and access cipher.' }), form));
  login.focus();
}

/* choose (or reset) the access code — after signing in */
function pinCreateView(stage, then) {
  const p1 = $('input', { id: 'cc-np1', type: 'password', inputmode: 'numeric', autocomplete: 'off', maxlength: '4', required: true, class: 'cc-code' });
  const p2 = $('input', { id: 'cc-np2', type: 'password', inputmode: 'numeric', autocomplete: 'off', maxlength: '4', required: true, class: 'cc-code' });
  [p1, p2].forEach(i => i.addEventListener('input', () => { i.value = i.value.replace(/\D/g, '').slice(0, 4); }));
  const st = status(), btn = $('button', { class: 'cc-sf-btn', type: 'submit' }, 'Save access code');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); st.textContent = '';
    if (!/^\d{4}$/.test(p1.value)) { st.textContent = 'Use exactly 4 digits.'; return; }
    if (p1.value !== p2.value) { st.textContent = 'The two codes don’t match.'; return; }
    busy(btn, true, 'Saving…');
    try {
      const r = await fetch('/api/admin/pin/set', { method: 'POST', headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${session.access_token}` }, body: JSON.stringify({ pin: p1.value }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.error || 'Could not save. Please try again.');
      p1.value = p2.value = '';
      await launch(stage); then();
    } catch (err) { st.textContent = err.message; busy(btn, false, 'Save access code'); }
  } }, field('cc-np1', 'New access code (4 digits)', p1, 'You’ll enter this first, every time you open the Command Centre.'), field('cc-np2', 'Repeat access code', p2), btn, st);
  stage.replaceChildren(frame('is-cipher', hud('Set up'), $('h1', { class: 'cc-sf-h', text: 'Create your access code' }), form));
  p1.focus();
}

async function launch(stage) {
  stage.replaceChildren(frame('is-launch', $('div', { class: 'cc-warp', 'aria-hidden': 'true' }, Array.from({ length: 24 }, (_, i) => $('i', { style: `--a:${i * 15}deg;--d:${(i % 5) * 60}ms` }))),
    $('p', { class: 'cc-sf-hud is-big', role: 'status', text: 'Systems online' })));
  await wait(1300);
}

/* ── backup · email link ── */
function emailView(stage) {
  const email = $('input', { id: 'cc-email', type: 'email', autocomplete: 'email', required: true });
  const st = status(), btn = $('button', { class: 'cc-btn cc-btn-gold cc-btn-block', type: 'submit' }, 'Email me a sign-in link');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); busy(btn, true, 'Sending…');
    try {
      await api(`/auth/v1/otp?redirect_to=${encodeURIComponent(location.origin + '/admin')}`, { method: 'POST', body: JSON.stringify({ email: email.value.trim(), create_user: false }) });
      st.textContent = 'If this email belongs to a NYOTLY admin, a sign-in link is on its way. Open it on this device.';
    } catch (err) { st.textContent = /rate|seconds/i.test(err.message) ? 'Too many sign-in emails. Please wait a few minutes and try again.' : 'Could not send the link. Please try again.'; }
    busy(btn, false, 'Email me a sign-in link');
  } }, field('cc-email', 'Admin email', email), btn, st, $('button', { type: 'button', class: 'cc-link', onclick: () => signinView(stage) }, 'Back to the access code'));
  show(stage, card('Email sign-in link', 'For your first sign-in, or if you have forgotten your password.', form));
}

/* ── after the first step: code, or first-time set-up ── */
export async function afterFirstStep(stage, method) {
  const user = await api('/auth/v1/user');
  const me = (await rest(`admin_users?select=role,login_id&user_id=eq.${user.id}`))?.[0];
  if (!me) { saveSession(null); return signinView(stage, 'This account is not a NYOTLY admin.'); }
  const factor = (user.factors || []).find(f => f.factor_type === 'totp' && f.status === 'verified');
  if (factor) return codeView(stage, factor, method);
  if (method === 'password') { await rpc('record_admin_signin', { p_method: method }).catch(() => {}); return done(); }
  return passwordView(stage, me);                                            // arrived by email link: set or reset the password
}

const codeInput = id => $('input', { id, inputmode: 'numeric', autocomplete: 'one-time-code', pattern: '[0-9]{6}', maxlength: '6', required: true, class: 'cc-code', placeholder: '••••••' });
async function verify(factorId, code) {
  const ch = await api(`/auth/v1/factors/${factorId}/challenge`, { method: 'POST', body: '{}' });
  const t = await api(`/auth/v1/factors/${factorId}/verify`, { method: 'POST', body: JSON.stringify({ challenge_id: ch.id, code }) });
  saveSession(fromTokens(t, { signed_at: session.signed_at }));
}
const codeError = err => /invalid|code|expired/i.test(err.message) ? 'That code didn’t match. Codes change every 30 seconds — enter the newest one.' : err.message;

/* ── 2 · authenticator code ── */
function codeView(stage, factor, method) {
  const code = codeInput('cc-code'), st = status(), btn = $('button', { class: 'cc-btn cc-btn-gold cc-btn-block', type: 'submit' }, 'Verify and enter');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); busy(btn, true, 'Verifying…'); st.textContent = '';
    try { await verify(factor.id, code.value.trim()); await rpc('record_admin_signin', { p_method: method }).catch(() => {}); done(); }
    catch (err) { st.textContent = codeError(err); code.value = ''; code.focus(); busy(btn, false, 'Verify and enter'); }
  } }, field('cc-code', '6-digit code', code, 'Open your authenticator app and enter the code shown for NYOTLY.'), btn, st,
    $('button', { type: 'button', class: 'cc-link', onclick: () => { saveSession(null); signinView(stage); } }, 'Cancel'));
  code.addEventListener('input', () => { code.value = code.value.replace(/\D/g, '').slice(0, 6); if (code.value.length === 6) form.requestSubmit(); });
  show(stage, card('One more step', 'Two-step sign-in keeps the Command Centre yours alone.', form));
}

/* ── first time · authenticator + login ID + password ── */
async function setupView(stage, user, me) {
  for (const f of (user.factors || []).filter(f => f.status !== 'verified')) await api(`/auth/v1/factors/${f.id}`, { method: 'DELETE' }).catch(() => {});
  let en;
  try { en = await api('/auth/v1/factors', { method: 'POST', body: JSON.stringify({ factor_type: 'totp', friendly_name: `NYOTLY admin ${new Date().toISOString().slice(0, 16)}`, issuer: 'NYOTLY' }) }); }
  catch (err) { return show(stage, card('Set-up could not start', err.message, $('button', { class: 'cc-btn cc-btn-gold', onclick: () => location.reload() }, 'Try again'))); }
  const secret = (en.totp?.secret || '').replace(/(.{4})/g, '$1 ').trim();
  const code = codeInput('cc-setup-code'), st = status(), btn = $('button', { class: 'cc-btn cc-btn-gold cc-btn-block', type: 'submit' }, 'Confirm code');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); busy(btn, true, 'Confirming…'); st.textContent = '';
    try { await verify(en.id, code.value.trim()); passwordView(stage, me); }
    catch (err) { st.textContent = codeError(err); code.value = ''; busy(btn, false, 'Confirm code'); }
  } },
    $('ol', { class: 'cc-steps' },
      $('li', {}, 'Install an authenticator app on your phone (Google Authenticator or Microsoft Authenticator).'),
      $('li', {}, 'In the app, add an account and scan this code.'),
      $('li', {}, 'Type the 6-digit code the app shows.')),
    $('figure', { class: 'cc-qr' }, $('img', { src: en.totp?.qr_code, alt: 'QR code for your authenticator app', width: '200', height: '200' }),
      $('figcaption', {}, 'Can’t scan? Enter this key in the app: ', $('code', { text: secret }))),
    field('cc-setup-code', '6-digit code', code), btn, st);
  code.addEventListener('input', () => { code.value = code.value.replace(/\D/g, '').slice(0, 6); });
  show(stage, card('Secure your Command Centre', `Signed in as ${user.email}. Step 1 of 2: connect your authenticator app.`, form));
}

function passwordView(stage, me) {
  const login = $('input', { id: 'cc-new-login', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', required: true, maxlength: '32', value: me.login_id || '' });
  const p1 = $('input', { id: 'cc-new-pass', type: 'password', autocomplete: 'new-password', required: true, minlength: '10', maxlength: '128' });
  const p2 = $('input', { id: 'cc-new-pass2', type: 'password', autocomplete: 'new-password', required: true, minlength: '10', maxlength: '128' });
  const st = status(), btn = $('button', { class: 'cc-btn cc-btn-gold cc-btn-block', type: 'submit' }, 'Save and enter');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); st.textContent = '';
    if (p1.value.length < 10) { st.textContent = 'Use at least 10 characters.'; return; }
    if (p1.value !== p2.value) { st.textContent = 'The two passwords don’t match.'; return; }
    busy(btn, true, 'Saving…');
    try {
      await rpc('set_my_login_id', { p_login: login.value });
      await api('/auth/v1/user', { method: 'PUT', body: JSON.stringify({ password: p1.value }) });
      p1.value = p2.value = '';
      await rpc('record_admin_signin', { p_method: 'setup' }).catch(() => {});
      pinCreateView(stage, () => done('Saved. Next time: access code, then callsign and access cipher.'));
    } catch (err) { st.textContent = err.message; busy(btn, false, 'Save and enter'); }
  } }, field('cc-new-login', 'Callsign', login, '3–32 characters: letters, numbers, dot, dash or underscore. Not case-sensitive.'),
    field('cc-new-pass', 'New access cipher', p1, 'At least 10 characters. Use one you don’t use anywhere else.'), field('cc-new-pass2', 'Repeat access cipher', p2), btn, st);
  show(stage, card('Choose your sign-in', 'Set your callsign and a new access cipher.', form));
}
