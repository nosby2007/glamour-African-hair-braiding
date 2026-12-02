#!/usr/bin/env python3
"""Builds the static pages of the Glamour site from tools/site.json.

Run from the repository root:  python3 tools/build.py
Edit prices, styles and photos in tools/site.json, then rebuild and commit the HTML.
"""
import html
import json
import pathlib
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "tools" / "site.json").read_text())
V = "20261202b"  # bump to bust caches after CSS/JS changes
e = html.escape


def photo(i, w=900):
    return f"{S['cdn']}f_auto,q_auto,c_fill,w_{w}/{S['photos'][i % len(S['photos'])]}"


def book(style=None):
    return S["book"] + (f"?style={urllib.parse.quote(style['name'])}" if style else "")


def page_url(style):
    return f"{style['slug']}-perry-ga.html"


ADDRESS = f"{S['street']}, {S['city']}, {S['state']} {S['zip']}"
MAPS_DIR = "https://www.google.com/maps/dir/?api=1&destination=" + urllib.parse.quote(ADDRESS)
MAP_EMBED = "https://www.google.com/maps?q=" + urllib.parse.quote(f"{S['name']}, {ADDRESS}") + "&output=embed"
MIN_PRICE = min(s["price"] for s in S["styles"])
WA = S["whatsapp"]
BTN_WA = 'class="btn btn-line" target="_blank" rel="noopener"'
BTN_WA_DARK = 'class="btn btn-line-dark" target="_blank" rel="noopener"'
BTN_BOOK = 'class="btn btn-gold" target="_blank" rel="noopener"'
ICON = {
    "phone": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
    "star": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 17.3l6.2 3.7-1.6-7 5.4-4.7-7.1-.6L12 2 9.1 8.7 2 9.3l5.4 4.7-1.6 7z"/></svg>',
    "cal": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 2v2H5a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6a2 2 0 0 0-2-2h-2V2h-2v2H9V2zm12 8v10H5V10z"/></svg>',
    "wa": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
    "msg": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H8l-4 4V6a2 2 0 0 1 2-2z"/></svg>',
}


