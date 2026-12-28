"""Shared head, header and footer for generated pages.

Cleaning Services Kenya is a service-area business. Work is done at the
customer's property. The only contact details on the site are the phone
number and its WhatsApp link. Do not add a street address, geo
coordinates, or opening hours.
"""
import html
import json
import os

SITE_URL = (os.environ.get("SITE_URL") or "https://www.cleaningserviceskenya.co.ke").rstrip("/")
PHONE_DISPLAY = "+254 740 292662"
PHONE_TEL = "+254740292662"
WHATSAPP_NUMBER = "254740292662"
HOME_TITLE = "Cleaning Services Kenya | Nairobi, Mombasa & 80+ Towns"
HOME_DESCRIPTION = (
    "Cleaning Services Kenya: house, office, carpet, sofa, parapet cleaning and "
    "fumigation in Nairobi, Mombasa and 80+ towns. WhatsApp +254 740 292662."
)
# Compressed copies of the Assets photos. width/height are the file's pixel size.
IMG_FLOOR = "/Assets/floor.webp"
IMG_HOME = "/Assets/home.webp"
IMG_WORK = "/Assets/work.webp"
IMG_TEAM = "/Assets/team.webp"
IMG_MATTRESS = "/Assets/mattress.webp"
IMG_DEEP = "/Assets/deep-clean.webp"
IMG_MOVE = "/Assets/move-clean.webp"
IMG_QUOTE = "/Assets/quote-notes.webp"
IMAGE_DIMS = {
    IMG_FLOOR: (1400, 933),
    IMG_HOME: (1000, 1500),
    IMG_WORK: (1400, 915),
    IMG_TEAM: (1000, 1500),
    IMG_MATTRESS: (1400, 933),
    IMG_DEEP: (1000, 1500),
    IMG_MOVE: (1400, 933),
    IMG_QUOTE: (1400, 927),
}
OG_IMAGE = f"{SITE_URL}/Assets/og.jpg"
OG_IMAGE_WIDTH = 1200
OG_IMAGE_HEIGHT = 630

# slug, navigation label
SERVICE_LINKS = [
    ("house-cleaning", "House cleaning"),
    ("office-cleaning", "Office cleaning"),
    ("fumigation", "Fumigation & pest control"),
    ("carpet-cleaning", "Carpet cleaning"),
    ("sofa-cleaning", "Sofa & upholstery"),
    ("parapet-cleaning", "Parapet cleaning"),
    ("post-construction-cleaning", "Post-construction cleaning"),
]

# Hand-written pages at /cleaning-services/<slug>/. Not rows in towns.csv.
# generate_pages.py refuses these slugs so a town regen cannot replace them.
NAIROBI_AREA_PAGES = [
    ("westlands", "Westlands"),
    ("kilimani", "Kilimani"),
    ("kileleshwa", "Kileleshwa"),
    ("lavington", "Lavington"),
    ("karen", "Karen"),
    ("runda", "Runda"),
    ("kiambu-road", "Kiambu Road"),
    ("nairobi-cbd", "Nairobi CBD"),
    ("south-b", "South B"),
    ("south-c", "South C"),
    ("embakasi", "Embakasi"),
    ("parklands", "Parklands"),
    ("kasarani", "Kasarani"),
    ("nairobi-west", "Nairobi West"),
]

# Hand-written Kiambu County area pages at /cleaning-services/<slug>/.
# Not rows in towns.csv. Kept out of NAIROBI_AREA_PAGES, protected from town
# regen, and listed under Kiambu County in the directory and sitemap.
KIAMBU_AREA_PAGES = [
    ("ruaka", "Ruaka"),
]


def nairobi_area_links_html() -> str:
    return "".join(
        f'<a href="/cleaning-services/{slug}/">{html.escape(label)}</a>'
        for slug, label in NAIROBI_AREA_PAGES
    )

def organization_ref():
    """Stable identity for the service-area business.

    Schema.org has no ServiceAreaBusiness type. ProfessionalService is the
    LocalBusiness subtype, published with areaServed and without address,
    geo, or openingHours.
    """
    return {
        "@type": "ProfessionalService",
        "@id": f"{SITE_URL}/#organization",
        "name": "Cleaning Services Kenya",
        "url": f"{SITE_URL}/",
        "telephone": PHONE_TEL,
        "contactPoint": {
            "@type": "ContactPoint",
            "telephone": PHONE_TEL,
            "contactType": "customer service",
            "url": f"https://wa.me/{WHATSAPP_NUMBER}",
        },
    }


