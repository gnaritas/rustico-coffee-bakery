#!/usr/bin/env python3
# build_pages.py — Rústico Coffee & Bakery (Tacoma WA) template-v2 site generator
# (t_48dfb5af, BUILT-2026-12-02). Facts ONLY from card t_48dfb5af verified-facts +
# OSM geocode (zip/geo, noted). No hours, no phone, no prices (unknown = omitted).
# Clone-source mechanics: chai-caafi/ortaya lineage (canonical funnel server, noindex
# demo hosts, identity-clean copy). Design is its own: terracotta/caramel/espresso.
import os, json

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
os.makedirs(PUB, exist_ok=True)
ORIGIN = "https://rustico-coffee-bakery-demo.up.railway.app"
NAME = "Rústico Coffee & Bakery"
NAME_ASCII = "Rustico Coffee & Bakery"
ADDR = "1312 N I St, Tacoma, WA 98403"
MAPQ = "1312%20N%20I%20St%2C%20Tacoma%2C%20WA%2098403"
EMAIL = "rusticotacoma@gmail.com"
FB = "https://www.facebook.com/people/Rustico-Coffee-Bakery/61591244863385/"
IG = "https://www.instagram.com/rusticotacoma/"
GEO_LAT = 47.26726
GEO_LON = -122.46787
BUILT = "<!-- BUILT-2026-12-02 -->"
NOIDX = '<meta name="robots" content="noindex, nofollow">'

def canonical(path):
    return ORIGIN + ("/" if path == "/" else path)

