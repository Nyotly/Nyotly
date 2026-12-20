#!/usr/bin/env python3
# NOTE (20 Dec 2026): superseded by the hand-written v2 pages (festive2.css / js/festive2.js). Running this would overwrite them.
"""Writes the seasonal collection pages public/christmas.html and public/new-years-eve.html (Dec 2026).

Christmas  — "the window and the advent calendar": a frosted night window with snow and a twinkling tree;
             the three designs sit behind advent doors (24, 25, 26 December) that guests open.
New Year   — "the last hour": a split-flap departure board counting down to midnight, a sky that launches a
             firework wherever you tap, and a clock dial whose hand picks between the three designs.

Names, summaries and covers are read from the template configs. Price and visibility are filled in the browser
from the live catalogue (public/js/festive.js); without JavaScript every design is still listed with its links."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
T = ROOT / 'public/engine/templates'
OPEN = {'tree': 'Light the tree', 'ribbon': 'Untie the ribbon', 'bauble': 'Tap the bauble', 'clock': 'The clock strikes twelve', 'chandelier': 'Light the chandelier', 'fireworks': 'Fireworks over the city'}


def cfg(id):
    s = (T / id / 'config.js').read_text()
    g = lambda k: re.search(k + r':\s*"((?:[^"\\]|\\.)*)"', s).group(1)
    return dict(id=id, name=g('name'), summary=g('summary'), opening=OPEN[re.search(r"opening: '(\w+)'", s).group(1)], cover=re.search(r"cover: '([^']+)'", s).group(1))


def body(d):
    return f'''<h3>{d['name']}</h3>
          <p class="fl-open">{d['opening']}</p>
          <p class="fl-sum">{d['summary']}</p>
          <p class="fl-price"><b>₹499</b> <small>per invitation</small></p>
          <div class="fl-acts"><a class="btn btn-wine" href="/build#new={d['id']}">Buy</a><a class="btn btn-outline" href="/preview/{d['id']}">Preview</a><a class="btn btn-text" href="/invitations/{d['id']}">Details</a></div>'''


def phone(d, eager=False):
    return f'''<a class="fl-ph" href="/preview/{d['id']}" aria-label="Watch the demo of {d['name']}"><img src="/img/designs/{d['id']}-phone-400.webp" alt="" width="400" height="866" loading="{'eager' if eager else 'lazy'}" decoding="async"></a>'''


def head(slug, title, desc, og, theme):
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
<meta name="theme-color" content="{theme}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
<link rel="stylesheet" href="/festive.css">
<script src="/js/track.js" defer></script>
</head>
<body data-page="{slug}">
<site-header></site-header>
'''


FOOT = '''<site-footer></site-footer>
<site-bottom-nav></site-bottom-nav>
<script type="module" src="/js/site.js"></script>
<script type="module" src="/js/festive.js"></script>
</body>
</html>
'''
NONE = '<p class="fl-none" hidden>These designs are being prepared. Please look again soon, or <a href="/invitations">browse all designs</a>.</p>'

# ───────────────────────────── Christmas ─────────────────────────────
X = [cfg(i) for i in ['enchanted-christmas-001', 'manor-christmas-001', 'soiree-christmas-001']]
DOORS = [('24', 'Christmas Eve', 'xd-green'), ('25', 'Christmas Day', 'xd-red'), ('26', 'Boxing Day', 'xd-gold')]


def door(d, k):
    n, day, tone = DOORS[k]
    return f'''      <article class="fl-card xm-day {tone}" data-id="{d['id']}" style="--k:{k}">
        <div class="xm-frame">
          {phone(d)}
          <button type="button" class="xm-door" aria-expanded="false" aria-label="Open door {n}: {d['name']}"><span class="xm-door-in"><span class="xm-num">{n}</span><span class="xm-dayname">{day}</span><span class="xm-knob" aria-hidden="true"></span></span></button>
        </div>
        <div class="xm-text">
          {body(d)}
        </div>
      </article>'''


TAGS = [('Open a door', 'Watch the full demo of each design for free, then press Buy.'),
        ('Fill in the evening', 'A short builder asks for the gathering, the hosts, the date and the venue. Pay once, edit any time.'),
        ('Send it on WhatsApp', 'Guests open it on their phones and reply; you see every answer and the headcount.')]

xmas = head('christmas', 'Christmas Invitations Online · Christmas Party & Dinner Invitation Websites · NYOTLY',
            'Three new Christmas invitation websites: light the tree, untie the ribbon or tap a golden bauble to open. With programme, venue map, countdown and RSVP. ₹499 per invitation.',
            '/img/designs/enchanted-christmas-og.jpg', '#13281E') + f'''<main id="main" class="fl fl-xmas">
<section class="xm-hero" aria-labelledby="xm-h1">
  <canvas class="xm-snow" aria-hidden="true"></canvas>
  <div class="wrap xm-hero-in">
    <div class="xm-copy">
      <p class="fl-kick">The Christmas collection · 2026</p>
      <h1 class="fl-h1" id="xm-h1">Christmas invitations that <em>open like a gift</em></h1>
      <p class="fl-lead">For Christmas Eve dinner, lunch on the day or carols by the tree. Each design begins with a small ritual of its own.</p>
      <div class="fl-cta"><a class="btn btn-gold" href="#designs">Open the advent doors</a><a class="btn xm-ghost" href="/preview/{X[0]['id']}">Watch a demo</a></div>
    </div>
    <div class="xm-window" aria-hidden="true">
      <div class="xm-room"><img class="xm-tree" src="/engine/templates/enchanted-christmas-001/assets/tree.svg" alt="" width="400" height="640" fetchpriority="high"></div>
      <div class="xm-frost"></div>
      <div class="xm-sill"></div>
      <img class="xm-wreath" src="/engine/templates/manor-christmas-001/assets/wreath.svg" alt="" width="400" height="400">
    </div>
  </div>
</section>
<section class="xm-advent" id="designs" aria-labelledby="xm-designs">
  <div class="wrap">
    <p class="fl-kick">Three doors · three Christmases</p>
    <h2 class="fl-h2" id="xm-designs">Open a door to meet a design</h2>
    <p class="fl-sub">Each one is original artwork with its own opening, colours and type. Tap a door, then tap the phone for the full demo.</p>
    <div class="xm-cal fl-grid">
{chr(10).join(door(d, k) for k, d in enumerate(X))}
    </div>
    {NONE}
  </div>
</section>
<section class="xm-how" aria-labelledby="xm-how">
  <div class="wrap">
    <h2 class="fl-h2" id="xm-how">From door to doorstep</h2>
    <ol class="xm-tags">
      <li class="xm-string" aria-hidden="true"></li>
{chr(10).join(f'      <li class="xm-tag" style="--k:{k}"><span class="xm-tag-n">{k + 1}</span><b>{a}</b><span>{b}</span></li>' for k, (a, b) in enumerate(TAGS))}
    </ol>
  </div>
</section>
<section class="fl-turn" aria-label="New Year’s Eve collection">
  <div class="wrap"><a class="fl-other fl-other-nye" href="/new-years-eve"><img src="/img/occasions/new-years-eve-300.webp" alt="" width="96" height="96" loading="lazy"><span><small>After Christmas, the countdown</small><b>New Year’s Eve invitations →</b><span>A gold clock, a chandelier or fireworks over the city.</span></span></a></div>
</section>
</main>
''' + FOOT

# ───────────────────────────── New Year's Eve ─────────────────────────────
N = {i: cfg(i) for i in ['midnight-gala-nye-001', 'sparkle-nye-001', 'midnight-gold-nye-001']}
HOURS = [('midnight-gala-nye-001', '10', -60, 'For a black-tie gala'), ('sparkle-nye-001', '11', -30, 'For a rooftop party'), ('midnight-gold-nye-001', '12', 0, 'For the stroke of midnight')]


def flap(label):
    return f'<div class="ny-unit"><span class="ny-flaps"><span class="ny-f"><b>0</b></span><span class="ny-f"><b>0</b></span></span><small>{label}</small></div>'


def panel(id, hr, deg, for_):
    d = N[id]
    return f'''      <article class="fl-card ny-panel" data-id="{id}" data-deg="{deg}" id="ny-p-{hr}" role="tabpanel" aria-labelledby="ny-t-{hr}">
        {phone(d)}
        <div class="ny-text">
          <p class="ny-for">{hr}:00 PM{' · midnight' if hr == '12' else ''} — {for_}</p>
          {body(d)}
        </div>
      </article>'''


TIMELINE = [('9:00 PM', 'Choose your hour', 'Open each demo for free and pick the one that feels like your party.'),
            ('10:30 PM', 'Make it yours', 'A short builder asks for the party, the hosts, the date and the venue. Pay once, edit any time.'),
            ('11:45 PM', 'Send it out', 'Share one link on WhatsApp. Guests reply in seconds; you see every answer.'),
            ('12:00 AM', 'Happy New Year', 'Your invitation counts down with your guests, right to the stroke of twelve.')]

ticks = ''.join(f'<i style="--a:{a * 6}deg" class="{"big" if a % 5 == 0 else ""}"></i>' for a in range(60))
nye = head('new-years-eve', 'New Year’s Eve Invitations Online · NYE Party Invitation Websites · NYOTLY',
           'Three new New Year’s Eve invitation websites: a gold clock striking twelve, a chandelier lighting up or fireworks over the city. With countdown, programme, venue map and RSVP. ₹499 per invitation.',
           '/img/designs/midnight-gold-nye-og.jpg', '#0A0D1C') + f'''<main id="main" class="fl fl-nye">
<section class="ny-hero" aria-labelledby="ny-h1">
  <canvas class="ny-sky" aria-hidden="true"></canvas>
  <div class="wrap ny-hero-in">
    <p class="fl-kick">The New Year’s Eve collection · 2026</p>
    <h1 class="fl-h1" id="ny-h1">Invitations that count down <em>to midnight</em></h1>
    <div class="ny-board" role="timer" aria-label="Time left until midnight on 31 December, India time">
      <p class="ny-row"><span>Departing</span><b>2026</b><span class="ny-gate">Gate 31·12</span></p>
      <div class="ny-flapset">{flap('Days')}{flap('Hours')}{flap('Mins')}{flap('Secs')}</div>
      <p class="ny-row"><span>Arriving</span><b class="ny-next">2027</b><span class="ny-status">On time</span></p>
    </div>
    <p class="fl-lead">For a black-tie gala, a rooftop party or dinner with friends. Each design opens with a moment of its own, then counts down the hours with your guests.</p>
    <div class="fl-cta"><a class="btn btn-gold" href="#designs">Pick your hour</a><a class="btn ny-ghost" href="/preview/midnight-gold-nye-001">Watch a demo</a></div>
    <p class="ny-hint" aria-hidden="true">Tap the sky to launch a firework</p>
  </div>
</section>
<section class="ny-pick" id="designs" aria-labelledby="ny-designs">
  <div class="wrap">
    <p class="fl-kick">Three designs · three hours</p>
    <h2 class="fl-h2" id="ny-designs">Pick your hour</h2>
    <p class="fl-sub">Turn the clock to meet each design. Every one is original artwork with its own opening.</p>
    <div class="ny-stage">
      <div class="ny-dial" aria-hidden="true"><span class="ny-ticks">{ticks}</span><span class="ny-num n10">X</span><span class="ny-num n11">XI</span><span class="ny-num n12">XII</span><span class="ny-hand"></span><span class="ny-pin"></span></div>
      <div class="ny-tabs" role="tablist" aria-label="New Year’s Eve designs">
{chr(10).join(f'        <button type="button" role="tab" class="ny-tab" id="ny-t-{hr}" aria-controls="ny-p-{hr}" aria-selected="false" data-id="{id}"><span>{hr}:00</span>{N[id]["name"]}</button>' for id, hr, deg, f in HOURS)}
      </div>
      <div class="ny-panels fl-grid">
{chr(10).join(panel(*h) for h in HOURS)}
      </div>
      {NONE}
    </div>
  </div>
</section>
<section class="ny-night" aria-labelledby="ny-how">
  <div class="wrap">
    <h2 class="fl-h2" id="ny-how">How the night goes</h2>
    <ol class="ny-line">
{chr(10).join(f'      <li style="--k:{k}"><time>{t}</time><b>{a}</b><span>{b}</span></li>' for k, (t, a, b) in enumerate(TIMELINE))}
    </ol>
  </div>
</section>
<section class="fl-turn" aria-label="Christmas collection">
  <div class="wrap"><a class="fl-other fl-other-xmas" href="/christmas"><img src="/img/occasions/christmas-300.webp" alt="" width="96" height="96" loading="lazy"><span><small>Before midnight, Christmas</small><b>Christmas invitations →</b><span>Light the tree, untie the ribbon or tap a golden bauble.</span></span></a></div>
</section>
</main>
''' + FOOT

(ROOT / 'public/christmas.html').write_text(xmas)
(ROOT / 'public/new-years-eve.html').write_text(nye)
print('written')
