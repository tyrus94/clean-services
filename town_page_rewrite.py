"""Plain-language rewrite for every generated town page.

Nairobi neighbourhood pages and the Ruaka page are not rewritten here.
Titles, meta descriptions and H1s stay as the generator wrote them.
"""
from __future__ import annotations

import csv
import html
import json
import re
from pathlib import Path

from page_chrome import faq_ld

# Larger towns, coastal towns, and the towns the owner named for search clicks.
INDIVIDUAL_SLUGS = (
    "nairobi",
    "mombasa",
    "nakuru",
    "ruiru",
    "eldoret",
    "kisumu",
    "thika",
    "malindi",
    "mtwapa",
    "ukunda",
    "kilifi",
    "watamu",
    "voi",
    "mariakani",
    "taveta",
    "kitui",
    "meru",
    "ongata-rongai",
    "homa-bay",
    "kericho",
    "migori",
    "mumias",
)

# One short local paragraph each. Facts are limited to place and climate
# that change the cleaning: dust, rain, mud, humidity or new building.
LOCAL_NOTES = {
    "nairobi": (
        "Nairobi is a highland city. The long rains usually fall from March to May, "
        "and parts of the county have red soil that comes in on shoes."
    ),
    "mombasa": (
        "Mombasa is a coastal city, and the air stays humid for most of the year. "
        "Bathrooms, window tracks and fabric hold that damp more than they would inland."
    ),
    "nakuru": (
        "Nakuru sits in the Rift Valley highlands. January and February are the driest months, "
        "and dust settles more easily on floors, window sills and fabric then. "
        "Say if the house has been closed, or if it faces a busy road."
    ),
    "ruiru": (
        "Ruiru is in Kiambu County, beside Thika Road. Much of the old coffee land is now apartments and new houses. "
        "A unit that builders have just left often needs a clean before anyone moves in. "
        "Say if the place is empty or furnished."
    ),
    "eldoret": (
        "Eldoret is the main town of Uasin Gishu, on a highland plateau. "
        "The warm dry season runs from January to March, and dust is more noticeable then."
    ),
    "kisumu": (
        "Kisumu sits on Lake Victoria. Rain falls through most of the year, "
        "so mud and damp floors are more common than a long dry spell."
    ),
    "thika": (
        "Thika is an industrial town in Kiambu County, at the end of the Thika Superhighway. "
        "Unpaved roads and building work leave dust that gets indoors. "
        "Say if the house faces a murram road, or if builders have just left."
    ),
    "malindi": (
        "Malindi is a coastal town in Kilifi County, and the air stays humid through the year. "
        "Bathrooms and fabric need more attention than the same rooms inland."
    ),
    "mtwapa": (
        "Mtwapa is a coastal town in Kilifi County, beside Mtwapa Creek. "
        "Humidity stays high, so bathrooms, window tracks and fabric hold damp more readily than inland. "
        "Say if the house is near the creek, or if it has been closed up."
    ),
    "ukunda": (
        "Ukunda is on the Kwale coast, next to Diani. The air stays humid, "
        "so bathrooms and fabric need the same extra care as elsewhere on the south coast."
    ),
    "kilifi": (
        "Kilifi town sits on Kilifi Creek. The coast here is hot and humid, drier once you go inland. "
        "Say which side of the creek the property is on."
    ),
    "watamu": (
        "Watamu is a coastal town in Kilifi County. The air stays humid through the year, "
        "so bathrooms and fabric hold damp more readily than inland."
    ),
    "voi": (
        "Voi is a dry lowland town in Taita Taveta County, beside Tsavo. "
        "June to September are usually the driest months, and dust settles more easily then. "
        "Say if the house has been closed, or if it sits on a dusty road."
    ),
    "mariakani": (
        "Mariakani is inland in Kilifi County, on the Mombasa-Nairobi road. "
        "It gets less rain than the coast, so dust is the more usual problem."
    ),
    "taveta": (
        "Taveta is a dry lowland town in Taita Taveta County, at the foot of Kilimanjaro and near the Tanzania border. "
        "The surrounding lowlands get little rain, so dust is common in the dry months."
    ),
    "kitui": (
        "Kitui is a semi-arid town in eastern Kenya. Dry spells often run from June to September, "
        "and dust from dry roads gets indoors. "
        "Say if the house has been closed, or if it faces an unpaved road."
    ),
    "meru": (
        "Meru town sits on the north-east slopes of Mount Kenya, and the air is cooler than on the coast. "
        "The main rains fall from March to May and from October to December, and mud comes in more easily then."
    ),
    "ongata-rongai": (
        "Ongata Rongai is a commuter town in Kajiado County, on Magadi Road. "
        "Many local roads are unpaved, so dust gets into houses in the dry months."
    ),
    "homa-bay": (
        "Homa Bay town sits on the shore of Lake Victoria. The lakeside air is humid, "
        "so bathrooms and fabric stay damp more easily than in a dry inland town."
    ),
    "kericho": (
        "Kericho is a cool highland town, and the tea areas around it get a lot of rain. "
        "January and February are usually the driest months. In the rains, mud comes in on shoes."
    ),
    "migori": (
        "Migori is in the Lake Victoria basin. The dry season usually runs from December to February, "
        "and dust is more noticeable then."
    ),
    "mumias": (
        "Mumias is in the sugar belt of Kakamega County. Rain falls through most of the year, "
        "and December to February are usually the drier months. "
        "In the wet months, mud comes in more easily."
    ),
}