def head(title, desc, path, extra_ld=None):
    canonical = S["base"] + ("" if path == "index.html" else path)
    ld = "".join(f'\n<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (extra_ld or []))
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#160b12">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{photo(0, 1200)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,500;0,600;1,500&family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="preconnect" href="https://res.cloudinary.com">
<link rel="stylesheet" href="styles.css?v={V}">
<link rel="stylesheet" href="platform.css?v={V}">{ld}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header" data-header>
  <div class="wrap header-inner">
    <a class="brand" href="index.html" aria-label="{e(S['name'])} home"><span class="brand-mark">G</span><span class="brand-text"><strong>GLAMOUR</strong><small>African Hair Braiding</small></span></a>
    <button class="menu-toggle" aria-expanded="false" aria-controls="nav"><span></span><span></span><span class="sr">Menu</span></button>
    <nav id="nav" class="nav" aria-label="Main">
      <a href="index.html">Home</a>
      <a href="services.html">Services &amp; prices</a>
      <a href="styles.html">Gallery</a>
      <a href="index.html#reviews">Reviews</a>
      <a href="contact.html">Contact</a>
      <a class="btn btn-gold nav-book" href="{book()}" target="_blank" rel="noopener">Book appointment</a>
    </nav>
  </div>
</header>
<main id="main">
"""


def footer():
    styles = "".join(f'<li><a href="{page_url(s)}">{e(s["title"])}</a></li>' for s in S["styles"] if s["featured"])
    return f"""</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <a class="brand brand-light" href="index.html"><span class="brand-mark">G</span><span class="brand-text"><strong>GLAMOUR</strong><small>African Hair Braiding</small></span></a>
      <p class="muted-light">Protective styles for Perry and Middle Georgia: knotless, box braids, twists, crochet and more.</p>
      <a class="btn btn-gold" href="{book()}" target="_blank" rel="noopener">Book appointment</a>
    </div>
    <div><h4>Explore</h4><ul><li><a href="index.html">Home</a></li><li><a href="services.html">Services &amp; prices</a></li><li><a href="styles.html">Gallery</a></li><li><a href="contact.html">Contact</a></li></ul></div>
    <div><h4>Popular styles</h4><ul>{styles}</ul></div>
    <div><h4>Visit</h4><ul class="contact-list">
      <li>{ICON['pin']}<a href="{MAPS_DIR}" target="_blank" rel="noopener">{e(S['street'])}<br>{e(S['city'])}, {S['state']} {S['zip']}</a></li>
      <li>{ICON['phone']}<a href="tel:{S['phoneE164']}">{S['phone']}</a></li>
      <li>{ICON['wa']}<a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li>
      <li>{ICON['star']}<a href="{S['google']['profile']}" target="_blank" rel="noopener">{S['google']['rating']} on Google</a></li>
    </ul></div>
  </div>
  <div class="wrap footer-bottom"><p>© <span data-year></span> {e(S['name'])}. All rights reserved.</p><p><a href="admin.html">Salon admin</a></p></div>
</footer>
<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp">{ICON['wa']}<span>WhatsApp us</span></a>
<div class="mobile-book"><a class="btn btn-gold" href="{book()}" target="_blank" rel="noopener">{ICON['cal']}Book now</a><a class="btn btn-line" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}WhatsApp</a><a class="btn btn-line btn-icon" href="tel:{S['phoneE164']}" aria-label="Call">{ICON['phone']}</a></div>
<script src="script.js?v={V}"></script>
<script type="module" src="app.js?v={V}"></script>
</body>
</html>
"""


def style_card(s, big=False):
    return f"""<article class="style-card{' style-card-big' if big else ''}">
  <a class="style-photo" href="{page_url(s)}"><img src="{photo(s['photo'], 1100 if big else 700)}" alt="{e(s['title'])} at {e(S['name'])} in Perry, GA" loading="lazy"></a>
  <div class="style-meta"><div><h3><a href="{page_url(s)}">{e(s['name'])}</a></h3><p class="price">From ${s['price']}</p></div>
  <a class="link-book" href="{book(s)}" target="_blank" rel="noopener">Book this style</a></div>
</article>"""


def info_strip():
    return f"""<section class="info-strip"><div class="wrap info-grid">
  <div>{ICON['star']}<strong>{S['google']['rating']} on Google</strong><span>from {S['google']['count']} reviews</span></div>
  <div>{ICON['cal']}<strong>Styles from ${MIN_PRICE}</strong><span>final price depends on size and length</span></div>
  <div>{ICON['pin']}<strong>{e(S['street'])}</strong><span>{e(S['city'])}, {S['state']} {S['zip']}</span></div>
</div></section>"""


FAQ = [
    ("How do I book an appointment?", f"Tap <strong>Book appointment</strong> or <strong>Book this style</strong>, pick an open time and enter your name, email and mobile number. No account is needed. You can also message us on <a href=\"{S['whatsapp']}\">WhatsApp</a> or call <a href=\"tel:{S['phoneE164']}\">{S['phone']}</a> and we will book you in."),
    ("Will I get a confirmation and a reminder?", "Yes. You receive a confirmation right after booking and a reminder before your visit, by email and by text if you add your mobile number. Reply STOP to any text to stop texts."),
    ("How much will my style cost?", "Each style starts at the price shown. The final price depends on the size, length, fullness and any add-ons you choose, and we confirm it with you before we start."),
    ("How do I change or cancel my appointment?", f"Use the private link in your confirmation email. Online changes close a few hours before the appointment; after that, please call <a href=\"tel:{S['phoneE164']}\">{S['phone']}</a>."),
    ("Can I bring a photo of the look I want?", f"Absolutely. Send it to us on <a href=\"{S['whatsapp']}\">WhatsApp</a> before your visit, or bring it with you, and we will talk through size, length and color before we start."),
]


def faq_block(title="Questions before you book"):
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": html.unescape(a.replace("<strong>", "").replace("</strong>", ""))}} for q, a in FAQ]}
    return f"""<section class="section" id="faq"><div class="wrap faq-layout">
  <div><p class="eyebrow">Good to know</p><h2>{title}</h2><p class="lead">Anything else on your mind? Message us on WhatsApp and we will get back to you.</p>
  <a {BTN_WA_DARK} href="{WA}">{ICON['wa']}Chat on WhatsApp</a></div>
  <div class="faq-list">{items}</div>
