# One-off helper: writes the inner marketing pages with a shared <head>/chrome.
# Pages are plain static HTML; the Worker injects header, footer and bottom nav.
import pathlib
OUT = pathlib.Path(__file__).resolve().parent.parent / 'public'
def page(file, slug, title, desc, body, script=None, canonical=None, robots=None):
    canon = canonical if canonical is not None else f'https://nyotly.com/{slug}'
    html = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{f'<link rel="canonical" href="{canon}">' if canon else ''}
{f'<meta name="robots" content="{robots}">' if robots else ''}
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://nyotly.com/logo.png">
<meta name="theme-color" content="#F7F1E7">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/site.css">
</head>
<body data-page="{slug.split('/')[0] or 'home'}">
<site-header></site-header>
<main id="main">
{body}
</main>
<site-footer></site-footer>
<site-bottom-nav></site-bottom-nav>
<script type="module" src="/js/{script or 'site'}.js"></script>
</body>
</html>
'''
    (OUT / file).write_text(html)

page('invitations.html', 'invitations', 'All Invitation Designs · NYOTLY', 'Browse premium digital invitation designs for weddings, engagements, birthdays, pujas and more.', '''
<section class="page-hero"><div class="wrap">
  <h1 id="cat-title">All Invitations</h1>
  <p id="cat-sub">Premium, interactive invitation designs. Preview any live design for free.</p>
  <div class="toolbar">
    <label class="search"><span class="sr-only">Search designs</span><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM20 20l-4.4-4.4"/></svg><input id="q" type="search" placeholder="Search designs, occasions, styles" autocomplete="off"></label>
    <nav class="filters" id="filters" aria-label="Filter by occasion"></nav>
  </div>
</div></section>
<section class="wrap"><p class="result-count" id="count" aria-live="polite"></p><div class="grid-cards" id="grid"></div></section>''', 'catalogue')

page('design.html', 'design', 'Invitation design · NYOTLY', 'An interactive NYOTLY invitation design.', '''
<section class="page-hero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/invitations">Invitations</a></nav></div></section>
<section class="wrap" id="detail"></section>''', 'design', canonical='')

page('hub.html', 'hub', 'My Hub · NYOTLY', 'Your invitations, orders, favourites and details — no account needed.', '''
<section class="page-hero"><div class="wrap"><h1>My Hub</h1><p>Everything in one place — no account or password needed. Favourites and recently viewed designs are saved on this device.</p></div></section>
<section class="wrap">
  <div class="hub-grid">
    <a class="hub-tile" href="#orders"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 7h14l-1.5 12.5H6.5zM9 7a3 3 0 0 1 6 0"/></svg><b>My Orders</b><span>Find a purchase</span></a>
    <a class="hub-tile" href="#invitations"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M3.5 6.5h17v12h-17zM3.5 7l8.5 6.5L20.5 7"/></svg><b>My Invitations</b><span>Open your editor</span></a>
    <a class="hub-tile" href="#favourites"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.2a4.3 4.3 0 0 1 7.5 2.6C19.5 15.4 12 20 12 20z"/></svg><b>My Favourites</b><span id="fav-sub">Saved designs</span></a>
    <a class="hub-tile" href="#recent"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5a8.5 8.5 0 1 0 0 17 8.5 8.5 0 0 0 0-17zM12 7.5V12l3 2"/></svg><b>Recently Viewed</b><span>Pick up where you left off</span></a>
    <a class="hub-tile" href="#details"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4a4 4 0 1 0 0 8 4 4 0 0 0 0-8zM4 20.5c1.4-3.6 4.4-5.5 8-5.5s6.6 1.9 8 5.5"/></svg><b>My Details</b><span>Contact information</span></a>
    <a class="hub-tile" href="/help"><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.5a8.5 8.5 0 1 0 0 17 8.5 8.5 0 0 0 0-17zM9.6 9.5a2.5 2.5 0 1 1 3.4 2.3c-.6.3-1 .8-1 1.5v.7M12 17h.01"/></svg><b>Help &amp; Support</b><span>FAQs and contact</span></a>
  </div>
  <div class="hub-sec" id="invitations"><h2>My Invitations</h2>
    <p>After purchase you receive two links: a public guest link and a <b>private editing link</b>. Paste your private link below to open your invitation editor. We never store it on this device.</p>
    <form class="link-form" id="open-link"><label class="sr-only" for="owner-link">Your private editing link</label><input id="owner-link" type="url" placeholder="https://nyotly.com/manage#t=…" autocomplete="off" spellcheck="false"><button class="btn btn-wine" type="submit">Open editor</button></form>
    <p class="form-msg" id="link-msg" role="status"></p></div>
  <div class="hub-sec" id="orders"><h2>My Orders</h2><p>Online checkout is being set up. Once it opens, your order confirmation will show both links and you’ll be able to look up an order here with your order number and email.</p></div>
  <div class="hub-sec" id="favourites"><h2>My Favourites</h2><p id="fav-empty">Tap the heart on any design to save it here.</p><div class="grid-cards" id="fav-grid"></div></div>
  <div class="hub-sec" id="recent"><h2>Recently Viewed</h2><p id="recent-empty">Designs you open will appear here.</p><div class="grid-cards" id="recent-grid"></div></div>
  <div class="hub-sec" id="details"><h2>My Details</h2><p>You’ll enter your name and contact details at checkout — they’re used only for your order and invitation. There’s no account to create and nothing to remember.</p></div>
