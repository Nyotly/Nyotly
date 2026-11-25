// NYOTLY Invitation Engine — “Door” opening (reusable by any template).
// Guest turns a key (drag up into the lock, tap, Enter/Space) → key turns → doors swing open →
// camera pushes through the doorway into the first scene. Music starts inside that same gesture.
import { h } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const KEY_SVG = `<svg viewBox="0 0 60 200" aria-hidden="true"><defs><linearGradient id="kg" x1="0" x2="1"><stop offset="0" stop-color="#8A6224"/><stop offset=".45" stop-color="#F6DC98"/><stop offset="1" stop-color="#9C6E2A"/></linearGradient></defs>
<path d="M30 6a20 20 0 1 0 .1 0zM30 16a10 10 0 1 1-.1 0z" fill="url(#kg)" fill-rule="evenodd"/><circle cx="12" cy="20" r="6" fill="url(#kg)"/><circle cx="48" cy="20" r="6" fill="url(#kg)"/>
<rect x="26" y="44" width="8" height="120" rx="3" fill="url(#kg)"/><path d="M34 140h14v8H34zM34 154h10v8H34z" fill="url(#kg)"/><rect x="22" y="44" width="16" height="8" rx="2" fill="#B78A42"/></svg>`;
const TASSEL_SVG = `<svg viewBox="0 0 40 140" aria-hidden="true"><path d="M20 0v40" stroke="#B3263E" stroke-width="5"/><circle cx="20" cy="44" r="8" fill="#C99A48"/>
<path d="M12 50h16l6 80H6z" fill="#B3263E"/><path d="M12 50l-6 80M28 50l6 80M20 50v82M16 50l-5 80M24 50l5 80" stroke="#7A1426" stroke-width="1.5"/><rect x="10" y="54" width="20" height="6" fill="#E9C46A"/></svg>`;

/**
 * opts: { config, music, names: [a, b], dateText }
 * config.opening: { frame, left, right, doorway: [x%, y%, w%, h%] within frame, view: [layer names], prompt, wall }
 */
export function mountDoor(opts) {
  const { config, music } = opts;
  const o = config.opening;
  const base = `/engine/templates/${config.id}/assets/`;
  const pic = (n, cls) => h('img', { class: cls, src: `${base}${n}-m.webp`, srcset: `${base}${n}-m.webp 1000w, ${base}${n}.webp 2400w`, sizes: '100vw', alt: '', decoding: 'async', fetchpriority: 'high' });
  const [dx, dy, dw, dh] = o.doorway;

  const key = h('button', { type: 'button', class: 'dr-key', 'aria-label': 'Turn the key to open the invitation' });
  key.innerHTML = KEY_SVG + `<span class="dr-tassel">${TASSEL_SVG}</span>`; // static, trusted markup
  const soundBtn = h('button', { type: 'button', class: 'env-ctrl env-sound', 'aria-pressed': String(!!music?.wanted) }, music?.enabled ? (music.wanted ? '♪ Music on' : '♪ Music off') : '');
  if (!music?.enabled) soundBtn.hidden = true;
  const skip = h('button', { type: 'button', class: 'env-ctrl env-skip' }, 'Skip');
  const stage = h('div', { class: 'dr-stage' },
    h('div', { class: 'dr-doorway', style: `left:${dx}%;top:${dy}%;width:${dw}%;height:${dh}%` },
      h('div', { class: 'dr-view' }, (o.view || []).map(n => pic(n, 'dr-view-layer'))),
      h('div', { class: 'dr-light' }),
      h('div', { class: 'dr-leaf dr-left' }, pic(o.left, '')), h('div', { class: 'dr-leaf dr-right' }, pic(o.right, '')),
      h('div', { class: 'dr-lock' }, h('span', { class: 'dr-plate' }), key)),
    pic(o.frame, 'dr-frame'));
  const overlay = h('div', { class: 'env dr', role: 'dialog', 'aria-modal': 'true', 'aria-label': 'Invitation door', 'data-stage': 'idle' },
    h('div', { class: 'dr-wall', style: o.wall ? `--wall:${o.wall}` : null }),
    h('p', { class: 'dr-over' }, h('span', { text: o.kicker || 'You are invited' }), h('b', { text: `${opts.names[0][0] || ''} & ${opts.names[1][0] || ''}` })),
    stage,
    h('p', { class: 'dr-prompt' }, h('span', { class: 'env-pulse', 'aria-hidden': 'true' }), o.prompt || 'Turn the key to enter', h('small', { text: 'or simply tap' })),
    h('div', { class: 'env-ctrls' }, soundBtn, skip));

  document.documentElement.classList.add('env-lock');
  document.body.append(overlay);
  requestAnimationFrame(() => key.focus({ preventScroll: true }));
  soundBtn.addEventListener('click', e => { e.stopPropagation(); const on = !music.wanted; music.setWanted(on); soundBtn.setAttribute('aria-pressed', String(on)); soundBtn.textContent = on ? '♪ Music on' : '♪ Music off'; });

  return new Promise(resolve => {
    let started = false;
    const set = s => { overlay.dataset.stage = s; overlay.classList.add('s-' + s); };
    const finish = fast => {
      set('done'); document.documentElement.classList.remove('env-lock');
      setTimeout(() => { overlay.remove(); resolve(); }, fast ? 250 : 900);
    };
    const open = () => {
      if (started) return; started = true;
      music?.start();                                   // same user gesture
      if (reduce()) return finish(true);
      set('insert');                                    // key slides into the lock
      setTimeout(() => set('turn'), 420);               // key turns
      setTimeout(() => set('open'), 900);               // doors swing, light spills out
      setTimeout(() => set('push'), 1500);              // camera moves through the doorway
      setTimeout(() => finish(false), 2500);
    };
    // drag the key up into the lock, or tap/click/Enter/Space
    let y0 = null;
    key.addEventListener('pointerdown', e => { y0 = e.clientY; key.setPointerCapture?.(e.pointerId); });
    key.addEventListener('pointermove', e => { if (y0 == null || started) return; const dy2 = Math.max(-60, Math.min(0, e.clientY - y0)); key.style.setProperty('--drag', `${dy2}px`); if (dy2 <= -40) open(); });
    key.addEventListener('pointerup', () => { y0 = null; key.style.removeProperty('--drag'); });
    key.addEventListener('click', open);
    overlay.addEventListener('click', e => { if (!started && !e.target.closest('.env-ctrls')) open(); });
    skip.addEventListener('click', e => { e.stopPropagation(); if (!started) music?.start(); started = true; finish(true); });
    overlay.addEventListener('keydown', e => { if (e.key === 'Escape') { started = true; finish(true); } });
  });
}
