// NYOTLY Invitation Engine — background music (standard feature for every template).
// • Never autoplays: playback starts only inside the guest's tap on the seal/opening element.
// • Gentle default volume with a fade-in; visible pause/resume and mute controls.
// • Remembers the guest's choice; pauses when the tab is hidden; degrades gracefully if blocked.
import { tracks, trackFiles, resolveTrack, youtubeId, allowsYouTubeSong } from './music/library.js';

const PREF = 'nyotly-music';
const pref = {
  get(optIn) { try { const v = localStorage.getItem(PREF); return optIn ? v === 'on' : v !== 'off'; } catch { return !optIn; } },   // optIn: silent until the guest asks for music
  set(on) { try { localStorage.setItem(PREF, on ? 'on' : 'off'); } catch {} }
};
const saveData = () => !!navigator.connection?.saveData;

export function createMusic(config, content) {
  const enabled = content?.music?.enabled !== false && config.music?.enabled !== false;
  // The owner's own song from YouTube: never played by NYOTLY's audio, only in YouTube's own visible player when a guest taps it.
  const yt = content?.music?.track === 'youtube' && allowsYouTubeSong(config.id) ? youtubeId(content.music.youtube) : '';
  if (enabled && yt) {   // enabled:false keeps every opening's own music toggle hidden; the song button appears after opening
    const noop = () => {};
    return { enabled: false, state: 'idle', muted: false, wanted: false, title: 'Our song', trackId: 'youtube', youtube: yt,
      prepare: noop, start: noop, pause: noop, resume: noop, toggleMute: noop, setWanted: noop, on() { return noop; } };
  }
  const id = resolveTrack(config, content);
  const files = trackFiles(id);
  const volume = Math.min(1, Math.max(0, config.music?.volume ?? .35));
  const fadeIn = (config.music?.fadeInMs ?? 2500) / 1000;
  const listeners = new Set();
  let audio = null, ctx = null, gain = null, state = 'idle', wanted = pref.get(config.music?.optIn), muted = false, autoPaused = false;

  const emit = () => listeners.forEach(fn => fn(api));
  const set = s => { state = s; emit(); };

  function element() {
    if (audio) return audio;
    audio = new Audio();
    const a = document.createElement('audio');
    audio.src = a.canPlayType('audio/webm; codecs="opus"') ? files.webm : files.m4a;
    audio.loop = true; audio.preload = saveData() ? 'none' : 'auto';
    audio.setAttribute('playsinline', ''); audio.crossOrigin = 'anonymous';
    audio.addEventListener('playing', () => set('playing'));
    audio.addEventListener('pause', () => { if (state === 'playing') set(autoPaused ? 'hidden' : 'paused'); });
    audio.addEventListener('error', () => set('error'));
    return audio;
  }
  function graph() {
    if (ctx) return;
    try {
      ctx = new (window.AudioContext || window.webkitAudioContext)();
      gain = ctx.createGain(); gain.gain.value = 0;
      ctx.createMediaElementSource(element()).connect(gain).connect(ctx.destination);
    } catch { ctx = null; gain = null; }   // fall back to element volume
  }
  function fadeTo(v, secs) {
    if (gain && ctx) { const t = ctx.currentTime; gain.gain.cancelScheduledValues(t); gain.gain.setValueAtTime(gain.gain.value, t); gain.gain.linearRampToValueAtTime(v, t + secs); }
    else if (audio) audio.volume = v;     // iOS ignores element volume, but Web Audio path above handles it
  }

  /** Warm the cache after the page settles (never plays). */
  function prepare() { if (enabled && wanted && !saveData()) element().load(); }

  /** Must be called synchronously inside a user gesture (tap/click/Enter). */
  function start() {
    if (!enabled || !wanted || state === 'playing') return;
    element(); graph();
    try { ctx?.resume(); } catch {}
    fadeTo(0, 0);
    const p = audio.play();
    if (p && p.catch) p.then(() => fadeTo(muted ? 0 : volume, fadeIn)).catch(() => set('blocked'));
    else fadeTo(muted ? 0 : volume, fadeIn);
  }
  function pause() { if (!audio) return; autoPaused = false; fadeTo(0, .25); setTimeout(() => audio.pause(), 260); set('paused'); }
  function resume() {
    if (!enabled) return;
    wanted = true; pref.set(true);
    element(); graph(); try { ctx?.resume(); } catch {}
    const p = audio.play(); if (p?.catch) p.then(() => fadeTo(muted ? 0 : volume, .8)).catch(() => set('blocked'));
  }
  function toggleMute() { muted = !muted; fadeTo(muted ? 0 : volume, .3); emit(); }
  function setWanted(on) { wanted = on; pref.set(on); if (!on && audio && !audio.paused) pause(); emit(); }

  // Pause while the page is hidden; resume when it returns (only if it was playing).
  document.addEventListener('visibilitychange', () => {
    if (!audio) return;
    if (document.hidden && !audio.paused) { autoPaused = true; audio.pause(); }
    else if (!document.hidden && autoPaused) { autoPaused = false; audio.play().catch(() => set('blocked')); }
  });

  const api = {
    get enabled() { return enabled; }, get state() { return state; }, get muted() { return muted; }, get wanted() { return wanted; },
    title: tracks[id]?.title || 'Music', trackId: id,
    prepare, start, pause, resume, toggleMute, setWanted, on(fn) { listeners.add(fn); return () => listeners.delete(fn); }
  };
  return api;
}

