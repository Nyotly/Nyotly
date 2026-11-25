// Prototype loader: decides 3D vs lightweight, lazy-loads the 3D bundle, wires controls.
import './site.js';
const stage = document.getElementById('stage'), badge = document.getElementById('badge');
const openBtn = document.getElementById('open-btn'), after = document.getElementById('after'), replay = document.getElementById('replay');
const hv = document.getElementById('hv');
const mode = new URLSearchParams(location.search).get('mode') || 'auto';
document.querySelectorAll('.lab-modes a').forEach(a => { if (a.getAttribute('href') === `?mode=${mode}`) a.setAttribute('aria-current', 'page'); });

function capability() {
  const reasons = [];
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) reasons.push('reduce motion is on');
  if (navigator.connection?.saveData) reasons.push('data saver is on');
  if ((navigator.deviceMemory || 8) < 4) reasons.push('low memory');
  if ((navigator.hardwareConcurrency || 8) < 4) reasons.push('few CPU cores');
  let gl = false; try { gl = !!document.createElement('canvas').getContext('webgl2'); } catch {}
  if (!gl) reasons.push('no WebGL2');
  return { ok: !reasons.length, reasons, mobile: matchMedia('(pointer: coarse)').matches || innerWidth < 760 };
}

// Lightweight CSS envelope behaviour (same as the homepage hero)
let cssOpen = false;
function openCss() { if (cssOpen) return; cssOpen = true; hv.dataset.state = 'opening'; setTimeout(() => { hv.dataset.state = 'opened'; showAfter(); }, matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 1900); }
function resetCss() { cssOpen = false; hv.classList.add('resetting'); hv.dataset.state = 'idle'; void hv.offsetWidth; hv.classList.remove('resetting'); }
function showAfter() { openBtn.hidden = true; after.hidden = false; }

let api = null;
openBtn.addEventListener('click', () => api ? api.open() : openCss());
document.getElementById('hv-env').addEventListener('click', openCss);
replay.addEventListener('click', () => { after.hidden = true; openBtn.hidden = false; if (api) { api.reset(); setTimeout(() => api.open(), 350); } else { resetCss(); setTimeout(openCss, 300); } });

const cap = capability();
const use3d = mode === '3d' || (mode === 'auto' && cap.ok);
if (!use3d) badge.innerHTML = `Mode: <b>Lightweight (CSS)</b>${mode === 'auto' ? ` · because ${cap.reasons.join(', ')}` : ''}`;
else {
  badge.textContent = 'Mode: preparing 3D…';
  const start = () => new Promise(r => (window.requestIdleCallback || setTimeout)(r, { timeout: 1500 }));
  const visible = new Promise(r => { const io = new IntersectionObserver(([e]) => { if (e.isIntersecting) { io.disconnect(); r(); } }); io.observe(stage); });
  (async () => {
    await Promise.all([visible, new Promise(r => document.readyState === 'complete' ? r() : addEventListener('load', r, { once: true }))]);
    await start();
    const t0 = performance.now();
    try {
      const { createEnvelope3D } = await import('/js/dist/envelope3d.js');
      api = await createEnvelope3D(stage, { lite: cap.mobile, onOpenStart: () => { openBtn.hidden = true; }, onOpened: showAfter });
      stage.classList.add('is-3d');
      const ms = Math.round(performance.now() - t0);
      badge.innerHTML = `Mode: <b>3D (WebGL)</b> · ${cap.mobile ? 'mobile quality' : 'full quality'} · ready in ${ms} ms`;
      // measure frame rate during the next opening
      let frames = 0, t1 = 0; const count = now => { if (!t1) t1 = now; frames++; if (now - t1 < 2000) requestAnimationFrame(count); else badge.dataset.fps = Math.round(frames / ((now - t1) / 1000)); };
      openBtn.addEventListener('click', () => requestAnimationFrame(count), { once: true });
      window.__envelope = api;
    } catch (e) {
      badge.innerHTML = 'Mode: <b>Lightweight (CSS)</b> · 3D could not start on this device';
    }
  })();
}