FORM_SERVICES = [
    "Residential cleaning",
    "House cleaning",
    "Commercial cleaning",
    "Office cleaning",
    "Deep cleaning",
    "Move-in / move-out cleaning",
    "Mattress cleaning",
    "Regular maintenance cleaning",
    "Fumigation & pest control",
    "Carpet cleaning",
    "Sofa & upholstery cleaning",
    "Parapet cleaning",
    "Post-construction cleaning",
    "Other / not sure yet",
]

# Towns used as internal links from service pages. All of these exist as town pages.
FEATURED_TOWNS = [
    ("nairobi", "Nairobi"),
    ("mombasa", "Mombasa"),
    ("kisumu", "Kisumu"),
    ("nakuru", "Nakuru"),
    ("eldoret", "Eldoret"),
    ("thika", "Thika"),
    ("ruiru", "Ruiru"),
    ("nyeri", "Nyeri"),
    ("meru", "Meru"),
    ("kakamega", "Kakamega"),
    ("malindi", "Malindi"),
    ("kiambu", "Kiambu"),
    ("kisii", "Kisii"),
]


def json_ld_script(data) -> str:
    raw = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f'<script type="application/ld+json">{raw}</script>'


def seo_tags(path: str, title: str, description: str, og_type: str = "website") -> str:
    if not path.startswith("/"):
        path = "/" + path
    if path != "/" and not path.endswith("/"):
        path += "/"
    url = SITE_URL + path
    t = html.escape(title, quote=True)
    d = html.escape(description, quote=True)
    u = html.escape(url, quote=True)
    img = html.escape(OG_IMAGE, quote=True)
    return (
        f'<link rel="canonical" href="{u}">\n'
        f'  <link rel="icon" href="/favicon.ico" sizes="any">\n'
        f'  <link rel="icon" href="/favicon.svg" type="image/svg+xml">\n'
        f'  <meta property="og:type" content="{html.escape(og_type, quote=True)}">\n'
        f'  <meta property="og:site_name" content="Cleaning Services Kenya">\n'
        f'  <meta property="og:locale" content="en_KE">\n'
        f'  <meta property="og:title" content="{t}">\n'
        f'  <meta property="og:description" content="{d}">\n'
        f'  <meta property="og:url" content="{u}">\n'
        f'  <meta property="og:image" content="{img}">\n'
        f'  <meta property="og:image:alt" content="Professional cleaner carefully cleaning a floor">\n'
        f'  <meta property="og:image:width" content="{OG_IMAGE_WIDTH}">\n'
        f'  <meta property="og:image:height" content="{OG_IMAGE_HEIGHT}">\n'
        f'  <meta name="twitter:card" content="summary_large_image">\n'
        f'  <meta name="twitter:title" content="{t}">\n'
        f'  <meta name="twitter:description" content="{d}">\n'
        f'  <meta name="twitter:image" content="{img}">'
    )


def website_ref():
    return {
        "@type": "WebSite",
        "@id": f"{SITE_URL}/#website",
        "name": "Cleaning Services Kenya",
        "url": f"{SITE_URL}/",
        "inLanguage": "en-KE",
        "publisher": {"@id": f"{SITE_URL}/#organization"},
    }


def page_canonical(path: str) -> str:
    if not path.startswith("/"):
        path = "/" + path
    if path != "/" and not path.endswith("/"):
        path += "/"
    return SITE_URL + path


def breadcrumb_ld(items):
    """items: list of (name, path)."""
    page_path = items[-1][1] if items else "/"
    canonical = page_canonical(page_path)
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": f"{canonical}#breadcrumb",
        "name": "Breadcrumb",
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index + 1,
                "name": name,
                "item": SITE_URL + path,
            }
            for index, (name, path) in enumerate(items)
        ],
    }


def faq_ld(faqs, path: str):
    canonical = page_canonical(path)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": f"{canonical}#faq",
        "url": canonical,
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
        "about": {"@id": f"{SITE_URL}/#organization"},
        "publisher": {"@id": f"{SITE_URL}/#organization"},
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in faqs
        ],
    }


def breadcrumb_nav(items) -> str:
    parts = []
    for index, (name, path) in enumerate(items):
        if index:
            parts.append('<span aria-hidden="true">/</span>')
        if index == len(items) - 1:
            parts.append(f'<span aria-current="page">{html.escape(name)}</span>')
        else:
            parts.append(f'<a href="{html.escape(path, quote=True)}">{html.escape(name)}</a>')
    return '<nav class="breadcrumb" aria-label="Breadcrumb">' + "".join(parts) + "</nav>"