def ld(objs):
    out = []
    for o in objs:
        out.append('<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False, indent=None) + '\n</script>')
    return "\n".join(out)

def head(title, desc, path, og_title, og_desc, lds=()):
    return f"""<!DOCTYPE html>
{BUILT}
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{NOIDX}
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical(path)}">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_desc}">
<meta property="og:url" content="{canonical(path)}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/style.css">
{ld(list(lds))}
</head>
<body>
"""

BRAND_SVG = '''<svg viewBox="0 0 44 44" aria-hidden="true"><rect x="1.5" y="1.5" width="41" height="41" rx="10" fill="#8a3d13"/><path d="M14 12.5 q5.5 -3.2 11 -1.2 q5.5 2 5.5 6.2 q0 3.4 -2.6 5.1 l4.1 9.9 h-5.6 l-3.4 -8.6 h-2.9 v8.6 h-5.3 z m5.3 -2.9 v5.9 h2.7 q2.6 0 2.7 -2.9 q.1 -3 -2.7 -3 z" fill="#f6ead4"/><path d="M15.5 8.2 q1.5 -1.7 0 -3.4 M22 8.2 q1.5 -1.7 0 -3.4 M28.5 8.2 q1.5 -1.7 0 -3.4" stroke="#e0a55f" stroke-width="1.5" fill="none" stroke-linecap="round" opacity=".85"/></svg>'''

def nav():
    return f"""<a class="skip" href="#main">Skip to main content</a>
<header class="site">
  <div class="bar wrap">
    <a class="brand" href="/">
      {BRAND_SVG}
      <span><span class="bname">Rústico</span><span class="bsub">Coffee &amp; Bakery · North End</span></span>
    </a>
    <nav class="top">
      <a href="/menu">Menu</a>
      <a href="/coffee-drinks-tacoma">Coffee &amp; Drinks</a>
      <a href="/bakery-tacoma">Bakery</a>
      <a href="/contact">Visit</a>
      <a class="pill" href="mailto:{EMAIL}">Email the shop</a>
    </nav>
  </div>
</header>
"""

def crumbs(items):
    parts = []
    for i, (label, href) in enumerate(items):
        if i:
            parts.append('<span aria-hidden="true">›</span>')
        if href:
            parts.append(f'<a href="{href}">{label}</a>')
        else:
            parts.append(f'<span>{label}</span>')
    return '<p class="crumbs">' + " ".join(parts) + '</p>'

CTA = f"""<section class="ctaband">
  <div class="wrap">
    <h2>The corner of N I St is set.</h2>
    <p>Coffee on, bakery out. Stop by the old Dave's Meat &amp; Produce corner, or email Diego and the family.</p>
    <p class="ctas">
      <a class="btn" href="https://www.google.com/maps?q={MAPQ}" rel="noopener">Get directions</a>
      <a class="btn-ghost" href="mailto:{EMAIL}">Email the shop</a>
      <a class="btn-ghost" href="/menu">See the menu</a>
    </p>
  </div>
</section>
"""

FOOT = f"""<footer class="site">
  <div class="wrap footgrid">
    <div class="footbrand">
      <p class="fbname">Rústico Coffee &amp; Bakery</p>
      <address class="footline">
        1312 N I St<br>Tacoma, WA 98403<br>
        <a href="mailto:{EMAIL}">{EMAIL}</a>
      </address>
      <p class="footline">North End · family owned &amp; operated</p>
    </div>
    <nav class="footcol" aria-label="Pages">
      <a href="/">Home</a>
      <a href="/menu">Menu</a>
      <a href="/coffee-drinks-tacoma">Coffee &amp; Drinks</a>
      <a href="/bakery-tacoma">Bakery</a>
      <a href="/contact">Visit &amp; Contact</a>
      <a href="/privacy">Privacy</a>
    </nav>
    <div class="footcol">
      <p class="flabel">Find the shop online</p>
      <a href="{IG}" rel="noopener">Instagram @rusticotacoma</a>
      <a href="{FB}" rel="noopener">Facebook</a>
      <a href="https://www.google.com/maps?q={MAPQ}" rel="noopener">Google Maps listing</a>
    </div>
  </div>
  <div class="wrap"><p class="fineprint">© 2026 Rústico Coffee &amp; Bakery · 1312 N I St, Tacoma, WA 98403</p></div>
</footer>
</body>
</html>
"""

MAP_EMBED = f'''<iframe src="https://www.google.com/maps?q={MAPQ}&amp;output=embed" loading="eager" title="Map showing {NAME} at 1312 N I St, Tacoma, WA" referrerpolicy="no-referrer-when-downgrade"></iframe>'''

HERO_ART = '''<svg viewBox="0 0 420 420" role="img" aria-label="Illustration of a cinnamon roll with icing beside a steaming cup of coffee, with cookies nearby">
  <ellipse cx="212" cy="382" rx="128" ry="20" fill="#3d2112" opacity=".14"/>
  <circle cx="178" cy="238" r="96" fill="#cf8f47" stroke="#5a3317" stroke-width="8"/>
  <path d="M178 238 m0 -78 a78 78 0 1 1 -0.1 0 m0.1 -58 a58 58 0 1 0 0.1 0 m-1 -38 a38 38 0 1 1 0.1 0 m0.1 -19 a19 19 0 1 0 -0.1 0" fill="none" stroke="#8a4a1e" stroke-width="7" stroke-linecap="round" transform="rotate(24 178 238)"/>
  <path d="M96 196 q26 20 52 10 q26 -10 48 2 q22 12 46 0 q12 -6 16 -16 q-24 10 -44 2 q-24 -10 -48 -2 q-26 8 -48 -4 q-16 -8 -22 8 z" fill="#f6ead4" stroke="#c9b078" stroke-width="2.5"/>
  <path d="M108 212 q18 12 36 6 M168 214 q22 10 44 0" stroke="#f6ead4" stroke-width="6" fill="none" stroke-linecap="round" opacity=".9"/>
  <g transform="translate(262 246)">
    <ellipse cx="64" cy="128" rx="66" ry="14" fill="#3d2112" opacity=".16"/>
    <path d="M18 46 h92 l-9 70 a12 12 0 0 1 -12 10 h-50 a12 12 0 0 1 -12 -10 z" fill="#f6ead4" stroke="#5a3317" stroke-width="7" stroke-linejoin="round"/>
    <path d="M24 58 h80 l-6 54 a9 9 0 0 1 -9 8 h-50 a9 9 0 0 1 -9 -8 z" fill="#6b3c1b"/>
    <path d="M24 58 q40 12 80 0 l-2.5 22 q-38 10 -75 0 z" fill="#e6c58f"/>
    <path d="M114 66 q26 4 24 26 q-2 22 -28 22" fill="none" stroke="#5a3317" stroke-width="7" stroke-linecap="round"/>
    <path d="M46 26 q4 -12 -2 -22 M68 22 q4 -12 -2 -22 M90 26 q4 -12 -2 -22" stroke="#b9531f" stroke-width="6" fill="none" stroke-linecap="round" opacity=".8"/>
  </g>
  <g transform="translate(60 328)"><circle cx="26" cy="22" r="24" fill="#d9a05b" stroke="#5a3317" stroke-width="5"/><g fill="#5a3317"><circle cx="18" cy="14" r="3.4"/><circle cx="33" cy="18" r="3"/><circle cx="24" cy="30" r="3"/><circle cx="36" cy="31" r="2.6"/></g></g>
  <g transform="translate(120 352)"><circle cx="20" cy="17" r="19" fill="#cf8f47" stroke="#5a3317" stroke-width="4.6"/><g fill="#5a3317"><circle cx="14" cy="11" r="2.7"/><circle cx="26" cy="15" r="2.5"/><circle cx="19" cy="24" r="2.5"/></g></g>
  <g fill="#b9531f" opacity=".5"><circle cx="330" cy="84" r="6"/><circle cx="356" cy="118" r="4.4"/><circle cx="312" cy="58" r="4"/><circle cx="372" cy="72" r="3.4"/></g>
</svg>'''

CARD_ICONS = {
    "bakery": '<svg viewBox="0 0 44 44" aria-hidden="true"><circle cx="22" cy="23" r="15" fill="#cf8f47" stroke="#e6c58f" stroke-width="2.4"/><path d="M22 23 m0 -11 a11 11 0 1 1 -0.1 0 m.1 -6 a6 6 0 1 0 0.1 0" fill="none" stroke="#8a4a1e" stroke-width="2.4" transform="rotate(20 22 23)"/><path d="M9 15 q8 6 15 2 q7 -4 13 1" stroke="#f6ead4" stroke-width="3" fill="none" stroke-linecap="round"/></svg>',
    "drinks": '<svg viewBox="0 0 44 44" aria-hidden="true"><path d="M10 16 h20 l-2 18 a4 4 0 0 1 -4 3.6 h-8 a4 4 0 0 1 -4 -3.6 z" fill="#f6ead4" stroke="#e6c58f" stroke-width="2.4" stroke-linejoin="round"/><path d="M11.4 22 h17.2 l-1.3 11 a3 3 0 0 1 -3 2.7 h-8.4 a3 3 0 0 1 -3 -2.7 z" fill="#b9531f"/><path d="M30 19 q7 1.2 6.4 7.5 q-0.6 6.2 -8 6.2" fill="none" stroke="#e6c58f" stroke-width="2.4" stroke-linecap="round"/><path d="M16 11.5 q2.2 -3 0 -6 M23 11.5 q2.2 -3 0 -6" stroke="#e0a55f" stroke-width="2.2" fill="none" stroke-linecap="round"/></svg>',
    "family": '<svg viewBox="0 0 44 44" aria-hidden="true"><path d="M6 22 L22 8 l16 14 v14 a2.4 2.4 0 0 1 -2.4 2.4 H8.4 A2.4 2.4 0 0 1 6 36 z" fill="#f6ead4" stroke="#e6c58f" stroke-width="2.4" stroke-linejoin="round"/><path d="M22 33 q-6.4 -4.6 -6.4 -8.6 a3.5 3.5 0 0 1 6.4 -2.1 a3.5 3.5 0 0 1 6.4 2.1 q0 4 -6.4 8.6 z" fill="#b9531f"/></svg>',
}

FAQ = [
    ("Where is Rústico Coffee &amp; Bakery?",
     f"1312 N I St in Tacoma’s North End — the corner the neighborhood knew as Dave’s Meat &amp; Produce. Parking is right on the block, and the <a href=\"https://www.google.com/maps?q={MAPQ}\" rel=\"noopener\">map listing</a> will walk you in."),
    ("What do you serve?",
     "Homemade cookies, cinnamon rolls, cakes and more from our own bakery counter — plus coffee and hand crafted drinks. The pastries are made in-house, by the family."),
    ("Are you open?",
     f"Yes — the shop has opened on N I St. Hours can shift while we’re new, so check our Google Maps listing or email {EMAIL} before making a special trip."),
    ("Are you family-owned?",
     "Yes. Diego and Kristin Sierra run Rústico together with Diego’s cousins from Honduras — two families, one kitchen, family owned and operated."),
    ("Can I ask about cakes or a special order?",
     f"Yes — cakes are baked in-house. Email {EMAIL} and the family will tell you what they can bake for your occasion."),
]

def faq_html():
    rows = []
    for q, a in FAQ:
        rows.append(f'<div class="faqitem"><h3>{q}</h3><p>{a}</p></div>')
    return "\n".join(rows)

def _clean(s):
    import re
    s = re.sub(r"<[^>]+>", "", s)
    for tok, ch in (("&amp;", "&"), ("&nbsp;", " ")):
        s = s.replace(tok, ch)
    return " ".join(s.split())

FAQ_LD = {
    "@context": "https://schema.org", "@type": "FAQPage",
    "mainEntity": [
        {"@type": "Question", "name": _clean(q), "acceptedAnswer": {"@type": "Answer", "text": _clean(a)}}
        for q, a in FAQ
    ],
}

BUSINESS_LD = {
    "@context": "https://schema.org", "@type": "CafeOrCoffeeShop",
    "name": NAME,
    "alternateName": ["Rustico Coffee & Bakery", "Rústico Coffee and Bakery", "Rustico Tacoma"],
    "description": "Family-owned coffee shop and in-house bakery in Tacoma’s North End — homemade cookies, cinnamon rolls, cakes and more, plus coffee and hand crafted drinks. Opened late 2026 at 1312 N I St, the corner long known as Dave’s Meat & Produce, run by Diego and Kristin Sierra with Diego’s cousins from Honduras.",
    "url": ORIGIN + "/",
    "logo": ORIGIN + "/favicon.svg",
    "image": ORIGIN + "/og.png",
    "email": "mailto:" + EMAIL,
    "address": {"@type": "PostalAddress", "streetAddress": "1312 N I St", "addressLocality": "Tacoma", "addressRegion": "WA", "postalCode": "98403", "addressCountry": "US"},
    "geo": {"@type": "GeoCoordinates", "latitude": GEO_LAT, "longitude": GEO_LON},
    "hasMap": "https://www.google.com/maps?q=" + MAPQ,
    "sameAs": [IG, FB],
}

def provider_node():
    return {
        "@type": "CafeOrCoffeeShop", "name": NAME,
        "address": {"@type": "PostalAddress", "streetAddress": "1312 N I St", "addressLocality": "Tacoma", "addressRegion": "WA", "postalCode": "98403", "addressCountry": "US"},
        "url": ORIGIN + "/",
    }

def service_ld(sname, sdesc):
    return {
        "@context": "https://schema.org", "@type": "Service",
        "name": sname, "description": sdesc,
        "areaServed": {"@type": "City", "name": "Tacoma", "addressRegion": "WA"},
        "provider": provider_node(),
        "url": ORIGIN + "/",
    }

def crumbs_ld(items):
    return {
        "@context": "https://schema.org", "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": label, "item": ORIGIN + (href if href else "")}
            for i, (label, href) in enumerate(items)
        ],
    }

