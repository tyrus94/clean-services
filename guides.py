#!/usr/bin/env python3
"""Guides for Cleaning Services Kenya.

Run from the project folder:
    python guides.py

Writes /guides/ and the four articles with the same chrome as the service
pages, adds them to sitemap.xml, and inserts a Guides link in existing
nav and footer HTML so the published pages match page_chrome.py.
"""
import html
import re
from pathlib import Path

from page_chrome import (
    IMAGE_DIMS,
    IMG_FLOOR,
    IMG_HOME,
    IMG_QUOTE,
    IMG_TEAM,
    IMG_WORK,
    OG_IMAGE,
    PHONE_DISPLAY,
    PHONE_TEL,
    SITE_URL,
    WHATSAPP_NUMBER,
    breadcrumb_ld,
    breadcrumb_nav,
    json_ld_script,
    render_page,
)
from service_pages import _booking

BASE_DIR = Path(__file__).resolve().parent
UPDATED = "2026-12-05"
UPDATED_VISIBLE = "5 December 2026"
BRAND = "Cleaning Services Kenya"

# Exact title and meta strings from the brief. Lengths are checked on write.
INDEX_TITLE = "Cleaning & Fumigation Guides | Cleaning Services Kenya"
INDEX_DESCRIPTION = (
    "Practical guides for Kenyan homes and offices: preparing for fumigation, "
    "bed bugs, carpet and sofa care, move-out checklists and what changes a quote."
)


def _p(paragraphs):
    return "".join(f"<p>{part}</p>" for part in paragraphs)


def _items(tag, items):
    body = "".join(f"<li>{item}</li>" for item in items)
    return f"<{tag}>{body}</{tag}>"


def _table(caption, headers, rows):
    head = "".join(f"<th>{html.escape(cell)}</th>" for cell in headers)
    body = "".join(
        "<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in rows
    )
    cap = f"<caption>{html.escape(caption)}</caption>" if caption else ""
    return f'<table class="guide-table">{cap}<thead><tr>{head}</tr></thead><tbody>{body}</tbody></table>'


def _inline_cta(lead):
    return f"""<aside class="guide-cta">
      <p class="eyebrow"><span class="eyebrow-line"></span> REQUEST A QUOTE</p>
      <h2>Request a quote</h2>
      <p>{lead}</p>
      <div class="hero-actions">
        <a class="button" href="#booking">Request a quote <span>↗</span></a>
        <a class="text-link" href="tel:{PHONE_TEL}"><span class="phone-icon">↗</span> Call {PHONE_DISPLAY}</a>
      </div>
    </aside>"""


def _render_blocks(blocks):
    parts = []
    for block in blocks:
        kind = block[0]
        if kind == "p":
            parts.append(_p(block[1]))
        elif kind == "h3":
            parts.append(f"<h3>{html.escape(block[1])}</h3>")
        elif kind == "ul":
            parts.append(_items("ul", block[1]))
        elif kind == "ol":
            parts.append(_items("ol", block[1]))
        elif kind == "table":
            caption, headers, rows = block[1]
            parts.append(_table(caption, headers, rows))
        elif kind == "cta":
            parts.append(_inline_cta(block[1]))
        elif kind == "html":
            parts.append(block[1])
        else:
            raise SystemExit(f"Unknown block {kind}")
    return "".join(parts)


def _toc(items):
    links = "".join(
        f'<li><a href="#{html.escape(anchor, quote=True)}">{html.escape(label)}</a></li>'
        for anchor, label in items
    )
    return f'<nav class="guide-toc" aria-label="On this page"><p>ON THIS PAGE</p><ol>{links}</ol></nav>'


def _hero(guide):
    width, height = IMAGE_DIMS[guide["image"]]
    crumbs = breadcrumb_nav([("Home", "/"), ("Guides", "/guides/"), (guide["crumb"], guide["path"])])
    return f"""<section class="hero">
      <div class="hero-copy">
        {crumbs}
        <p class="eyebrow"><span class="eyebrow-line"></span> {html.escape(guide["eyebrow"])}</p>
        <h1>{html.escape(guide["h1"])}</h1>
        <p class="guide-byline">By {BRAND}{'' if guide.get("hide_date") else " · Updated " + UPDATED_VISIBLE}</p>
        <p class="hero-description">{html.escape(guide["lead"])}</p>
        <div class="hero-actions">
          <a class="button" href="#booking">Request a quote <span>↗</span></a>
          <a class="text-link" href="tel:{PHONE_TEL}"><span class="phone-icon">↗</span> Call {PHONE_DISPLAY}</a>
        </div>
      </div>
      <div class="hero-visual">
        <img class="hero-image" src="{guide["image"]}" width="{width}" height="{height}" alt="{html.escape(guide["image_alt"], quote=True)}" fetchpriority="high">
        <div class="image-note"><span class="note-spark">✳</span><span>Make room for<br><strong>feeling good.</strong></span></div>
        <div class="vertical-label">CLEAN SPACES, CALMER DAYS</div>
      </div>
    </section>"""


def _article(guide):
    sections = []
    for section in guide["sections"]:
        sections.append(
            f'<section id="{html.escape(section["id"], quote=True)}">'
            f"<h2>{html.escape(section['h2'])}</h2>"
            f"{_render_blocks(section['blocks'])}"
            "</section>"
        )
    return (
        '<section class="section guide-article">'
        '<div class="copy">'
        + _p(guide["intro"])
        + _toc(guide["toc"])
        + "".join(sections)
        + "</div></section>"
    )


def _org():
    return {
        "@type": "Organization",
        "@id": f"{SITE_URL}/#organization",
        "name": BRAND,
        "url": f"{SITE_URL}/",
    }


def _article_graph(guide):
    url = SITE_URL + guide["path"]
    article = {
        "@type": "Article",
        "@id": f"{url}#article",
        "headline": guide["h1"][:110],
        "description": guide["description"],
        "image": OG_IMAGE,
        "datePublished": UPDATED,
        "dateModified": UPDATED,
        "author": _org(),
        "publisher": {**_org(), "logo": {"@type": "ImageObject", "url": f"{SITE_URL}/favicon.svg"}},
        "mainEntityOfPage": url,
        "inLanguage": "en-KE",
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
        "about": {"@type": "Service", "name": guide["about"]},
    }
    faq = {
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "url": url,
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
        "about": {"@id": f"{SITE_URL}/#organization"},
        "publisher": {"@id": f"{SITE_URL}/#organization"},
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in guide["faqs"]
        ],
    }
    crumbs = _strip(breadcrumb_ld([("Home", "/"), ("Guides", "/guides/"), (guide["crumb"], guide["path"])]))
    website = {
        "@type": "WebSite",
        "@id": f"{SITE_URL}/#website",
        "name": BRAND,
        "url": f"{SITE_URL}/",
        "publisher": {"@id": f"{SITE_URL}/#organization"},
    }
    org = _org()
    return {"@context": "https://schema.org", "@graph": [org, website, article, faq, crumbs]}


def _strip(node):
    data = dict(node)
    data.pop("@context", None)
    return data


def _final(em, wa_text):
    from urllib.parse import quote

    wa = f"https://wa.me/{WHATSAPP_NUMBER}?text={quote(wa_text)}"
    return (
        '<section class="final-cta"><div><p class="eyebrow eyebrow-light"><span class="eyebrow-line"></span> '
        "A FRESH START IS ONE MESSAGE AWAY</p>"
        f"<h2>Ready to talk about<br><em>{html.escape(em)}</em></h2></div>"
        f'<div class="final-actions"><a class="button button-light" href="{html.escape(wa, quote=True)}" '
        'target="_blank" rel="noopener">Book on WhatsApp <span>↗</span></a>'
        f'<a href="tel:{PHONE_TEL}" class="final-call">Or call {PHONE_DISPLAY}</a></div></section>'
    )


def _faq_html(faqs):
    blocks = "".join(
        f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>"
        for q, a in faqs
    )
    return (
        '<section class="section faq-section" id="faqs">'
        '<div class="center-heading"><p class="eyebrow"><span class="eyebrow-line"></span> GOOD TO KNOW</p>'
        "<h2>FAQs</h2></div>"
        f'<div class="faq-list">{blocks}</div></section>'
    )


def render_guide(guide) -> str:
    main = (
        "<main>\n"
        + _hero(guide)
        + _article(guide)
        + _faq_html(guide["faqs"])
        + _booking(guide["form_service"], guide["booking_intro"])
        + _final(guide["cta_em"], guide["whatsapp_text"])
        + "\n</main>"
    )
    return render_page(
        guide["title"],
        guide["description"],
        guide["path"],
        main,
        extra_ld=[_article_graph(guide)],
        whatsapp_text=guide["whatsapp_text"],
        og_type="article",
        robots="index, follow",
    )


def _index_graph():
    elements = []
    for index, guide in enumerate(GUIDES, start=1):
        elements.append(
            {
                "@type": "ListItem",
                "position": index,
                "name": guide["h1"],
                "url": SITE_URL + guide["path"],
            }
        )
    item_list = {
        "@type": "ItemList",
        "@id": f"{SITE_URL}/guides/#list",
        "name": "Cleaning and fumigation guides",
        "itemListElement": elements,
    }
    collection = {
        "@type": "CollectionPage",
        "@id": f"{SITE_URL}/guides/",
        "name": "Cleaning and fumigation guides",
        "description": INDEX_DESCRIPTION,
        "url": f"{SITE_URL}/guides/",
        "inLanguage": "en-KE",
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
        "publisher": {"@id": f"{SITE_URL}/#organization"},
        "mainEntity": {"@id": f"{SITE_URL}/guides/#list"},
    }
    crumbs = _strip(breadcrumb_ld([("Home", "/"), ("Guides", "/guides/")]))
    website = {
        "@type": "WebSite",
        "@id": f"{SITE_URL}/#website",
        "name": BRAND,
        "url": f"{SITE_URL}/",
        "publisher": {"@id": f"{SITE_URL}/#organization"},
    }
    return {"@context": "https://schema.org", "@graph": [_org(), website, collection, crumbs, item_list]}


