// NYOTLY · after-payment celebration.
// open() shows a neutral "confirming" state while the server verifies the payment; only success() — called
// after the server says the payment is captured and the invitation is published — plays the celebration
// and prints the receipt. User data is always set with textContent; the Order ID never goes into a URL,
// the page title or analytics.
import { namesText } from '../render.js';

const reduce = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
const wait = ms => new Promise(r => setTimeout(r, reduce() ? 0 : ms));
const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
const anim = (node, kf, o) => reduce() || !node.animate ? null : node.animate(kf, { fill: 'both', easing: 'cubic-bezier(.2,.8,.2,1)', ...o });

const WISH = {
  wedding: { hi: 'शुभ विवाह', en: 'Wishing you a lifetime of togetherness', what: 'wedding invitation', fx: 'petals' },
  birthday: { hi: 'जन्मदिन की शुभकामनाएँ', en: 'Here’s to a celebration to remember', what: 'birthday invitation', fx: 'confetti' },
  housewarming: { hi: 'गृह प्रवेश की शुभकामनाएँ', en: 'May your new home be filled with joy', what: 'housewarming invitation', fx: 'leaves' },
  puja: { hi: 'मंगलमय हो', en: 'May the blessings reach every guest', what: 'puja invitation', fx: 'sparks' },
  'baby-shower': { hi: 'नन्हे मेहमान का स्वागत', en: 'Welcoming a little bundle of joy', what: 'invitation', fx: 'stars' },
  christmas: { hi: 'क्रिसमस की शुभकामनाएँ', en: 'Wishing you a merry Christmas', what: 'Christmas invitation', fx: 'stars' },
  'new-years-eve': { hi: 'नव वर्ष की शुभकामनाएँ', en: 'Here’s to the year ahead', what: 'New Year’s Eve invitation', fx: 'confetti' },
};
const wishFor = occ => WISH[occ] || { hi: 'शुभकामनाएँ', en: 'Let the celebrations begin', what: 'invitation', fx: 'petals' };

let cssLoaded = false;
const loadCss = () => { if (cssLoaded) return; cssLoaded = true; const l = document.createElement('link'); l.rel = 'stylesheet'; l.href = '/engine/builder/celebrate.css'; document.head.append(l); };

/* ── particles, one personality per occasion ─────────────────────────── */
const FX = {
  petals: { n: 90, col: ['#F59E0B', '#F97316', '#FBBF24', '#EA580C', '#B78A42'], up: false, shape: 'petal' },
  confetti: { n: 120, col: ['#650D25', '#B78A42', '#E4C98E', '#F472B6', '#60A5FA', '#34D399'], up: false, shape: 'rect' },
  leaves: { n: 70, col: ['#4D7C0F', '#65A30D', '#F59E0B', '#F97316'], up: false, shape: 'leaf' },
  sparks: { n: 110, col: ['#FDE68A', '#FBBF24', '#F59E0B', '#FFF7D6'], up: true, shape: 'dot' },
  stars: { n: 70, col: ['#F9A8D4', '#93C5FD', '#FDE68A', '#C4B5FD'], up: false, shape: 'star' },
};
function particles(canvas, kind) {
  if (reduce()) return () => {};
  const cfg = FX[kind] || FX.petals, ctx = canvas.getContext('2d'), dpr = Math.min(2, devicePixelRatio || 1);
  let W = 0, H = 0; const size = () => { W = canvas.clientWidth; H = canvas.clientHeight; canvas.width = W * dpr; canvas.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0); };
  size(); addEventListener('resize', size);
  const born = performance.now(), ps = [];
  const spawn = () => ps.push({
    x: Math.random() * W, y: cfg.up ? H + 10 : -20 - Math.random() * 60,
    vx: (Math.random() - .5) * .6, vy: cfg.up ? -(1.2 + Math.random() * 1.8) : 1 + Math.random() * 1.6,
    r: cfg.shape === 'dot' ? 1.5 + Math.random() * 2.5 : 5 + Math.random() * 6, a: Math.random() * 6.28, va: (Math.random() - .5) * .12,
    sw: Math.random() * 6.28, c: cfg.col[(Math.random() * cfg.col.length) | 0], life: 1,
  });
  const draw = p => {
    ctx.save(); ctx.translate(p.x, p.y); ctx.rotate(p.a); ctx.globalAlpha = Math.max(0, p.life); ctx.fillStyle = p.c;
    if (cfg.shape === 'petal') { ctx.beginPath(); ctx.ellipse(0, 0, p.r, p.r * .55, 0, 0, 6.28); ctx.fill(); }
    else if (cfg.shape === 'leaf') { ctx.beginPath(); ctx.ellipse(0, 0, p.r * 1.3, p.r * .4, 0, 0, 6.28); ctx.fill(); }
    else if (cfg.shape === 'rect') { ctx.fillRect(-p.r / 2, -p.r / 4, p.r, p.r / 2); }
    else if (cfg.shape === 'dot') { ctx.shadowColor = p.c; ctx.shadowBlur = 8; ctx.beginPath(); ctx.arc(0, 0, p.r, 0, 6.28); ctx.fill(); }
    else { ctx.beginPath(); for (let i = 0; i < 10; i++) { const rr = i % 2 ? p.r * .45 : p.r; ctx.lineTo(Math.cos(i * .628) * rr, Math.sin(i * .628) * rr); } ctx.closePath(); ctx.fill(); }
    ctx.restore();
  };
  let raf = 0, stop = false;
  const tick = t => {
    const age = t - born;
    if (!stop && age < 3600) for (let i = 0; i < cfg.n / 40; i++) spawn();
    ctx.clearRect(0, 0, W, H);
    for (let i = ps.length - 1; i >= 0; i--) {
      const p = ps[i]; p.sw += .04; p.x += p.vx + Math.sin(p.sw) * .7; p.y += p.vy; p.a += p.va;
      if (cfg.up) p.life -= .006; if (age > 6000) p.life -= .02;
      if (p.life <= 0 || p.y > H + 30 || p.y < -40) { ps.splice(i, 1); continue; }
      draw(p);
    }
    if (ps.length || age < 3600) raf = requestAnimationFrame(tick); else canvas.remove();
  };
  raf = requestAnimationFrame(tick);
  return () => { stop = true; cancelAnimationFrame(raf); removeEventListener('resize', size); ctx.clearRect(0, 0, W, H); };
}