MENU_LD = {
    "@context": "https://schema.org", "@type": "Menu",
    "name": "Rústico Coffee & Bakery menu",
    "hasMenuSection": [
        {"@type": "MenuSection", "name": "Bakery", "description": "Baked in-house by the family",
         "hasMenuItem": [
             {"@type": "MenuItem", "name": n} for n in
             ["Homemade cookies", "Cinnamon rolls", "Cakes and more", "Fresh pastries"]
         ]},
        {"@type": "MenuSection", "name": "Drinks", "description": "Made to order at the counter",
         "hasMenuItem": [
             {"@type": "MenuItem", "name": n} for n in
             ["Coffee", "Hand crafted drinks"]
         ]},
    ],
}

def page(name, title, desc, path, og_title, og_desc, body, lds=()):
    html = head(title, desc, path, og_title, og_desc, lds) + nav() + "\n<main id=\"main\">\n" + body + "\n</main>\n" + CTA + "\n" + FOOT
    with open(os.path.join(PUB, name), "w") as f:
        f.write(html)
    print("wrote", name, os.path.getsize(os.path.join(PUB, name)), "B")

# ---------------- HOME ----------------
HOME_BODY = f"""
<section class="hero">
  <div class="wrap">
    <div class="grid">
      <div>
        <p class="kicker">Now open · North End · Tacoma, Washington</p>
        <h1>Coffee, cinnamon rolls, and a room that feels like home.</h1>
        <blockquote class="motto">“A taste of home in the heart of Tacoma.”</blockquote>
        <p class="lead">Rústico Coffee &amp; Bakery is a family-owned coffee shop and in-house bakery at 1312 N I St — the corner the North End has known as Dave’s Meat &amp; Produce. Our own kitchen bakes homemade cookies, cinnamon rolls, cakes and more, and every drink is hand crafted, cup by cup.</p>
        <p class="ctas">
          <a class="btn" href="/menu">See the menu</a>
          <a class="btn-ghost" href="https://www.google.com/maps?q={MAPQ}" rel="noopener">Get directions</a>
          <a class="btn-ghost" href="mailto:{EMAIL}">Email the shop</a>
        </p>
        <p class="here">1312 N I St, Tacoma, WA 98403 · the old Dave’s Meat &amp; Produce corner</p>
      </div>
      <div class="hero-art" aria-hidden="false">{HERO_ART}</div>
    </div>
  </div>
</section>

<section class="band">
  <div class="wrap">
    <p class="kicker">Bakery &amp; drinks</p>
    <h2>What’s waiting for you.</h2>
    <hr class="rule">
    <p class="note">Baked by the family in the shop’s own kitchen; drinks built by hand at the counter. This is a neighborhood coffee shop and bakery in the sense that matters.</p>
    <div class="cards">
      <div class="card">
        {CARD_ICONS["bakery"]}
        <h3>The bakery counter</h3>
        <p>Homemade cookies, cinnamon rolls, cakes and more — all baked in-house. Come back for what’s fresh that day.</p>
        <a class="more" href="/bakery-tacoma">Inside the bakery →</a>
      </div>
      <div class="card">
        {CARD_ICONS["drinks"]}
        <h3>Hand crafted drinks</h3>
        <p>Coffee and hand crafted drinks, made to order. Slow mornings, weekend tables, after-school pick-ups — the counter works them all.</p>
        <a class="more" href="/coffee-drinks-tacoma">The drink menu →</a>
      </div>
      <div class="card">
        {CARD_ICONS["family"]}
        <h3>Two families, one shop</h3>
        <p>Diego and Kristin Sierra built Rústico with Diego’s cousins from Honduras — family owned and operated, in a room the family renovated top to bottom.</p>
        <a class="more" href="/contact">Plan a visit →</a>
      </div>
    </div>
  </div>
</section>

<section class="story">
  <div class="wrap">
    <div class="storygrid">
      <div>
        <p class="kicker">Two families, one corner</p>
        <h2>Rústico started as a taste of home.</h2>
        <hr class="rule">
        <p>Diego and Kristin Sierra went in with Diego’s cousins from Honduras — two families betting on one North End corner: the old Dave’s Meat &amp; Produce, renovated from wall to wall. The neighborhood got its market back in spirit, with a coffee bar where the meat counter used to be.</p>
        <p>What comes out of the kitchen is family baking: homemade cookies, cinnamon rolls, cakes and more, made in-house. The drinks are hand crafted the same way — from the counter, not from a machine on autopilot.</p>
        <p class="ctas"><a class="btn-ghost" href="/bakery-tacoma">The bakery story</a><a class="btn-ghost" href="/coffee-drinks-tacoma">Coffee &amp; drinks</a></p>
      </div>
      <aside class="storyaside">
        <blockquote class="motto big">“A taste of home in the heart of Tacoma.”</blockquote>
        <p class="why">Family owned &amp; operated · baked in-house · hand crafted drinks</p>
      </aside>
    </div>
  </div>
</section>

<section class="visit">
  <div class="wrap">
    <div class="visitgrid">
      <div>
        <p class="kicker">Find us</p>
        <h2>The old Dave’s Meat &amp; Produce corner.</h2>
        <hr class="rule">
        <p class="addr">1312 N I St<br>Tacoma, WA 98403</p>
        <p>Email gets answered fastest while the shop is new: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
        <p>Hours shift while we’re finding our rhythm — check the Google Maps listing for open-today times, or email the shop.</p>
        <p class="socials"><a href="{IG}" rel="noopener">Instagram @rusticotacoma</a> · <a href="{FB}" rel="noopener">Facebook</a></p>
        <p class="ctas"><a class="btn" href="https://www.google.com/maps?q={MAPQ}" rel="noopener">Get directions</a><a class="btn-ghost" href="/contact">Send a note</a></p>
      </div>
      <div class="mapcell">{MAP_EMBED}</div>
    </div>
  </div>
</section>

<section class="faq">
  <div class="wrap">
    <p class="kicker">Good to know</p>
    <h2>Questions people ask.</h2>
    <hr class="rule">
    {faq_html()}
  </div>
</section>
"""