def render_index() -> str:
    cards = []
    for index, guide in enumerate(GUIDES, start=1):
        width, height = IMAGE_DIMS[guide["image"]]
        cards.append(
            "<article class=\"service-card\">"
            f'<img class="service-photo" src="{guide["image"]}" width="{width}" height="{height}" '
            f'alt="{html.escape(guide["image_alt"], quote=True)}" loading="lazy">'
            '<div class="service-content">'
            f'<span class="service-number">{index:02d} / GUIDE</span>'
            f"<h2>{html.escape(guide['h1'])}</h2>"
            f"<p>{html.escape(guide['summary'])}</p>"
            f'<a class="arrow-link" href="{html.escape(guide["path"], quote=True)}">Read the guide <span>↗</span></a>'
            "</div></article>"
        )
    crumbs = breadcrumb_nav([("Home", "/"), ("Guides", "/guides/")])
    main = f"""<main>
    <section class="hero">
      <div class="hero-copy">
        {crumbs}
        <p class="eyebrow"><span class="eyebrow-line"></span> PRACTICAL GUIDES</p>
        <h1>Cleaning and fumigation guides</h1>
        <p class="guide-byline">By {BRAND} · Updated {UPDATED_VISIBLE}</p>
        <p class="hero-description">Plain-English notes for Kenyan homes and workplaces, written so you can prepare, decide and then ask for a quote.</p>
        <p class="hero-description">For cleaning services across Kenya, start at the <a href="/">Cleaning Services Kenya homepage</a>.</p>
        <div class="hero-actions">
          <a class="button" href="#guides">Browse the guides <span>↗</span></a>
          <a class="text-link" href="tel:{PHONE_TEL}"><span class="phone-icon">↗</span> Call {PHONE_DISPLAY}</a>
        </div>
      </div>
      <div class="hero-visual">
        <img class="hero-image" src="{IMG_HOME}" width="{IMAGE_DIMS[IMG_HOME][0]}" height="{IMAGE_DIMS[IMG_HOME][1]}" alt="A bright living room in a home that has just been cleaned" fetchpriority="high">
        <div class="image-note"><span class="note-spark">✳</span><span>Make room for<br><strong>feeling good.</strong></span></div>
        <div class="vertical-label">CLEAN SPACES, CALMER DAYS</div>
      </div>
    </section>
    <section class="section guide-index" id="guides">
      <div class="section-heading"><div><p class="eyebrow"><span class="eyebrow-line"></span> START HERE</p><h2>Five guides for<br><em>Kenyan homes.</em></h2></div>
      <p class="section-intro">Homes and workplaces in Kenya deal with red-soil dust, rainy-season mud, and pests that travel through flats and shared drains. These guides explain how to prepare for fumigation, what to do about bed bugs and cockroaches, how often to clean carpets and sofas, how to hand a house over, and what changes a cleaning quote.</p></div>
      <div class="service-grid">{"".join(cards)}</div>
    </section>
    <section class="coverage">
      <div><p class="eyebrow"><span class="eyebrow-line"></span> WHEN YOU ARE READY</p><h2>Ask about a visit<br><em>in your town.</em></h2></div>
      <div class="coverage-copy"><p>Browse <a href="/cleaning-services/">cleaning services</a> across Kenya, or go straight to <a href="/fumigation/">fumigation</a> if pests are the reason you came. Tell us the town and the property, and we will confirm what we can arrange.</p><a class="text-link" href="#booking">Request a quote <span>↗</span></a></div>
    </section>
    {_booking("", "Send the town, the type of property and the job you have in mind. The form opens WhatsApp so you can review the message before it is sent.")}
    {_final("your home or workplace?", "Hello Cleaning Services Kenya, I would like to request a quote.")}
    </main>"""
    return render_page(
        INDEX_TITLE,
        INDEX_DESCRIPTION,
        "/guides/",
        main,
        extra_ld=[_index_graph()],
        whatsapp_text="Hello Cleaning Services Kenya, I would like to request a quote.",
        robots="index, follow",
    )


def _output(base_dir: Path, path: str) -> Path:
    parts = [part for part in path.strip("/").split("/") if part]
    return base_dir.joinpath(*parts, "index.html")


def guide_paths():
    return ["/guides/"] + [guide["path"] for guide in GUIDES]


def _words_in(fragment: str) -> int:
    text = re.sub(r"<[^>]+>", " ", fragment)
    text = html.unescape(text)
    return len(re.findall(r"[A-Za-z0-9]+(?:'[A-Za-z0-9]+)?", text))


def _guide_word_count(page_html: str) -> int:
    article = re.search(r'<section class="section guide-article">(.*)</section>\s*<section class="section faq-section"', page_html, re.S)
    faq = re.search(r'<section class="section faq-section" id="faqs">(.*?)</section>', page_html, re.S)
    if not article or not faq:
        raise SystemExit("Could not isolate guide prose for a word count.")
    return _words_in(article.group(1) + faq.group(1))


_BANNED = re.compile(
    r"\bKES\b|\bKsh\b|safe for|non-toxic|100%|buzeki\.co\.ke|\bhours\b",
    re.I,
)


def _validate(guide, page_html, base_dir: Path):
    title = guide["title"]
    description = guide["description"]
    if len(title) >= 60:
        raise SystemExit(f"{guide['path']} title is {len(title)} characters: {title}")
    if len(description) > 155:
        raise SystemExit(f"{guide['path']} meta description is {len(description)} characters.")
    if page_html.count("<h1>") != 1:
        raise SystemExit(f"{guide['path']} should have one H1.")
    if f"<title>{html.escape(title)}</title>" not in page_html:
        raise SystemExit(f"{guide['path']} title tag does not match the brief.")
    if f'content="{html.escape(description, quote=True)}"' not in page_html:
        raise SystemExit(f"{guide['path']} meta description does not match the brief.")
    if f'<link rel="canonical" href="{SITE_URL}{guide["path"]}">' not in page_html:
        raise SystemExit(f"{guide['path']} is missing its canonical URL.")
    if 'content="article"' not in page_html:
        raise SystemExit(f"{guide['path']} should use og:type article.")
    if 'name="robots" content="index, follow"' not in page_html:
        raise SystemExit(f"{guide['path']} is missing robots index, follow.")
    if PHONE_DISPLAY not in page_html or f"tel:{PHONE_TEL}" not in page_html:
        raise SystemExit(f"{guide['path']} is missing the published phone number.")
    words = _guide_word_count(page_html)
    guide["word_count"] = words
    if not 1200 <= words <= 1800:
        raise SystemExit(f"{guide['path']} is {words} words; keep it between 1200 and 1800.")
    banned = _BANNED.search(page_html)
    if banned:
        raise SystemExit(f"{guide['path']} contains a disallowed term: {banned.group(0)}")
    if guide["path"] != "/guides/move-out-cleaning-checklist-kenya/" and re.search(r"guarant", page_html, re.I):
        raise SystemExit(f"{guide['path']} uses a guarantee claim.")
    if guide["path"] == "/guides/how-to-prepare-for-fumigation/":
        if page_html.count('href="/fumigation/">fumigation services</a>') < 2:
            raise SystemExit("Fumigation services link should appear in the intro and the Kenya section.")
    for href, text in guide["required_links"]:
        needle = f'href="{href}">{text}</a>'
        if needle not in page_html:
            raise SystemExit(f"{guide['path']} is missing the link {text!r} to {href}")
    for href in guide["required_hrefs"]:
        if f'href="{href}"' not in page_html:
            raise SystemExit(f"{guide['path']} is missing {href}")
    visible = re.findall(r"<details><summary>(.*?)</summary><p>(.*?)</p></details>", page_html, re.S)
    visible = [(html.unescape(q), html.unescape(a)) for q, a in visible]
    if visible != list(guide["faqs"]):
        raise SystemExit(f"{guide['path']} FAQ text does not match the schema source.")
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', page_html, re.S)
    if len(blocks) != 1:
        raise SystemExit(f"{guide['path']} should have one JSON-LD graph.")
    import json

    data = json.loads(blocks[0])
    types = [node.get("@type") for node in data.get("@graph", [])]
    for required in ("Article", "FAQPage", "BreadcrumbList"):
        if required not in types:
            raise SystemExit(f"{guide['path']} JSON-LD is missing {required}.")
    faq_node = next(node for node in data["@graph"] if node["@type"] == "FAQPage")
    schema_faqs = [
        (item["name"], item["acceptedAnswer"]["text"]) for item in faq_node["mainEntity"]
    ]
    if schema_faqs != list(guide["faqs"]):
        raise SystemExit(f"{guide['path']} FAQPage text does not match the visible FAQs.")
    article = next(node for node in data["@graph"] if node["@type"] == "Article")
    if article.get("datePublished") != UPDATED or article.get("dateModified") != UPDATED:
        raise SystemExit(f"{guide['path']} article dates are wrong.")
    if article.get("image") != OG_IMAGE:
        raise SystemExit(f"{guide['path']} article image should be the existing og image.")
    crumbs = next(node for node in data["@graph"] if node["@type"] == "BreadcrumbList")
    for item in crumbs["itemListElement"]:
        if not item.get("name") or not item.get("item"):
            raise SystemExit(f"{guide['path']} breadcrumb item is missing name or item.")
    for href in re.findall(r'href="(/[^"#]+)"', page_html):
        if href.startswith("/Assets") or href in ("/favicon.ico", "/favicon.svg", "/styles.css", "/script.js"):
            continue
        target = base_dir.joinpath(*[part for part in href.strip("/").split("/") if part])
        if href.endswith("/") or href == "/":
            if href != "/" and not (target / "index.html").exists() and href not in guide_paths():
                # Written in this same run; the file exists once every guide is saved.
                if not (target / "index.html").exists():
                    raise SystemExit(f"{guide['path']} links to missing {href}")


def patch_chrome(base_dir: Path) -> int:
    """Insert the Guides link into nav and footer HTML that predates it."""
    replacements = [
        (
            '<a href="/cleaning-services/">Locations</a><a href="#contact">Contact</a>',
            '<a href="/cleaning-services/">Locations</a><a href="/guides/">Guides</a><a href="#contact">Contact</a>',
        ),
        (
            '<a href="/cleaning-services/">Locations</a>\n      <a href="#contact">Contact</a>',
            '<a href="/cleaning-services/">Locations</a>\n      <a href="/guides/">Guides</a>\n      <a href="#contact">Contact</a>',
        ),
        (
            '<a href="/cleaning-services/">Locations</a><a href="/testimonials/">Testimonials</a>',
            '<a href="/cleaning-services/">Locations</a><a href="/guides/">Guides</a>',
        ),
        (
            '<a href="#locations">Locations</a>\n      <a href="#contact">Contact</a>',
            '<a href="#locations">Locations</a>\n      <a href="/guides/">Guides</a>\n      <a href="#contact">Contact</a>',
        ),
        (
            '<a href="#locations">Locations</a><a href="/testimonials/">Testimonials</a>',
            '<a href="#locations">Locations</a><a href="/guides/">Guides</a>',
        ),
    ]
    changed = 0
    for path in base_dir.rglob("*.html"):
        if "node_modules" in path.parts:
            continue
        original = path.read_text(encoding="utf-8")
        updated = original
        for old, new in replacements:
            updated = updated.replace(old, new)
        updated = updated.replace('<a href="/testimonials/">Testimonials</a>', "")
        if updated != original:
            path.write_text(updated, encoding="utf-8")
            changed += 1
    return changed


def patch_sitemap(base_dir: Path) -> None:
    path = base_dir / "sitemap.xml"
    text = path.read_text(encoding="utf-8")
    fresh = []
    for url_path in guide_paths():
        url = f"{SITE_URL}{url_path}"
        if f"<loc>{url}</loc>" in text:
            continue
        fresh.append(f"  <url><loc>{url}</loc><lastmod>{UPDATED}</lastmod></url>")
    if not fresh:
        return
    block = "\n".join(fresh) + "\n"
    needle = f"  <url><loc>{SITE_URL}/cleaning-services/</loc>"
    if needle in text:
        text = text.replace(needle, block + needle, 1)
    else:
        text = text.replace("</urlset>", block + "</urlset>", 1)
    path.write_text(text, encoding="utf-8")


