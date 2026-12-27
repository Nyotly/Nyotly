# Writes the policy pages (terms, privacy, refunds, delivery, contact, legal index) and the pricing page.
# Business details live in ONE place below — update them and re-run:  python3 scripts/make-legal.py
import pathlib, html

OUT = pathlib.Path(__file__).resolve().parent.parent / 'public'

BUSINESS = {
    'brand': 'NYOTLY',
    'legal_name': '',            # e.g. "Firstname Lastname (sole proprietor), trading as NYOTLY" — shown when filled in
    'address': '',               # registered / business address — shown when filled in
    'phone': '',                 # support phone — shown when filled in
    'email': 'support@nyotly.com',
    'grievance_officer': '',     # name of the person responsible for complaints — shown when filled in
    'jurisdiction': '',          # city whose courts have jurisdiction, e.g. "Mumbai" — shown when filled in
    'price': 499,
    'effective': '25 November 2026',
    'support_hours': 'Monday to Saturday, 10:00 am – 7:00 pm IST',
}
B = BUSINESS
E = lambda s: html.escape(str(s))
MAIL = f'<a href="mailto:{E(B["email"])}">{E(B["email"])}</a>'
OPERATOR = E(B['legal_name']) if B['legal_name'] else f'{B["brand"]}'


def page(file, slug, title, desc, body):
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://nyotly.com/{slug}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://nyotly.com/logo.png">
<meta name="theme-color" content="#F7F1E7">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="preload" href="/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/instrument-serif-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fonts/fonts.css">
<link rel="stylesheet" href="/site.css">
</head>
<body data-page="{slug.split('/')[0] or 'home'}">
<site-header></site-header>
<main id="main">
{body}
</main>
<site-footer></site-footer>
<site-bottom-nav></site-bottom-nav>
<script type="module" src="/js/site.js"></script>
</body>
</html>
'''
    (OUT / file).write_text(doc)


def legal(file, slug, title, intro, sections):
    toc = ''.join(f'<li><a href="#{sid}">{E(h)}</a></li>' for sid, h, _ in sections)
    body = ''.join(f'<h2 id="{sid}">{E(h)}</h2>\n{content}\n' for sid, h, content in sections)
    page(file, slug, f'{title} · NYOTLY', intro, f'''
<section class="page-hero"><div class="wrap"><h1>{E(title)}</h1><p>{E(intro)}</p><p class="legal-date">Last updated: {E(B["effective"])}</p></div></section>
<section class="wrap prose legal">
  <nav class="legal-toc" aria-label="On this page"><ol>{toc}</ol></nav>
{body}
  <p class="legal-more">Related: <a href="/terms">Terms &amp; Conditions</a> · <a href="/privacy">Privacy Policy</a> · <a href="/refund-policy">Refund &amp; Cancellation</a> · <a href="/delivery-policy">Delivery Policy</a> · <a href="/contact">Contact us</a></p>
</section>''')


who = f'{OPERATOR} (“NYOTLY”, “we”, “us”)'
contact_lines = ''.join(x for x in [
    f'<li>Email: {MAIL}</li>',
    f'<li>Phone: <a href="tel:{E(B["phone"].replace(" ", ""))}">{E(B["phone"])}</a></li>' if B['phone'] else '',
    f'<li>Address: {E(B["address"])}</li>' if B['address'] else '',
])

# ───────────────────────── Terms ─────────────────────────
legal('terms.html', 'terms', 'Terms & Conditions',
      'The agreement between you and NYOTLY when you use nyotly.com or buy an invitation.', [
    ('about', 'About these terms', f'''<p>These terms apply to nyotly.com and to every invitation created with it. The service is operated by {who}. By using the website or buying an invitation you agree to these terms. If you do not agree, please do not use the service.</p>'''),
    ('service', 'What we provide', '''<p>NYOTLY sells <b>interactive invitation websites</b>: a personalised, animated web page for your event (for example a wedding, birthday, housewarming, puja or baby ceremony) that your guests open from a link. Depending on the design it can include an opening animation, background music, event schedule, venues and maps, photo gallery, countdown and guest RSVP.</p>