page("index.html",
     "Coffee, Cinnamon Rolls &amp; Cakes — Rústico Coffee &amp; Bakery, Tacoma WA",
     "Family-owned coffee shop and in-house bakery in Tacoma's North End — homemade cookies, cinnamon rolls, cakes and more, plus coffee and hand crafted drinks, at 1312 N I St.",
     "/", "Rústico Coffee &amp; Bakery — a taste of home in the North End",
     "Homemade cookies, cinnamon rolls, cakes and more, baked in-house. Coffee and hand crafted drinks. Now open at 1312 N I St, Tacoma WA.",
     HOME_BODY, [BUSINESS_LD, FAQ_LD])

# ---------------- MENU ----------------
MENU_BODY = f"""
<section class="pagehead">
  <div class="wrap">
    {crumbs([("Home", "/"), ("Menu", None)])}
    <p class="kicker">Bakery first · drinks by hand</p>
    <h1>The menu: what the bakery makes, what the counter pours.</h1>
    <p class="lead">Everything on this board is baked in-house or made to order. The shop is newly open — for what’s coming out today, email <a href="mailto:{EMAIL}">{EMAIL}</a> or ask at the counter.</p>
  </div>
</section>

<section class="menugrid">
  <div class="wrap">
    <div class="menucol">
      <h2><span aria-hidden="true">🥐</span> The bakery</h2>
      <ul class="menuitems">
        <li><span>Homemade cookies</span><em>baked in-house</em></li>
        <li><span>Cinnamon rolls</span><em>the counter’s claim to fame</em></li>
        <li><span>Cakes and more</span><em>for birthdays and walk-ins</em></li>
        <li><span>Fresh pastries</span><em>made by the family</em></li>
      </ul>
      <p><a class="more" href="/bakery-tacoma">Inside the bakery →</a></p>
    </div>
    <div class="menucol">
      <h2><span aria-hidden="true">☕</span> Coffee &amp; drinks</h2>
      <ul class="menuitems">
        <li><span>Coffee</span><em>the anchor of the bar</em></li>
        <li><span>Hand crafted drinks</span><em>made to order</em></li>
      </ul>
      <p><a class="more" href="/coffee-drinks-tacoma">The drink page →</a></p>
    </div>
  </div>
</section>

<section class="notecard">
  <div class="wrap">
    <p>The bakery list grows with the family’s recipe book — cakes and special bakes follow the calendar. Email the shop and Diego or Kristin will tell you what’s on this week.</p>
  </div>
</section>
"""