def write_guides(base_dir: Path, update_sitemap: bool = True) -> int:
    if not GUIDES:
        raise SystemExit("Guide content is missing.")
    for guide in GUIDES:
        dest = _output(base_dir, guide["path"])
        dest.parent.mkdir(parents=True, exist_ok=True)
        page_html = render_guide(guide)
        dest.write_text(page_html, encoding="utf-8")
    index = _output(base_dir, "/guides/")
    index.parent.mkdir(parents=True, exist_ok=True)
    index.write_text(render_index(), encoding="utf-8")
    for guide in GUIDES:
        _validate(guide, _output(base_dir, guide["path"]).read_text(encoding="utf-8"), base_dir)
    _validate_index(index.read_text(encoding="utf-8"))
    patch_chrome(base_dir)
    if update_sitemap:
        patch_sitemap(base_dir)
    return len(GUIDES) + 1


def _validate_index(page_html: str) -> None:
    if len(INDEX_TITLE) >= 60 or len(INDEX_DESCRIPTION) > 155:
        raise SystemExit("Guides index title or description is too long.")
    if page_html.count("<h1>") != 1:
        raise SystemExit("Guides index should have one H1.")
    if f"<title>{html.escape(INDEX_TITLE)}</title>" not in page_html:
        raise SystemExit("Guides index title does not match the brief.")
    if "CollectionPage" not in page_html or "ItemList" not in page_html or "BreadcrumbList" not in page_html:
        raise SystemExit("Guides index is missing schema.")
    for guide in GUIDES:
        if f'href="{guide["path"]}"' not in page_html:
            raise SystemExit(f"Guides index is missing {guide['path']}")
    if 'href="/cleaning-services/"' not in page_html or 'href="/fumigation/"' not in page_html:
        raise SystemExit("Guides index is missing the closing links.")
    if _BANNED.search(page_html):
        raise SystemExit("Guides index contains a disallowed term.")


# ---------------------------------------------------------------------------
# Articles. Link text is trusted HTML written for this site. Keep the FAQ
# answers identical to the brief so the visible text matches FAQPage.
# ---------------------------------------------------------------------------

_BOOKING = (
    "Tell us the town, the property and what you need. The form opens WhatsApp "
    "with your enquiry ready for you to review before it is sent."
)