<p>Every live design can be previewed in full, free of charge, before you buy. What you see in the live demo is what you get, with your own details.</p>'''),
    ('eligibility', 'Who can buy', '<p>You must be at least 18 years old and able to enter into a binding contract under Indian law to buy an invitation.</p>'),
    ('price', 'Prices and payment', f'''<ul>
<li>The price of each invitation website is <b>₹{B["price"]}</b> per invitation (one event), unless a different price is shown on the design at the time of purchase.</li>
<li>Prices are in Indian Rupees (INR) and include applicable taxes, if any. There are no subscriptions and no hidden charges.</li>
<li>Payments are processed securely by our payment partner, Razorpay, using UPI, cards, net banking or wallets. We never see or store your full card or bank details.</li>
<li>Your order is confirmed once the payment is successful.</li></ul>'''),
    ('delivery', 'Delivery', '<p>Your invitation is delivered digitally. Please see our <a href="/delivery-policy">Delivery Policy</a>.</p>'),
    ('links', 'Your two links', '''<p>After purchase you receive two links:</p>
<ul><li><b>Guest link</b> — the public link you share with your guests.</li>
<li><b>Private editing link</b> — lets you change your invitation and see RSVP replies. Anyone who has this link can edit your invitation, so keep it private. If it is lost or shared by mistake, contact us and we will replace it after verifying your purchase.</li></ul>
<p>No account or password is needed. Changes you make become visible to guests only after you press <b>Save</b>.</p>'''),
    ('content', 'Your content', '''<p>You are responsible for the names, text, photos and other content you add to your invitation. You confirm that you have the right to use it and that it is not unlawful, hateful, obscene, defamatory or infringing anyone’s rights. We may remove content or disable an invitation that breaks these rules or the law.</p>
<p>You keep ownership of your content. You give us permission to store and display it only to run your invitation.</p>'''),
    ('ip', 'Designs, artwork and music', '''<p>The invitation designs, artwork, animations, code and the music provided with the designs belong to NYOTLY or are licensed to us. When you buy an invitation you receive a personal, non-transferable licence to use that design and its music for your event invitation on nyotly.com. You may not copy, resell or reuse the designs, artwork or music elsewhere.</p>'''),
    ('availability', 'How long your invitation stays online', '''<p>Your invitation stays online for at least <b>12 months after your event date</b>. After that it may be archived and its photos and RSVP replies deleted. You can download your RSVP replies at any time from your private editing link.</p>
<p>We work hard to keep the service available at all times, but short interruptions for maintenance or reasons outside our control (for example internet or hosting outages) can happen.</p>'''),
    ('refunds', 'Cancellations and refunds', '<p>Please see our <a href="/refund-policy">Refund &amp; Cancellation Policy</a>.</p>'),
    ('liability', 'Limitation of liability', '''<p>The service is provided “as is”. To the extent permitted by law, NYOTLY is not liable for indirect or consequential losses (for example a guest not seeing an invitation in time), and our total liability for any claim relating to an invitation is limited to the amount you paid for that invitation.</p>'''),
    ('changes', 'Changes to these terms', '<p>We may update these terms from time to time. The version in force at the time of your purchase applies to that purchase. The date at the top shows when they were last changed.</p>'),
    ('law', 'Governing law', f'<p>These terms are governed by the laws of India. Any dispute will be subject to the exclusive jurisdiction of the courts {"at " + E(B["jurisdiction"]) if B["jurisdiction"] else "in India"}.</p>'),
    ('contact', 'Contact', f'<ul>{contact_lines}</ul>'),
])

# ───────────────────────── Privacy ─────────────────────────
legal('privacy.html', 'privacy', 'Privacy Policy',
      'What information NYOTLY collects, why, who we share it with, and the choices you have.', [
    ('summary', 'In short', '''<ul><li>We collect only what is needed to create your invitation, take payment and collect your guests’ RSVPs.</li>