page("menu.html",
     "Coffee &amp; Bakery Menu — Rústico Coffee &amp; Bakery, Tacoma WA",
     "The Rústico board: homemade cookies, cinnamon rolls, cakes and more baked in-house, plus coffee and hand crafted drinks made to order. Newly open in Tacoma's North End.",
     "/menu", "The menu — Rústico Coffee &amp; Bakery, Tacoma WA",
     "Bakery first: homemade cookies, cinnamon rolls, cakes and more. Plus coffee and hand crafted drinks, made to order at the counter.",
     MENU_BODY, [MENU_LD, crumbs_ld([("Home", "/"), ("Menu", "/menu")])])

# ---------------- COFFEE DETAIL ----------------
COFFEE_BODY = f"""
<section class="pagehead">
  <div class="wrap">
    {crumbs([("Home", "/"), ("Menu", "/menu"), ("Coffee &amp; Drinks", None)])}
    <p class="kicker">Hand crafted drinks</p>
    <h1>Coffee and hand crafted drinks, made to order.</h1>
    <p class="lead">The shop is a neighborhood coffee bar in the old Dave’s Meat &amp; Produce corner of Tacoma’s North End — and the drinks are exactly that: hand crafted, cup by cup, while the bakery works the counter beside you.</p>
  </div>
</section>

<section class="detail">
  <div class="wrap">
    <div class="grid">
      <div>
        <h2>The counter</h2>
        <hr class="rule">
        <p>Coffee is the anchor; the hand crafted drinks are where the counter gets creative. Whatever you order, a person makes it — no autopilot machines in this room.</p>
        <p>Come for the morning cup, stay for the table. This was the block’s meeting corner when it sold meat; it is one again, with cinnamon rolls.</p>
        <p class="ctas"><a class="btn" href="https://www.google.com/maps?q={MAPQ}" rel="noopener">Get directions</a><a class="btn-ghost" href="mailto:{EMAIL}">Email the shop</a></p>
      </div>
      <aside class="detailaside">
        <p class="flabel">Now pouring</p>
        <ul class="menuitems tight">
          <li><span>Coffee</span></li>
          <li><span>Hand crafted drinks</span></li>
        </ul>
        <p class="fineprint">For today’s specials, email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
      </aside>
    </div>
  </div>
</section>
"""

page("coffee-drinks-tacoma.html",
     "Coffee &amp; Hand Crafted Drinks — Rústico Coffee &amp; Bakery, Tacoma WA",
     "Coffee and hand crafted drinks, made to order at the counter of Rústico Coffee & Bakery — a family-owned cafe in Tacoma's North End at 1312 N I St.",
     "/coffee-drinks-tacoma", "Coffee &amp; hand crafted drinks — Rústico, Tacoma WA",
     "Coffee as the anchor, hand crafted drinks made to order — at the counter of a family-run bakery cafe in the North End.",
     COFFEE_BODY, [service_ld("Coffee & hand crafted drinks", "Coffee and hand crafted drinks, made to order at the counter of Rústico Coffee & Bakery, 1312 N I St, Tacoma WA."), crumbs_ld([("Home", "/"), ("Menu", "/menu"), ("Coffee & Drinks", "/coffee-drinks-tacoma")])])

# ---------------- BAKERY DETAIL ----------------
BAKERY_BODY = f"""
<section class="pagehead">
  <div class="wrap">
    {crumbs([("Home", "/"), ("Menu", "/menu"), ("Bakery", None)])}
    <p class="kicker">In-house bakery</p>
    <h1>Cookies, cinnamon rolls and cakes — baked by the family.</h1>
    <p class="lead">“Homemade” at Rústico means what it says: the family bakes in the shop’s own kitchen — homemade cookies, cinnamon rolls, cakes and more, out of the former Dave’s Meat &amp; Produce on N I St.</p>
  </div>
</section>

<section class="detail">
  <div class="wrap">
    <div class="grid">
      <div>
        <h2>What comes out of the kitchen</h2>
        <hr class="rule">
        <p>The bakery is the heart of the shop: cinnamon rolls you can smell from the sidewalk, trays of cookies, and cakes for birthdays, quinceañeras and every other table that needs one. Two families run it — Diego and Kristin Sierra with Diego’s cousins from Honduras — and the recipes came with them.</p>
        <p>Planning something that needs a cake? Email <a href="mailto:{EMAIL}">{EMAIL}</a> — cakes are on the menu, and the family will tell you what they can bake for your date.</p>
        <p class="ctas"><a class="btn" href="mailto:{EMAIL}">Ask about a cake</a><a class="btn-ghost" href="/menu">Full menu</a></p>
      </div>
      <aside class="detailaside">
        <p class="flabel">From the bake list</p>
        <ul class="menuitems tight">
          <li><span>Homemade cookies</span></li>
          <li><span>Cinnamon rolls</span></li>
          <li><span>Cakes and more</span></li>
          <li><span>Fresh pastries</span></li>
        </ul>
        <p class="fineprint">Baked in-house, by the family.</p>
      </aside>
    </div>
  </div>
</section>
"""

page("bakery-tacoma.html",
     "Cakes, Cinnamon Rolls &amp; Cookies — Rústico Coffee &amp; Bakery, Tacoma WA",
     "The in-house bakery at Rústico Coffee & Bakery: homemade cookies, cinnamon rolls, cakes and more, baked by the Sierra family in Tacoma's North End.",
     "/bakery-tacoma", "The bakery — Rústico, Tacoma WA",
     "Homemade cookies, cinnamon rolls, cakes and more — baked in-house by the family. Cakes for every Tacoma occasion.",
     BAKERY_BODY, [service_ld("In-house bakery — cookies, cinnamon rolls and cakes", "Baked in-house by the family: homemade cookies, cinnamon rolls, cakes and more, at Rústico Coffee & Bakery, 1312 N I St, Tacoma WA."), crumbs_ld([("Home", "/"), ("Menu", "/menu"), ("Bakery", "/bakery-tacoma")])])