</div></section>""", ld


def cta_visit():
    return f"""<section class="section visit"><div class="wrap visit-grid">
  <div>
    <p class="eyebrow">Visit us</p><h2>Ready for your next style?</h2>
    <p class="lead">Choose a style and a time online, or send us a WhatsApp message and we will help you pick.</p>
    <div class="actions"><a {BTN_BOOK} href="{book()}">Book appointment</a><a {BTN_WA_DARK} href="{WA}">{ICON['wa']}Chat on WhatsApp</a></div>
    <ul class="contact-list dark">
      <li>{ICON['pin']}<a href="{MAPS_DIR}" target="_blank" rel="noopener">{e(ADDRESS)}</a></li>
      <li>{ICON['phone']}<a href="tel:{S['phoneE164']}">{S['phone']}</a></li>
      <li>{ICON['wa']}<a href="{WA}" target="_blank" rel="noopener">WhatsApp {S['phone']}</a></li>
      <li>{ICON['star']}<a href="{S['google']['profile']}" target="_blank" rel="noopener">{S['google']['rating']} on Google · see us on Maps</a></li>
      <li>{ICON['cal']}<span>Open times are shown live when you book</span></li>
    </ul>
  </div>
  <div class="map"><iframe title="Map to {e(S['name'])}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
</div></section>"""


def salon_ld():
    return {
        "@context": "https://schema.org", "@type": "BeautySalon", "@id": S["base"] + "#salon", "name": S["name"], "url": S["base"],
        "image": photo(0, 1200), "telephone": S["phoneE164"], "priceRange": "$$",
        "address": {"@type": "PostalAddress", "streetAddress": S["street"], "addressLocality": S["city"], "addressRegion": S["state"], "postalCode": S["zip"], "addressCountry": "US"},
        "areaServed": S["areas"], "sameAs": [S["google"]["profile"], "https://www.google.com/maps/search/?api=1&query=Glamour+African+Hair+braiding+Perry+GA&query_place_id=ChIJ_YbvxpPh84gROfKMBHfpXgk"],
        "aggregateRating": {"@type": "AggregateRating", "ratingValue": S["google"]["rating"], "reviewCount": S["google"]["count"]},
        "potentialAction": {"@type": "ReserveAction", "target": {"@type": "EntryPoint", "urlTemplate": S["book"], "actionPlatform": ["https://schema.org/DesktopWebPlatform", "https://schema.org/MobileWebPlatform"]}, "result": {"@type": "Reservation", "name": "Hair braiding appointment"}},
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["title"], "url": S["base"] + page_url(s)}, "priceSpecification": {"@type": "PriceSpecification", "minPrice": s["price"], "priceCurrency": "USD"}} for s in S["styles"]],
    }


def build_index():
    featured = [s for s in S["styles"] if s["featured"]][:5]
    grid = style_card(featured[0], big=True) + "".join(style_card(s) for s in featured[1:])
    faq, faq_ld = faq_block()
    chair = "".join(f'<figure class="chair-card"><img src="{photo(i, 600)}" alt="Recent braided style at {e(S["name"])}" loading="lazy"></figure>' for i in range(10))
    body = f"""