# Nearby links chosen by road and county, using only towns that have pages.
NEARBY = {
    "nairobi": ("ruiru", "kikuyu", "ongata-rongai", "kitengela"),
    "mombasa": ("mtwapa", "kilifi", "ukunda", "mariakani"),
    "nakuru": ("njoro", "gilgil", "naivasha", "molo"),
    "ruiru": ("juja", "thika", "nairobi", "kiambu"),
    "eldoret": ("kitale", "kapsabet", "webuye", "bungoma"),
    "kisumu": ("ahero", "bondo", "siaya", "kendu-bay"),
    "kikuyu": ("nairobi", "kiambu", "limuru", "karuri"),
    "thika": ("juja", "ruiru", "kenol", "muranga"),
    "naivasha": ("gilgil", "nakuru", "narok", "limuru"),
    "karuri": ("ruaka", "kiambu", "limuru", "nairobi"),
    "ongata-rongai": ("ngong", "kiserian", "kitengela", "nairobi"),
    "kitale": ("eldoret", "bungoma", "webuye", "kimilili"),
    "juja": ("ruiru", "thika", "nairobi", "kiambu"),
    "kitengela": ("athi-river", "isinya", "ongata-rongai", "nairobi"),
    "kiambu": ("karuri", "limuru", "githunguri", "nairobi"),
    "mlolongo": ("athi-river", "nairobi", "machakos", "kitengela"),
    "malindi": ("watamu", "kilifi", "mtwapa", "mariakani"),
    "kisii": ("ogembo", "nyamira", "kericho", "rongo"),
    "kakamega": ("mumias", "malava", "bungoma", "vihiga"),
    "ngong": ("ongata-rongai", "kiserian", "nairobi", "kitengela"),
    "mtwapa": ("mombasa", "kilifi", "mariakani", "malindi"),
    "limuru": ("kikuyu", "kiambu", "karuri", "nairobi"),
    "athi-river": ("mlolongo", "kitengela", "machakos", "nairobi"),
    "meru": ("maua", "chuka", "nanyuki", "embu"),
    "nyeri": ("karatina", "othaya", "nyahururu", "nanyuki"),
    "ukunda": ("mombasa", "mariakani", "kilifi", "mtwapa"),
    "kiserian": ("ngong", "ongata-rongai", "kitengela", "nairobi"),
    "kilifi": ("mtwapa", "malindi", "watamu", "mombasa"),
    "nanyuki": ("nyeri", "nyahururu", "meru", "karatina"),
    "busia": ("nambale", "bungoma", "siaya", "bondo"),
    "migori": ("rongo", "awendo", "kisii", "homa-bay"),
    "bungoma": ("webuye", "kimilili", "busia", "kakamega"),
    "narok": ("naivasha", "bomet", "nakuru", "njoro"),
    "embu": ("chuka", "meru", "kerugoya", "mwea"),
    "machakos": ("kangundo", "matuu", "athi-river", "mlolongo"),
    "githunguri": ("kiambu", "limuru", "karuri", "ruiru"),
    "gilgil": ("nakuru", "naivasha", "njoro", "molo"),
    "kimilili": ("bungoma", "webuye", "kitale", "kakamega"),
    "kericho": ("bomet", "sotik", "kisumu", "kisii"),
    "voi": ("taveta", "mariakani", "mombasa", "mtwapa"),
    "wanguru": ("mwea", "sagana", "kerugoya", "embu"),
    "homa-bay": ("kendu-bay", "rongo", "kisii", "kisumu"),
    "kenol": ("muranga", "thika", "sagana", "kangari"),
    "muranga": ("kenol", "kangari", "sagana", "thika"),
    "webuye": ("bungoma", "kimilili", "eldoret", "kitale"),
    "njoro": ("nakuru", "molo", "elburgon", "naivasha"),
    "kapsabet": ("eldoret", "kisumu", "kakamega", "kericho"),
    "mumias": ("kakamega", "bungoma", "busia", "malava"),
    "nyahururu": ("ol-kalou", "nyeri", "nanyuki", "nakuru"),
    "siaya": ("bondo", "kisumu", "busia", "ahero"),
    "mariakani": ("mombasa", "mtwapa", "kilifi", "voi"),
    "kerugoya": ("sagana", "wanguru", "mwea", "karatina"),
    "kitui": ("mwingi", "machakos", "wote", "embu"),
    "elburgon": ("molo", "njoro", "nakuru", "naivasha"),
    "watamu": ("malindi", "kilifi", "mtwapa", "mombasa"),
    "bomet": ("sotik", "kericho", "narok", "kisii"),
    "sotik": ("bomet", "kericho", "narok", "kisii"),
    "ahero": ("kisumu", "kericho", "kendu-bay", "homa-bay"),
    "awendo": ("rongo", "migori", "homa-bay", "kisii"),
    "bondo": ("siaya", "kisumu", "ahero", "busia"),
    "chuka": ("embu", "meru", "maua", "nanyuki"),
    "wote": ("machakos", "kitui", "mwingi", "embu"),
    "taveta": ("voi", "mariakani", "mombasa", "kilifi"),
    "karatina": ("nyeri", "othaya", "sagana", "kerugoya"),
    "othaya": ("nyeri", "karatina", "sagana", "muranga"),
    "ol-kalou": ("nyahururu", "nakuru", "gilgil", "naivasha"),
    "molo": ("elburgon", "njoro", "nakuru", "naivasha"),
    "kangundo": ("machakos", "matuu", "mlolongo", "athi-river"),
    "matuu": ("machakos", "kangundo", "thika", "juja"),
    "isinya": ("kitengela", "kiserian", "athi-river", "ongata-rongai"),
    "mwea": ("wanguru", "sagana", "kerugoya", "embu"),
    "sagana": ("karatina", "kerugoya", "kenol", "muranga"),
    "kangari": ("muranga", "kenol", "sagana", "thika"),
    "maua": ("meru", "chuka", "nanyuki", "embu"),
    "nambale": ("busia", "bungoma", "webuye", "kakamega"),
    "luanda": ("vihiga", "mbale", "kisumu", "kakamega"),
    "mbale": ("vihiga", "luanda", "kakamega", "bungoma"),
    "vihiga": ("mbale", "luanda", "kakamega", "kisumu"),
    "malava": ("kakamega", "bungoma", "mumias", "webuye"),
    "ogembo": ("kisii", "nyamira", "kericho", "rongo"),
    "nyamira": ("kisii", "kericho", "ogembo", "kisumu"),
    "rongo": ("migori", "awendo", "homa-bay", "kisii"),
    "kendu-bay": ("homa-bay", "kisumu", "ahero", "rongo"),
    "mwingi": ("kitui", "embu", "meru", "machakos"),
}