</section>''', 'hub')

page('pricing.html', 'pricing', 'Pricing · NYOTLY', 'NYOTLY pricing for interactive digital invitations.', '''
<section class="page-hero"><div class="wrap"><h1>Pricing</h1><p>Simple, per-event pricing. No subscriptions and no account required.</p></div></section>
<section class="wrap prose">
  <div class="notice"><b>Prices are being finalised.</b> We’ll publish them here when online checkout opens. Until then, every live design can be previewed in full for free.</div>
  <h2>What every invitation includes</h2>
  <ul><li>Your own invitation link to share on WhatsApp and anywhere else</li><li>A private editing link — change details any time; guests see updates after you save</li><li>Animated opening, countdown, event schedule, venue directions and gallery (as included in the design)</li><li>Guest RSVP with headcount and spreadsheet download, where enabled</li><li>No account, no password, no app for your guests</li></ul>
  <div class="cta-row"><a class="btn btn-wine" href="/invitations">Explore Designs</a><a class="btn btn-outline" href="/preview/royal-burgundy-wedding-001">Watch Demo</a></div>
</section>''')

page('about.html', 'about', 'About NYOTLY', 'NYOTLY creates beautiful, interactive digital invitations for Indian celebrations.', '''
<section class="page-hero"><div class="wrap"><h1>About NYOTLY</h1><p>Where invitations become celebrations.</p></div></section>
<section class="wrap prose">
  <p>An invitation is the first moment of every celebration. NYOTLY brings the feeling of receiving a beautiful printed invitation — the envelope, the seal, the reveal — to the phone in every guest’s hand.</p>
  <p>Choose a design, fill in a short friendly form, and share one link. Your guests open an animated invitation with every detail they need: functions, timings, venues, directions, photos and RSVP.</p>
  <h2>What we believe</h2>
  <ul><li><b>Beauty first.</b> Original artwork and refined typography, made for Indian celebrations.</li><li><b>No friction.</b> No accounts, no passwords, no apps.</li><li><b>Your data, respected.</b> Private by default; only what you publish is shown to guests.</li></ul>
  <div class="cta-row"><a class="btn btn-wine" href="/invitations">Explore Designs</a></div>