<section class="hero"><div class="wrap hero-grid">
  <div class="hero-copy">
    <p class="eyebrow eyebrow-gold">African hair braiding in Perry, GA</p>
    <h1>Protective styles,<br><em>beautifully finished.</em></h1>
    <p class="hero-lead">Knotless, box braids, twists, crochet and more, braided with neat parts and even tension for clients across Perry and Middle Georgia.</p>
    <div class="actions"><a {BTN_BOOK} href="{book()}">Book appointment</a><a {BTN_WA} href="{WA}">{ICON['wa']}Chat on WhatsApp</a></div>
    <a class="hero-rating" href="{S['google']['profile']}" target="_blank" rel="noopener"><span class="stars">★★★★★</span><span><strong>{S['google']['rating']}</strong> on Google · {S['google']['count']} reviews</span></a>
  </div>
  <div class="hero-art"><div class="arch"><img src="{photo(0, 900)}" alt="Braided style by {e(S['name'])} in Perry, Georgia" fetchpriority="high"></div>
  <div class="hero-badge"><strong>From ${MIN_PRICE}</strong><span>book online in a minute</span></div></div>
</div></section>
{info_strip()}

<section class="section"><div class="wrap">
  <div class="section-head split"><div><p class="eyebrow">Popular styles</p><h2>Find your next look</h2></div>
  <p class="lead">Prices start from a base rate and adjust to the length, size and fullness you choose. Pick a style to book it.</p></div>
  <div class="styles-grid">{grid}</div>
  <div class="center"><a class="btn btn-line-dark" href="services.html">See all styles and prices</a></div>
</div></section>

<section class="section dark" id="reviews"><div class="wrap reviews-grid">
  <div class="rating-block"><p class="eyebrow eyebrow-gold">What clients say</p><div class="big-rating">{S['google']['rating']}</div>
  <p class="muted-light">out of 5 on Google, from {S['google']['count']} reviews</p>
  <div class="actions"><a class="btn btn-gold" href="{S['google']['profile']}" target="_blank" rel="noopener">Read reviews on Google</a><a class="btn btn-line" href="{S['google']['review']}" target="_blank" rel="noopener">Write a review</a></div></div>
  <div><div id="testimonials-list" class="testimonials"><div class="review-invite"><p class="quote">“</p><h3>Loved your style?</h3><p class="muted-light">Your review helps other clients in Perry and Middle Georgia find us. It takes less than a minute.</p><a class="btn btn-gold btn-sm" href="{S['google']['review']}" target="_blank" rel="noopener">Leave a Google review</a> <a class="btn btn-line btn-sm" href="contact.html#testimonial-form">Share it here</a></div></div></div>
</div></section>

<section class="section"><div class="wrap about-grid">
  <figure class="about-photo"><img src="{photo(2, 900)}" alt="Finished braids at {e(S['name'])}" loading="lazy"></figure>
  <div><p class="eyebrow">Why Glamour</p><h2>Neat parts, gentle hands, braids that last</h2>
  <p class="lead">Every appointment starts with a short chat about the style, size and length you want. Then we take our time with clean parts and even tension, so your style looks polished and feels comfortable.</p>
  <ul class="checks"><li>Protective styles for every length and texture</li><li>Clear starting prices, confirmed before we begin</li><li>Online booking with reminders</li></ul>
  <a class="btn btn-line-dark" href="styles.html">See our work</a></div>
</div></section>

<section class="section tint"><div class="wrap">
  <div class="section-head split"><div><p class="eyebrow">Fresh from the chair</p><h2>Recent looks</h2></div><a class="text-link" href="styles.html">Open the full gallery →</a></div>
  <div class="chair-row" id="firebase-gallery">{chair}</div>
</div></section>

<section class="section"><div class="wrap media-grid">
  <div><p class="eyebrow">Inside Glamour</p><h2>See the work in motion</h2><p class="lead">A closer look at the care and detail behind every style.</p><a {BTN_BOOK} href="{book()}">Book your appointment</a></div>
  <div class="video-frame"><video controls playsinline preload="metadata" poster="{photo(0, 900)}"><source src="{S['video']}" type="video/mp4"></video></div>
</div></section>