SHARED_FAQS = (
    (
        "What does a house clean include?",
        "The rooms you name, usually the kitchen, bathrooms, floors and dusting. Inside the oven is included when you ask for it.",
    ),
    (
        "Can I book carpet or sofa cleaning on its own?",
        "Yes. For a carpet, say if it is fitted or loose. For a sofa, say the number of seats and the fabric.",
    ),
    (
        "Is a WhatsApp message a booking?",
        "No. It is an enquiry. We reply to confirm availability before anything is booked. You can also call +254 740 292662.",
    ),
    (
        "Can I book regular cleaning?",
        "Yes. Ask for a regular schedule, for example weekly or fortnightly, and we will confirm what works for your location.",
    ),
)


def _areas_block(page: str, slug: str) -> str:
    blocks = []
    neighbourhoods = re.search(
        r'<div class="areas-block"><h3>Neighbourhoods in and around.*?</ul>(?:<p class="areas-note">.*?</p>)?</div>',
        page,
    )
    if neighbourhoods:
        blocks.append(neighbourhoods.group(0))
    blocks.append(_nearby_block(slug))
    main = re.search(
        r'<div class="areas-block"><h3>Main towns.*?</ul>(?:<p class="areas-note">.*?</p>)?</div>',
        page,
    )
    if main:
        nearby_hrefs = set(re.findall(r'href="([^"]+)"', blocks[-1]))
        def keep(match):
            href = match.group(1)
            return "" if href in nearby_hrefs else match.group(0)
        blocks.append(re.sub(r'<li><a href="([^"]+)">.*?</a></li>', keep, main.group(0)))
    return "".join(blocks)