<li>We do not sell personal data and we do not use advertising cookies.</li>
<li>Photos you upload stay private until you publish them in your invitation.</li></ul>'''),
    ('who', 'Who we are', f'<p>This policy explains how {who} handles personal data on nyotly.com, in line with the Information Technology Act, 2000 and the Digital Personal Data Protection Act, 2023.</p>'),
    ('collect', 'What we collect', '''<h3>When you buy and create an invitation</h3>
<ul><li>Your name, email address and phone number (to deliver your links and support you).</li>
<li>The details you enter in your invitation: names, dates, venues, messages and photos.</li>
<li>Payment status and order reference from Razorpay. We do not receive or store your card, UPI PIN or bank login details.</li></ul>
<h3>When a guest replies (RSVP)</h3>
<ul><li>The guest’s name, whether they are attending, the number of guests and an optional message. These are visible only to the invitation’s owner.</li></ul>
<h3>Automatically</h3>
<ul><li>Basic technical data needed to run and protect the website (such as IP address, browser type and pages visited), including privacy-friendly analytics from Cloudflare Web Analytics that do not use cookies.</li>
<li>Your device remembers some choices locally (for example favourite designs and your music on/off choice). This stays on your device.</li></ul>'''),
    ('use', 'How we use it', '''<ul><li>To create, show and host your invitation and its RSVP replies.</li>
<li>To process payments, deliver your links and provide support.</li>
<li>To prevent misuse (for example spam RSVPs) and keep the service secure.</li>
<li>To meet legal obligations, such as keeping payment records.</li></ul>
<p>We will not send marketing messages without your consent.</p>'''),
    ('share', 'Who we share it with', '''<p>We share data only with service providers who help us run NYOTLY, under their own security and privacy commitments:</p>
<ul><li><b>Razorpay</b> — payment processing.</li>
<li><b>Mithila Jodi</b> — only if you enter your Mithila Jodi mobile number to claim the member discount: we send that number to Mithila Jodi’s server, which answers only yes or no. We keep it only as a protected one-way code, so the discount is used once per member.</li>
<li><b>Cloudflare</b> — website hosting, security and analytics.</li>
<li><b>Supabase</b> — secure database and photo storage.</li>
<li><b>Google</b> — fonts, and maps when an invitation shows a venue map (Google receives the visitor’s IP address and may set its own cookies when the map is shown).</li></ul>
<p>We may also disclose information when required by law. Some providers may process data outside India with appropriate safeguards.</p>'''),
    ('retention', 'How long we keep it', '''<ul><li>Invitations, photos and RSVP replies: for as long as the invitation is online — at least 12 months after the event — and then deleted.</li>
