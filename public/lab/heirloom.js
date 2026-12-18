// Lab page for the Heirloom opening, dressed in the Heirloom Collection art set (the grey paper version is one tap away). Plays the opening over a placeholder invitation whose
// cover is the same card standing still, so the last step reads as one continuous move. Demo couple: Amit & Janaki.
// ?a=…&b=… try other names · ?css plays the simple version (no GSAP) · ?grey starts on the grey paper version.
import { mountHeirloom, heirloomCard, heirloomSeal } from '/engine/openings/heirloom.js';

const qs = new URLSearchParams(location.search);
const clean = v => String(v || '').replace(/[<>]/g, '').trim().slice(0, 30);
const DEMO = {
  invite: { blessing: '॥ श्री गणेशाय नमः ॥', connector: 'weds' },
  cover: { partnerA: 'Amit', partnerB: 'Janaki', heading: 'Together with their families', date: '2027-02-20', time: '17:00',
    city: 'Jaipur, Rajasthan', familyLine: 'Son of Mr. & Mrs. Jha · Daughter of Mr. & Mrs. Mishra' }
};
const LONG = { partnerA: 'Venkatalakshmi', partnerB: 'Bhuvaneshwaran' };
let content = structuredClone(DEMO);
if (clean(qs.get('a')) || clean(qs.get('b'))) Object.assign(content.cover, { partnerA: clean(qs.get('a')) || 'Amit', partnerB: clean(qs.get('b')) || 'Janaki' });
const dateText = new Date(2027, 1, 20).toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long', year: 'numeric' });

const BASE = window.heirloomArtBase || '/img/heirloom/';
const ART = { paper: 'paper.webp', cap: 'cap.webp', left: 'wing-left.webp', right: 'wing-right.webp', seal: 'seal.webp',
  cornerTop: 'corner-top.webp', cornerBottom: 'corner-bottom.webp', florets: ['floret-a.webp', 'floret-b.webp', 'floret-c.webp', 'floret-d.webp'] };
const art = Object.fromEntries(Object.entries(ART).map(([k, v]) => [k, Array.isArray(v) ? v.map(f => BASE + f) : BASE + v]));
let useArt = !qs.has('grey');
let useGsap = !qs.has('css'), motionMod = null;
const motionReady = (typeof window.heirloomMotion === 'object' ? Promise.resolve(window.heirloomMotion)
  : import('/js/dist/invite-motion.js')).then(m => { motionMod = m; }).catch(() => {});

const inv = document.getElementById('inv');
const bar = document.querySelector('.lab-bar');
const SECTIONS = [['The celebrations', 'Mehendi, Sangeet, the wedding and the reception.'], ['The venue', 'Map, directions and a photo.'],
  ['Our moments', 'A gallery of photos.'], ['With the blessings of', 'Both families.'], ['Kindly respond', 'The RSVP form.'], ['We hope to see you there', 'A closing note.']];

function renderPage() {
  const a = useArt ? art : {};
  const { card } = heirloomCard({ content, dateText, art: a });
  const seal = heirloomSeal(content, a); seal.tabIndex = -1; seal.setAttribute('aria-hidden', 'true');
  const cover = document.createElement('section');
  cover.className = `hl hl-still lab-cover${useArt ? ' hl-art' : ''}`;
  document.body.classList.toggle('lab-art', useArt);
  cover.innerHTML = '<div class="hl-stage"><div class="hl-tilt"><div class="hl-obj"><i class="hl-shadow"></i></div></div></div>';
  cover.querySelector('.hl-obj').append(card, seal);
  card.querySelector('.hl-names').classList.add('cover-names');
  inv.replaceChildren(cover, ...SECTIONS.map(([t, p]) => {
    const s = document.createElement('section'); s.className = 'lab-sec';
    s.innerHTML = (useArt ? `<img class="lab-div" src="${BASE}divider.webp" alt="" width="1000" height="200" loading="lazy">` : '') + '<h2></h2><p></p><div class="lab-box" aria-hidden="true"></div>';
    s.querySelector('h2').textContent = t; s.querySelector('p').textContent = p + ' (placeholder in this prototype)';
    return s;
  }));
}

async function play() {
  bar.hidden = true;
  scrollTo(0, 0);
  renderPage();
  await motionReady;
  await mountHeirloom({ config: { opening: { type: 'heirloom', art: useArt ? art : undefined } }, music: null, content, dateText, motion: () => (useGsap ? motionMod : null) });
  bar.hidden = false;
}

document.getElementById('replay').addEventListener('click', play);
const modeBtn = document.getElementById('mode');
modeBtn.setAttribute('aria-pressed', String(!useGsap));
modeBtn.addEventListener('click', () => { useGsap = !useGsap; modeBtn.setAttribute('aria-pressed', String(!useGsap)); play(); });
const artBtn = document.getElementById('grey');
artBtn.setAttribute('aria-pressed', String(!useArt));
artBtn.addEventListener('click', () => { useArt = !useArt; artBtn.setAttribute('aria-pressed', String(!useArt)); play(); });
const longBtn = document.getElementById('long');
longBtn.addEventListener('click', () => {
  const isLong = content.cover.partnerA === LONG.partnerA;
  Object.assign(content.cover, isLong ? { partnerA: DEMO.cover.partnerA, partnerB: DEMO.cover.partnerB } : LONG);
  longBtn.textContent = isLong ? 'Try long names' : 'Back to Amit & Janaki';
  play();
});
play();