def service_menu() -> str:
    links = "\n".join(
        f'        <a href="/{slug}/">{html.escape(label)}</a>'
        for slug, label in SERVICE_LINKS
    )
    return (
        '<details class="nav-services">\n'
        '        <summary>Services</summary>\n'
        '        <div class="nav-services-menu">\n'
        f'{links}\n'
        '          <a href="/#services">All services</a>\n'
        '        </div>\n'
        '      </details>'
    )


def service_options(selected: str = "") -> str:
    parts = ['<option value="">Select a service</option>']
    for name in FORM_SERVICES:
        sel = " selected" if name == selected else ""
        parts.append(f"<option{sel}>{html.escape(name)}</option>")
    return "".join(parts)


def header_html(whatsapp_url: str) -> str:
    return f"""<div class="announcement"><span>Professional cleaning, with a personal touch</span><a href="tel:{PHONE_TEL}">Call our team: {PHONE_DISPLAY}</a></div>
  <header class="site-header" id="top">
    <a class="brand" href="/" aria-label="Cleaning Services Kenya home"><span class="brand-mark" aria-hidden="true"><span></span><span></span><span></span></span><span class="brand-name">CLEANING SERVICES <b>KENYA</b></span></a>
    <button class="menu-toggle" aria-label="Open navigation" aria-expanded="false"><span></span><span></span></button>
    <nav class="main-nav" aria-label="Main navigation">
      <a href="/">Home</a>
      {service_menu()}
      <a href="/#about">Why choose us</a>
      <a href="/#process">Our process</a>
      <a href="/cleaning-services/">Locations</a>
      <a href="/guides/">Guides</a>
      <a href="#contact">Contact</a>
      <a class="nav-call" href="tel:{PHONE_TEL}">Call us</a>
      <a class="button button-small" href="{html.escape(whatsapp_url, quote=True)}" target="_blank" rel="noopener">Book on WhatsApp <span>↗</span></a>
    </nav>
  </header>"""


def footer_html(whatsapp_url: str) -> str:
    service_links = "".join(
        f'<a href="/{slug}/">{html.escape(label)}</a>' for slug, label in SERVICE_LINKS
    )
    return f"""<footer class="site-footer">
    <a class="brand brand-footer" href="/"><span class="brand-mark"><span></span><span></span><span></span></span><span class="brand-name">CLEANING SERVICES <b>KENYA</b></span></a>
    <p>Professional care. Beautifully clean spaces.</p>
    <div class="footer-links">{service_links}<a href="/cleaning-services/">Locations</a><a href="/guides/">Guides</a><a href="/testimonials/">Testimonials</a><a href="/privacy-policy/">Privacy Policy</a></div>
    <small>© <span id="year"></span> Cleaning Services Kenya. All rights reserved. <span class="footer-credit">Made by <a href="/">Lumen Labs</a></span></small>
    <nav class="footer-links footer-areas" aria-label="Areas we serve in Nairobi"><span>Nairobi areas</span>{nairobi_area_links_html()}</nav>
  </footer>
  <a class="floating-whatsapp" href="{html.escape(whatsapp_url, quote=True)}" target="_blank" rel="noopener" aria-label="Chat with us on WhatsApp"><span>◉</span><b>Chat with us</b></a>
  <a class="floating-call" href="tel:{PHONE_TEL}" aria-label="Call us"><span>☎</span><b>Call us</b></a>
  <script src="/script.js"></script>"""


# Official Google Tag Manager container install. The loader is the standard
# async snippet. It is the first thing in <head>. The GA4 tag sits immediately
# after it. The charset meta that follows still sits inside the first 1024 bytes.
# https://developers.google.com/tag-platform/tag-manager/web
# https://developers.google.com/tag-platform/gtagjs
GTM_ID = "GTM-WP85JCRV"
GTM_HEAD = """  <!-- Google Tag Manager -->
  <script>(function(w,d,s,l,i){w[l]=w[l]||[];w[l].push({'gtm.start':
  new Date().getTime(),event:'gtm.js'});var f=d.getElementsByTagName(s)[0],
  j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src=
  'https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);
  })(window,document,'script','dataLayer','GTM-WP85JCRV');</script>
  <!-- End Google Tag Manager -->"""
GTM_BODY = """  <!-- Google Tag Manager (noscript) -->
  <noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-WP85JCRV"
  height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>
  <!-- End Google Tag Manager (noscript) -->"""

