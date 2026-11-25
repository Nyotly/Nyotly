import { Motion } from '/motion/motion.js';
  Motion.init(document);
  document.getElementById('seal').addEventListener('click', e => Motion.burst(e.clientX, e.clientY, { count: 50 }));
  const flap = document.getElementById('flap'); const words = ['86 DAYS', '12 HRS', 'TODAY!', '20 FEB'];
  let w = 0; Motion.flap(flap, words[0]); const flip = () => Motion.flap(flap, words[w = (w + 1) % words.length]); flap.parentElement.addEventListener('click', flip); setInterval(flip, 3500);
  const btns = [...document.querySelectorAll('[data-level]')];
  btns.forEach(b => b.addEventListener('click', () => { document.documentElement.dataset.motionLevel = b.dataset.level; Motion.level = b.dataset.level; btns.forEach(x => x.setAttribute('aria-pressed', String(x === b))); }));
  document.getElementById('replay').addEventListener('click', () => document.querySelectorAll('[data-motion="kinetic"]').forEach(el => { el.classList.remove('m-in'); void el.offsetWidth; setTimeout(() => el.classList.add('m-in'), 60); }));