/* ───────── visible controls (shown after the invitation opens) ───────── */
const ICON = {
  play: 'M8 5v14l11-7z', pause: 'M7 5h3.5v14H7zM13.5 5H17v14h-3.5z',
  sound: 'M4 9h4l5-4v14l-5-4H4zM16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11', mute: 'M4 9h4l5-4v14l-5-4H4zM16 9l5 6M21 9l-5 6'
};
const svg = d => { const s = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); s.setAttribute('viewBox', '0 0 24 24'); s.setAttribute('aria-hidden', 'true'); const p = document.createElementNS('http://www.w3.org/2000/svg', 'path'); p.setAttribute('d', d); s.append(p); return s; };

/* The owner's own song: a small "Our song" button; a tap opens YouTube's player (visible, as YouTube requires) and starts it. */
function mountYouTubeSong(id) {
  const bar = document.createElement('div'); bar.className = 'music-ctl music-yt-pill'; bar.dataset.state = 'idle';
  const btn = document.createElement('button'); btn.type = 'button'; btn.className = 'music-yt-open';
  btn.setAttribute('aria-label', 'Play our song (opens a YouTube player)');
  const eq = document.createElement('span'); eq.className = 'music-eq'; eq.setAttribute('aria-hidden', 'true'); eq.innerHTML = '<i></i><i></i><i></i>';
  const label = document.createElement('span'); label.className = 'music-title'; label.textContent = 'Our song';
  const ico = document.createElement('span'); ico.className = 'music-btn'; ico.append(svg(ICON.play));
  btn.append(eq, label, ico); bar.append(btn);
  let panel = null;
  const close = () => { panel?.remove(); panel = null; bar.hidden = false; btn.focus(); };
  btn.addEventListener('click', () => {
    if (panel) return;
    document.dispatchEvent(new CustomEvent('nyotly:video'));   // anything else playing makes way
    panel = document.createElement('div'); panel.className = 'music-yt'; panel.setAttribute('role', 'dialog'); panel.setAttribute('aria-label', 'Our song on YouTube');
    const head = document.createElement('div'); head.className = 'music-yt-head';
    const t = document.createElement('span'); t.textContent = '♪ Our song';
    const x = document.createElement('button'); x.type = 'button'; x.className = 'music-yt-close'; x.setAttribute('aria-label', 'Close the song player'); x.textContent = '✕';
    x.addEventListener('click', close); head.append(t, x);
    const f = document.createElement('iframe');
    f.src = `https://www.youtube-nocookie.com/embed/${encodeURIComponent(id)}?autoplay=1&playsinline=1&rel=0`;
    f.title = 'Our song (YouTube)'; f.allow = 'autoplay; encrypted-media; picture-in-picture'; f.referrerPolicy = 'strict-origin-when-cross-origin';
    f.setAttribute('allowfullscreen', '');
    panel.append(head, f);
    panel.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
    document.body.append(panel); bar.hidden = true; x.focus();
  });
  document.body.append(bar);
  return bar;
}

export function mountMusicControls(music) {
  if (music.youtube) return mountYouTubeSong(music.youtube);
  if (!music.enabled) return null;
  const bar = document.createElement('div'); bar.className = 'music-ctl'; bar.setAttribute('role', 'group'); bar.setAttribute('aria-label', 'Background music');
  const label = document.createElement('span'); label.className = 'music-title';
  const eq = document.createElement('span'); eq.className = 'music-eq'; eq.setAttribute('aria-hidden', 'true'); eq.innerHTML = '<i></i><i></i><i></i>';
  const play = document.createElement('button'); play.type = 'button'; play.className = 'music-btn';
  const mute = document.createElement('button'); mute.type = 'button'; mute.className = 'music-btn';
  bar.append(eq, label, play, mute);
  const sync = () => {
    const playing = music.state === 'playing';
    bar.dataset.state = music.state; bar.classList.toggle('is-muted', music.muted);
    label.textContent = music.state === 'blocked' ? 'Tap ▶ for music' : music.title;
    play.replaceChildren(svg(playing ? ICON.pause : ICON.play));
    play.setAttribute('aria-label', playing ? 'Pause music' : 'Play music');
    mute.replaceChildren(svg(music.muted ? ICON.mute : ICON.sound));
    mute.setAttribute('aria-label', music.muted ? 'Unmute music' : 'Mute music'); mute.setAttribute('aria-pressed', String(music.muted));
    mute.hidden = !playing && !music.muted;
  };
  play.addEventListener('click', () => (music.state === 'playing' ? music.pause() : music.resume()));
  mute.addEventListener('click', () => music.toggleMute());
  music.on(sync); sync();
  // Show the track name briefly, then shrink to two small icon buttons so it never covers the invitation.
  let compactTimer = 0;
  const compactSoon = (ms = 4000) => { clearTimeout(compactTimer); compactTimer = setTimeout(() => { if (music.state !== 'blocked') bar.classList.add('is-compact'); }, ms); };
  music.on(() => { if (music.state === 'blocked') bar.classList.remove('is-compact'); else compactSoon(); });
  bar.addEventListener('focusin', () => { bar.classList.remove('is-compact'); compactSoon(5000); });
  compactSoon();
  document.body.append(bar);
  return bar;
}