<li>Payment and order records: as long as required by tax and accounting laws.</li>
<li>You can ask us to delete your invitation and its data sooner (see below).</li></ul>'''),
    ('rights', 'Your rights and choices', f'''<p>You can ask us to access, correct or delete your personal data, or withdraw consent, by writing to {MAIL}. Guests who replied to an invitation can ask the invitation’s owner or us to remove their reply. We will respond within 30 days.</p>'''),
    ('security', 'Security', '<p>Data is encrypted in transit (HTTPS). Private editing links are stored only as a one-way code that even we cannot read. Uploaded photos are private until published. Access to our systems is restricted to authorised people.</p>'),
    ('children', 'Children', '<p>NYOTLY is meant for adults organising events. We do not knowingly collect data from children, other than names or photos that a parent or guardian chooses to include in an invitation.</p>'),
    ('grievance', 'Grievance Officer', f'''<p>For any complaint about your personal data, contact our Grievance Officer{": " + E(B["grievance_officer"]) if B["grievance_officer"] else ""} at {MAIL}. We aim to acknowledge complaints within 48 hours and resolve them within 30 days.</p>'''),
    ('changes', 'Changes to this policy', '<p>We may update this policy. The date at the top shows the latest version.</p>'),
])

# ───────────────────────── Refunds ─────────────────────────
legal('refund-policy.html', 'refund-policy', 'Refund & Cancellation Policy',
      'When you can cancel an order and how refunds work at NYOTLY.', [
    ('before', 'Try before you buy', '<p>Every live design has a free, full live demo. Please open the demo and check the design before buying, because invitations are digital products delivered instantly.</p>'),
    ('cancel', 'Cancellation', '''<p>You can cancel your order and get a <b>full refund within 7 days of purchase</b>, as long as you have <b>not yet shared your invitation’s guest link</b> or received any RSVP replies. Write to us from the email used for the purchase with your order reference.</p>'''),
    ('after', 'After the invitation has been shared', '<p>Once your invitation has been shared with guests (or has received RSVP replies), the order cannot be cancelled and is not refundable, because the product has been used. You can still edit your invitation as often as you like.</p>'),
    ('problems', 'If something goes wrong', '''<p>You will always get a full refund if:</p>
<ul><li>you were charged more than once for the same order;</li>
<li>the payment succeeded but you did not receive your invitation links and we cannot fix this within 48 hours; or</li>
<li>a technical problem on our side stops your invitation from working and we cannot fix it within 3 working days of your report.</li></ul>'''),
    ('process', 'How refunds are paid', f'''<ul><li>Approved refunds are initiated within <b>2 working days</b> and credited to the original payment method (UPI, card, net banking or wallet).</li>
<li>Your bank may take <b>5–7 working days</b> after that to show the money in your account.</li>
<li>To request a cancellation or refund, email {MAIL} with your order reference.</li></ul>'''),
])

# ───────────────────────── Delivery ─────────────────────────
legal('delivery-policy.html', 'delivery-policy', 'Delivery Policy',
      'How and when your NYOTLY invitation is delivered.', [
    ('digital', 'Digital delivery — nothing is shipped', '<p>NYOTLY sells digital invitation websites only. <b>No physical product is shipped</b> and there are no shipping charges.</p>'),
    ('when', 'When you receive it', '''<p>As soon as your payment is successful you receive your <b>guest link</b> and your <b>private editing link</b> on screen, and by email. Delivery is normally <b>instant</b> and always within <b>24 hours</b>.</p>'''),
    ('missing', 'If you did not receive your links', f'<p>Check your spam folder first. If they still haven’t arrived within 24 hours, email {MAIL} with your payment reference and we will send them again. If we cannot deliver them, you will receive a full refund (see our <a href="/refund-policy">Refund &amp; Cancellation Policy</a>).</p>'),
    ('where', 'Where we deliver', '<p>Invitations can be bought from anywhere in India and opened by guests anywhere in the world on any modern phone or computer.</p>'),
])

# ───────────────────────── Contact ─────────────────────────
details = ''.join(x for x in [
    f'<div class="contact-card"><h2>Email</h2><p>{MAIL}</p><p class="muted">We reply within 1 working day.</p></div>',
    f'<div class="contact-card"><h2>Phone</h2><p><a href="tel:{E(B["phone"].replace(" ", ""))}">{E(B["phone"])}</a></p><p class="muted">{E(B["support_hours"])}</p></div>' if B['phone'] else '',
    f'<div class="contact-card"><h2>Address</h2><p>{E(B["address"])}</p></div>' if B['address'] else '',
    '<div class="contact-card"><h2>Social</h2><p><a href="https://www.instagram.com/nyotly/" target="_blank" rel="noopener">Instagram @nyotly</a><br><a href="https://www.facebook.com/TheNyotly" target="_blank" rel="noopener">Facebook @TheNyotly</a><br><a href="https://www.youtube.com/@nyotly" target="_blank" rel="noopener">YouTube @nyotly</a></p></div>',
])
page('contact.html', 'contact', 'Contact us · NYOTLY', 'Contact NYOTLY for help with your invitation, orders, refunds or anything else.', f'''
<section class="page-hero"><div class="wrap"><h1>Contact us</h1><p>Questions about a design, your order, a refund or your invitation? We’re happy to help.</p></div></section>
<section class="wrap prose">
  <div class="contact-grid">{details}</div>
  {f'<p class="muted">{OPERATOR} · operator of nyotly.com</p>' if B['legal_name'] else ''}
  <h2>Helpful links</h2>
  <ul><li><a href="/help">FAQs</a></li><li><a href="/pricing">Pricing</a></li><li><a href="/refund-policy">Refund &amp; Cancellation Policy</a></li><li><a href="/delivery-policy">Delivery Policy</a></li><li><a href="/terms">Terms &amp; Conditions</a></li><li><a href="/privacy">Privacy Policy</a></li></ul>