# ---------------- CONTACT ----------------
CONTACT_BODY = f"""
<section class="pagehead">
  <div class="wrap">
    {crumbs([("Home", "/"), ("Visit &amp; Contact", None)])}
    <p class="kicker">North End · Tacoma</p>
    <h1>Come by, or send a note.</h1>
    <p class="lead">1312 N I St — the old Dave’s Meat &amp; Produce corner. Email gets answered fastest while the shop is new: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>

<section class="visit">
  <div class="wrap">
    <div class="visitgrid">
      <div>
        <h2>The shop</h2>
        <hr class="rule">
        <p class="addr">Rústico Coffee &amp; Bakery<br>1312 N I St<br>Tacoma, WA 98403</p>
        <p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
        <p class="socials"><a href="{IG}" rel="noopener">Instagram @rusticotacoma</a> · <a href="{FB}" rel="noopener">Facebook</a></p>
        <p class="fineprint">Hours shift while the shop is new — check the Google Maps listing for open-today times.</p>
      </div>
      <div class="mapcell">{MAP_EMBED}</div>
    </div>
  </div>
</section>

<section class="formsec">
  <div class="wrap">
    <h2>Send the family a message</h2>
    <hr class="rule">
    <p class="note">Cakes, special orders, or anything else — this form goes straight to the shop.</p>
    <form class="contact" method="post" action="/contact">
      <label>Your name<input name="name" type="text" maxlength="120" required autocomplete="name"></label>
      <div class="formrow">
        <label>Phone <span class="opt">(optional)</span><input name="phone" type="tel" maxlength="60" autocomplete="tel"></label>
        <label>Email <span class="opt">(optional)</span><input name="email" type="email" maxlength="120" autocomplete="email"></label>
      </div>
      <label>Message<textarea name="message" rows="5" maxlength="4000" required placeholder="Cake for Saturday? Tell us what you need."></textarea></label>
      <p class="submitrow"><button class="btn" type="submit">Send to the shop</button></p>
      <p class="fineprint">We only use what you send to answer you — see <a href="/privacy">privacy notes</a>.</p>
    </form>
  </div>
</section>
"""

page("contact.html",
     "Visit &amp; Contact — Rústico Coffee &amp; Bakery, 1312 N I St, Tacoma WA",
     "Visit Rústico Coffee & Bakery at 1312 N I St, Tacoma WA 98403, or email rusticotacoma@gmail.com — map, directions and a contact form for cake orders and questions.",
     "/contact", "Visit Rústico Coffee &amp; Bakery — North End, Tacoma",
     "1312 N I St, Tacoma WA — map pin, directions and a direct line to the family behind the counter.",
     CONTACT_BODY, [crumbs_ld([("Home", "/"), ("Visit & Contact", "/contact")])])

# ---------------- PRIVACY ----------------
PRIV_BODY = f"""
<section class="pagehead">
  <div class="wrap">
    {crumbs([("Home", "/"), ("Privacy", None)])}
    <p class="kicker">Privacy</p>
    <h1>Privacy at the shop’s site.</h1>
  </div>
</section>

<section class="prose">
  <div class="wrap">
    <h2>What this site collects</h2>
    <hr class="rule">
    <p>This site is the website of Rústico Coffee &amp; Bakery (1312 N I St, Tacoma, WA 98403). It sets no cookies and loads no tracking scripts or advertising pixels of its own on its pages.</p>
    <p>The only information the site collects is what you choose to send through the contact form — your name, and optionally your phone and email, plus your message. That information is used for one purpose: to answer you. It is not sold, and it is not shared with third parties.</p>
    <p>To ask for the form message to be deleted after we’ve answered, email <a href="mailto:{EMAIL}">{EMAIL}</a> and say so.</p>
    <h2>Maps</h2>
    <hr class="rule">
    <p>The visit pages show a Google Maps embed. Loading it passes your browser’s basic request information to Google; everything else on this site stays between you and the shop.</p>
    <p class="fineprint">Questions about privacy: <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>
"""

page("privacy.html",
     "Privacy — Rústico Coffee &amp; Bakery, Tacoma WA",
     "Privacy notes for the Rústico Coffee & Bakery website: no cookies, no trackers, and contact-form details used only to answer you.",
     "/privacy", "Privacy — Rústico Coffee &amp; Bakery",
     "No cookies, no tracking scripts — the contact form is used only to answer you.",
     PRIV_BODY, [crumbs_ld([("Home", "/"), ("Privacy", "/privacy")])])

# ---------------- THANKS ----------------
THANKS_BODY = f"""
<section class="pagehead slim">
  <div class="wrap">
    <p class="kicker">Sent</p>
    <h1>Thanks — your message is on its way to the shop.</h1>
    <p class="lead">Diego and the family will get back to you. While you’re here, the menu is a click away — and the corner of N I St is open.</p>
    <p class="ctas"><a class="btn" href="/menu">See the menu</a><a class="btn-ghost" href="/">Back home</a></p>
  </div>
</section>
"""

page("thanks.html",
     "Thanks — Rústico Coffee &amp; Bakery, Tacoma WA",
     "Your message is on its way to Rústico Coffee & Bakery in Tacoma's North End.",
     "/thanks", "Thanks — Rústico Coffee &amp; Bakery",
     "Your message is on its way to the shop.",
     THANKS_BODY)

# ---------------- 404 ----------------
NOTFOUND_BODY = f"""
<section class="pagehead slim">
  <div class="wrap">
    <p class="kicker">404</p>
    <h1>That page isn’t here.</h1>
    <p class="lead">The bakery is. Try the menu, or send the family a note.</p>
    <p class="ctas"><a class="btn" href="/menu">See the menu</a><a class="btn-ghost" href="/contact">Visit &amp; contact</a></p>
  </div>
</section>
"""

page("404.html",
     "Page not found — Rústico Coffee &amp; Bakery, Tacoma WA",
     "Page not found at the Rústico Coffee & Bakery site — links to the menu, bakery and contact pages.",
     "/404", "Page not found — Rústico Coffee &amp; Bakery",
     "That page isn't here — links to the menu, the bakery and the contact page.",
     NOTFOUND_BODY)