<section class="section tint" id="booking"><div class="wrap">
  <div class="section-head"><p class="eyebrow">Appointments</p><h2>Book in under a minute</h2><p class="lead">No account needed. Only open times are shown, so your spot is held the moment you book.</p></div>
  <ol class="steps">
    <li><span>1</span><h3>Choose your style</h3><p>Pick the service you want; the final price depends on size, length and add-ons.</p></li>
    <li><span>2</span><h3>Pick a time</h3><p>See live availability and choose what suits you.</p></li>
    <li><span>3</span><h3>Get your confirmation</h3><p>By email, and by text if you add your mobile, plus a reminder before your visit.</p></li>
    <li><span>4</span><h3>Change plans easily</h3><p>Your confirmation has a private link to reschedule or cancel online.</p></li>
  </ol>
  <div class="center"><a {BTN_BOOK} href="{book()}">Book appointment</a></div>
</div></section>

{faq}
{cta_visit()}
"""
    title = "African Hair Braiding in Perry, GA | Glamour African Hair Braiding"
    desc = f"Knotless, box braids, tribal braids, twists, crochet and Ghana braids in Perry, GA. Rated {S['google']['rating']} on Google. Book online in a minute."
    return head(title, desc, "index.html", [salon_ld(), faq_ld]) + body + footer()


def build_services():
    cards = "".join(f"""<article class="service-card">
  <a href="{page_url(s)}" class="service-photo"><img src="{photo(s['photo'], 700)}" alt="{e(s['title'])} in Perry, GA" loading="lazy"></a>
  <div class="service-body"><h2><a href="{page_url(s)}">{e(s['name'])}</a></h2><p class="price">Starts at ${s['price']}</p><p>{e(s['short'])}</p>
  <div class="actions"><a class="btn btn-gold btn-sm" href="{book(s)}" target="_blank" rel="noopener">Book now</a><a class="text-link" href="{page_url(s)}">Details</a></div></div>
</article>""" for s in S["styles"])
    chips = "".join(f'<a class="chip" href="{page_url(s)}">{e(s["title"])}</a>' for s in S["styles"])
    faq, faq_ld = faq_block()
    body = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow eyebrow-gold">Braiding services and prices in Perry, GA</p>
<h1>Find your <em>next style</em></h1><p class="hero-lead">Every style starts from a base price that adjusts to the length, size and fullness you choose. Tap Book now on any style to pick a time.</p>
<div class="actions"><a {BTN_BOOK} href="{book()}">Book appointment</a><a {BTN_WA} href="{WA}">{ICON['wa']}Ask us on WhatsApp</a></div></div></section>
<section class="section"><div class="wrap"><div class="services-grid">{cards}</div>
<div class="chips-block"><h2 class="h3">Learn more about our styles</h2><div class="chips">{chips}</div></div></div></section>
{faq}
{cta_visit()}
"""
    return head("Braiding Services & Prices in Perry, GA | Glamour African Hair Braiding",
                "Prices and details for knotless, box braids, tribal braids, Marley and kinky twists, crochet and Ghana braids in Perry, GA. Book online.",
                "services.html", [faq_ld]) + body + footer()


