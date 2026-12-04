// Command Centre sign-in (owner's choice, Dec 2026: no authenticator for now).
//   Usual way:  login ID + password.
//   First time or forgotten password: email sign-in link → choose login ID + password.
//   If an authenticator is linked later, its 6-digit code is asked after the first step (codeView / setupView kept for that).
// The password goes only to our server (/api/admin/signin) and on to Supabase Auth, where it is stored as a one-way hash.
import { $, api, rest, rpc, saveSession, fromTokens, session } from './core.js';

const seal = () => $('div', { class: 'cc-auth-seal', 'aria-hidden': 'true' }, $('img', { src: '/icon-192.png', alt: '', width: '56', height: '56' }));
const card = (title, sub, ...kids) => $('div', { class: 'cc-auth-card' }, seal(), $('p', { class: 'cc-eyebrow', text: 'NYOTLY Command Centre' }), $('h1', { class: 'cc-auth-h', text: title }), sub ? $('p', { class: 'cc-auth-sub', text: sub }) : null, ...kids);
const field = (id, label, input, hint) => $('div', { class: 'cc-field' }, $('label', { for: id, text: label }), input, hint ? $('small', { class: 'cc-hint', text: hint }) : null);
const status = () => $('p', { class: 'cc-auth-msg', role: 'status', 'aria-live': 'polite' });
const busy = (btn, on, text) => { btn.disabled = on; if (text) btn.textContent = text; };
const show = (stage, el) => { stage.replaceChildren(el); el.querySelector('input')?.focus(); };

let done = () => {};
export function startAuth(stage, onDone, msg) { done = onDone; signinView(stage, msg); }
export const onAuthDone = fn => { done = fn; };

/* ── 1 · login ID + password ── */
export function signinView(stage, msg) {
  const login = $('input', { id: 'cc-login', name: 'username', autocomplete: 'username', autocapitalize: 'none', spellcheck: 'false', required: true, maxlength: '32' });
  const pass = $('input', { id: 'cc-pass', name: 'password', type: 'password', autocomplete: 'current-password', required: true, maxlength: '128' });
  const st = status(); st.textContent = msg || '';
  const btn = $('button', { class: 'cc-btn cc-btn-gold cc-btn-block', type: 'submit' }, 'Continue');
  const form = $('form', { class: 'cc-auth-form', onsubmit: async e => {
    e.preventDefault(); busy(btn, true, 'Checking…'); st.textContent = '';
    try {
      const r = await fetch('/api/admin/signin', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ login: login.value.trim(), password: pass.value }) });
      const j = await r.json().catch(() => ({}));
      if (!r.ok) throw new Error(j.error || 'Could not sign in. Please try again.');
      pass.value = '';
      saveSession(fromTokens(j, { signed_at: Date.now() / 1000 }));
      await afterFirstStep(stage, 'password');
    } catch (err) { st.textContent = err.message; busy(btn, false, 'Continue'); }
  } }, field('cc-login', 'Login ID', login), field('cc-pass', 'Password', pass), btn, st,
    $('button', { type: 'button', class: 'cc-link', onclick: () => emailView(stage) }, 'First time here, or forgot your password? Use an email sign-in link'));
  show(stage, card('Welcome back', 'Sign in to see how NYOTLY is doing.', form));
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
  } }, field('cc-email', 'Admin email', email), btn, st, $('button', { type: 'button', class: 'cc-link', onclick: () => signinView(stage) }, 'Back to login ID and password'));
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
      done('Saved. Next time, sign in with your login ID and password.');
    } catch (err) { st.textContent = err.message; busy(btn, false, 'Save and enter'); }
  } }, field('cc-new-login', 'Login ID', login, '3–32 characters: letters, numbers, dot, dash or underscore. Not case-sensitive.'),
    field('cc-new-pass', 'New password', p1, 'At least 10 characters. Use one you don’t use anywhere else.'), field('cc-new-pass2', 'Repeat password', p2), btn, st);
  show(stage, card('Choose your sign-in', 'Set your login ID and a new password.', form));
}