/* ── the overlay ─────────────────────────────────────────────────────── */
export function open({ config, draft, guestUrl, price, start = false, waText = '' }) {
  loadCss();
  const occ = config?.occasion || 'wedding', wish = wishFor(occ);
  const names = namesText(draft?.cover) || '';
  const prevOverflow = document.documentElement.style.overflow;
  document.documentElement.style.overflow = 'hidden';

  const root = el('div', 'cel'); root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true'); root.setAttribute('aria-labelledby', 'cel-h'); root.dataset.occ = occ; root.tabIndex = -1;
  const fx = el('canvas', 'cel-fx'); fx.setAttribute('aria-hidden', 'true');

  // ① confirming — honest, neutral, no success language
  const waitBox = el('section', 'cel-wait'); waitBox.setAttribute('role', 'status'); waitBox.setAttribute('aria-live', 'polite');
  waitBox.innerHTML = '<svg class="cel-pen" viewBox="0 0 220 60" aria-hidden="true"><path class="cel-ink" d="M10 40 C 40 10, 60 50, 90 30 S 140 15, 160 35 S 200 40, 210 28"/><g class="cel-nib"><path d="M0 0 L16 -30 L22 -27 L6 3 Z"/><path d="M0 0 L3 -6 L6 3 Z" class="cel-nib-tip"/></g></svg>';
  waitBox.append(el('p', 'cel-wait-t', 'Confirming your payment…'), el('small', 'cel-wait-s', 'Please keep this page open — it usually takes a few seconds.'));

  root.append(fx, waitBox);
  document.body.append(root); root.focus();

  let stopFx = () => {}, closed = false;
  const close = () => {
    if (closed) return; closed = true; stopFx(); document.documentElement.style.overflow = prevOverflow;
    root.remove(); document.removeEventListener('keydown', onKey);
  };
  const onKey = e => { if (e.key === 'Escape' && root.classList.contains('is-done')) { close(); location.reload(); } };
  document.addEventListener('keydown', onKey);

  async function success({ orderRef, receipt, mobile }) {
    if (closed) return;
    root.classList.add('is-paid');
    anim(waitBox, [{ opacity: 1 }, { opacity: 0, transform: 'translateY(-10px)' }], { duration: 300 });
    await wait(280); waitBox.remove();

    const skip = el('button', 'cel-skip', 'Skip animation'); skip.type = 'button';
    const x = el('button', 'cel-x'); x.type = 'button'; x.setAttribute('aria-label', 'Close and continue'); x.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
    x.onclick = () => { close(); location.reload(); };   // the builder reloads straight into the next step

    // ② the seal, the envelope, the wish
    const stage = el('section', 'cel-stage');
    const env = el('div', 'cel-env'); env.setAttribute('aria-hidden', 'true');
    const card = el('div', 'cel-card');
    const hi = el('span', 'cel-hi', wish.hi); hi.lang = 'hi';
    card.append(el('i', 'cel-card-orn'), hi, el('b', 'cel-names', names || config?.name || 'Your celebration'), el('span', 'cel-en', wish.en));
    const seal = el('div', 'cel-seal'); seal.append(el('span', '', 'N'));
    env.append(el('div', 'cel-env-back'), card, el('div', 'cel-env-front'), el('div', 'cel-env-flap'), seal, el('div', 'cel-ring'));
    const hd = el('h2', 'cel-h'); hd.id = 'cel-h';
    (start ? 'Booked! Now make it yours' : 'Your invitation is live').split(' ').forEach((w, i) => { const s = el('span', '', w); s.style.setProperty('--i', i); hd.append(s); });
    const sub = el('p', 'cel-sub', start ? `Payment confirmed · add your ${wish.what} details next — edit any time` : `Payment confirmed · your ${wish.what} is ready for guests`);
    stage.append(env, hd, sub);

    // ③ the receipt — unrolls from a brass rod, then the PAID seal is stamped
    const rc = el('section', 'cel-rc'); rc.setAttribute('aria-label', 'Your receipt');
    const rod = el('div', 'cel-rod'); rod.setAttribute('aria-hidden', 'true');
    const clip = el('div', 'cel-clip');
    const paper = el('article', 'cel-paper');
    const amount = receipt?.amountPaise ? receipt.amountPaise / 100 : price || 0;
    const money = `₹${amount.toLocaleString('en-IN', { minimumFractionDigits: amount % 1 ? 2 : 0 })}`;
    const now = new Date();
    const head = el('header', 'cel-p-head');
    const logo = el('img'); logo.src = '/logo-t.webp'; logo.alt = 'NYOTLY'; logo.width = 150; logo.height = 48;
    head.append(logo, el('small', '', 'Invitation receipt'));
    const tot = el('div', 'cel-p-tot'); tot.append(el('small', '', 'Amount paid'), el('b', '', money), el('span', '', 'One-time · inclusive of applicable taxes'));
    const idBox = el('div', 'cel-p-id'); const idc = el('code', '', orderRef || '—'); const cp = el('button', 'cel-copy', 'Copy'); cp.type = 'button';
    cp.onclick = async () => { try { await navigator.clipboard.writeText(orderRef); cp.textContent = 'Copied ✓'; setTimeout(() => (cp.textContent = 'Copy'), 1800); } catch { cp.textContent = 'Select & copy'; } };
    idBox.append(el('small', '', 'Your Order ID'), idc, cp);
    const dl = el('dl', 'cel-p-rows');
    const row = (k, v) => { const d = el('div'); d.append(el('dt', '', k), el('dd', '', v)); dl.append(d); };
    row('Invitation', config?.name || 'NYOTLY invitation');
    if (names) row('For', names);
    row('Paid on', now.toLocaleString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', hour: 'numeric', minute: '2-digit' }));
    row('Payment', receipt?.paymentId ? `Razorpay · ${receipt.paymentId}` : 'Razorpay');
    const qrWrap = el('div', 'cel-p-qr'); const qrBox = el('div', 'cel-qr'); const qrT = el('div'); qrT.append(el('b', '', 'Scan to open the invitation'), el('small', '', guestUrl.replace(/^https?:\/\//, '')));
    qrWrap.append(qrBox, qrT);
    import('/js/dist/qr.js').then(m => qrBox.append(m.qrSvg(guestUrl))).catch(() => qrWrap.remove());
    const foot = el('footer', 'cel-p-foot'); const tg = el('span', '', 'जहाँ आमंत्रण बने उत्सव'); tg.lang = 'hi';
    foot.append(el('span', '', 'Where invitations become celebrations'), tg);
    const stamp = el('div', 'cel-stamp'); stamp.setAttribute('aria-hidden', 'true'); const sh = el('em', '', 'भुगतान'); sh.lang = 'hi';
    stamp.append(el('b', '', 'PAID'), sh, el('small', '', now.toLocaleDateString('en-IN', { day: '2-digit', month: 'short', year: 'numeric' })));
    paper.append(head, tot, idBox, dl, qrWrap, foot, stamp);
    clip.append(paper);
    const roller = el('div', 'cel-roller'); roller.setAttribute('aria-hidden', 'true');

    const wa = `https://wa.me/?text=${encodeURIComponent(waText || `You're invited${names ? ` — ${names}` : ''}! Open the invitation: ${guestUrl}`)}`;
    const acts = el('div', 'cel-acts');
    const pr = el('button', 'cel-btn', 'Print / save PDF'); pr.type = 'button';
    const share = el('a', 'cel-btn cel-btn-wa', 'Share on WhatsApp'); share.href = wa; share.target = '_blank'; share.rel = 'noopener';
    const view = el('a', 'cel-btn', 'Open invitation'); view.href = guestUrl; view.target = '_blank'; view.rel = 'noopener';
    if (start) acts.append(pr); else acts.append(pr, share, view);
    const keep = el('p', 'cel-keep', `Keep your Order ID safe. With your mobile number${mobile ? ` ${mobile}` : ''} it opens My Invitations, no password needed.`);
    const scroll = el('div', 'cel-scroll'); scroll.append(rod, clip, roller);
    rc.append(scroll, acts, keep);

    // ④ what's next
    const next = el('section', 'cel-next');
    next.append(el('h3', '', 'What’s next'));
    const nx = el('div', 'cel-next-row');
    (start ? [['01', 'Add your details', 'Events, venue, family and photos — step by step.', ''], ['02', 'Preview & save', 'See it exactly as guests will. Change anything, any time.', ''], ['03', 'Share it', 'Send the link on WhatsApp when you are happy with it.', '']]
      : [['01', 'Add your guests', 'Personal links greet each guest by name.', '/my-invitations'], ['02', 'Share it', 'Send the link on WhatsApp — you tap send.', wa], ['03', 'Watch RSVPs arrive', 'Replies, counts and meals in one place.', '/my-invitations']])
      .forEach(([n, t, d, href]) => { const a = el(href ? 'a' : 'div', 'cel-nx'); if (href) a.href = href; if (href.startsWith('http')) { a.target = '_blank'; a.rel = 'noopener'; } a.append(el('i', '', n), el('b', '', t), el('small', '', d)); nx.append(a); });
    const cont = el('button', 'cel-cont', start ? 'Continue — add my details' : 'Continue to my invitation'); cont.type = 'button'; cont.onclick = x.onclick;
    next.append(nx, cont);

    root.append(x, skip, stage, rc, next);
    root.classList.add('is-stage');

    let skipped = false; const go = () => !closed && !skipped;
    const finish = () => { seal.style.visibility = env.classList.contains('is-open') || skipped ? 'hidden' : ''; root.classList.add('is-done', 'is-skip'); skip.remove(); stamp.classList.add('is-on'); rc.classList.add('is-in'); next.classList.add('is-in'); };
    skip.onclick = () => { skipped = true; root.getAnimations?.({ subtree: true }).forEach(a => a.finish()); env.classList.add('is-sealed', 'is-open'); hd.classList.add('is-in'); sub.classList.add('is-in'); finish(); };
    stopFx = particles(fx, wish.fx);

    // the timeline
    anim(env, [{ transform: 'translateY(40px) scale(.9)', opacity: 0 }, { transform: 'none', opacity: 1 }], { duration: 600 });
    anim(seal, [{ transform: 'translate(-50%,-50%) translateY(-160px) scale(1.8) rotate(-20deg)', opacity: 0 }, { transform: 'translate(-50%,-50%) scale(1.8)', opacity: 1, offset: .55 }, { transform: 'translate(-50%,-50%) scale(.86,1.1)', offset: .8 }, { transform: 'translate(-50%,-50%) scale(1)', opacity: 1 }], { duration: 700, delay: 350, easing: 'ease-in' });
    await wait(1000); if (!go()) return;
    env.classList.add('is-sealed');
    await wait(450); if (!go()) return; env.classList.add('is-open');
    anim(seal, [{ transform: 'translate(-50%,-50%) scale(1)', opacity: 1 }, { transform: 'translate(-50%,-50%) translateY(26px) scale(.55) rotate(28deg)', opacity: 0 }], { duration: 450, easing: 'ease-in' });
    await wait(700); if (!go()) return; hd.classList.add('is-in'); sub.classList.add('is-in');
    await wait(900); if (!go()) return;
    rc.classList.add('is-in');
    if (!reduce()) rc.scrollIntoView({ behavior: 'smooth', block: 'start' });
    await unroll(); if (!go()) return;
    async function unroll(ms = 1500) {
      const H = paper.offsetHeight;
      anim(clip, [{ clipPath: 'inset(0 0 100% 0)' }, { clipPath: 'inset(0 0 0 0)' }], { duration: ms, easing: 'cubic-bezier(.45,.05,.3,1)' });
      const r = anim(roller, [{ transform: `translateY(${-H}px)` }, { transform: 'none' }], { duration: ms, easing: 'cubic-bezier(.45,.05,.3,1)' });
      if (r) await r.finished.catch(() => {});
    }
    await wait(150); if (!go()) return;
    stamp.classList.add('is-on');
    anim(paper, [{ transform: 'none' }, { transform: 'translateY(3px) rotate(.3deg)' }, { transform: 'none' }], { duration: 260, delay: 180 });
    await wait(600); if (!go()) return; finish();

    pr.onclick = async () => {
      if (!reduce()) { rc.classList.add('is-reprint'); await unroll(1100); rc.classList.remove('is-reprint'); }
      const t = document.title; document.title = 'NYOTLY receipt';
      document.body.classList.add('cel-printing'); window.print();
      setTimeout(() => { document.body.classList.remove('cel-printing'); document.title = t; }, 400);
    };
    x.focus({ preventScroll: true });
  }

  return { success, close };
}