# ---------------- style.css ----------------
CSS = """/* Rústico Coffee & Bakery — Tacoma WA — hand-rolled single stylesheet (template v2, BUILT-2026-12-02) */
:root{
  --paper:#f8f0df; --paper2:#f1e5cd; --card:#fffaef; --line:#e6d6b6;
  --ink:#2c1a0e; --ink2:#65492f;
  --terra:#b9531f; --terra-deep:#8a3d13; --terra-lit:#e07a3e;
  --caramel:#d9a05b; --butter:#f2d3a0; --olive:#6f7a4a;
  --dark:#2a130a; --dark2:#3b1e0d; --cream:#f6ead4; --cream2:#cfb28a;
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,"Times New Roman",Georgia,serif;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{background:var(--paper);color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.55;-webkit-font-smoothing:antialiased}
img,svg{max-width:100%}
a{color:var(--terra-deep)}
address{font-style:normal}
.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}
.skip:focus{left:16px;top:12px;background:var(--ink);color:var(--cream);padding:10px 16px;border-radius:8px;z-index:9}
h1,h2,h3{font-family:var(--serif);font-weight:700;text-wrap:balance}
h1{font-size:clamp(34px,5vw,54px);line-height:1.07;letter-spacing:-.01em}
h2{font-size:clamp(25px,3.2vw,36px);line-height:1.12;margin-bottom:10px}
h3{font-family:var(--serif);font-size:19px;letter-spacing:0}
p{color:var(--ink2)}
main>section+section .wrap, main>section:first-child .wrap{}
.kicker{font-size:12px;font-weight:700;letter-spacing:.18em;text-transform:uppercase;color:var(--terra-deep);margin-bottom:14px}
.lead{font-size:18px;line-height:1.62;color:var(--ink2);max-width:60ch}
.crumbs{font-size:13px;color:var(--ink2);margin-bottom:14px}
.crumbs a{color:var(--terra-deep);text-decoration:none}
.crumbs a:hover{text-decoration:underline}
.rule{width:64px;height:3px;background:var(--terra);border:0;margin:16px 0 22px}
.note{max-width:62ch;margin-bottom:26px}
.motto{font-family:var(--serif);font-style:italic;font-size:22px;line-height:1.35;color:var(--terra-deep);margin:18px 0;max-width:34ch;border-left:4px solid var(--caramel);padding-left:16px}
.motto.big{font-size:clamp(26px,3vw,34px)}
.why{font-size:13px;letter-spacing:.08em;text-transform:uppercase;color:var(--cream2);margin-top:14px}

/* header */
header.site{background:var(--paper);border-bottom:1px solid var(--line)}
.bar{display:flex;align-items:center;justify-content:space-between;gap:18px;padding:14px 24px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--ink)}
.brand svg{width:44px;height:44px;flex:none}
.brand .bname{display:block;font-family:var(--serif);font-size:22px;font-weight:700;line-height:1.05}
.brand .bsub{display:block;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--terra-deep);margin-top:3px}
nav.top{display:flex;align-items:center;gap:20px;flex-wrap:wrap}
nav.top a{font-size:14px;font-weight:600;color:var(--ink);text-decoration:none}
nav.top a:hover{color:var(--terra-deep)}
nav.top a.pill{background:var(--terra);color:#fff;border-radius:999px;padding:9px 16px}
nav.top a.pill:hover{background:var(--terra-deep);color:#fff}

/* hero */
.hero{padding:54px 0 60px;background:linear-gradient(180deg,var(--paper) 0%,var(--paper2) 100%)}
.grid{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center}
.ctas{display:flex;gap:12px;flex-wrap:wrap;margin-top:22px}
.btn,.btn-ghost{display:inline-block;border-radius:10px;padding:13px 22px;font-size:15px;font-weight:700;text-decoration:none;line-height:1.2}
.btn{background:var(--terra);color:#fff;border:2px solid var(--terra)}
.btn:hover{background:var(--terra-deep);border-color:var(--terra-deep);color:#fff}
.btn-ghost{background:transparent;color:var(--ink);border:2px solid var(--terra)}
.btn-ghost:hover{background:var(--terra);color:#fff}
.here{margin-top:18px;font-size:14px;color:var(--ink2)}
.hero-art{display:flex;justify-content:center}
.hero-art svg{width:min(420px,100%);height:auto}

/* dark band */
.band{background:var(--dark);color:var(--cream);padding:58px 0}
.band .kicker{color:var(--caramel)}
.band h2{color:var(--cream)}
.band .note{color:var(--cream2)}
.cards{display:grid;grid-template-columns:repeat(3,1fr);gap:18px;margin-top:8px}
.card{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:14px;padding:22px}
.card svg{width:44px;height:44px;display:block;margin-bottom:14px}
.card h3{color:var(--cream);margin-bottom:8px}
.card p{color:var(--cream2);font-size:15px}
.card .more{display:inline-block;margin-top:12px;font-size:14px;font-weight:700;color:var(--caramel);text-decoration:none}
.card .more:hover{color:var(--butter)}

/* story */
.story{padding:64px 0}
.storygrid{display:grid;grid-template-columns:1.35fr 1fr;gap:44px;align-items:center}
.story p+p{margin-top:14px}
.storyaside{background:var(--dark2);border-radius:16px;padding:34px 30px}
.storyaside .motto{color:var(--cream);border-left-color:var(--terra-lit)}

/* visit + maps */
.visit{padding:0 0 64px}
.visitgrid{display:grid;grid-template-columns:1fr 1.15fr;gap:36px;align-items:stretch;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:32px}
.addr{font-family:var(--serif);font-size:22px;line-height:1.35;color:var(--ink);margin:8px 0 14px}
.socials{margin-top:12px;font-size:15px}
.mapcell{display:flex;min-width:0}
.mapcell iframe{width:100%;min-height:300px;border:0;border-radius:12px;flex:1}

/* faq */
.faq{padding:8px 0 70px}
.faqitem{border-bottom:1px solid var(--line);padding:18px 0}
.faqitem:last-child{border-bottom:0}
.faqitem p{margin-top:6px;max-width:72ch}

/* generic page head */
.pagehead{padding:44px 0 30px;background:linear-gradient(180deg,var(--paper) 0%,var(--paper2) 100%)}
.pagehead.slim{padding:64px 0 56px}
.pagehead h1{max-width:26ch}

/* menu grid */
.menugrid{padding:34px 0 8px}
.menugrid .wrap{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.menucol{background:var(--card);border:1px solid var(--line);border-radius:18px;padding:28px}
.menucol h2{font-size:26px}
.menuitems{list-style:none;margin:16px 0 12px}
.menuitems li{display:flex;justify-content:space-between;gap:18px;align-items:baseline;border-bottom:1px dashed var(--line);padding:11px 2px;font-family:var(--serif);font-size:18px;color:var(--ink)}
.menuitems li em{font-family:var(--sans);font-style:normal;font-size:13px;color:var(--ink2);flex:none}
.menuitems.tight li{font-size:16px}
.more{font-weight:700;text-decoration:none}
.more:hover{text-decoration:underline}
.notecard{padding:22px 0 10px}
.notecard .wrap{background:var(--paper2);border:1px solid var(--line);border-radius:14px;padding:20px 24px}
.notecard p{font-size:15px}

/* detail pages */
.detail{padding:22px 0 52px}
.detail p+p{margin-top:12px}
.detailaside{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:24px;align-self:start}
.flabel{font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:var(--terra-deep);margin-bottom:6px}
.fineprint{font-size:13px;color:var(--ink2);margin-top:12px}

/* form */
.formsec{padding:20px 0 66px}
.contact{max-width:640px;margin-top:16px}
.contact label{display:block;font-size:14px;font-weight:700;color:var(--ink);margin-bottom:16px}
.contact .opt{font-weight:400;color:var(--ink2)}
.contact input,.contact textarea{display:block;width:100%;margin-top:6px;font:inherit;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:10px;padding:12px 14px}
.contact input:focus,.contact textarea:focus{outline:2px solid var(--terra);outline-offset:1px}
.formrow{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.submitrow{margin-top:4px}
button.btn{font:inherit;cursor:pointer;border-radius:10px;padding:13px 26px;background:var(--terra);color:#fff;border:2px solid var(--terra)}
button.btn:hover{background:var(--terra-deep);border-color:var(--terra-deep)}

.prose{padding:10px 0 64px}
.prose p{max-width:72ch;margin-bottom:14px}

/* cta band */
.ctaband{background:linear-gradient(120deg,var(--terra) 0%,var(--terra-deep) 100%);color:#fff;padding:46px 0;text-align:center}
.ctaband h2{color:#fff}
.ctaband p{color:#fbe6d2;max-width:58ch;margin:0 auto}
.ctaband .ctas{justify-content:center;margin-top:20px}
.ctaband .btn{background:#fff;border-color:#fff;color:var(--terra-deep)}
.ctaband .btn:hover{background:var(--butter);border-color:var(--butter);color:var(--terra-deep)}
.ctaband .btn-ghost{border-color:#fff;color:#fff}
.ctaband .btn-ghost:hover{background:#fff;color:var(--terra-deep)}

/* footer */
footer.site{background:var(--dark);color:var(--cream2);padding:48px 0 26px}
.footgrid{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:32px}
.fbname{font-family:var(--serif);font-size:20px;color:var(--cream);margin-bottom:10px}
.footline{font-size:14px;line-height:1.7;margin-bottom:10px}
.footline a{color:var(--caramel)}
.footcol{display:flex;flex-direction:column;gap:8px}
.footcol a{font-size:14px;color:var(--cream2);text-decoration:none}
.footcol a:hover{color:var(--cream);text-decoration:underline}
.flabel{color:var(--caramel);margin-bottom:4px}
.fineprint2{}
footer .fineprint{border-top:1px solid rgba(255,255,255,.12);padding-top:16px;margin-top:20px;font-size:13px}
footer a{color:var(--caramel)}

/* responsive */
@media (max-width:940px){
  .grid,.storygrid,.visitgrid{grid-template-columns:1fr}
  .hero{padding:38px 0 44px}
  .cards{grid-template-columns:1fr}
  .menugrid .wrap{grid-template-columns:1fr}
  .story{padding:44px 0}
  .visit{padding:0 0 44px}
  .visitgrid{padding:24px}
  .mapcell iframe{min-height:260px}
  .hero-art{order:-1}
  .hero-art svg{width:min(320px,86%)}
  .footgrid{grid-template-columns:1fr;gap:22px}
  .detail .grid{grid-template-columns:1fr}
}
@media (max-width:560px){
  .bar{padding:12px 18px}
  .formrow{grid-template-columns:1fr}
  .motto{font-size:19px}
  .band{padding:44px 0}
}
"""
with open(os.path.join(PUB, "style.css"), "w") as f:
    f.write(CSS)