def build_style(s):
    others = [o for o in S["styles"] if o["slug"] != s["slug"]]
    links = ", ".join(f'<a href="{page_url(o)}">{e(o["title"])}</a>' for o in others[:4])
    more = "".join(f'<figure class="chair-card"><img src="{photo(s["photo"] + k + 1, 600)}" alt="Style by {e(S["name"])}" loading="lazy"></figure>' for k in range(4))
    service_ld = {
        "@context": "https://schema.org", "@type": "Service", "name": f"{s['title']} in {S['city']}, {S['state']}", "serviceType": s["title"],
        "provider": {"@id": S["base"] + "#salon", "@type": "BeautySalon", "name": S["name"], "telephone": S["phoneE164"],
                     "address": {"@type": "PostalAddress", "streetAddress": S["street"], "addressLocality": S["city"], "addressRegion": S["state"], "postalCode": S["zip"], "addressCountry": "US"}},
        "areaServed": S["areas"], "url": S["base"] + page_url(s),
        "offers": {"@type": "Offer", "url": book(s), "priceSpecification": {"@type": "PriceSpecification", "minPrice": s["price"], "priceCurrency": "USD"}},
    }
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": S["base"]},
        {"@type": "ListItem", "position": 2, "name": "Services", "item": S["base"] + "services.html"},
        {"@type": "ListItem", "position": 3, "name": s["title"], "item": S["base"] + page_url(s)}]}
    body = f"""
<section class="hero hero-style"><div class="wrap hero-grid">
  <div class="hero-copy">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <a href="services.html">Services</a> / <span>{e(s['title'])}</span></nav>
    <p class="eyebrow eyebrow-gold">{e(s['title'])} in Perry, GA</p>
    <h1>{e(s['title'])}, <em>done with care</em></h1>
    <p class="hero-lead">{e(s['short'])} Braided at our salon in {e(S['city'])}, GA.</p>
    <div class="actions"><a {BTN_BOOK} href="{book(s)}">Book {e(s['title'].lower())}</a><a {BTN_WA} href="{WA}">{ICON['wa']}Chat on WhatsApp</a></div>
  </div>
  <div class="hero-art"><div class="arch"><img src="{photo(s['photo'], 900)}" alt="{e(s['title'])} at {e(S['name'])}" fetchpriority="high"></div></div>
</div></section>
<section class="info-strip"><div class="wrap info-grid">
  <div>{ICON['cal']}<strong>From ${s['price']}</strong><span>final price depends on size and length</span></div>
  <div>{ICON['star']}<strong>{S['google']['rating']} on Google</strong><span>from {S['google']['count']} reviews</span></div>
  <div>{ICON['pin']}<strong>{e(S['street'])}</strong><span>{e(S['city'])}, {S['state']} {S['zip']}</span></div>
</div></section>
<section class="section"><div class="wrap two-col">
  <div><h2>What are {e(s['title'].lower())}?</h2><p>{e(s['what'])}</p>
  <p>Prices start at ${s['price']} and change with the size, length and fullness you choose. Not sure what to ask for? Send us a photo of the look you like on WhatsApp.</p></div>
  <div><h2>Caring for your style</h2><p>{e(s['care'])}</p>
  <p class="other"><strong>Other popular styles:</strong> {links}, or <a href="services.html">see all styles and prices</a>.</p>
  <a {BTN_BOOK} href="{book(s)}">Book this style</a></div>
</div></section>
<section class="section tint"><div class="wrap">
  <div class="section-head split"><div><p class="eyebrow">Our work</p><h2>More from our salon</h2></div><a class="btn btn-line-dark" href="styles.html">See the full gallery</a></div>
  <div class="chair-row">{more}</div>
</div></section>
{cta_visit()}
"""
    return head(f"{s['title']} in Perry, GA | From ${s['price']} | {S['name']}",
                f"{s['title']} in Perry, GA at {S['name']}. From ${s['price']}. {s['short']} Book online.",
                page_url(s), [service_ld, crumbs]) + body + footer()


def build_gallery():
    tiles = "".join(f'<figure class="gallery-tile{" tall" if i % 5 == 0 else ""}"><img src="{photo(i, 800)}" alt="Braided style at {e(S["name"])} in Perry, GA" loading="lazy"></figure>' for i in range(len(S["photos"])))
    body = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow eyebrow-gold">Gallery</p><h1>Made to <em>turn heads</em></h1>
<p class="hero-lead">Recent looks from our chair. When you book, bring the photo you love as inspiration.</p>
<div class="actions"><a {BTN_BOOK} href="{book()}">Book appointment</a></div></div></section>
<section class="section"><div class="wrap"><div class="gallery-masonry" id="firebase-gallery">{tiles}</div></div></section>
{cta_visit()}
"""
    return head("Braiding Gallery | Glamour African Hair Braiding, Perry GA",
                "Recent braids, twists and protective styles from Glamour African Hair Braiding in Perry, GA.",
                "styles.html") + body + footer()


def build_contact():
    body = f"""
