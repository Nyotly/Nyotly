// About — scene motion. Content is complete without this script; reduced motion keeps the final state.
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
if (!RM && 'IntersectionObserver' in window) {
  document.documentElement.classList.add('ax-js');
  const once = (el, fn, opts = { threshold: .35 }) => {
    if (!el) return;
    const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { fn(e.target); io.unobserve(e.target); } }), opts);
    io.observe(el);
  };

  // 1 · doors swing open, then the word blooms like ink settling into paper
  const door = document.getElementById('ax-door');
  const L = door?.querySelector('.ax-leaf-l'), R = door?.querySelector('.ax-leaf-r');
  const disp = document.getElementById('ax-disp'), blur = document.getElementById('ax-blur');
  const ink = door?.querySelector('.ax-ink text'), say = door?.querySelector('.ax-say');
  let busy = false;
  const bloom = () => {
    const t0 = performance.now(), D = 1700;
    const f = t => {
      const k = Math.min(1, (t - t0) / D), e = 1 - Math.pow(1 - k, 3);
      disp.setAttribute('scale', (38 * (1 - e)).toFixed(2));
      blur.setAttribute('stdDeviation', (5 * (1 - e)).toFixed(2));
      ink.style.opacity = Math.min(1, k * 2.2);
      if (k < 1) requestAnimationFrame(f);
    };
    requestAnimationFrame(f);
    say.animate([{ opacity: 0, letterSpacing: '.5em' }, { opacity: 1, letterSpacing: '.06em' }], { duration: 1200, delay: 700, easing: 'cubic-bezier(.2,.8,.2,1)', fill: 'both' });
  };
  const swing = (open, delay = 0) => {
    const o = { duration: 1500, delay, easing: 'cubic-bezier(.55,0,.15,1)', fill: 'forwards' };
    const a = open ? [0, 72] : [72, 0], b = open ? [0, -72] : [-72, 0];
    const kf = (from, to) => [{ transform: `rotateY(${from}deg)`, '--shade': Math.abs(from) / 260 }, { transform: `rotateY(${to}deg)`, '--shade': Math.abs(to) / 260 }];
    L.animate(kf(a[0], a[1]), o);
    return R.animate(kf(b[0], b[1]), { ...o, delay: delay + 90 }).finished;
  };
  if (door && L && R && ink) {
    ink.style.opacity = 0; say.style.opacity = 0;
    swing(true, 500).then(() => door.classList.add('is-open'));
    setTimeout(bloom, 1150);
    door.querySelector('.ax-knock').addEventListener('click', async () => {
      if (busy) return; busy = true; door.classList.remove('is-open');
      await swing(false);
      ink.style.opacity = 0; say.style.opacity = 0;
      await swing(true, 250); door.classList.add('is-open'); busy = false;
    });
    door.querySelector('.ax-knock').addEventListener('click', () => setTimeout(bloom, 1900));
  }
  const h1 = document.querySelectorAll('.ax-h1 > *');
  h1.forEach((s, i) => s.animate([{ opacity: 0, transform: 'translateY(.4em)', filter: 'blur(6px)' }, { opacity: 1, transform: 'none', filter: 'blur(0)' }],
    { duration: 900, delay: 1500 + i * 160, easing: 'cubic-bezier(.2,.8,.2,1)', fill: 'both' }));
  document.querySelector('.ax-lede')?.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 900, delay: 2100, fill: 'both' });

  // 2 · haldi highlighter, one phrase after another
  document.querySelectorAll('.ax-hl').forEach((m, i) => once(m, el => setTimeout(() => el.classList.add('is-on'), 150 + i * 250), { threshold: 1 }));

  // 3 · the pothi unties and its leaves spread
  once(document.getElementById('ax-pothi'), el => el.classList.add('is-open'), { threshold: .45 });

  // 4 · paper becomes a phone as the section scrolls past
  const morph = document.getElementById('ax-morph');
  if (morph) {
    const feats = [...morph.querySelectorAll('.ax-feats li')];
    let raf = 0;
    const upd = () => {
      raf = 0;
      const r = morph.getBoundingClientRect(), run = r.height - innerHeight;
      const raw = Math.min(1, Math.max(0, -r.top / Math.max(1, run)));
      const p = Math.min(1, Math.max(0, (raw - .08) / .5));
      morph.style.setProperty('--p', p.toFixed(3));
      morph.classList.toggle('is-now', p > .5);
      const n = Math.round(Math.min(1, Math.max(0, (raw - .3) / .6)) * feats.length);
      feats.forEach((li, i) => li.classList.toggle('is-on', i < n));
    };
    addEventListener('scroll', () => { if (!raf) raf = requestAnimationFrame(upd); }, { passive: true });
    addEventListener('resize', upd);
    upd();
  }

  // 5 · founder: arch reveals the kohbar, her name is written, a gold thread is drawn beneath it
  once(document.querySelector('.ax-found'), el => el.classList.add('is-in'), { threshold: .3 });

  // 6 · the name unfolds
  once(document.getElementById('ax-close'), el => el.classList.add('is-in'), { threshold: .4 });
}
