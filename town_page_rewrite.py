"""Plain-language rewrite for every generated town page.

Nairobi neighbourhood pages and the Ruaka page are not rewritten here.
Titles, meta descriptions and H1s stay as the generator wrote them.
"""
from __future__ import annotations

import html
import json
import re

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
        "and parts of the county have red soil that comes in on shoes. "
        "Name the estate, because a flat in one neighbourhood and a house in another are different jobs."
    ),
    "mombasa": (
        "Mombasa is a coastal city, and the air stays humid for most of the year. "
        "Bathrooms, window tracks and fabric hold that damp more than they would inland. "
        "Say whether the property is on the island, in Nyali, Likoni or another area."
    ),
    "nakuru": (
        "Nakuru sits in the Rift Valley highlands. January and February are the driest months, "
        "and dust settles more easily on floors, window sills and fabric then. "
        "Say if the house has been closed, or if it faces a busy road."
    ),
    "ruiru": (
        "Ruiru is in Kiambu County, beside Thika Road. Much of the old coffee land is now apartments and new houses. "
        "A unit that builders have just left often needs a clean before anyone moves in. "
        "Name the estate, and say if the place is empty or furnished."
    ),
    "eldoret": (
        "Eldoret is the main town of Uasin Gishu, on a highland plateau. "
        "The warm dry season runs from January to March, and dust is more noticeable then. "
        "Name the estate, such as Elgon View, Kapsoya or Langas."
    ),
    "kisumu": (
        "Kisumu sits on Lake Victoria. Rain falls through most of the year, and January is usually the driest month. "
        "Say the estate, such as Milimani, Kondele or Nyalenda, and whether the job is a home or a workplace."
    ),
    "thika": (
        "Thika is an industrial town in Kiambu County, at the end of the Thika Superhighway. "
        "The municipal plan notes dust from unpaved roads and from building work. "
        "Say if the house faces a murram road, or if builders have just left."
    ),
    "malindi": (
        "Malindi is a coastal town in Kilifi County, and the air stays humid through the year. "
        "Bathrooms and fabric need more attention than the same rooms inland. "
        "Name the area, such as Casuarina, Shella or Barani."
    ),
    "mtwapa": (
        "Mtwapa is a coastal town in Kilifi County, beside Mtwapa Creek. "
        "Humidity stays high, so bathrooms, window tracks and fabric hold damp more readily than inland. "
        "Say if the house is near the creek, or if it has been closed up."
    ),
    "ukunda": (
        "Ukunda is on the Kwale coast, next to Diani. The air stays humid, much like the rest of the south coast. "
        "Say the area, such as Diani Beach, Galu or Tiwi, and whether the property is a home or a guest house."
    ),
    "kilifi": (
        "Kilifi town sits on Kilifi Creek. The coastal strip is hot and humid, unlike the drier hinterland further inland. "
        "Say which side of the creek the property is on, and whether it is a home or a workplace."
    ),
    "watamu": (
        "Watamu is a coastal town in Kilifi County. Humidity stays high through the year, usually in the mid-70s. "
        "Say if the property is a home, a rental or a small workplace, and name the area."
    ),
    "voi": (
        "Voi is a dry lowland town in Taita Taveta County, beside Tsavo. "
        "June to September are usually the driest months, and dust settles more easily then. "
        "Say if the house has been closed, or if it sits on a dusty road."
    ),
    "mariakani": (
        "Mariakani is in the drier hinterland of Kilifi County, on the Mombasa-Nairobi road. "
        "It gets less rain than the coastal strip, so dust is the more usual problem. "
        "Name the estate or a landmark on the highway."
    ),
    "taveta": (
        "Taveta is a dry lowland town in Taita Taveta County, at the foot of Kilimanjaro and near the Tanzania border. "
        "The surrounding lowlands get little rain, so dust is common in the dry months. "
        "Name the estate or a landmark."
    ),
    "kitui": (
        "Kitui is a semi-arid town in eastern Kenya. Dry spells often run from June to September, "
        "and dust from dry roads gets indoors. "
        "Say if the house has been closed, or if it faces an unpaved road."
    ),
    "meru": (
        "Meru town sits on the north-east slopes of Mount Kenya, and the air is cooler than on the coast. "
        "The main rains fall from March to May and from October to December, and mud comes in more easily then. "
        "Name the estate, such as Makutano or Milimani."
    ),
    "ongata-rongai": (
        "Ongata Rongai is a commuter town in Kajiado County, on Magadi Road. "
        "Many local roads are unpaved, and residents have reported heavy dust in the dry months. "
        "Name the estate, such as Tuala, Nkoroi, Gataka or Kware."
    ),
    "homa-bay": (
        "Homa Bay town sits on the shore of Lake Victoria. The lakeside air is humid, and January and February are the hot dry months. "
        "Say the estate and whether the property is a home or a workplace."
    ),
    "kericho": (
        "Kericho is a cool highland town, and the tea areas around it get a lot of rain. "
        "January and February are usually the driest months. In the rains, mud comes in on shoes. "
        "Name the estate and the service you want."
    ),
    "migori": (
        "Migori town is in the Lake Victoria basin, about 55 km from the lake at Muhuru Bay. "
        "The dry season usually runs from December to February. "
        "Name the estate and whether the job is a regular clean or a one-off."
    ),
    "mumias": (
        "Mumias is in the sugar belt of Kakamega County. Rain falls through most of the year, "
        "and December to February are usually the drier months. "
        "In the wet months, mud comes in more easily. Name the estate."
    ),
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
        "How do I give the address?",
        "Write the estate or a landmark, and say if someone else will open the door.",
    ),
)


def _areas_block(page: str) -> str:
    blocks = []
    for heading in ("Neighbourhoods in and around", "Nearby towns", "Main towns"):
        match = re.search(
            rf'<div class="areas-block"><h3>{re.escape(heading)}.*?</ul>(?:<p class="areas-note">.*?</p>)?</div>',
            page,
        )
        if match:
            block = match.group(0)
            # Drop a main-town chip that repeats a nearby-town chip.
            blocks.append(block)
    if len(blocks) >= 2:
        nearby_hrefs = set(re.findall(r'href="([^"]+)"', blocks[-2] if "Nearby towns" in blocks[-2] else ""))
        if blocks and "Main towns" in blocks[-1] and nearby_hrefs:
            def keep(match):
                href = match.group(1)
                return "" if href in nearby_hrefs else match.group(0)
            blocks[-1] = re.sub(r'<li><a href="([^"]+)">.*?</a></li>', keep, blocks[-1])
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


def _local_paragraph(slug: str, town: str, county: str, note: str) -> str:
    if slug in LOCAL_NOTES:
        return LOCAL_NOTES[slug]
    text = f"Tell us the estate or a landmark in {town}, {county} County. We confirm we can reach the address before a visit is booked."
    if note:
        text = note.rstrip(".") + ". " + text
    return text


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

    local_heading = "Around <em>the property.</em>" if slug not in LOCAL_NOTES else "What to know <em>locally.</em>"
    local = (
        '<section class="section local-section" id="local"><div class="section-heading"><div>'
        '<p class="eyebrow"><span class="eyebrow-line"></span> YOUR AREA</p>'
        f"<h2>{local_heading}</h2></div>"
        f'<p class="section-intro">{html.escape(_local_paragraph(slug, town, county, note))}</p></div>'
        f"{_areas_block(page)}</section>"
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
        "<p>Send the estate, whether it is a home or a workplace, the rough size, the service you want, and a day that suits you. "
        "We confirm we can reach the address before anything is booked.</p>"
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
