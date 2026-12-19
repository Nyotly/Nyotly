import { Motion } from '/motion/motion.js';
// NYOTLY Invitation Engine — EnvelopeExperience (full-screen, four-flap).
// Sequence: seal releases → golden glow → top flap opens → card rises →
// light floods the screen → invitation revealed. Timing comes from template config.
import { h } from './render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const soundPref = {
  get() { try { return localStorage.getItem('nyotly-sound') === 'on'; } catch { return false; } },
  set(v) { try { localStorage.setItem('nyotly-sound', v ? 'on' : 'off'); } catch {} }
};

function playOpenSound(ctxRef) {
  try {
    ctxRef.ctx ||= new (window.AudioContext || window.webkitAudioContext)();
    const c = ctxRef.ctx, t = c.currentTime;
    const o = c.createOscillator(), g = c.createGain();
    o.type = 'triangle'; o.frequency.setValueAtTime(480, t); o.frequency.exponentialRampToValueAtTime(160, t + .14);
    g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.05, t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + .18);
    o.connect(g).connect(c.destination); o.start(t); o.stop(t + .2);
    const len = Math.floor(c.sampleRate * .9), buf = c.createBuffer(1, len, c.sampleRate), d = buf.getChannelData(0);
    for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / len);
    const n = c.createBufferSource(), f = c.createBiquadFilter(), ng = c.createGain();
    n.buffer = buf; f.type = 'bandpass'; f.frequency.value = 2200; f.Q.value = .6;
    ng.gain.setValueAtTime(.0001, t + .3); ng.gain.exponentialRampToValueAtTime(.04, t + .5); ng.gain.exponentialRampToValueAtTime(.0001, t + 1.2);
    n.connect(f).connect(ng).connect(c.destination); n.start(t + .3);
    // soft chime for the light
    [880, 1320].forEach((fr, k) => { const oc = c.createOscillator(), gc = c.createGain(); oc.type = 'sine'; oc.frequency.value = fr;
      gc.gain.setValueAtTime(.0001, t + 1.3 + k * .08); gc.gain.exponentialRampToValueAtTime(.02, t + 1.36 + k * .08); gc.gain.exponentialRampToValueAtTime(.0001, t + 2.6);
      oc.connect(gc).connect(c.destination); oc.start(t + 1.3 + k * .08); oc.stop(t + 2.7); });
  } catch {}
}

const edges = `<svg class="env-edges" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
  <path d="M0 0 L52 50 L0 100 M100 0 L48 50 L100 100 M0 100 L50 46 L100 100" fill="none" stroke="currentColor" stroke-width="1" vector-effect="non-scaling-stroke"/>
  <rect x=".8" y=".5" width="98.4" height="99" fill="none" stroke="currentColor" stroke-width=".6" vector-effect="non-scaling-stroke" opacity=".6"/></svg>`;
const topEdges = `<svg class="env-edges" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">
  <path d="M0 0 L50 100 L100 0" fill="none" stroke="currentColor" stroke-width="1.2" vector-effect="non-scaling-stroke"/></svg>`;
const florals = `<svg class="env-florals" viewBox="0 0 400 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <defs><linearGradient id="fg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6D98B"/><stop offset=".5" stop-color="#B78A42"/><stop offset="1" stop-color="#7A5520"/></linearGradient>
  <g id="fl"><circle r="22" fill="none" stroke="url(#fg)" stroke-width="3"/><path d="M0-22c10 8 10 26 0 32-10-6-10-24 0-32zM-20 6c12-2 24 8 22 18-12 2-22-6-22-18zM20 6c-12-2-24 8-22 18 12 2 22-6 22-18z" fill="url(#fg)" opacity=".85"/>
  <path d="M-30 30c-20 10-40 6-52-6M30 30c20 10 40 6 52-6M-8 -30c-6-18 2-32 16-40" fill="none" stroke="url(#fg)" stroke-width="2.4" stroke-linecap="round"/>
  <path d="M-62 26c-8-10-4-20 6-22 2 10-1 18-6 22zM62 26c8-10 4-20-6-22-2 10 1 18 6 22z" fill="url(#fg)"/></g></defs>
  <g opacity=".95"><use href="#fl" transform="translate(70 230) scale(1.3)"/><use href="#fl" transform="translate(40 470) scale(.9) rotate(-20)"/><use href="#fl" transform="translate(95 650) scale(1.1) rotate(15)"/>
  <use href="#fl" transform="translate(330 250) scale(1.2) rotate(10)"/><use href="#fl" transform="translate(360 480) scale(.95) rotate(25)"/><use href="#fl" transform="translate(305 660) scale(1.15) rotate(-12)"/>
  <use href="#fl" transform="translate(200 740) scale(1)"/></g></svg>`;