<section class="page-hero"><div class="wrap"><p class="eyebrow eyebrow-gold">Contact</p><h1>We would love to <em>hear from you</em></h1>
<p class="hero-lead">Questions about a style, a price or your appointment? Send a message or call the salon.</p></div></section>
<section class="section"><div class="wrap contact-grid">
  <div class="contact-info">
    <div><h3>Visit</h3><p>{e(S['street'])}<br>{e(S['city'])}, {S['state']} {S['zip']}</p><a class="text-link" href="{MAPS_DIR}" target="_blank" rel="noopener">Get directions →</a></div>
    <div><h3>Call</h3><p><a href="tel:{S['phoneE164']}">{S['phone']}</a></p></div>
    <div><h3>WhatsApp</h3><p>Send a photo of the style you want and we will help you choose.</p><a class="btn btn-line-dark btn-sm" href="{WA}" target="_blank" rel="noopener">{ICON['wa']}Chat on WhatsApp</a></div>
    <div><h3>Book</h3><p>See open times and book online in a minute.</p><a class="btn btn-gold btn-sm" href="{book()}" target="_blank" rel="noopener">Book appointment</a></div>
    <div><h3>Google</h3><p>{S['google']['rating']} out of 5 on Google.</p><a class="text-link" href="{S['google']['profile']}" target="_blank" rel="noopener">See us on Google Maps →</a><br><a class="text-link" href="{S['google']['review']}" target="_blank" rel="noopener">Write a Google review →</a></div>
  </div>
  <div class="card form-card"><h2>Send us a message</h2>
    <form id="contact-form" class="form-grid">
      <label>Name<input name="name" maxlength="80" autocomplete="name" required></label>
      <div class="form-row"><label>Email<input name="email" type="email" maxlength="120" autocomplete="email"></label>
      <label>Phone<input name="phone" type="tel" maxlength="30" autocomplete="tel"></label></div>
      <label>Style you are interested in<input name="style" maxlength="120" placeholder="e.g. knotless braids, medium, waist length"></label>
      <label>Your message<textarea name="message" maxlength="800" required></textarea></label>
      <button class="btn btn-gold" type="submit">Send message</button><p class="form-status" aria-live="polite"></p>
    </form>
  </div>
</div></section>
<section class="section tint"><div class="wrap narrow"><div class="card form-card"><h2>Share your experience</h2>
  <p class="muted">Approved stories appear on our home page. You can also <a href="{S['google']['review']}" target="_blank" rel="noopener">review us on Google</a>.</p>
  <form id="testimonial-form" class="form-grid"><label>Name<input name="name" maxlength="80" required></label><label>Your review<textarea name="message" maxlength="700" required></textarea></label>
  <button class="btn btn-line-dark" type="submit">Submit review</button><p class="form-status" aria-live="polite"></p></form>
</div></div></section>
<section class="section"><div class="wrap"><div class="map map-wide"><iframe title="Map to {e(S['name'])}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
"""
    return head("Contact Glamour African Hair Braiding | Perry, GA",
                f"Call {S['phone']}, visit {ADDRESS} or send a message to Glamour African Hair Braiding.",
                "contact.html") + body + footer()


def build_sitemap(pages):
    urls = "".join(f"  <url><loc>{S['base']}{'' if p == 'index.html' else p}</loc><changefreq>{'weekly' if p in ('index.html', 'styles.html') else 'monthly'}</changefreq><priority>{'1.0' if p == 'index.html' else '0.8'}</priority></url>\n" for p in pages)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'


def main():
    pages = {"index.html": build_index(), "services.html": build_services(), "styles.html": build_gallery(), "contact.html": build_contact()}
    for s in S["styles"]:
        pages[page_url(s)] = build_style(s)
    for name, content in pages.items():
        (ROOT / name).write_text(content)
    (ROOT / "sitemap.xml").write_text(build_sitemap(list(pages)))
    print(f"built {len(pages)} pages")


if __name__ == "__main__":
    main()
