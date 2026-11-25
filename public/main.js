/* NYOTLY homepage interactions — no dependencies.
   Set data-whatsapp="91XXXXXXXXXX" on <body> to show WhatsApp support. */
(() => {
  const root = document.documentElement;
  root.classList.remove('no-js'); root.classList.add('js');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const finePointer = matchMedia('(hover: hover) and (pointer: fine)');
  const store = {
    get(k) { try { return localStorage.getItem(k); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch {} }
  };

  /* Header: border/blur on scroll; back-to-top; bottom-nav highlight */
  const nav = document.getElementById('nav');
  const toTop = document.getElementById('to-top');
  const onScroll = () => {
    nav.classList.toggle('scrolled', scrollY > 12);
    toTop.classList.toggle('show', scrollY > innerHeight * 1.2);
  };
  addEventListener('scroll', onScroll, { passive: true }); onScroll();
  toTop.addEventListener('click', () => { scrollTo({ top: 0, behavior: reduce.matches ? 'auto' : 'smooth' }); document.querySelector('.nav-logo').focus({ preventScroll: true }); });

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

  /* Toast + "coming soon" links */
  const toast = document.getElementById('toast');
  let toastTimer = 0;
  const showToast = msg => {
    toast.textContent = msg; toast.hidden = false;
    clearTimeout(toastTimer); toastTimer = setTimeout(() => { toast.hidden = true; }, 2600);
  };
  document.addEventListener('click', e => {
    const a = e.target.closest('[data-soon]');
    if (!a) return;
    e.preventDefault();
    showToast('Opening 1st December — almost there!');
  });

  /* WhatsApp support (hidden until a number is configured) */
  const wa = (document.body.dataset.whatsapp || '').replace(/\D/g, '');
  if (wa) {
    const href = `https://wa.me/${wa}?text=${encodeURIComponent('Hi NYOTLY, I have a question about invitations.')}`;
    document.querySelectorAll('[data-wa]').forEach(el => {
      el.href = href; el.target = '_blank'; el.rel = 'noopener'; el.hidden = false;
    });
    document.body.classList.add('has-wa');
  }

  /* Bottom navigation: highlight the section in view */
  const bnLinks = [...document.querySelectorAll('.bn[href^="#"]')];
  const sections = bnLinks.map(a => document.querySelector(a.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window && sections.length) {
    const seen = new Map();
    const bio = new IntersectionObserver(entries => {
      entries.forEach(en => seen.set(en.target, en.isIntersecting ? en.intersectionRatio : 0));
      let best = null, max = 0;
      seen.forEach((r, el) => { if (r > max) { max = r; best = el; } });
      if (!best) return;
      bnLinks.forEach(a => {
        const on = document.querySelector(a.getAttribute('href')) === best;
        on ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current');
      });
    }, { threshold: [0, .25, .5, .75] });
    sections.forEach(el => bio.observe(el));
  }

  /* Invitation Finder */
  const form = document.getElementById('finder-form');
  if (form) {
    const steps = [...form.querySelectorAll('.finder-step')];
    const names = ['occasion', 'vibe', 'format'];
    const next = document.getElementById('finder-next');
    const back = document.getElementById('finder-back');
    const actions = document.getElementById('finder-actions');
    const bar = document.getElementById('finder-bar');
    const label = document.getElementById('finder-step-label');
    const result = document.getElementById('finder-result');
    const palettes = {
      Royal: ['linear-gradient(170deg,#7A1530,#3E0716)', '#F3D9A4'],
      Traditional: ['radial-gradient(circle at 50% 30%,#C9792F,#7A2E0E)', '#FBE7BE'],
      Minimal: ['#F7F3EE', '#24152F'],
      Modern: ['linear-gradient(170deg,#24152F,#3B2350)', '#F2B84B'],
      Playful: ['linear-gradient(170deg,#F7C9B8,#E8735A)', '#FFFFFF'],
      Luxury: ['linear-gradient(170deg,#1B1023,#000)', '#D9B26A'],
      Festive: ['linear-gradient(170deg,#E8735A,#A4471B)', '#FFF3D6']
    };
    let step = 0;
    const value = i => (form.querySelector(`input[name="${names[i]}"]:checked`) || {}).value;
    const render = () => {
      steps.forEach((f, i) => { f.hidden = i !== step; });
      back.hidden = step === 0;
      next.disabled = !value(step);
      next.textContent = step === steps.length - 1 ? 'Show my match' : 'Continue';
      bar.style.width = ((step + 1) / steps.length * 100) + '%';
      label.textContent = `Step ${step + 1} of ${steps.length}`;
    };
    const finish = () => {
      const [o, v, f] = names.map((_, i) => value(i));
      const occ = o === 'Something else' ? 'celebration' : o.toLowerCase();
      const fmt = { 'Digital card': 'digital cards', 'Invitation website': 'invitation websites', 'Printable PDF': 'printable invitations', 'Not sure yet': 'invitations' }[f];
      document.getElementById('result-title').textContent = `${v} ${occ} ${fmt}`;
      document.getElementById('rc-occ').textContent = o === 'Something else' ? 'Your' : o;
      document.getElementById('rc-vibe').textContent = o === 'Something else' ? 'Celebration' : v;
      const card = document.getElementById('result-card');
      card.style.background = palettes[v][0]; card.style.color = palettes[v][1];
      steps.forEach(fs => { fs.hidden = true; });
      actions.hidden = true; label.textContent = 'Your match'; bar.style.width = '100%';
      result.hidden = false; result.focus({ preventScroll: true });
      store.set('nyotly-finder', JSON.stringify({ o, v, f }));
    };
    form.addEventListener('change', render);
    form.addEventListener('submit', e => {
      e.preventDefault();
      if (!value(step)) return;
      if (step < steps.length - 1) { step++; render(); steps[step].querySelector('input').focus({ preventScroll: true }); }
      else finish();
    });
    back.addEventListener('click', () => { if (step > 0) { step--; render(); } });
    document.getElementById('finder-restart').addEventListener('click', () => {
      form.reset(); step = 0; result.hidden = true; actions.hidden = false; render();
      steps[0].querySelector('input').focus({ preventScroll: true });
    });
    // Occasion tiles pre-select the Finder
    const map = { 'Religious Ceremonies': 'Puja', 'Corporate Events': 'Something else' };
    document.querySelectorAll('[data-occ]').forEach(t => t.addEventListener('click', () => {
      const want = map[t.dataset.occ] || t.dataset.occ;
      const input = form.querySelector(`input[name="occasion"][value="${want}"]`) || form.querySelector('input[name="occasion"][value="Something else"]');
      form.reset(); result.hidden = true; actions.hidden = false; input.checked = true; step = 1; render();
    }));
    render();
  }

  /* Experience: live countdown + sample RSVP */
  const cd = document.getElementById('countdown');
  if (cd) {
    const target = new Date('2027-02-20T18:30:00+05:30').getTime();
    const pad = n => String(Math.max(0, n)).padStart(2, '0');
    const tick = () => {
      const ms = Math.max(0, target - Date.now());
      cd.querySelector('[data-u="d"]').textContent = pad(Math.floor(ms / 864e5));
      cd.querySelector('[data-u="h"]').textContent = pad(Math.floor(ms / 36e5) % 24);
      cd.querySelector('[data-u="m"]').textContent = pad(Math.floor(ms / 6e4) % 60);
    };
    tick(); setInterval(tick, 30000);
  }
  const rsvpMsg = document.getElementById('rsvp-msg');
  document.querySelectorAll('.rsvp-b').forEach(b => b.addEventListener('click', () => {
    document.querySelectorAll('.rsvp-b').forEach(x => x.setAttribute('aria-pressed', String(x === b)));
    rsvpMsg.textContent = b.dataset.rsvp === 'yes' ? 'Wonderful! The hosts would see your RSVP instantly.' : 'Thank you — the hosts would be notified kindly.';
  }));
})();