function wants3d() {
  const mode = new URLSearchParams(location.search).get('mode');
  if (mode === 'lite') return false;
  if (mode === '3d') return true;
  if (reduce() || navigator.connection?.saveData) return false;
  if ((navigator.deviceMemory || 8) < 4 || (navigator.hardwareConcurrency || 8) < 4) return false;
  try { return !!document.createElement('canvas').getContext('webgl2'); } catch { return false; }
}
const afterLoad = () => new Promise(r => {
  const go = () => (window.requestIdleCallback || setTimeout)(r, { timeout: 600 });
  document.readyState === 'complete' ? go() : addEventListener('load', go, { once: true });
});

/**
 * Mount the envelope over the page. Resolves when the invitation is revealed.
 * opts: { config, names: [a, b], dateText }
 */
export function mountEnvelope(opts) {
  const { config } = opts;
  const env = config.envelope;
  const mobile = innerWidth < 700;
  const k = mobile ? env.mobileScale || 1 : 1;
  const T = Object.fromEntries(Object.entries(env.timing).map(([n, v]) => [n, Math.round(v * k)]));
  const music = opts.music && opts.music.enabled ? opts.music : null;
  const audio = { on: music ? music.wanted : soundPref.get(), ctx: null };
  const label = () => music ? (audio.on ? '♪ Music on' : '♪ Music off') : (audio.on ? '♪ Sound on' : '♪ Sound off');

  const tpl = document.createElement('template');
  const stat = m => { tpl.innerHTML = m; return tpl.content.firstElementChild.cloneNode(true); }; // static markup only

  const seal = h('button', { type: 'button', class: 'env-seal', 'aria-label': 'Open the invitation' },
    h('img', { src: env.seal, alt: '', width: '240', height: '240', decoding: 'async', fetchpriority: 'high' }), h('span', { class: 'env-seal-shine', 'aria-hidden': 'true' }));
  const soundBtn = h('button', { type: 'button', class: 'env-ctrl env-sound', 'aria-pressed': String(audio.on), 'aria-label': music ? 'Play music when opening' : 'Opening sound' }, label());
  const skip = h('button', { type: 'button', class: 'env-ctrl env-skip' }, 'Skip');

  const card = h('div', { class: 'env-card', 'aria-hidden': 'true' },
    h('span', { class: 'env-card-k', text: env.kicker || (opts.config?.occasion === 'wedding' || !opts.config?.occasion ? 'The wedding of' : 'You are invited to') }),
    h('span', { class: 'env-card-n', text: opts.names.filter(Boolean).join(' & ') }),
    h('span', { class: 'env-card-d', text: opts.dateText || '' }));

  const overlay = h('div', { class: 'env', role: 'dialog', 'aria-modal': 'true', 'aria-label': opts.config?.occasion === 'wedding' || !opts.config?.occasion ? 'Wedding invitation envelope' : 'Invitation envelope', 'data-stage': 'idle' },
    h('div', { class: 'env-inside', 'aria-hidden': 'true' }, h('div', { class: 'env-glow' })),
    card,
    h('div', { class: 'env-shadow-wrap env-sides', 'aria-hidden': 'true' },
      h('div', { class: 'env-flap env-left' }), h('div', { class: 'env-flap env-right' })),
    h('div', { class: 'env-shadow-wrap env-bottom-wrap', 'aria-hidden': 'true' }, h('div', { class: 'env-flap env-bottom' })),
    stat(florals),
    stat(edges),
    h('div', { class: 'env-shadow-wrap env-top-wrap', 'aria-hidden': 'true' }, h('div', { class: 'env-flap env-top' }, h('div', { class: 'env-top-back' })), stat(topEdges)),
    h('div', { class: 'env-rays', 'aria-hidden': 'true' }),
    seal,
    h('p', { class: 'env-prompt' }, h('span', { class: 'env-pulse', 'aria-hidden': 'true' }), env.prompt),
    h('div', { class: 'env-flash', 'aria-hidden': 'true' }),
    h('div', { class: 'env-ctrls' }, soundBtn, skip));

  for (const [n, v] of Object.entries(T)) overlay.style.setProperty(`--t-${n}`, v + 'ms');
  document.documentElement.classList.add('env-lock');
  document.body.append(overlay);
  requestAnimationFrame(() => seal.focus({ preventScroll: true }));

  soundBtn.addEventListener('click', () => {
    audio.on = !audio.on;
    if (music) music.setWanted(audio.on); else soundPref.set(audio.on);
    soundBtn.setAttribute('aria-pressed', String(audio.on));
    soundBtn.textContent = label();
    if (audio.on) { try { (audio.ctx ||= new (window.AudioContext || window.webkitAudioContext)()).resume(); } catch {} }
  });

  // Optional real-time 3D version (templates opt in with envelope.render3d). The CSS envelope above
  // is shown immediately and stays as the fallback; the 3D scene fades in only when ready.
  let api3d = null, gone = false;
  if (env.render3d && wants3d()) {
    const host = h('div', { class: 'env-3d', 'aria-hidden': 'true' });
    overlay.prepend(host);
    afterLoad().then(() => import('/js/dist/invite3d.js')).then(m => m.createInvite3D(host, {
      lite: mobile || matchMedia('(pointer: coarse)').matches, seal: env.seal, debugCapture: new URLSearchParams(location.search).has('capture'), timing: T, pointerTarget: overlay,
      names: opts.names.filter(Boolean).join(' & '), dateText: opts.dateText || '',
      sealRadius: () => { const r = seal.getBoundingClientRect(); return (r.width / 2) / innerHeight * 2; },
      sealY: () => { const r = seal.getBoundingClientRect(); return 1 - 2 * (r.top + r.height / 2) / innerHeight; }
    })).then(api => {
      if (gone || overlay.dataset.stage !== 'idle') { api.destroy(); return; }
      api3d = api; overlay.classList.add('is-3d');
    }).catch(() => { /* keep the CSS envelope */ });
  }

  return new Promise(resolve => {
    let started = false, timers = [];
    const at = (ms, fn) => timers.push(setTimeout(fn, ms));
    const stage = n => { overlay.dataset.stage = n; overlay.classList.add('s-' + n); };
    const finish = (fast) => {
      timers.forEach(clearTimeout); timers = [];
      stage('done');
      overlay.style.setProperty('--t-fade', (fast ? 220 : T.fade) + 'ms');
      document.documentElement.classList.remove('env-lock');
      setTimeout(() => { gone = true; api3d?.destroy(); overlay.remove(); resolve(); }, fast ? 240 : T.fade + 40);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                       // same user gesture → allowed by every browser
      skip.textContent = 'Skip';
      if (reduce()) { finish(true); return; }
      if (audio.on) playOpenSound(audio);
      { const r = seal.getBoundingClientRect(); Motion.burst(r.left + r.width / 2, r.top + r.height / 2, { count: 46 }); }   // gold dust as the seal breaks
      if (api3d) { stage('seal'); api3d.open().then(() => finish(false)); return; }
      let t = 0;
      stage('seal');
      at(t += T.seal, () => { stage('glow'); });
      at(t += T.glow * .6, () => { stage('flap'); });
      at(t += T.flap, () => { stage('card'); });
      at(t += T.card, () => { stage('light'); });
      at(t += T.light, () => finish(false));
    };
    seal.addEventListener('click', open);
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.env-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
