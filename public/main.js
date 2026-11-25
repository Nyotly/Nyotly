/* NYOTLY homepage interactions — no dependencies. */
(() => {
  const root = document.documentElement;
  root.classList.remove('no-js'); root.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)');
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} }
  };

  /* Navigation: blur on scroll, mobile menu */
  const nav = document.getElementById('nav');
  const sticky = document.getElementById('sticky-cta');
  const hero = document.querySelector('.hero');
  const onScroll = () => {
    nav.classList.toggle('scrolled', scrollY > 12);
    if (sticky && hero) {
      const past = hero.getBoundingClientRect().bottom < 0;
      const closing = document.getElementById('create').getBoundingClientRect().top < innerHeight;
      sticky.classList.toggle('show', past && !closing);
    }
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();

  const toggle = document.querySelector('.nav-toggle');
  const menu = document.getElementById('mobile-menu');
  const setMenu = open => {
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    menu.hidden = !open;
    nav.classList.toggle('scrolled', open || scrollY > 12);
  };
  toggle.addEventListener('click', () => setMenu(menu.hidden));
  menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && !menu.hidden) { setMenu(false); toggle.focus(); } });

  /* Reveal on scroll */
  const items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && !reduce.matches) {
    const io = new IntersectionObserver(entries => {
      entries.forEach(en => {
        if (!en.isIntersecting) return;
        const el = en.target;
        const sibs = [...el.parentElement.children].filter(c => c.classList.contains('reveal'));
        el.style.transitionDelay = Math.min(sibs.indexOf(el), 6) * 70 + 'ms';
        el.classList.add('in'); io.unobserve(el);
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(el => io.observe(el));
  } else items.forEach(el => el.classList.add('in'));

  /* Living Envelope */
  const stage = document.getElementById('stage');
  const env = document.getElementById('envelope');
  const tilt = document.getElementById('tilt');
  const after = document.getElementById('after');
  const replay = document.getElementById('replay');
  const live = document.getElementById('live');
  const label = document.getElementById('env-label');
  const seal = stage.querySelector('.seal');
  const sealImg = new Image();
  sealImg.onerror = () => seal.classList.add('no-img');
  sealImg.src = '/seal.webp';

  let timer = 0;
  const duration = () => {
    if (reduce.matches) return 0;
    return innerWidth <= 820 ? 1400 : 1800;
  };

  function open() {
    if (stage.dataset.state !== 'idle') return; // ignore repeat clicks mid-sequence
    stage.dataset.state = 'opening';
    env.setAttribute('aria-disabled', 'true');
    label.textContent = 'Sample wedding invitation, opened';
    sound.play();
    clearTimeout(timer);
    timer = setTimeout(() => {
      stage.dataset.state = 'opened';
      after.hidden = false;
      live.textContent = 'Invitation opened. A Celebration of Love. Aarav and Meera. Saturday, 20 February 2027. Jaipur, Rajasthan.';
    }, duration());
  }

  function reset(thenOpen) {
    clearTimeout(timer);
    after.hidden = true;
    live.textContent = '';
    stage.classList.add('resetting');
    stage.style.setProperty('--t', '0');
    stage.dataset.state = 'idle';
    env.removeAttribute('aria-disabled');
    label.textContent = 'Open the sample wedding invitation';
    void stage.offsetWidth; // apply instantly
    stage.style.removeProperty('--t');
    stage.classList.remove('resetting');
    if (thenOpen) requestAnimationFrame(() => setTimeout(open, reduce.matches ? 0 : 350));
  }

  env.addEventListener('click', open);
  replay.addEventListener('click', () => { reset(true); env.focus({ preventScroll: true }); });

  /* Subtle 3D tilt — desktop pointers only */
  if (!reduce.matches) {
    let raf = 0;
    stage.addEventListener('pointermove', e => {
      if (!finePointer.matches || stage.dataset.state !== 'idle') return;
      const r = stage.getBoundingClientRect();
      const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
      cancelAnimationFrame(raf);
      raf = requestAnimationFrame(() => { tilt.style.transform = `rotateY(${x * 10}deg) rotateX(${-y * 8}deg)`; });
    });
    stage.addEventListener('pointerleave', () => { tilt.style.transform = ''; });
  }

  /* Optional sound — off by default, synthesised (no audio files) */
  const soundBtn = document.getElementById('sound');
  const sound = {
    on: store.get('nyotly-sound') === 'on',
    ctx: null,
    sync() {
      soundBtn.setAttribute('aria-pressed', String(this.on));
      soundBtn.setAttribute('aria-label', this.on ? 'Sound on. Turn off envelope sound' : 'Sound off. Turn on envelope sound');
    },
    play() {
      if (!this.on) return;
      try {
        this.ctx ||= new (window.AudioContext || window.webkitAudioContext)();
        const c = this.ctx, t = c.currentTime;
        // seal "tick"
        const o = c.createOscillator(), g = c.createGain();
        o.type = 'triangle'; o.frequency.setValueAtTime(520, t); o.frequency.exponentialRampToValueAtTime(180, t + .12);
        g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.06, t + .01); g.gain.exponentialRampToValueAtTime(.0001, t + .16);
        o.connect(g).connect(c.destination); o.start(t); o.stop(t + .2);
        // paper rustle
        const len = Math.floor(c.sampleRate * .7), buf = c.createBuffer(1, len, c.sampleRate), d = buf.getChannelData(0);
        for (let i = 0; i < len; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / len);
        const n = c.createBufferSource(), f = c.createBiquadFilter(), ng = c.createGain();
        n.buffer = buf; f.type = 'bandpass'; f.frequency.value = 2400; f.Q.value = .7;
        ng.gain.setValueAtTime(.0001, t + .25); ng.gain.exponentialRampToValueAtTime(.05, t + .4); ng.gain.exponentialRampToValueAtTime(.0001, t + .95);
        n.connect(f).connect(ng).connect(c.destination); n.start(t + .25);
      } catch {}
    }
  };
  sound.sync();
  soundBtn.addEventListener('click', () => {
    sound.on = !sound.on; sound.sync(); store.set('nyotly-sound', sound.on ? 'on' : 'off');
    if (sound.on) { try { (sound.ctx ||= new (window.AudioContext || window.webkitAudioContext)()).resume(); } catch {} }
  });
})();