print("wrote style.css", os.path.getsize(os.path.join(PUB, "style.css")), "B")

# favicon
FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect x="2" y="2" width="60" height="60" rx="14" fill="#8a3d13"/><path d="M20 18 q7.5 -4.4 15 -1.7 q7.5 2.8 7.5 8.5 q0 4.6 -3.6 6.9 l5.6 13.5 h-7.7 l-4.6 -11.7 h-4 V45.2 H22.7 z m7.2 -4 v8 h3.7 q3.5 0 3.6 -4 q.1 -4 -3.6 -4 z" fill="#f6ead4"/><path d="M21.7 12.2 q2 -2.3 0 -4.6 M31 12.2 q2 -2.3 0 -4.6 M40.3 12.2 q2 -2.3 0 -4.6" stroke="#e0a55f" stroke-width="2.1" fill="none" stroke-linecap="round" opacity=".85"/></svg>'''
with open(os.path.join(PUB, "favicon.svg"), "w") as f:
    f.write(FAVICON)
print("wrote favicon.svg")

# sitemap + robots
paths = ["/", "/menu", "/coffee-drinks-tacoma", "/bakery-tacoma", "/contact", "/privacy", "/thanks"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in paths:
    loc = ORIGIN + ("/" if p == "/" else p)
    sm.append(f"  <url><loc>{loc}</loc><lastmod>2026-12-02</lastmod></url>")
sm.append("</urlset>")
with open(os.path.join(PUB, "sitemap.xml"), "w") as f:
    f.write("\n".join(sm) + "\n")
with open(os.path.join(PUB, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nDisallow: /open\nDisallow: /pixel.gif\nSitemap: {ORIGIN}/sitemap.xml\n")
print("wrote sitemap.xml + robots.txt")