GUIDES = [
    {
        "slug": "how-to-prepare-for-fumigation",
        "path": "/guides/how-to-prepare-for-fumigation/",
        "crumb": "Prepare for fumigation",
        "title": "How to Prepare for Fumigation in Kenya: Home Checklist",
        "description": "What fumigation means, what happens on the day, and a room-by-room checklist to prepare your Kenyan home or office before the technician arrives.",
        "h1": "How to prepare your home for fumigation in Kenya",
        "eyebrow": "FUMIGATION GUIDE",
        "summary": "What fumigation means, what happens on the day, and a room-by-room checklist before the technician arrives.",
        "lead": "A plain-English explanation of fumigation, plus a checklist you can use on the morning of the visit.",
        "image": IMG_TEAM,
        "image_alt": "A cleaning team standing together, ready for a home visit in Kenya",
        "about": "Fumigation",
        "form_service": "Fumigation & pest control",
        "whatsapp_text": "Hello Cleaning Services Kenya, I would like a fumigation quote and advice on how to prepare.",
        "booking_intro": _BOOKING,
        "cta_em": "a fumigation visit?",
        "intro": [
            "A fumigation visit is already booked, or you are still deciding whether a flat, a maisonette, a bedsitter or an office needs one. You want a plain answer to what the word means, and a list you can actually follow before anyone arrives. This guide covers both.",
            "It is written for Kenyan homes: concrete apartment blocks, mabati-roofed houses, and the servant quarter, or SQ, that is easy to forget. When you are ready to arrange the work, start with our <a href=\"/fumigation/\">fumigation services</a> and request a quote for your address.",
        ],
        "toc": [
            ("what-fumigation-means", "What fumigation means"),
            ("what-happens-on-the-day", "What happens on the day"),
            ("questions-to-ask", "Questions to ask before you book"),
            ("preparation-checklist", "Room-by-room preparation checklist"),
            ("flats-and-apartment-blocks", "Flats and apartment blocks"),
            ("after-fumigation", "After fumigation"),
            ("fumigation-across-kenya", "Fumigation in Nairobi and across Kenya"),
            ("faqs", "FAQs"),
        ],
        "sections": [
            {
                "id": "what-fumigation-means",
                "h2": "What fumigation means",
                "blocks": [
                    ("p", [
                        "Fumigation means treating a space to control pests. In a Kenyan home that usually means cockroaches, bed bugs, termites, rodents or mosquitoes. The point is to deal with the pest that is actually there, not to spray every room out of habit.",
                        "In everyday Kenyan usage, fumigation covers several methods, including spraying, gel baits, dusting and rodent stations. True gas fumigation, where a whole structure is sealed, is a specialist process and is not what most flats and maisonettes need. Ask which method is planned, and what you must move or cover.",
                        "If you are seeing bites, dark spots on a mattress, or cockroaches after dark, read the <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">signs of bed bugs and cockroaches</a> before you assume which pest it is. Naming the wrong one leads to the wrong preparation.",
                    ]),
                    ("h3", "Fumigation vs pest control vs cleaning: what's the difference"),
                    ("p", [
                        "Pest control is the wider practice: find the pest, choose a method, treat, and come back if needed. Fumigation is one method, though in Kenya the word is often used for the whole visit. Cleaning is separate. It removes food scraps, grease and droppings. A wipe-down does not replace a treatment, and a treatment does not replace a clean.",
                    ]),
                    ("h3", "When people in Kenya usually call for fumigation"),
                    ("ul", [
                        "Moving into a house, a bedsitter or a flat and wanting the place checked before furniture arrives.",
                        "Seeing cockroaches in the kitchen, especially around the sink, the drain and the gap behind the fridge.",
                        "Finding bed bugs after travel, a visitor, or a second-hand mattress or sofa.",
                        "Seeing termite mud or damaged timber in a roof, a door frame or compound fencing.",
                        "Preparing a school office or a workplace before a new term, or after a renovation that opened up ceilings and stores.",
                    ]),
                    ("p", [
                        "Calls also pick up before the long rains, around March to May, and in the short rains, around October to December, when damp cupboards are harder to keep clear.",
                    ]),
                ],
            },
            {
                "id": "what-happens-on-the-day",
                "h2": "What happens on the day",
                "blocks": [
                    ("h3", "Inspection first"),
                    ("p", [
                        "A careful provider looks before treating, identifies the pest and asks where you have seen it. In a Nairobi flat that may be a kitchen duct. In a maisonette it may be a timber roof or a store. Walk them through night sightings, spots on sheets, wings on a sill or scratching in the ceiling. Clear the rooms, but do not wipe away every clue before they arrive.",
                    ]),
                    ("h3", "The treatment"),
                    ("p", [
                        "The technician treats the affected areas using the method suited to the pest. That may be one room, or it may include the kitchen, the bedrooms, the SQ and the store. Shared drains and ceiling voids in apartment blocks sometimes need access beyond your front door. Say so if the caretaker has to open a duct.",
                    ]),
                    ("h3", "Staying out and coming back in"),
                    ("p", [
                        "People and pets usually leave. Go when you are told, and come back only when the technician says it is OK. Follow their instructions for this property rather than a neighbour's experience of a different building.",
                    ]),
                    ("h3", "Follow-up visits"),
                    ("p", [
                        "Bed bugs and cockroach eggs often need a second visit. Ask whether a follow-up is included. Results depend on the pest, how far it has spread, and whether food and leaks are dealt with as well.",
                    ]),
                ],
            },
            {
                "id": "questions-to-ask",
                "h2": "Questions to ask before you book",
                "blocks": [
                    ("p", [
                        "A short list, asked before the day, saves a rushed conversation on the doorstep. In Kenya, pest-control products are regulated by the Pest Control Products Board (PCPB). You can ask a provider whether the product they will use is registered with the PCPB. That is a fair question. You do not need to judge the product yourself.",
                    ]),
                    ("ol", [
                        "Which pest do you think it is, and which areas will you treat?",
                        "What method will you use, and is the product registered with the PCPB?",
                        "What do I need to remove or cover?",
                        "What should I do with food, utensils, pets, fish tanks and plants?",
                        "When can people and pets come back in?",
                        "Is a follow-up visit needed, and is it included in the plan?",
                        "Can you work in this building? Ask about caretaker access, shared walls in flats, and where the team can park.",
                    ]),
                ],
            },
            {
                "id": "preparation-checklist",
                "h2": "Room-by-room preparation checklist",
                "blocks": [
                    ("p", [
                        "Use this as a morning-of list. If the technician gives you a different instruction for a room, follow theirs. The aim is to clear food and give them access, without dragging a suspected problem into a clean room.",
                    ]),
                    ("h3", "Kitchen"),
                    ("ul", [
                        "Pack open food, utensils, plates and cooking items into sealed containers or bags, or move them out of the kitchen.",
                        "Empty the cupboards under the sink so the drain and the back panel can be reached.",
                        "Clear the countertops and leave the sink area open.",
                        "Pull the fridge and the cooker slightly forward if you are asked to.",
                    ]),
                    ("h3", "Bedrooms"),
                    ("ul", [
                        "Strip the beds. Wash and bag the bedding only as instructed. Ask before you start a wash, because the advice can differ for bed bugs and for other pests.",
                        "Clear the space under the beds and empty the bedside drawers.",
                        "Do not move a mattress or a bag of suspected infested linen into another room.",
                    ]),
                    ("h3", "Living room"),
                    ("ul", [
                        "Clear the floors so the edges of the room can be reached.",
                        "Move sofas slightly away from the walls if asked.",
                        "Cover or remove electronics if the technician asks, and lift rugs so the floor edge is clear.",
                    ]),
                    ("h3", "Bathroom and store or SQ"),
                    ("ul", [
                        "Clear the bathroom floor and open access to drains.",
                        "If there is a ceiling hatch, make sure it can be opened.",
                        "Do the same in the store and the domestic worker's quarters. The SQ is easy to forget, and it often shares a wall or a drain with the main house.",
                    ]),
                    ("h3", "Pets, plants and fish"),
                    ("ul", [
                        "Follow the technician's instructions for pets, plants and fish tanks.",
                        "Arrange for pets to leave with you, and ask about fish tanks and plants before the day.",
                    ]),
                    ("h3", "Offices, shops and restaurants"),
                    ("ul", [
                        "Clear the desks and store paperwork in boxes or cupboards.",
                        "Plan the visit for a weekend or after closing, and tell staff in advance so nobody walks back in early.",
                        "Empty open food from a kitchenette or a shop store.",
                        "A restaurant should agree which prep surfaces to clear. Pair the visit with <a href=\"/office-cleaning/\">office cleaning</a> only after the technician says the rooms can be cleaned. In Nairobi, that follow-up is <a href=\"/office-cleaning/nairobi/\">office cleaning in Nairobi</a>.",
                    ]),
                    ("cta", "If the checklist has raised questions about your flat, maisonette or shop, send the details and request a quote. Say which pest you have seen and which rooms are involved."),
                ],
            },
            {
                "id": "flats-and-apartment-blocks",
                "h2": "Flats and apartment blocks: tell your neighbours and caretaker",
                "blocks": [
                    ("p", [
                        "Pests travel through shared walls, ducts and drains. In a Nairobi block, treating one unit and ignoring the shaft beside it often means the same cockroaches are back within days. Bed bugs move more slowly, but a shared wall and borrowed furniture still matter.",
                        "Tell the caretaker, the landlord or the management committee before the day. Ask whether neighbouring units have reported the same pest, and whether the team can reach a corridor duct, a refuse room or the roof. A caretaker who is surprised by the visit may simply refuse access.",
                        "Blocks with many flats include <a href=\"/cleaning-services/kilimani/\">Kilimani</a>, <a href=\"/cleaning-services/south-b/\">South B</a>, <a href=\"/cleaning-services/embakasi/\">Embakasi</a>, <a href=\"/cleaning-services/kasarani/\">Kasarani</a> and <a href=\"/cleaning-services/ruaka/\">Ruaka</a>. The same idea applies in other estates. One kitchen is not the whole building.",
                    ]),
                ],
            },
            {
                "id": "after-fumigation",
                "h2": "After fumigation: what to do when you get home",
                "blocks": [
                    ("ul", [
                        "Open windows if the technician advises it. If they say to keep them shut for a while, do that instead.",
                        "Wipe food-contact surfaces before you use them, as instructed. Then unpack the sealed food.",
                        "Hold off deep mopping or vacuuming the treated edges until the technician says it is fine. An early wash can undo the point of the visit.",
                        "Seeing some pests for a few days can be normal, especially cockroaches leaving hiding places. Report it to the provider if it continues, and keep the kitchen free of open food while you wait.",
                        "Fix leaks, seal obvious cracks and keep bins closed. Those are the conditions that invite the pest back.",
                    ]),
                    ("p", [
                        "Once you are told it is fine to clean properly, book a <a href=\"/house-cleaning/\">deep clean after fumigation</a>. Kitchens, bathrooms and floors are the usual brief. Workplaces can use the same sequence: treatment first, then a clean. That order keeps the two jobs from working against each other.",
                    ]),
                ],
            },
            {
                "id": "fumigation-across-kenya",
                "h2": "Fumigation in Nairobi and across Kenya",
                "blocks": [
                    ("p", [
                        "Cleaning Services Kenya arranges <a href=\"/fumigation/nairobi/\">fumigation services in Nairobi</a> and <a href=\"/fumigation/\">fumigation services</a> in other towns. Preparation stays the same. What changes is the building: a flat, a townhouse, a shop, or a mabati house with a store at the back.",
                        "Outside Nairobi, name the town. On the coast, use the same list before <a href=\"/fumigation/mombasa/\">fumigation in Mombasa</a>. Cleaning pages for <a href=\"/cleaning-services/mombasa/\">Mombasa</a>, <a href=\"/cleaning-services/nakuru/\">Nakuru</a>, <a href=\"/cleaning-services/kisumu/\">Kisumu</a>, <a href=\"/cleaning-services/eldoret/\">Eldoret</a> and <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning services</a> are still the place to start a general clean. For the pest itself, open <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a>, <a href=\"/pest-control/cockroach-control/\">cockroach control</a>, <a href=\"/pest-control/termite-control/\">termite control</a> or <a href=\"/pest-control/rodent-control/\">rodent control</a>. Town visits are listed for <a href=\"/fumigation/nakuru/\">fumigation in Nakuru</a>, <a href=\"/fumigation/kisumu/\">fumigation in Kisumu</a>, <a href=\"/fumigation/eldoret/\">fumigation in Eldoret</a>, <a href=\"/fumigation/thika/\">Thika</a>, <a href=\"/fumigation/ruiru/\">Ruiru</a>, <a href=\"/fumigation/kitengela/\">Kitengela</a> and <a href=\"/fumigation/ongata-rongai/\">Ongata Rongai</a>.",
                    ]),
                ],
            },
        ],
        "faqs": [
            ("What does fumigation mean?", "Treating a home or business to control pests such as cockroaches, bed bugs or termites, using a method chosen for that pest."),
            ("Do I need to leave the house during fumigation?", "Usually yes. Your technician will tell you when to leave and when it's OK to come back. Follow their instructions."),
            ("What should I do with food before fumigation?", "Pack it into sealed containers or move it out of the treated area, and ask the technician about anything left in the kitchen."),
            ("Will one fumigation visit get rid of the pests?", "It depends on the pest and how far it has spread. Bed bugs and cockroaches often need a follow-up visit."),
            ("Should I clean before or after fumigation?", "Declutter and tidy before. Do a deep clean after, once the technician says it's OK."),
            ("How much does fumigation cost in Kenya?", "3 details set the figure: property size, the pest and the location. Request a quote with those details."),
        ],
        "required_links": [
            ("/fumigation/", "fumigation services"),
            ("/fumigation/nairobi/", "fumigation services in Nairobi"),
            ("/house-cleaning/", "deep clean after fumigation"),
            ("/office-cleaning/", "office cleaning"),
            ("/guides/bed-bugs-and-cockroaches-kenya/", "signs of bed bugs and cockroaches"),
        ],
        "required_hrefs": [
            "/cleaning-services/nairobi/",
            "/cleaning-services/kilimani/",
            "/cleaning-services/south-b/",
            "/cleaning-services/embakasi/",
            "/cleaning-services/kasarani/",
            "/cleaning-services/ruaka/",
            "/cleaning-services/mombasa/",
            "/cleaning-services/nakuru/",
            "/cleaning-services/kisumu/",
            "/cleaning-services/eldoret/",
            "/fumigation/mombasa/",
            "/office-cleaning/nairobi/",
        ],
    },
    {
        "slug": "bed-bugs-and-cockroaches-kenya",
        "path": "/guides/bed-bugs-and-cockroaches-kenya/",
        "crumb": "Bed bugs and cockroaches",
        "title": "Bed Bugs & Cockroaches in Kenya: Signs and What to Do",
        "description": "How to spot bed bugs and cockroaches in a Kenyan home, why they spread in flats, everyday prevention and when it's time to call for fumigation.",
        "h1": "Bed bugs and cockroaches in Kenya: signs, prevention and when to call for fumigation",
        "eyebrow": "PEST GUIDE",
        "summary": "How to tell bed bugs from cockroaches, why they spread in flats, and when to call for fumigation.",
        "lead": "Confirm what you are seeing, then decide whether it is time to book a visit.",
        "image": IMG_HOME,
        "image_alt": "A living room with a sofa and nearby bedroom doorway in a Kenyan home",
        "about": "Fumigation",
        "form_service": "Fumigation & pest control",
        "whatsapp_text": "Hello Cleaning Services Kenya, I would like a quote for bed bugs or cockroaches.",
        "booking_intro": _BOOKING,
        "cta_em": "bed bugs or cockroaches?",
        "intro": [
            "Bed bugs and cockroaches are the two pests Kenyan households call about most often. That is an observation from the jobs people describe, not a counted survey. Both show up in flats, maisonettes, bedsitters and SQs, and both are easier to deal with once you know which one you have.",
            "This guide helps you check the signs, see why a single unit in a block is sometimes not enough, and decide on the next step. It does not replace an inspection.",
        ],
        "toc": [
            ("bed-bugs", "Bed bugs"),
            ("cockroaches", "Cockroaches"),
            ("comparison", "Bed bugs vs cockroaches"),
            ("when-to-call", "When to call for fumigation"),
            ("professional-treatment", "What a professional treatment involves"),
            ("keeping-them-away", "Keeping them away after treatment"),
            ("flats-and-estates", "Flats and estates"),
            ("faqs", "FAQs"),
        ],
        "sections": [
            {
                "id": "bed-bugs",
                "h2": "Bed bugs",
                "blocks": [
                    ("h3", "Signs you have bed bugs"),
                    ("p", [
                        "Look before you throw anything out. The useful signs are on the bed and the nearest furniture, not a guess from a mark on the skin.",
                    ]),
                    ("ul", [
                        "Small dark spots on sheets and along mattress seams.",
                        "Tiny spots of blood on the linen.",
                        "Shed skins, pale and papery, in the bed-frame joints or the headboard.",
                        "Live bugs in bed-frame joints, headboards, sofa seams and wall cracks. Adults are flat and brown, about the size of an apple seed.",
                        "Itchy marks in a line are a common complaint. Marks on the skin alone do not prove bed bugs. Other insects and simple irritation can look similar, so check the bed as well.",
                    ]),
                    ("h3", "How bed bugs get into a home"),
                    ("p", [
                        "They travel with people and furniture. Luggage after a trip, seats on a matatu or a long-distance bus, a second-hand sofa or mattress, and a visitor who stayed over are the usual routes. In flats they also move through shared walls. Boarding schools and hostels see the same pattern, because many people use the same beds. None of this is a reason to blame a guest. It is a reason to check the bed when someone has been travelling.",
                    ]),
                    ("h3", "Where to check"),
                    ("ul", [
                        "Mattress seams, labels and the piping around the edge.",
                        "Bed slats and the joints of the frame.",
                        "The headboard, including the gap where it meets the wall.",
                        "Sofa joints and the seam under the seat cushions.",
                        "Curtain folds near the bed.",
                        "Cracks behind wall frames. Look only. Do not open plug sockets.",
                    ]),
                    ("h3", "What not to do"),
                    ("ul", [
                        "Do not drag the mattress into the sitting room. You can spread the insects to the sofa.",
                        "Do not throw furniture out before an inspection. Many mattresses and frames can be treated.",
                        "Do not use a random off-the-shelf spray on bedding. DIY sprays often scatter bugs. Let a trained technician choose the treatment.",
                    ]),
                ],
            },
            {
                "id": "cockroaches",
                "h2": "Cockroaches",
                "blocks": [
                    ("h3", "Signs"),
                    ("p", [
                        "Cockroaches leave droppings like ground pepper or coffee grounds in kitchen cupboards, especially the ones under the sink. You may also find egg cases, small brown capsules, in a drawer or behind the fridge. A musty smell in a closed cupboard is another clue. Most sightings are at night, around the sink, the drain and the compressor side of the fridge. Seeing them in daylight usually means the hiding place is crowded.",
                    ]),
                    ("h3", "Why kitchens in Kenya attract them"),
                    ("p", [
                        "A kitchen offers warmth, open food and water. Dishes left overnight, a leaking tap, cracked tiles and a bin without a lid are enough. In apartment blocks the shared drainage matters as much as your own sink. Cockroaches use the pipe and the duct, not only the cupboard you wiped. A bedsitter where the kitchen is in the same room as the bed needs the same care. The SQ and the store count too, if grain, charcoal or a second fridge is kept there.",
                    ]),
                    ("h3", "Everyday prevention"),
                    ("ul", [
                        "Store food, including unga and pet food, in sealed containers.",
                        "Do not leave dishes overnight.",
                        "Empty bins daily and keep the lid on.",
                        "Fix leaking taps and cracked tiles where water sits.",
                        "Seal cracks along the skirting and around the pipe under the sink.",
                        "Pull the cooker and fridge out and clean behind them.",
                        "Keep the SQ and the store as tidy as the main kitchen.",
                    ]),
                ],
            },
            {
                "id": "comparison",
                "h2": "Bed bugs vs cockroaches: quick comparison",
                "blocks": [
                    ("p", [
                        "Use this only as a first sort. An inspection still decides the treatment.",
                    ]),
                    ("table", [
                        "A general comparison, not a diagnosis.",
                        ["", "Bed bugs", "Cockroaches"],
                        [
                            ["Where they hide", "Mattress seams, bed frames, sofa joints, wall cracks near the bed", "Kitchens, drains, cupboards, behind the fridge"],
                            ["Signs", "Dark spots, shed skins, live bugs in the bed", "Pepper-like droppings, egg cases, a musty smell, night sightings"],
                            ["When you notice them", "Often when you check the bed, not only after dark", "Mostly after dark, around sinks and drains"],
                            ["How they spread", "Luggage, second-hand furniture, visitors, shared walls", "Open food, shared drains, movement between flats"],
                            ["Typical treatment approach", "Inspection, then targeted treatment, then a likely follow-up", "Inspection, then targeted treatment, then a likely follow-up"],
                        ],
                    ]),
                ],
            },
            {
                "id": "when-to-call",
                "h2": "When to call for fumigation",
                "blocks": [
                    ("p", [
                        "Call when you are seeing pests during the day, when signs are in more than one room, when they return after a DIY attempt, or when you are about to move into a house and want it checked first. Landlords often do the same between tenants, before the next person brings furniture in. It is also sensible before you move a used sofa or mattress into a new house.",
                        "Cleaning Services Kenya can arrange <a href=\"/fumigation/\">bed bug fumigation</a> and <a href=\"/fumigation/\">cockroach fumigation</a>, including <a href=\"/fumigation/nairobi/\">bed bug fumigation in Nairobi</a>. Say which pest you think it is, how many rooms are affected, and whether the property is a flat with shared walls.",
                        "When you are ready to book, use <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a> or <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. Termites and rodents are their own visits: <a href=\"/pest-control/termite-control/\">termite control</a> and <a href=\"/pest-control/rodent-control/\">rodent control</a>. A monthly or quarterly workplace round starts on <a href=\"/commercial-pest-control/\">commercial pest control</a>, and the wider list is <a href=\"/pest-control/\">pest control</a>.",
                    ]),
                    ("cta", "Describe what you have seen and request a quote. Mention the estate or town, and whether a caretaker has to open a duct or a gate."),
                ],
            },
            {
                "id": "professional-treatment",
                "h2": "What a professional treatment involves",
                "blocks": [
                    ("p", [
                        "The visit starts with an inspection, then treatment of the affected areas, then a follow-up where the pest needs one. Bed bugs in particular often need that second visit because eggs can hatch after the first treatment. Ask about the follow-up, and ask how to handle bedding, before the day rather than after.",
                        "Follow the technician's instructions on what to wash, what to bag, and when people and pets can return. The <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a> guide is the room-by-room list for that morning. In Kenya you can also ask whether the product is registered with the Pest Control Products Board (PCPB).",
                    ]),
                ],
            },
            {
                "id": "keeping-them-away",
                "h2": "Keeping them away after treatment",
                "blocks": [
                    ("p", [
                        "Treatment works better when the rooms stop offering food and hiding places. Keep a regular deep clean, wash bedding on a steady routine, and check luggage when you get home from a trip. Look over second-hand furniture before it comes inside, especially a sofa or a mattress from a friend or a roadside seller.",
                        "Sofa seams are a common leftover spot for bed bugs. A <a href=\"/sofa-cleaning/\">sofa cleaning</a> visit, once the technician agrees the furniture can be cleaned, reaches the crevices a quick vacuum misses. A <a href=\"/house-cleaning/\">deep house cleaning</a> does the kitchen, floors and the SQ. For how often to repeat carpet, sofa and mattress cleaning through the year, see the guide on <a href=\"/guides/how-often-to-clean-carpets-sofas-mattresses/\">carpets, sofas and mattresses</a>.",
                    ]),
                ],
            },
            {
                "id": "flats-and-estates",
                "h2": "Flats and estates: why one unit isn't always enough",
                "blocks": [
                    ("p", [
                        "Shared walls, drains and ducts let both pests move. Coordinating with the caretaker or the landlord is often the difference between a quiet month and a repeat visit. Ask neighbours, without accusing anyone, whether they have seen the same thing. A management committee can agree a block-wide inspection when several units are affected.",
                        "This comes up often in <a href=\"/cleaning-services/south-c/\">South C</a>, <a href=\"/cleaning-services/nairobi-west/\">Nairobi West</a>, <a href=\"/cleaning-services/parklands/\">Parklands</a>, <a href=\"/cleaning-services/kileleshwa/\">Kileleshwa</a>, <a href=\"/cleaning-services/ongata-rongai/\">Ongata Rongai</a> and <a href=\"/cleaning-services/kitengela/\">Kitengela</a>, where flats and townhouses sit close together. On the coast, humidity in <a href=\"/cleaning-services/mombasa/\">Mombasa</a> makes kitchens and stores damp more quickly, and the same visit is booked as <a href=\"/fumigation/mombasa/\">fumigation in Mombasa</a>. The signs are the same. The building is what changes.",
                    ]),
                ],
            },
        ],
        "faqs": [
            ("How do I know if I have bed bugs?", "Look for dark spots, shed skins and live bugs in mattress seams, bed frames and sofa joints."),
            ("Can bed bugs be removed in one fumigation visit?", "Often a follow-up visit is needed because eggs can hatch after the first treatment. Your technician will advise."),
            ("Why do I still see cockroaches after fumigation?", "Some activity for a short while can be normal. Keep the kitchen clean and tell the provider if it continues."),
            ("Should I throw away my mattress if it has bed bugs?", "Not before an inspection. Many mattresses can be treated, so ask the technician."),
            ("Do neighbours' flats affect my pest problem?", "Yes, pests can move through shared walls and drains, so coordinating with the caretaker helps."),
            ("Do you offer bed bug fumigation in Nairobi?", "Yes. Cleaning Services Kenya connects you with fumigation teams across Nairobi and other towns. Request a quote."),
        ],
        "required_links": [
            ("/fumigation/", "bed bug fumigation"),
            ("/fumigation/", "cockroach fumigation"),
            ("/fumigation/nairobi/", "bed bug fumigation in Nairobi"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
            ("/sofa-cleaning/", "sofa cleaning"),
            ("/house-cleaning/", "deep house cleaning"),
        ],
        "required_hrefs": [
            "/guides/how-often-to-clean-carpets-sofas-mattresses/",
            "/cleaning-services/south-c/",
            "/cleaning-services/nairobi-west/",
            "/cleaning-services/parklands/",
            "/cleaning-services/kileleshwa/",
            "/cleaning-services/ongata-rongai/",
            "/cleaning-services/kitengela/",
            "/cleaning-services/mombasa/",
            "/fumigation/mombasa/",
        ],
    },
    {
        "slug": "how-often-to-clean-carpets-sofas-mattresses",
        "path": "/guides/how-often-to-clean-carpets-sofas-mattresses/",
        "crumb": "Carpets, sofas and mattresses",
        "title": "How Often to Clean Carpets, Sofas & Mattresses in Kenya",
        "description": "A practical schedule for cleaning carpets, sofa sets and mattresses in Kenyan homes, with dust, rainy-season and pet tips, and when to call professionals.",
        "h1": "How often should you clean carpets, sofas and mattresses in Kenya?",
        "eyebrow": "HOME CARE GUIDE",
        "summary": "A practical schedule for carpets, sofa sets and mattresses, plus the signs it is time to call.",
        "lead": "Red-soil dust, rainy-season mud and busy rooms mean upholstery in Kenya needs a simple plan.",
        "image": IMG_FLOOR,
        "image_alt": "A carpeted floor being cleaned in a Kenyan home",
        "about": "Carpet cleaning",
        "form_service": "",
        "whatsapp_text": "Hello Cleaning Services Kenya, I would like a quote for carpet, sofa or mattress cleaning.",
        "booking_intro": _BOOKING,
        "cta_em": "the carpets or the sofa?",
        "intro": [
            "Red-soil dust, mud from the long and short rains, children, pets and a full house mean carpets, sofa sets and mattresses in Kenya get dirty faster than a quick vacuum suggests. A grey path by the door or a darkened armrest is usually the first sign, not a stain you can name.",
            "This guide gives a simple schedule, the signs it is time, and the difference between everyday care and a professional clean. The timings are general guidance for a typical home, not a rule for every room.",
        ],
        "toc": [
            ("schedule", "Quick schedule at a glance"),
            ("carpets-and-rugs", "Carpets and rugs"),
            ("sofa-sets", "Sofa sets and couches"),
            ("mattresses", "Mattresses"),
            ("seasonal-plan", "Seasonal plan for Kenyan homes"),
            ("diy-or-professional", "DIY vs professional cleaning"),
            ("near-you", "Carpet and sofa cleaning near you"),
            ("faqs", "FAQs"),
        ],
        "sections": [
            {
                "id": "schedule",
                "h2": "Quick schedule at a glance",
                "blocks": [
                    ("p", [
                        "Treat this table as a starting point. A quiet guest room can wait. A sitting room that faces a red-soil road, or a sofa the dog uses, cannot.",
                    ]),
                    ("table", [
                        "General guidance for a typical Kenyan home. Adjust for dust, pets and how the room is used.",
                        ["Item", "Everyday care", "Deep clean, typical home", "Kids, pets or heavy use"],
                        [
                            ["Wall-to-wall carpet", "Vacuum high-traffic areas weekly", "Roughly every 6 to 12 months", "More often, closer to every 6 months"],
                            ["Rugs", "Vacuum or shake, and rotate them", "With the carpet schedule, or when you send them for a carpet wash", "When mud and red soil show in the pile"],
                            ["Fabric sofa sets", "Vacuum the crevices weekly and flip cushions", "About once or twice a year", "When armrests darken or a smell lingers"],
                            ["Leather sofas", "Dust them and keep them out of harsh sun", "When the surface looks dull or marked", "Same, with throws if children or pets use the seat"],
                            ["Mattresses", "Protector, regular bedding wash, air, rotate, vacuum seams", "About once a year", "When stains or smells remain"],
                            ["Curtains", "Shake and air them", "When they look grey, often with the sofa", "After the dusty months and the rains"],
                        ],
                    ]),
                ],
            },
            {
                "id": "carpets-and-rugs",
                "h2": "Carpets and rugs",
                "blocks": [
                    ("h3", "Signs it's time"),
                    ("ul", [
                        "The pile looks dull or flattened, especially in the doorway and in front of the sofa.",
                        "Grey traffic lanes that vacuuming no longer lifts.",
                        "A smell that stays after the room has been aired.",
                        "Stains you can still see, including tea, mud and soda.",
                        "Dust that rises when someone walks across.",
                    ]),
                    ("h3", "Kenya-specific factors"),
                    ("p", [
                        "Red-soil dust is part of life on Nairobi's outskirts and in many upcountry towns. It rides in on shoes and settles in the pile even when the room looks tidy. The long rains, around March to May, and the short rains, around October to December, add mud at the door. On the coast, humidity in Mombasa and Malindi encourages a musty smell in rugs that never quite dry. A doormat helps. It does not replace a deep clean.",
                    ]),
                    ("h3", "Everyday care"),
                    ("ul", [
                        "Put a doormat at every entrance, and keep a shoes-off habit if the household will stick to it.",
                        "Vacuum regularly, slower on the traffic lanes than on the middle of the room.",
                        "Blot spills. Do not rub them deeper into the pile.",
                        "Rotate rugs so the same edge is not always at the door.",
                    ]),
                    ("h3", "Carpet shampooing vs carpet wash: what's the difference"),
                    ("p", [
                        "People search for both <a href=\"/carpet-cleaning/\">carpet shampooing</a> and a carpet wash, and they are not quite the same job. Carpet shampooing, in ordinary use, means a deep clean done on site: the fitted carpet stays down and the work happens in the room. A carpet wash usually means a loose rug is taken away, washed, and brought back. Fitted wall-to-wall carpet almost always stays. A small rug can go either way. Say which you have when you ask about <a href=\"/carpet-cleaning/\">carpet cleaning</a>.",
                    ]),
                ],
            },
            {
                "id": "sofa-sets",
                "h2": "Sofa sets and couches",
                "blocks": [
                    ("h3", "Signs"),
                    ("p", [
                        "Look at the armrests and the headrest. Those darken first. A smell in the cushions, stains where people eat, and pet hair worked into the weave are the other usual signs. A couch against a window also fades, which is sun rather than dirt, and cleaning will not put the colour back.",
                    ]),
                    ("h3", "Fabric vs leather vs suede: what to check before cleaning"),
                    ("p", [
                        "Check the care label, if there is one, and test any home method on a hidden edge. Fabric sofa sets are the most common brief. Leather needs different care from fabric, and suede marks if it is soaked. When you are unsure, ask for <a href=\"/sofa-cleaning/\">sofa set cleaning</a> and name the material. A professional can tell you if the piece should be cleaned in place.",
                    ]),
                    ("h3", "Everyday care"),
                    ("ul", [
                        "Vacuum the crevices, including under the seat cushions.",
                        "Flip and rotate the cushions so one side does not take all the wear.",
                        "Keep the sofa out of direct afternoon sun where you can.",
                        "Use throws in homes with children or pets, and wash the throws.",
                    ]),
                    ("p", [
                        "For a one-off <a href=\"/sofa-cleaning/\">couch cleaning</a> visit, say how many seats, whether the cushions come off, and if a pet uses the sofa. A seven-seater in a family room is a different job from a two-seater in a quiet office.",
                    ]),
                ],
            },
            {
                "id": "mattresses",
                "h2": "Mattresses",
                "blocks": [
                    ("h3", "Why mattresses need attention"),
                    ("p", [
                        "Dust and sweat build up in a mattress over months of ordinary use. You will not see most of it. A protector and a regular change of sheets slow that down. They do not replace an occasional deeper clean when stains or smells stay.",
                    ]),
                    ("h3", "Everyday care"),
                    ("ul", [
                        "Use a washable mattress protector and wash it with the sheets.",
                        "Wash bedding regularly rather than waiting for it to look grey.",
                        "Air the mattress, and rotate or flip it if the maker says you can.",
                        "Vacuum the seams and the top when you change the bed.",
                    ]),
                    ("h3", "When to call a professional"),
                    ("p", [
                        "Call when stains or smells remain after airing, when you move into a house and the mattress stays, or when you simply want a general refresh. After bed-bug treatment, wait until the technician agrees the mattress can be cleaned. Ask through <a href=\"/house-cleaning/\">mattress and deep house cleaning</a> and mention the bed in the same enquiry. If you are not sure the marks are bed bugs, read <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">bed bugs and cockroaches</a> first.",
                    ]),
                ],
            },
            {
                "id": "seasonal-plan",
                "h2": "Seasonal plan for Kenyan homes",
                "blocks": [
                    ("ul", [
                        "Before the long rains, around February to March: carpets and rugs, so mud is not ground into a pile that is already full of dust.",
                        "After the rains ease: sofa sets and mattresses, once windows can stay open and rooms can dry.",
                        "Before the December holidays and visiting relatives: a full deep clean of the sitting room and the guest bed.",
                        "When you move in or out: everything, including rugs the landlord is leaving. The <a href=\"/guides/move-out-cleaning-checklist-kenya/\">move-out cleaning checklist</a> puts that in room order.",
                    ]),
                ],
            },
            {
                "id": "diy-or-professional",
                "h2": "DIY vs professional cleaning",
                "blocks": [
                    ("table", [
                        "Everyday care is home work. Deep extraction and stubborn marks are the usual reason to call.",
                        ["Job", "Usually at home", "Usually a professional visit"],
                        [
                            ["Vacuuming, blotting a fresh spill, washing throws and protectors", "Yes", "No"],
                            ["Deep cleaning a fitted carpet or a large rug", "Light surface care only", "Yes"],
                            ["A fabric sofa set with darkened arms or a set-in stain", "Throws and vacuuming", "Yes"],
                            ["Leather", "Dusting, if the care label agrees", "Ask, and name the material"],
                            ["A mattress with stains or a smell that airing did not shift", "Protector and vacuuming", "Yes"],
                        ],
                    ]),
                    ("p", [
                        "The cost depends on the size and the condition. A small rug is not quoted like a wall-to-wall sitting room, and a lightly used guest sofa is not quoted like a family settee. Send the details and request a quote. There is no tariff on this page.",
                    ]),
                    ("cta", "Tell us what needs cleaning, the rough size and the town. We will say whether a visit can be arranged and what the quote covers."),
                ],
            },
            {
                "id": "near-you",
                "h2": "Carpet and sofa cleaning near you",
                "blocks": [
                    ("p", [
                        "Start with <a href=\"/cleaning-services/nairobi/\">Nairobi</a> if the property is in the city. The visits themselves are <a href=\"/carpet-cleaning/nairobi/\">carpet cleaning in Nairobi</a> and <a href=\"/sofa-cleaning/nairobi/\">sofa cleaning in Nairobi</a>, and the estate pages people use are <a href=\"/cleaning-services/westlands/\">Westlands</a>, <a href=\"/cleaning-services/kilimani/\">Kilimani</a>, <a href=\"/cleaning-services/lavington/\">Lavington</a>, <a href=\"/cleaning-services/karen/\">Karen</a> and <a href=\"/cleaning-services/runda/\">Runda</a>. Outside the city, <a href=\"/cleaning-services/mombasa/\">Mombasa</a> and <a href=\"/cleaning-services/nakuru/\">Nakuru</a> follow the same enquiry. Name the town either way. Availability is confirmed for the address.",
                    ]),
                ],
            },
        ],
        "faqs": [
            ("How often should carpets be deep cleaned in Kenya?", "6 to 12 months is the general guide, and more often in dusty areas or homes with pets and children."),
            ("How often should I clean my sofa set?", "1 weekly vacuum and 1 or 2 deep cleans a year is the general guide, depending on use."),
            ("How long does a carpet take to dry after cleaning?", "It depends on the method, the carpet and the weather. Ventilation helps, and drying is slower in the rainy season. Ask the cleaner."),
            ("Can you clean leather sofas?", "Leather needs different care from fabric. Tell us the material when you request a quote."),
            ("Is it worth cleaning a mattress professionally?", "A professional clean can lift stains and odours that home care can't reach. Use a protector between cleans."),
            ("Do you offer carpet and sofa cleaning in Nairobi?", "Yes, across Nairobi estates and other Kenyan towns. Request a quote."),
        ],
        "required_links": [
            ("/carpet-cleaning/", "carpet cleaning"),
            ("/carpet-cleaning/", "carpet shampooing"),
            ("/sofa-cleaning/", "sofa set cleaning"),
            ("/sofa-cleaning/", "couch cleaning"),
            ("/house-cleaning/", "mattress and deep house cleaning"),
        ],
        "required_hrefs": [
            "/guides/bed-bugs-and-cockroaches-kenya/",
            "/guides/move-out-cleaning-checklist-kenya/",
            "/cleaning-services/nairobi/",
            "/cleaning-services/westlands/",
            "/cleaning-services/kilimani/",
            "/cleaning-services/lavington/",
            "/cleaning-services/karen/",
            "/cleaning-services/runda/",
            "/cleaning-services/mombasa/",
            "/cleaning-services/nakuru/",
            "/carpet-cleaning/nairobi/",
            "/sofa-cleaning/nairobi/",
        ],
    },
    {
        "slug": "move-out-cleaning-checklist-kenya",
        "path": "/guides/move-out-cleaning-checklist-kenya/",
        "crumb": "Move-out cleaning checklist",
        "title": "Move-Out & Post-Construction Cleaning Checklist (Kenya)",
        "description": "A room-by-room checklist for move-in, move-out and post-construction cleaning in Kenya, to help you hand over a house, get your deposit back or settle in.",
        "h1": "Move-in, move-out and post-construction cleaning checklist for Kenyan homes",
        "eyebrow": "CHECKLIST",
        "summary": "A room-by-room list for handing a house over, settling in, or cleaning after building work.",
        "lead": "A printable list for the handover, the move-in, and the dust a renovation leaves behind.",
        "image": IMG_WORK,
        "image_alt": "A room being cleaned after work on the building",
        "about": "House cleaning",
        "form_service": "Move-in / move-out cleaning",
        "whatsapp_text": "Hello Cleaning Services Kenya, I would like a quote for move-out or post-construction cleaning.",
        "booking_intro": _BOOKING,
        "cta_em": "the handover?",
        "intro": [
            "Moving house in Kenya often means a landlord or caretaker inspection, a deposit at stake, and a short gap between one tenant and the next. The flat may be a bedsitter, a maisonette or a house with an SQ, and the list of rooms is longer than people expect.",
            "New builds and renovations add a different kind of dirt: cement dust, paint splashes and debris that a normal weekly clean does not lift. This guide is a checklist for each situation. Deposit terms depend on your agreement. A thorough clean helps you hand the house over in good order. It is not legal advice.",
        ],
        "toc": [
            ("move-out", "Move-out cleaning"),
            ("move-in", "Move-in cleaning"),
            ("post-construction", "Post-construction and after-renovation cleaning"),
            ("diy-or-hire", "DIY or hire a team?"),
            ("near-you", "Move-out and post-construction cleaning near you"),
            ("printable-checklist", "Printable checklist"),
            ("faqs", "FAQs"),
        ],
        "sections": [
            {
                "id": "move-out",
                "h2": "Move-out cleaning: getting the house ready for handover",
                "blocks": [
                    ("h3", "Before you start"),
                    ("ul", [
                        "Read the tenancy agreement so you know what the inspection covers.",
                        "Take photos of each room before you clean, and again when you finish.",
                        "Agree the inspection date with the caretaker or landlord.",
                        "Arrange rubbish removal. A clean room with bags in the compound still fails a handover.",
                    ]),
                    ("h3", "Room-by-room checklist"),
                    ("h3", "Kitchen"),
                    ("ul", [
                        "Cupboards inside and out, including the tops if you can reach them safely.",
                        "Cooker, burners and the space the fridge occupied.",
                        "Sink, tiles and grout.",
                        "The extractor area, or the mesh if there is no hood.",
                    ]),
                    ("h3", "Bathrooms"),
                    ("ul", [
                        "Tiles, grout, taps, shower, toilet, mirrors and drains.",
                        "The silicone where the sink meets the wall, and the floor corners.",
                    ]),
                    ("h3", "Bedrooms"),
                    ("ul", [
                        "Wardrobes, including the rails and the floor of the cupboard.",
                        "Windows and tracks, floors, and spot marks on the walls.",
                    ]),
                    ("h3", "Living areas"),
                    ("ul", [
                        "Floors, skirting, light switches, curtain rails and the balcony.",
                        "The balcony drain, which blocks with dust and hair.",
                    ]),
                    ("h3", "SQ, store and compound"),
                    ("ul", [
                        "The domestic worker's quarters, the store, and the parking or compound.",
                        "Gates, a tap in the yard, and any bin store the caretaker will look at.",
                    ]),
                    ("h3", "Commonly missed spots"),
                    ("p", [
                        "Window tracks and grilles, the tops of cupboards, the gap behind the cooker, and the balcony drain are the spots that show up in photos later. Burglar-proof grills hold dust on every bar. On a mabati roof or a concrete parapet, gutters fill with leaves and red soil. That exterior work is <a href=\"/parapet-cleaning/\">parapet and gutter cleaning</a>, and it is worth naming if the inspection includes the outside.",
                    ]),
                    ("h3", "Deposit tips"),
                    ("p", [
                        "These are practical notes, not legal advice. Document the condition, walk the house with the caretaker, and hand over the keys at the inspection rather than leaving them with a guard and hoping. Deposit terms depend on your agreement and on the condition of the house. A careful <a href=\"/house-cleaning/\">move-out cleaning</a> helps that conversation. It cannot decide the deposit on its own.",
                    ]),
                ],
            },
            {
                "id": "move-in",
                "h2": "Move-in cleaning: before you unpack",
                "blocks": [
                    ("p", [
                        "You rarely know when the house was last deep cleaned. The previous tenant's handover and your idea of clean are often different. Do the work before boxes fill the rooms.",
                    ]),
                    ("ul", [
                        "Wipe cupboards, inside and out, before you store food.",
                        "Clean the bathrooms, including the drains.",
                        "If a water tank is accessible, have it cleaned by someone who does that work. Do not climb an unsafe ladder to reach it yourself.",
                        "Wash the windows, tracks and grills.",
                        "Clean carpets and sofas the landlord has left. Ask about <a href=\"/carpet-cleaning/\">carpet cleaning</a> and <a href=\"/sofa-cleaning/\">sofa cleaning</a> before you put your own furniture on top.",
                    ]),
                    ("p", [
                        "Many people also book fumigation before the furniture arrives, especially in a flat. See <a href=\"/fumigation/\">fumigation</a> and the guide on <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>. It is easier when the rooms are empty.",
                    ]),
                ],
            },
            {
                "id": "post-construction",
                "h2": "Post-construction and after-renovation cleaning",
                "blocks": [
                    ("h3", "Why it's different"),
                    ("p", [
                        "Fine cement and plaster dust settles on every ledge, including inside cupboards you thought were shut. Paint and putty splashes sit on tiles and glass. Grout haze clouds a new floor. Stickers stay on window glass. Debris collects on the balcony and in the stairwell. A duster moves that dust around. It does not remove it.",
                    ]),
                    ("h3", "Order of work"),
                    ("ol", [
                        "Remove debris, offcuts and bags first.",
                        "Dust down from the top: ceilings, light fittings, then walls.",
                        "Windows, frames and tracks next.",
                        "Fittings, sanitary ware and kitchen units after that.",
                        "Floors last. A second detail pass is often needed once the fine dust has settled again.",
                    ]),
                    ("h3", "Checklist"),
                    ("ul", [
                        "Ceilings and cornices.",
                        "Light fittings and switches.",
                        "Window frames, tracks and glass.",
                        "Tiles and sanitary ware.",
                        "Kitchen units, inside as well as the faces.",
                        "Floors, the balcony and the staircase.",
                    ]),
                    ("h3", "Tips for new builds in Kenya"),
                    ("p", [
                        "Ask the contractor when snagging ends, and do not start the final clean while sanding is still going on upstairs. Protect new finishes, and tell the cleaners about delicate surfaces such as marble or timber. A mabati roof and a concrete parapet both shed dust into the gutters during the build. House work is booked as <a href=\"/post-construction-cleaning/\">post-construction cleaning</a>. An office fit-out is <a href=\"/office-cleaning/\">office cleaning after a fit-out</a>. In Nairobi, the office visit is <a href=\"/office-cleaning/nairobi/\">office cleaning in Nairobi</a>. Say which one it is, and whether <a href=\"/house-cleaning/\">deep cleaning services</a> for the whole floor are part of the same visit.",
                    ]),
                ],
            },
            {
                "id": "diy-or-hire",
                "h2": "DIY or hire a team?",
                "blocks": [
                    ("p", [
                        "A bedsitter you are leaving with a free weekend can be a home job if you are honest about the corners. A maisonette, a tight handover date, or a house full of post-construction dust favours a team. Cement dust in particular takes more than one person and more than one pass.",
                        "The cost depends on the size, the condition and the location. A freshly vacated flat is a different quote from a site still covered in plaster dust. Request a quote and describe what is actually on the floors. There are no figures on this page.",
                    ]),
                    ("cta", "Send the town, the number of rooms and whether this is a move-out, a move-in or a post-construction clean. We will confirm what we can arrange."),
                ],
            },
            {
                "id": "near-you",
                "h2": "Move-out and post-construction cleaning near you",
                "blocks": [
                    ("p", [
                        "In Nairobi, start with <a href=\"/house-cleaning/nairobi/\">house cleaning in Nairobi</a> or the <a href=\"/cleaning-services/nairobi/\">Nairobi</a> page, then the estate: <a href=\"/cleaning-services/kilimani/\">Kilimani</a>, <a href=\"/cleaning-services/kileleshwa/\">Kileleshwa</a>, <a href=\"/cleaning-services/westlands/\">Westlands</a> and <a href=\"/cleaning-services/ruaka/\">Ruaka</a>. New builds and handovers are also common in <a href=\"/cleaning-services/kitengela/\">Kitengela</a>, <a href=\"/cleaning-services/athi-river/\">Athi River</a>, <a href=\"/cleaning-services/thika/\">Thika</a>, <a href=\"/cleaning-services/ruiru/\">Ruiru</a> and <a href=\"/cleaning-services/juja/\">Juja</a>. On the coast, use <a href=\"/cleaning-services/mombasa/\">Mombasa</a>. For carpets and sofas that are part of the same move, the guide on <a href=\"/guides/how-often-to-clean-carpets-sofas-mattresses/\">how often to clean carpets, sofas and mattresses</a> sits alongside this list.",
                    ]),
                ],
            },
            {
                "id": "printable-checklist",
                "h2": "Printable checklist",
                "blocks": [
                    ("p", [
                        "A short version you can take to the house. The sections above explain each line.",
                    ]),
                    ("html", '<p class="no-print"><button type="button" class="button" onclick="window.print()">Print this checklist</button></p>'),
                    ("ul", [
                        "Photos before and after, and an inspection time agreed with the caretaker.",
                        "Kitchen: cupboards, cooker, sink, tiles, fridge space.",
                        "Bathrooms: tiles, taps, shower, toilet, mirrors, drains.",
                        "Bedrooms: wardrobes, windows, floors, wall marks.",
                        "Living areas: floors, switches, rails, balcony and balcony drain.",
                        "SQ, store, compound, grills and gutters.",
                        "Move-in: cupboards before food, bathrooms, windows, left-behind carpets and sofas.",
                        "After building work: debris out, dust from the top down, floors last, then a second pass.",
                    ]),
                ],
            },
        ],
        "faqs": [
            ("What is included in move-out cleaning?", "A top-to-bottom clean of every room: kitchen, bathrooms, cupboards, windows, floors and fittings, so the house is ready for inspection."),
            ("Will a move-out clean guarantee my deposit back?", "No clean can guarantee that, since deposit terms depend on your agreement and the house's condition. A thorough clean helps you hand over in good order."),
            ("What is post-construction cleaning?", "Cleaning after building or renovation work to remove cement dust, paint splashes, debris and residue so the space is ready to use."),
            ("When should post-construction cleaning be done?", "After the builders finish and snagging is done, before you move furniture in."),
            ("Should I fumigate before moving into a new house?", "Many people do, before furniture arrives. See our guide on preparing for fumigation."),
            ("Do you cover move-out cleaning outside Nairobi?", "Yes. Cleaning Services Kenya connects you with teams in many towns. Request a quote."),
        ],
        "required_links": [
            ("/house-cleaning/", "move-out cleaning"),
            ("/house-cleaning/", "deep cleaning services"),
            ("/post-construction-cleaning/", "post-construction cleaning"),
            ("/office-cleaning/", "office cleaning after a fit-out"),
            ("/office-cleaning/nairobi/", "office cleaning in Nairobi"),
            ("/house-cleaning/nairobi/", "house cleaning in Nairobi"),
            ("/parapet-cleaning/", "parapet and gutter cleaning"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        "required_hrefs": [
            "/carpet-cleaning/",
            "/sofa-cleaning/",
            "/fumigation/",
            "/guides/how-often-to-clean-carpets-sofas-mattresses/",
            "/cleaning-services/nairobi/",
            "/cleaning-services/kilimani/",
            "/cleaning-services/kileleshwa/",
            "/cleaning-services/westlands/",
            "/cleaning-services/ruaka/",
            "/cleaning-services/kitengela/",
            "/cleaning-services/athi-river/",
            "/cleaning-services/thika/",
            "/cleaning-services/ruiru/",
            "/cleaning-services/juja/",
            "/cleaning-services/mombasa/",
        ],
    },
    {
        "slug": "cleaning-services-prices-kenya",
        "path": "/guides/cleaning-services-prices-kenya/",
        "crumb": "Cleaning prices in Kenya",
        "title": "Cleaning Prices in Kenya | What Changes a Quote",
        "description": "What changes a cleaning quote in Kenya: rooms, condition, access and extras. No fixed tariff is published. Call or WhatsApp +254 740 292662.",
        "h1": "Cleaning prices in Kenya: what changes the cost of each service",
        "eyebrow": "QUOTE FACTORS",
        "summary": "What to send for each service, and why two homes in the same town can receive different quotes.",
        "lead": "This guide explains what drives a quote. It does not publish a tariff, because the site quotes each property after the details are known.",
        "image": IMG_QUOTE,
        "image_alt": "Hands working through figures on a printed sheet beside a laptop and notebook",
        "about": "Cleaning quote factors",
        "form_service": "Other / not sure yet",
        "whatsapp_text": "Hello Cleaning Services Kenya, I would like a cleaning quote and I can send the property details.",
        "booking_intro": _BOOKING,
        "cta_em": "a quote for your property?",
        "hide_date": True,
        "intro": [
            "People search for cleaning prices in Kenya because they want a number before they call. Cleaning Services Kenya does not publish a national tariff. A bedsitter and a family house are not the same job, and a dusty handover is not the same job as a weekly tidy.",
            "What we can publish is the list of details that change the quote for each service. Send those details on WhatsApp or by phone, and the reply is for that property. A figure copied from another house will not match yours.",
        ],
        "toc": [
            ("why-no-tariff", "Why this site has no price list"),
            ("house-quotes", "House, deep and handover cleans"),
            ("soft-furnishings", "Carpets, sofas and mattresses"),
            ("other-services", "Offices, parapets, fumigation and after building work"),
            ("what-to-send", "What to send with the enquiry"),
            ("faqs", "FAQs"),
        ],
        "sections": [
            {
                "id": "why-no-tariff",
                "h2": "Why this site has no price list",
                "blocks": [
                    ("p", [
                        "A printed list looks simple, then fails on the first real house. One kitchen has light dust. Another has grease on the splashback and inside the oven. One sofa is a two-seater in fabric. Another is a leather 7-seater with stained cushions. The time is different, so the quote is different.",
                    ]),
                    ("p", [
                        "Town and access also matter. A walk-up flat, a gated estate and a house at the edge of town are not the same visit. We confirm we can reach the address before a booking is agreed. The phone and WhatsApp line is +254 740 292662.",
                    ]),
                    ("p", [
                        "If a page on this site talks about cost, it is talking about those inputs. It is not hiding a tariff further down. Ask for the quote after you have described the property.",
                    ]),
                    ("p", [
                        "Photos save a second round of messages. A stain on a mattress, a greasy cooker, or dust left by builders tells us more than the word dirty. Send the photos with the town and the service, and the reply can be about that property rather than a guess.",
                    ]),
                    ("p", [
                        "A WhatsApp enquiry is not a confirmed booking. We reply with whether that address can be served and what the quote covers. You then decide. Nothing on this guide is a figure you can treat as the price for your home.",
                    ]),
                ],
            },
            {
                "id": "house-quotes",
                "h2": "House, deep and handover cleans",
                "blocks": [
                    ("p", [
                        "Regular <a href=\"/house-cleaning/\">house cleaning</a> follows the rooms you name, how the home is kept, and whether you want a one-off or a repeating visit. Cupboards and the inside of the oven are included when you ask for them.",
                    ]),
                    ("p", [
                        "<a href=\"/deep-cleaning/\">Deep cleaning</a> is a heavier one-off. Grease, bathrooms, skirtings, fans and missed corners take longer than a weekly visit of the same rooms. Say if the house has gone a long time between cleans.",
                    ]),
                    ("p", [
                        "<a href=\"/move-in-move-out-cleaning/\">Move-in and move-out cleaning</a> follows the bedroom count, whether the home is empty or furnished, and the key date. An empty flat and a furnished maisonette are different handovers. The <a href=\"/guides/move-out-cleaning-checklist-kenya/\">move-out cleaning checklist</a> helps you list the rooms before you enquire.",
                    ]),
                    ("table", (
                        "House-cleaning quote inputs. These are not prices.",
                        ["Service", "What changes the quote"],
                        [
                            ["Regular house cleaning", "Rooms, condition, and whether the visit repeats"],
                            ["Deep cleaning", "Rooms, condition, and extras such as inside the oven"],
                            ["Move-in or move-out", "Bedrooms, empty or furnished, and the key date"],
                        ],
                    )),
                    ("p", [
                        "A regular visit and a deep clean of the same three-bedroom house are different quotes because the deep clean spends longer on grease, bathrooms and details. Say which one you want in the first message. If you are not sure, describe the rooms and we will say which brief fits.",
                    ]),
                    ("p", [
                        "Handover cleans also change when the house is still full of furniture. Empty rooms let the team reach floors, cupboard floors and the space behind appliances. A furnished flat can still be cleaned, but say so, because the time is not the same.",
                    ]),
                ],
            },
            {
                "id": "soft-furnishings",
                "h2": "Carpets, sofas and mattresses",
                "blocks": [
                    ("p", [
                        "<a href=\"/carpet-cleaning/\">Carpet cleaning</a> follows the area, how soiled the carpet is, and any stain work. Fibre type matters if you know it, because wool and polypropylene take water differently. A stair runner is not the same as one bedroom.",
                    ]),
                    ("p", [
                        "<a href=\"/sofa-cleaning/\">Sofa cleaning</a> follows the seat count, the material and the staining. Leather is quoted apart from fabric. A 7-seater is not a two-seater. Count the seats, including the ones that look clean.",
                    ]),
                    ("p", [
                        "<a href=\"/mattress-cleaning/\">Mattress cleaning</a> follows the number of mattresses and the bed sizes. A stain, an odour or a request for steam can add time. Bed bugs are a fumigation enquiry, not a mattress-clean line.",
                    ]),
                    ("table", (
                        "Soft-furnishing quote inputs. These are not prices.",
                        ["Service", "What to send"],
                        [
                            ["Carpet cleaning", "Rooms or rug size, soil level, stains, fibre if known"],
                            ["Sofa cleaning", "Seat count, fabric or leather, stains"],
                            ["Mattress cleaning", "Number of mattresses, bed sizes, stains or odour"],
                        ],
                    )),
                    ("p", [
                        "These jobs can share a visit, but they stay separate lines. A sofa quote does not silently include the mattress, and a carpet quote does not include the sofa in the same room. Name each piece so the reply lists what is covered.",
                    ]),
                    ("p", [
                        "The guide on <a href=\"/guides/how-often-to-clean-carpets-sofas-mattresses/\">how often to clean carpets, sofas and mattresses</a> helps you decide whether the piece needs a clean now. It does not set a price. The quote still follows the piece in front of us.",
                    ]),
                ],
            },
            {
                "id": "other-services",
                "h2": "Offices, parapets, fumigation and after building work",
                "blocks": [
                    ("p", [
                        "<a href=\"/office-cleaning/\">Office cleaning</a> follows floor area, the number of washrooms and how many visits you want. A one-room shop is a different quote from a full floor. Say whether the clean should happen when the office is empty.",
                    ]),
                    ("p", [
                        "<a href=\"/parapet-cleaning/\">Parapet cleaning</a> follows the area, the height and the access. Photos from the ground help. Shared walls often need the building's permission.",
                    ]),
                    ("p", [
                        "<a href=\"/fumigation/\">Fumigation</a> follows the rooms, the pest, how heavy the problem is, and whether a follow-up is wanted. It is booked apart from an ordinary clean.",
                    ]),
                    ("p", [
                        "<a href=\"/post-construction-cleaning/\">Post-construction cleaning</a> follows the property size, how much residue the builders left, and access. Photos of the dustiest room, the glass and the sanitary ware help. Carpet dust is an extra line.",
                    ]),
                    ("table", (
                        "Other services and the details that change the quote.",
                        ["Service", "What changes the quote"],
                        [
                            ["Office cleaning", "Floor area, washrooms, visits per week"],
                            ["Parapet cleaning", "Area, height and access"],
                            ["Fumigation", "Rooms, pest, how heavy the problem is"],
                            ["Post-construction cleaning", "Size, residue left, access"],
                        ],
                    )),
                ],
            },
            {
                "id": "what-to-send",
                "h2": "What to send with the enquiry",
                "blocks": [
                    ("p", [
                        "A useful message names the town, the service and the property. Photos help for stains, parapets and building dust. A preferred date is useful, and it is not a booking until we confirm we can come.",
                    ]),
                    ("ul", [
                        "The town and the estate or road.",
                        "The service: house, deep, handover, carpet, sofa, mattress, office, parapet, fumigation or after building work.",
                        "The size: rooms, seats, mattresses, floor area or height.",
                        "The condition: kept up, heavily soiled, empty, furnished, or left by builders.",
                        "Access notes: gate, lift, who will be home, and whether the office must be empty.",
                    ]),
                    ("cta", "Send those details and we will quote that property. There is no tariff to look up on this page."),
                    ("p", [
                        "In Nairobi, you can also start from <a href=\"/house-cleaning/nairobi/\">house cleaning in Nairobi</a> or the <a href=\"/cleaning-services/nairobi/\">Nairobi</a> page. Outside Nairobi, open the town page or write the town in the form.",
                    ]),
                    ("p", [
                        "If two services are needed, send both in one message and ask for separate lines. A handover clean plus carpet cleaning is a common pair. Fumigation is discussed on its own, because the pest and the rooms change that quote.",
                    ]),
                    ("p", [
                        "Keep the first message short and specific. Town, service, size and condition are enough to start. We will ask for a photo or an access note if the quote cannot be finished without it.",
                    ]),
                ],
            },
        ],
        "faqs": [
            ("Do you publish cleaning prices in Kenya?", "No. Each quote is confirmed after the property details for that service are known. Call or WhatsApp +254 740 292662."),
            ("Why can two homes in the same town get different quotes?", "Rooms, condition, access and extras change the time. A kept-up flat and a handover that has been left are not the same job."),
            ("What should I send for a house-cleaning quote?", "The town, the number of rooms, the condition and whether you want regular, deep or handover cleaning."),
            ("What changes a sofa or mattress quote?", "Sofa quotes follow seats, material and staining. Mattress quotes follow the number of mattresses and the bed sizes."),
            ("Does the town change the quote?", "The town decides whether we can reach you. Access, such as a gate, a walk-up or a distant estate, is part of planning the visit."),
            ("How do I get a figure for my property?", "Send the details on this page by phone or WhatsApp. Nothing is booked until availability is confirmed."),
        ],
        "required_links": [
            ("/house-cleaning/", "house cleaning"),
            ("/deep-cleaning/", "Deep cleaning"),
            ("/move-in-move-out-cleaning/", "Move-in and move-out cleaning"),
            ("/guides/move-out-cleaning-checklist-kenya/", "move-out cleaning checklist"),
            ("/carpet-cleaning/", "Carpet cleaning"),
            ("/sofa-cleaning/", "Sofa cleaning"),
            ("/mattress-cleaning/", "Mattress cleaning"),
            ("/office-cleaning/", "Office cleaning"),
            ("/parapet-cleaning/", "Parapet cleaning"),
            ("/fumigation/", "Fumigation"),
            ("/post-construction-cleaning/", "Post-construction cleaning"),
            ("/house-cleaning/nairobi/", "house cleaning in Nairobi"),
        ],
        "required_hrefs": [
            "/cleaning-services/nairobi/",
        ],
    },
]


def main() -> None:
    count = write_guides(BASE_DIR)
    for guide in GUIDES:
        print(f"{guide['path']} {guide.get('word_count', '?')} words")
    print(f"Wrote {count} guide pages.")


if __name__ == "__main__":
    main()