# Direct GA4 measurement, alongside the container. Standard gtag.js install.
GA4_ID = "G-E9D11JBEPJ"
GA4_HEAD = """  <!-- Google tag (gtag.js) -->
  <script async src="https://www.googletagmanager.com/gtag/js?id=G-E9D11JBEPJ"></script>
  <script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'G-E9D11JBEPJ');
  </script>"""


def ensure_gtm(page: str) -> str:
    """Insert the container snippet once. Leave a page that already has it unchanged."""
    if GTM_ID in page:
        assert_gtm_once(page)
        return page
    head = "<head>\n"
    body = "<body>\n"
    if page.count(head) != 1 or page.count(body) != 1:
        raise ValueError("expected exactly one <head> and one <body>")
    page = page.replace(head, head + GTM_HEAD + "\n", 1)
    page = page.replace(body, body + GTM_BODY + "\n", 1)
    assert_gtm_once(page)
    return page


def ensure_tracking(page: str) -> str:
    """Insert GTM and the direct GA4 tag once. GTM stays first; GA4 follows it."""
    page = ensure_gtm(page)
    if GA4_ID in page:
        assert_ga4_once(page)
        return page
    needle = GTM_HEAD + "\n"
    if page.count(needle) != 1:
        raise ValueError("GTM head snippet missing; cannot place the GA4 tag next to it")
    page = page.replace(needle, needle + GA4_HEAD + "\n", 1)
    assert_gtm_once(page)
    assert_ga4_once(page)
    return page


def assert_gtm_once(page: str) -> None:
    if page.count(GTM_ID) != 2:
        raise ValueError(f"expected {GTM_ID} exactly twice, found {page.count(GTM_ID)}")
    if page.count("https://www.googletagmanager.com/gtm.js") != 1:
        raise ValueError("expected one gtm.js loader")
    if page.count(f"https://www.googletagmanager.com/ns.html?id={GTM_ID}") != 1:
        raise ValueError("expected one GTM noscript iframe")
    if GTM_HEAD not in page or GTM_BODY not in page:
        raise ValueError("GTM snippet does not match the shared container install")
    head, rest = page.split("</head>", 1)
    if GTM_HEAD not in head or GTM_BODY in head:
        raise ValueError("GTM loader must be in <head> only")
    if GTM_BODY not in rest or rest.count(GTM_BODY) != 1:
        raise ValueError("GTM noscript must appear once in <body>")
    if not rest.split("<body>\n", 1)[1].startswith(GTM_BODY):
        raise ValueError("GTM noscript must be the first thing in <body>")
    charset_at = page.find('<meta charset="utf-8">')
    if charset_at < 0 or charset_at > 1024:
        raise ValueError("charset meta must stay inside the first 1024 bytes")


def assert_ga4_once(page: str) -> None:
    if page.count(GA4_ID) != 2:
        raise ValueError(f"expected {GA4_ID} exactly twice, found {page.count(GA4_ID)}")
    if page.count(f"https://www.googletagmanager.com/gtag/js?id={GA4_ID}") != 1:
        raise ValueError("expected one gtag.js loader")
    if page.count(f"gtag('config', '{GA4_ID}')") != 1:
        raise ValueError("expected one gtag config call")
    if GA4_HEAD not in page:
        raise ValueError("GA4 snippet does not match the shared gtag.js install")
    head, rest = page.split("</head>", 1)
    if GA4_HEAD not in head or GA4_HEAD in rest:
        raise ValueError("GA4 tag must be in <head> only")
    if GTM_HEAD + "\n" + GA4_HEAD not in head:
        raise ValueError("GA4 tag must sit immediately after the GTM head snippet")


def render_page(title, description, path, main_html, extra_ld=None, extra_body="", whatsapp_text="Hello Cleaning Services Kenya, I would like to request a cleaning quote.", og_type="website", robots=None):
    from urllib.parse import quote
    wa = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(whatsapp_text)}"
    ld_html = "\n  ".join(
        block if isinstance(block, str) else json_ld_script(block)
        for block in (extra_ld or [])
    )
    robots_tag = (
        f'  <meta name="robots" content="{html.escape(robots, quote=True)}">\n'
        if robots
        else ""
    )
    page = f"""<!doctype html>
<html lang="en-KE">
<head>
{GTM_HEAD}
{GA4_HEAD}
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="theme-color" content="#373b32">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(description, quote=True)}">
{robots_tag}  {seo_tags(path, title, description, og_type=og_type)}
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="/styles.css">
  {ld_html}
</head>
<body>
{GTM_BODY}
  {header_html(wa)}
  {main_html}
  {footer_html(wa)}
  {extra_body}
</body>
</html>
"""
    assert_gtm_once(page)
    assert_ga4_once(page)
    return page
