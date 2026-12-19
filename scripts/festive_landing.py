#!/usr/bin/env python3
"""Writes the seasonal collection pages public/christmas.html and public/new-years-eve.html (Dec 2026).
Design names, summaries and covers are read from the template configs, so the pages stay in step with the designs.
Price and visibility are filled in the browser from the live catalogue (public/js/festive.js)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / 'public/engine/templates'
OPEN = {'tree': 'Light the tree', 'ribbon': 'Untie the ribbon', 'bauble': 'Tap the bauble', 'clock': 'The clock strikes twelve', 'chandelier': 'Light the chandelier', 'fireworks': 'Fireworks over the city'}


def cfg(id):
    s = (T / id / 'config.js').read_text()
    g = lambda k: re.search(k + r':\s*"((?:[^"\\]|\\.)*)"', s).group(1)
    return dict(id=id, name=g('name'), summary=g('summary'), opening=OPEN[re.search(r"opening: '(\w+)'", s).group(1)], cover=re.search(r"cover: '([^']+)'", s).group(1))


def card(d):
    return f'''    <article class="fl-card" data-id="{d['id']}">
      <a class="fl-ph" href="/preview/{d['id']}" aria-label="Watch the demo of {d['name']}"><img src="/img/designs/{d['id']}-phone-400.webp" alt="" width="400" height="866" loading="lazy" decoding="async"><img class="fl-cov" src="{d['cover']}-400.webp" alt="" width="400" height="500" loading="lazy" decoding="async"></a>
      <div>
        <h3>{d['name']}</h3>
        <p class="fl-open">{d['opening']}</p>
        <p class="fl-sum">{d['summary']}</p>
        <p class="fl-price"><b>₹499</b> <small>per invitation</small></p>
        <div class="fl-acts"><a class="btn btn-wine" href="/build#new={d['id']}">Buy</a><a class="btn btn-outline" href="/preview/{d['id']}">Preview</a><a class="btn btn-text" href="/invitations/{d['id']}">Details</a></div>
      </div>
    </article>'''


def page(slug, cls, title, desc, og, kick, h1, lead, hero_bg, art, h2, sub, ids, steps, other):
    ds = [cfg(i) for i in ids]
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://nyotly.com/{slug}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://nyotly.com{og}">
<meta name="theme-color" content="{'#0A0D1C' if cls == 'fl-nye' else '#FBF8F1'}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
<link rel="stylesheet" href="/festive.css">
<script src="/js/track.js" defer></script>
</head>
<body data-page="{slug}">
<site-header></site-header>
<main id="main" class="fl {cls}">
<section class="fl-hero">
  {hero_bg}
  <div class="wrap">
    <div>
      <p class="fl-kick">{kick}</p>
      <h1 class="fl-h1">{h1}</h1>
      <p class="fl-lead">{lead}</p>
      <div class="fl-cta"><a class="btn btn-wine" href="#designs">See the designs</a><a class="btn btn-outline" href="/preview/{ids[0]}">Watch a demo</a></div>
    </div>
    {art}
  </div>
</section>
<section class="fl-sec" id="designs" aria-labelledby="fl-designs">
  <div class="wrap">
    <h2 class="fl-h2" id="fl-designs">{h2}</h2>
    <p class="fl-sub">{sub}</p>
    <div class="fl-grid">
{chr(10).join(card(d) for d in ds)}
    </div>
    <p class="fl-none" hidden>These designs are being prepared. Please look again soon, or <a href="/invitations">browse all designs</a>.</p>
  </div>
</section>
<section class="fl-sec" aria-labelledby="fl-how" style="padding-top:0">
  <div class="wrap">
    <h2 class="fl-h2" id="fl-how">How it works</h2>
    <ol class="fl-steps">{''.join(f'<li><b>{a}</b>{b}</li>' for a, b in steps)}</ol>
  </div>
</section>
<section class="fl-sec" style="padding-top:0">
  <div class="wrap">{other}</div>
</section>
</main>
<site-footer></site-footer>
<site-bottom-nav></site-bottom-nav>
<script type="module" src="/js/site.js"></script>
<script type="module" src="/js/festive.js"></script>
</body>
</html>
'''


STEPS = [('Choose a design', 'Open the full demo of each design for free, then press Buy.'),
         ('Make it yours', 'A short builder asks for the celebration, the hosts, the date and the venue. Pay once, then edit any time.'),
         ('Share one link', 'Send it on WhatsApp. Guests open it on their phones and reply through RSVP; you see every response.')]

xmas = page('christmas', 'fl-xmas',
    'Christmas Invitations Online · Christmas Party & Dinner Invitation Websites · NYOTLY',
    'Three new Christmas invitation websites: light the tree, untie the ribbon or tap a golden bauble to open. With programme, venue map, countdown and RSVP. ₹499 per invitation.',
    '/img/designs/enchanted-christmas-og.jpg',
    'The Christmas collection · 2026', 'Christmas invitations that <em>open like a gift</em>',
    'For a Christmas Eve dinner, a family lunch on the day or carols by the tree. Each design begins with a small ritual of its own, then shows guests the evening, the venue and a place to reply.',
    '<div class="fl-lights" aria-hidden="true"></div><div class="fl-snow" aria-hidden="true"></div>',
    '<div class="fl-art"><img src="/engine/templates/enchanted-christmas-001/assets/tree.svg" alt="" width="400" height="640" fetchpriority="high"></div>',
    'Three Christmas designs', 'Each one is original artwork, with its own opening, colours and type. Tap a phone to watch the full demo.',
    ['enchanted-christmas-001', 'manor-christmas-001', 'soiree-christmas-001'], STEPS,
    '<a class="fl-other" href="/new-years-eve"><img src="/img/occasions/new-years-eve-300.webp" alt="" width="84" height="84" loading="lazy"><span><b>New Year’s Eve invitations →</b><span>A gold clock, a chandelier or fireworks over the city.</span></span></a>')

nye = page('new-years-eve', 'fl-nye',
    'New Year’s Eve Invitations Online · NYE Party Invitation Websites · NYOTLY',
    'Three new New Year’s Eve invitation websites: a gold clock striking twelve, a chandelier lighting up or fireworks over the city. With countdown, programme, venue map and RSVP. ₹499 per invitation.',
    '/img/designs/midnight-gold-nye-og.jpg',
    'The New Year’s Eve collection · 2026', 'Invitations that count down <em>to midnight</em>',
    'For a black-tie gala, a rooftop party or dinner with friends. Each design opens with a moment of its own, then counts down the hours with your guests.',
    '<div class="fl-stars" aria-hidden="true"></div>',
    '<div class="fl-clockbox" role="timer" aria-label="Time left until midnight on 31 December, India time"><p>Until midnight · 31 December</p><div class="fl-count"><div><b>00</b><span>Days</span></div><div><b>00</b><span>Hours</span></div><div><b>00</b><span>Minutes</span></div><div><b>00</b><span>Seconds</span></div></div></div>',
    'Three New Year’s Eve designs', 'Each one is original artwork, with its own opening, colours and type. Tap a phone to watch the full demo.',
    ['midnight-gold-nye-001', 'midnight-gala-nye-001', 'sparkle-nye-001'], STEPS,
    '<a class="fl-other" href="/christmas"><img src="/img/occasions/christmas-300.webp" alt="" width="84" height="84" loading="lazy"><span><b>Christmas invitations →</b><span>Light the tree, untie the ribbon or tap a golden bauble.</span></span></a>')

(ROOT / 'public/christmas.html').write_text(xmas)
(ROOT / 'public/new-years-eve.html').write_text(nye)
print('written')