</section>''')

page('help.html', 'help', 'Help & FAQs · NYOTLY', 'Answers to common questions about NYOTLY digital invitations.', '''
<section class="page-hero"><div class="wrap"><h1>Help &amp; FAQs</h1><p>Quick answers about creating, editing and sharing your invitation.</p></div></section>
<section class="wrap prose">
  <details><summary>Do I need to create an account?</summary><p>No. After purchase you get a private editing link. Keep it safe — anyone with it can edit your invitation. You can replace it from the editor at any time.</p></details>
  <details><summary>Can I edit my invitation after sharing it?</summary><p>Yes. Make your changes and press <b>Save changes</b>. Guests keep seeing the previous version until you save, then the same link shows the update.</p></details>
  <details><summary>Can I change the design after purchase?</summary><p>The design you purchase stays locked to keep your invitation consistent. You can change all your text, dates, venues and photos.</p></details>
  <details><summary>How do guests RSVP?</summary><p>Guests tap the RSVP seal on your invitation and reply — no login needed. You’ll see responses and the total headcount in your editor, and can download them as a spreadsheet.</p></details>
  <details><summary>Are my photos private?</summary><p>Photos you upload stay private until you save them into your invitation. Only photos in your published invitation are visible to guests.</p></details>
  <details><summary>Does the invitation play sound automatically?</summary><p>Never. Sound is off by default and guests can switch it on themselves.</p></details>
  <h2 id="contact">Contact us</h2>
  <p>Our support email and WhatsApp line are being set up and will be listed here very soon.</p>
</section>''')

page('legal.html', 'legal', 'Privacy, Terms & Refunds · NYOTLY', 'How NYOTLY handles your data, and our terms and refund policy.', '''
<section class="page-hero"><div class="wrap"><h1>Privacy, Terms &amp; Refunds</h1><p>Plain-language summaries. Full policies will be published before online payments open.</p></div></section>
<section class="wrap prose">
  <h2 id="privacy">Privacy</h2>
  <ul><li>We collect only what you enter into your invitation, RSVP replies from your guests, and photos you upload.</li><li>Uploaded photos are private until you publish them in your invitation.</li><li>We don’t require accounts and we don’t sell personal data.</li><li>Your private editing link is stored only as a one-way scrambled code; we cannot read it.</li><li>Website analytics are privacy-friendly and don’t use advertising cookies.</li></ul>
  <h2 id="terms">Terms &amp; Conditions</h2>
  <p>Our full terms will be published here before online payments open.</p>
  <h2 id="refunds">Refund Policy</h2>
  <p>Our refund policy will be published here before online payments open.</p>
</section>''')
page('finder.html', 'finder', 'Invitation Finder · NYOTLY', 'Answer three quick questions and find invitation designs for your celebration.', '''
<section class="page-hero"><div class="wrap"><h1>Invitation Finder</h1><p>Answer three quick questions and we’ll suggest designs. Completely optional — you can always <a href="/invitations">browse every design</a>.</p></div></section>
<section class="wrap" style="padding-bottom:64px">
  <form class="finder" id="finder-form" novalidate>
    <div class="progress" aria-hidden="true"><span id="finder-bar"></span></div>
    <p class="finder-step-label" id="finder-label">Step 1 of 3</p>
    <div id="finder-steps"></div>
    <div class="finder-result" id="finder-result" hidden tabindex="-1"></div>
    <div class="finder-actions" id="finder-actions">
      <button type="button" class="btn btn-outline btn-sm" id="finder-back" hidden>Back</button>
      <button type="submit" class="btn btn-wine btn-sm" id="finder-next" disabled>Continue</button>
    </div>
  </form>
</section>''', 'finder')
page('occasions.html', 'occasions', 'All Occasions · NYOTLY', 'Explore digital invitations for every occasion.', '''
<section class="page-hero occ-hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb" id="occ-crumbs"><a href="/">Home</a><span aria-hidden="true">/</span><a href="/occasions">Occasions</a></nav>
  <h1 id="occ-h1">Every Occasion</h1>
  <p id="occ-sub">Find the perfect invitation for every special moment.</p>
  <label class="search occ-search"><span class="sr-only">Search occasions</span><svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4.5a6.5 6.5 0 1 0 0 13 6.5 6.5 0 0 0 0-13zM20 20l-4.4-4.4"/></svg><input id="occ-q" type="search" placeholder="Search occasions, festivals, traditions — e.g. Griha Pravesh, Mehndi, Eid" autocomplete="off"></label>
</div></section>
<section class="wrap occ-main" id="occ-app" aria-live="polite"></section>''', 'occasions', canonical='https://nyotly.com/occasions')
print('pages written')