def _fumigation_extra(page: str) -> str:
    match = re.search(
        r'Fumigation[^<]*</a><small>Pest control for homes and businesses\.\s*(<a href="/fumigation/[^"]+/">.*?</a>)</small>',
        page,
    )
    return match.group(1) if match else ""


def _service_list(page: str, slug: str) -> str:
    extra = _fumigation_extra(page)
    local_fumigation = {
        "nakuru": '<a href="/fumigation/nakuru/">Fumigation in Nakuru</a>',
        "ruiru": '<a href="/fumigation/ruiru/">Fumigation in Ruiru</a>',
    }
    fumigation_small = "Pest control for homes and businesses."
    if extra:
        fumigation_small += " " + extra
    elif slug in local_fumigation:
        fumigation_small += " " + local_fumigation[slug]
    house_href = "/house-cleaning/nairobi/" if slug == "nairobi" else "/house-cleaning/"
    office_href = "/office-cleaning/nairobi/" if slug == "nairobi" else "/office-cleaning/"
    carpet_href = "/carpet-cleaning/nairobi/" if slug == "nairobi" else "/carpet-cleaning/"
    sofa_href = "/sofa-cleaning/nairobi/" if slug == "nairobi" else "/sofa-cleaning/"
    fumigation_href = "/fumigation/mombasa/" if slug == "mombasa" else "/fumigation/"
    rows = [
        ("01", house_href, "House cleaning", "Homes, apartments and regular upkeep"),
        ("02", office_href, "Office cleaning", "Workplaces, shops and studios"),
        ("03", "/deep-cleaning/", "Deep cleaning", "A heavier clean of kitchens, bathrooms and floors"),
        ("04", "/move-in-move-out-cleaning/", "Move-in and move-out", "A clean when someone moves in or out"),
        ("05", carpet_href, "Carpet cleaning", "Rugs and fitted carpets"),
        ("06", sofa_href, "Sofa cleaning", "Sofas and cushions"),
        ("07", fumigation_href, "Fumigation", fumigation_small),
        ("08", "/parapet-cleaning/", "Parapet cleaning", "Exterior parapet walls"),
        ("09", "/post-construction-cleaning/", "Post-construction cleaning", "Dust left after building work"),
        ("10", "/mattress-cleaning/", "Mattress cleaning", "Stains, dust and smells"),
    ]
    parts = []
    for number, href, label, small in rows:
        small_html = small if label == "Fumigation" else html.escape(small)
        parts.append(
            f'<div><span>{number}</span><a href="{href}">{html.escape(label)}</a><small>{small_html}</small></div>'
        )
    return "".join(parts)