</section>''')

# ───────────────────────── Legal index (old /legal links) ─────────────────────────
page('legal.html', 'legal', 'Policies · NYOTLY', 'NYOTLY terms, privacy, refund and delivery policies.', '''
<section class="page-hero"><div class="wrap"><h1>Policies</h1><p>Everything about how NYOTLY works, in plain language.</p></div></section>
<section class="wrap prose">
  <ul class="policy-list">
    <li id="terms"><a href="/terms"><b>Terms &amp; Conditions</b><span>The agreement when you use NYOTLY or buy an invitation.</span></a></li>
    <li id="privacy"><a href="/privacy"><b>Privacy Policy</b><span>What we collect, why, and your choices.</span></a></li>
    <li id="refunds"><a href="/refund-policy"><b>Refund &amp; Cancellation Policy</b><span>When you can cancel and how refunds work.</span></a></li>
    <li id="delivery"><a href="/delivery-policy"><b>Delivery Policy</b><span>How and when your invitation is delivered.</span></a></li>
    <li id="contact"><a href="/contact"><b>Contact us</b><span>Email and other ways to reach us.</span></a></li>
  </ul>
</section>''')

# ───────────────────────── Pricing ─────────────────────────
page('pricing.html', 'pricing', 'Pricing · NYOTLY', f'Every NYOTLY interactive invitation website is ₹{B["price"]} per event. No subscriptions, no account needed.', f'''
<section class="page-hero"><div class="wrap"><h1>Pricing</h1><p>One simple price for every design. Pay once per event — no subscriptions, no account needed.</p></div></section>
<section class="wrap prose">
  <div class="price-card">
    <p class="price-kicker">Interactive Invitation Website</p>
    <p class="price-amount">₹{B["price"]}<span> per invitation</span></p>
    <p class="price-note">Inclusive of applicable taxes. One event, one invitation.</p>
    <ul><li>Your own invitation link to share on WhatsApp and anywhere else</li><li>A private editing link — change details any time; guests see updates after you save</li><li>Animated opening, background music, event schedule, venues with maps, gallery and countdown (as included in the design)</li><li>Guest RSVP with headcount and spreadsheet download</li><li>Online for at least 12 months after your event</li><li>No account, no password, no app for your guests</li></ul>
    <div class="cta-row"><a class="btn btn-wine" href="/invitations">Choose a design</a><a class="btn btn-outline" href="/preview/royal-burgundy-wedding-001">Watch a demo</a></div>
  </div>
  <h2>Good to know</h2>
  <ul><li>Every live design can be previewed in full for free before you buy.</li><li>Payments are processed securely by Razorpay (UPI, cards, net banking, wallets).</li><li>Delivered instantly online — see our <a href="/delivery-policy">Delivery Policy</a>.</li><li>Changed your mind before sharing? See our <a href="/refund-policy">Refund &amp; Cancellation Policy</a>.</li></ul>
</section>''')

print('pages written')