def _town_names() -> dict[str, str]:
    names = {"ruaka": "Ruaka"}
    towns_path = Path(__file__).with_name("towns.csv")
    with towns_path.open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            names[row["slug"]] = row["town"]
    return names


def _nearby_block(slug: str) -> str:
    names = _town_names()
    links = "".join(
        f'<li><a href="/cleaning-services/{html.escape(near)}/">Cleaning in {html.escape(names[near])}</a></li>'
        for near in NEARBY[slug]
        if near != slug
    )
    return f'<div class="areas-block"><h3>Nearby towns</h3><ul class="area-chips area-links">{links}</ul></div>'


def _local_paragraph(slug: str, town: str, county: str, note: str) -> str:
    if slug in LOCAL_NOTES:
        return LOCAL_NOTES[slug]
    if note:
        return note if note.endswith((".", "!", "?")) else note + "."
    return f"{town} is in {county} County."


def rewrite_town_page(page: str, slug: str, town: str, county: str, note: str = "") -> str:
    hero = (
        f"We clean homes, apartments and workplaces in {town}. "
        "Tell us the estate and the service you need, and we will confirm availability before a visit is booked."
    )
    if slug in LOCAL_NOTES:
        hero = (
            f"We clean homes, apartments and workplaces in {town}. "
            "Tell us where the property is and what you need cleaned. "
            "We confirm availability before a visit is booked."
        )

    page = re.sub(
        r'<p class="hero-description">(?!For cleaning services across Kenya).*?</p>',
        f'<p class="hero-description">{html.escape(hero)}</p>',
        page,
        count=1,
    )

    services_intro = (
        "A regular clean keeps the kitchen, bathrooms and floors in order. "
        'A <a href="/deep-cleaning/">deep clean</a> is for a home that needs more than the usual visit. '
        'If someone is moving in or out, ask for <a href="/move-in-move-out-cleaning/">move-in and move-out cleaning</a>. '
        'Dust left by builders is a separate job. See <a href="/post-construction-cleaning/">post-construction cleaning</a>.'
    )
    house_href = "/house-cleaning/nairobi/" if slug == "nairobi" else "/house-cleaning/"
    office_href = "/office-cleaning/nairobi/" if slug == "nairobi" else "/office-cleaning/"
    services = (
        '<section class="section services-section" id="services">'
        '<div class="section-heading"><div>'
        '<p class="eyebrow"><span class="eyebrow-line"></span> OUR SERVICES</p>'
        "<h2>Our <em>services.</em></h2></div>"
        f'<p class="section-intro">{services_intro}</p></div>'
        '<div class="service-grid">'
        '<article class="service-card service-home"><img class="service-photo photo-home" src="/Assets/home.webp" width="1000" height="1500" alt="Cleaning team refreshing a modern apartment living room" loading="lazy"><div class="service-content"><span class="service-number">01 / RESIDENTIAL</span><h3>Homes and rentals</h3>'
        "<p>Houses, apartments and rentals. Say if you want a regular visit, a one-off clean, or a clean when someone moves in or out.</p>"
        f'<a class="arrow-link" href="{house_href}">House cleaning <span>↗</span></a></div></article>'
        '<article class="service-card service-business"><img class="service-photo photo-business" src="/Assets/work.webp" width="1400" height="915" alt="Commercial cleaning staff at work" loading="lazy"><div class="service-content"><span class="service-number">02 / COMMERCIAL</span><h3>Offices and shops</h3>'
        "<p>Offices, shops and other workplaces. Tell us which rooms to clean, and when the space is free.</p>"
        f'<a class="arrow-link" href="{office_href}">Office cleaning <span>↗</span></a></div></article>'
        "</div>"
        f'<div class="service-list">{_service_list(page, slug)}</div>'
        "</section>"
    )
    page = re.sub(
        r'<section class="section services-section" id="services">.*?</section>',
        services,
        page,
        count=1,
        flags=re.S,
    )
    page = re.sub(
        r'\s*<section class="section"><div class="section-heading"><div>'
        r'<p class="eyebrow"><span class="eyebrow-line"></span> WHAT YOU CAN BOOK</p>.*?</section>',
        "",
        page,
        count=1,
        flags=re.S,
    )

    local = (
        '<section class="section local-section" id="local"><div class="section-heading"><div>'
        '<p class="eyebrow"><span class="eyebrow-line"></span> YOUR AREA</p>'
        "<h2>Cleaning in <em>your area.</em></h2></div>"
        f'<p class="section-intro">{html.escape(_local_paragraph(slug, town, county, note))}</p></div>'
        f"{_areas_block(page, slug)}</section>"
    )
    page = re.sub(
        r'<section class="section local-section" id="local">.*?</section>',
        local,
        page,
        count=1,
        flags=re.S,
    )

    about = (
        '<section class="about-section" id="about"><img class="about-photo" src="/Assets/team.webp" width="1000" height="1500" alt="A team of professional cleaners ready to work" loading="lazy"><div class="about-copy">'
        '<p class="eyebrow eyebrow-light"><span class="eyebrow-line"></span> BEFORE YOU WRITE</p>'
        "<h2>What to send <em>us.</em></h2>"
        "<p class=\"about-lead\">A few details help us reply with a clear quote.</p>"
        "<p>Send the estate, whether it is a home or a workplace, the rough size, the service you want, and a day that suits you.</p>"
        '<a class="button button-light" href="#booking">Send the details <span>↗</span></a></div></section>'
    )
    page = re.sub(
        r'<section class="about-section" id="about">.*?</section>',
        about,
        page,
        count=1,
        flags=re.S,
    )

    process = (
        '<section class="section process-section" id="process"><div class="center-heading">'
        '<p class="eyebrow"><span class="eyebrow-line"></span> BOOKING</p>'
        "<h2>How to <em>book.</em></h2></div><div class=\"process-grid\">"
        '<article><span class="process-no">01</span><div class="process-icon">⌕</div><h3>Tell us about the place</h3><p>Name the service, the estate, and whether it is a home or a workplace.</p></article>'
        '<article><span class="process-no">02</span><div class="process-icon">☏</div><h3>We check and reply</h3><p>We confirm we can reach the address, then talk through the quote and a suitable time.</p></article>'
        '<article><span class="process-no">03</span><div class="process-icon">✳</div><h3>You confirm the visit</h3><p>A message is only an enquiry. The visit is booked after you agree the details.</p></article>'
        "</div></section>"
    )
    page = re.sub(
        r'<section class="section process-section" id="process">.*?</section>',
        process,
        page,
        count=1,
        flags=re.S,
    )

    page = re.sub(
        r'\s*<section class="coverage">.*?</section>',
        "",
        page,
        count=1,
        flags=re.S,
    )

    faq_html = "".join(
        f"<details><summary>{html.escape(question)}</summary><p>{html.escape(answer)}</p></details>"
        for question, answer in SHARED_FAQS
    )
    faq_section = (
        '<section class="section faq-section" id="faq"><div class="center-heading">'
        '<p class="eyebrow"><span class="eyebrow-line"></span> GOOD TO KNOW</p>'
        "<h2>A few <em>questions.</em></h2></div>"
        f'<div class="faq-list">{faq_html}</div></section>'
    )
    page = re.sub(
        r'<section class="section faq-section" id="faq">.*?</section>',
        faq_section,
        page,
        count=1,
        flags=re.S,
    )
    schema = faq_ld(list(SHARED_FAQS), f"/cleaning-services/{slug}/")
    schema_tag = (
        '<script type="application/ld+json">'
        + json.dumps(schema, ensure_ascii=False).replace("</", "<\\/")
        + "</script>"
    )
    page = re.sub(
        r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
        schema_tag,
        page,
        count=1,
        flags=re.S,
    )
    if f"Cleaning services<br><em>in {html.escape(town)}.</em>" not in page:
        raise SystemExit(f"{slug} rewrite dropped the H1.")
    return page
