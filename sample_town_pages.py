"""Hand-written copy for the first three rewritten town pages.

Only Nakuru, Mtwapa and Ruiru use this module. Other town pages stay on the
shared generator until a later pass.
"""
from __future__ import annotations

import html
import json
import re

from page_chrome import faq_ld

SAMPLE_TOWN_SLUGS = ("nakuru", "mtwapa", "ruiru")

# Visible FAQ answers are plain text so JSON-LD can match them exactly.
SAMPLE_COPY = {
    "nakuru": {
        "hero": (
            "We clean houses, apartments, offices and shops in Nakuru. "
            "A regular visit, a deep clean, a handover, or carpet and sofa work can all start here. "
            "Tell us the estate and what the property needs. We confirm we can reach it before a visit is booked."
        ),
        "services_intro": (
            "A regular clean keeps kitchens, bathrooms and floors in order. "
            "A <a href=\"/deep-cleaning/\">deep clean</a> is the heavier reset when dust, grease and skirtings have built up. "
            "If the keys are changing, that is <a href=\"/move-in-move-out-cleaning/\">move-in and move-out cleaning</a>. "
            "Dust and paint left by builders is a different job, covered on <a href=\"/post-construction-cleaning/\">post-construction cleaning</a>."
        ),
        "home_card": (
            "Houses, apartments and rentals. Say whether you want regular upkeep, a one-off deep clean, "
            "or a clean when someone moves in or out. The rooms, and whether the place is empty, change the quote."
        ),
        "business_card": (
            "Offices, shops and other workplaces. Tell us the rooms in scope and when the space can be cleaned, "
            "so the visit does not land in the middle of the working day unless you want that."
        ),
        "local_heading": "Dust, roads and <em>closed houses.</em>",
        "local_intro": (
            "Nakuru sits in the Rift Valley highlands. January and February are the driest months, "
            "and dust settles more easily on floors, window sills and fabric then. "
            "A house that has been shut, or one facing a busy road, often needs more than a quick tidy. "
            "Say that when you enquire, so the quote matches the work."
        ),
        "local_cards": (
            (
                "Dry-season dust",
                "Floors, sills and fabric pick up dust faster in the dry months. "
                "A regular visit can keep up with it. A deep clean is the better start if the house has been left.",
            ),
            (
                "Estates people name",
                "Milimani, Section 58, Lanet, Pipeline and Free Area are already listed for this town. "
                "If yours is not there, write the name you would give a driver.",
            ),
            (
                "House, rental or shop",
                "A family house, an empty rental and a shop are different jobs. "
                "Say which one it is, and whether you want one visit or a regular schedule.",
            ),
        ),
        "about_heading": "What helps us <em>quote properly.</em>",
        "about_lead": "The quote follows the rooms, the condition and the type of clean. This page does not list prices.",
        "about_text": (
            "Send the estate, the type of property, a rough size, the service and a preferred date. "
            "For carpet, say whether it is fitted or loose. For a sofa, give the seat count and whether it is fabric or leather. "
            "If builders have just left, say so, and send a photo of the dustiest room if you can."
        ),
        "process": (
            ("Describe the property", "Name the service, the estate, and whether the place is a home, a rental or a workplace."),
            ("We confirm and quote", "We check the address, then talk through the quote and a time that can work."),
            ("You confirm the visit", "A WhatsApp message is only an enquiry. The visit is booked after you agree the details."),
        ),
        "coverage": (
            "Write the estate and the service. We check that we can reach the address before a visit is agreed."
        ),
        "faqs": (
            (
                "What should I send for a quote?",
                "The estate or a landmark, the type of property, a rough size, the service you want and a preferred date. Photos help if the place is very dusty or newly built.",
            ),
            (
                "What does a house clean cover?",
                "The rooms you name, usually the kitchen, bathrooms, floors and dusting. Cupboards and inside the oven are included when you ask for them.",
            ),
            (
                "Can carpet or sofa cleaning be booked on its own?",
                "Yes. For carpet, say whether it is fitted or loose and which rooms. For a sofa, say the number of seats and whether it is fabric or leather.",
            ),
            (
                "Is a deep clean the same as cleaning after builders?",
                "No. A deep clean is for household dirt and grease. Cement, paint marks and fine builders dust need post-construction cleaning.",
            ),
            (
                "Is a WhatsApp message a booking?",
                "No. It is an enquiry. We reply to confirm availability and the next step. You can also call +254 740 292662.",
            ),
            (
                "What if the property is outside Nakuru town?",
                "Njoro, Elburgon, Molo and Naivasha each have their own page. Name the town in the message so we check the right place.",
            ),
        ),
        "fumigation_href": "/fumigation/nakuru/",
        "fumigation_note": "Pest control for homes and businesses. Nakuru fumigation details",
    },
    "mtwapa": {
        "hero": (
            "We clean homes, rentals and small workplaces in Mtwapa. "
            "The town sits on the Kilifi coast beside Mtwapa Creek, where the air stays humid for most of the year. "
            "Tell us the property and the service you need, and we will confirm the address before anything is booked."
        ),
        "services_intro": (
            "Start with the kind of clean the property needs. "
            "A lived-in house usually wants <a href=\"/house-cleaning/\">house cleaning</a>, either as a regular visit or a one-off. "
            "An empty rental is closer to <a href=\"/move-in-move-out-cleaning/\">move-in and move-out cleaning</a>. "
            "Carpets and sofas can be added, or booked on their own, from the list below."
        ),
        "home_card": (
            "Houses, apartments and rentals. Say if you need regular upkeep, a deep clean, "
            "or a clean between tenants or guests. Mention damp rooms or sand indoors if that is part of the job."
        ),
        "business_card": (
            "Shops, small offices and guest rooms. Tell us which rooms are in scope and the hours the space is free."
        ),
        "local_heading": "Humidity, salt and <em>closed rooms.</em>",
        "local_intro": (
            "Mtwapa is a coastal town in Kilifi County, on Mtwapa Creek and north of Mombasa. "
            "Humidity stays high through the year. Bathrooms, kitchens, window tracks and fabric hold damp and salt more readily than the same rooms inland. "
            "If the house is near the creek, or has been closed up, say so when you enquire."
        ),
        "local_cards": (
            (
                "Damp rooms and fabric",
                "Warm, damp air is normal here. Window tracks, bathroom corners and sofas need more attention than they would inland. "
                "Mention any musty room when you enquire.",
            ),
            (
                "Creek and shore houses",
                "Glass, frames and outdoor furniture near the creek or the shore pick up salt. "
                "Say if those areas should be part of the clean.",
            ),
            (
                "Areas named here",
                "Shanzu and Mtwapa Creek are the areas listed for this page. "
                "If you are elsewhere in Mtwapa, write the estate or a landmark.",
            ),
        ),
        "about_heading": "What helps us <em>quote properly.</em>",
        "about_lead": "The quote follows the rooms, the condition and the type of clean. No price list is published here.",
        "about_text": (
            "Send the area, whether the property is a home, rental or workplace, a rough size, the service and a preferred date. "
            "Mention damp rooms, sand indoors, or furniture that should be cleaned with the house."
        ),
        "process": (
            ("Describe the property", "Name the service, the area, and whether the place is a home, a rental or a workplace."),
            ("We confirm and quote", "We check the address, then talk through the quote and a time that can work."),
            ("You confirm the visit", "A WhatsApp message is only an enquiry. The visit is booked after you agree the details."),
        ),
        "coverage": (
            "Write the area and the service. We check that we can reach the address before a visit is agreed."
        ),
        "faqs": (
            (
                "What should I send for a quote?",
                "The area or a landmark, the type of property, a rough size, the service you want and a preferred date.",
            ),
            (
                "What does a house clean cover?",
                "The rooms you name, usually the kitchen, bathrooms, floors and dusting. Cupboards and inside the oven are included when you ask for them.",
            ),
            (
                "Can carpet or sofa cleaning be booked on its own?",
                "Yes. For carpet, say whether it is fitted or loose and which rooms. For a sofa, say the number of seats and whether it is fabric or leather.",
            ),
            (
                "Should I mention damp or salt on the windows?",
                "Yes. Say if bathrooms stay damp, if fabric smells musty, or if salt is sitting on glass and frames. That changes what the clean needs to cover.",
            ),
            (
                "Is a WhatsApp message a booking?",
                "No. It is an enquiry. We reply to confirm availability and the next step. You can also call +254 740 292662.",
            ),
            (
                "What if the property is outside Mtwapa?",
                "Kilifi, Watamu, Malindi and Mariakani each have their own page. Name the town so we check the right place.",
            ),
        ),
        "fumigation_href": "/fumigation/",
        "fumigation_note": "Pest control for homes and businesses. Fumigation services in Mombasa",
    },
    "ruiru": {
        "hero": (
            "We clean houses, apartments and workplaces in Ruiru. "
            "The town has grown quickly along Thika Road, and many of the newer units need a first clean or a move-in clean. "
            "Tell us the estate, the type of property and the service you want."
        ),
        "services_intro": (
            "Choose the clean that matches the state of the property. "
            "A lived-in home usually starts with <a href=\"/house-cleaning/\">house cleaning</a>. "
            "If builders have just left, the right job is <a href=\"/post-construction-cleaning/\">post-construction cleaning</a>, not a standard deep clean. "
            "When the keys are changing, use <a href=\"/move-in-move-out-cleaning/\">move-in and move-out cleaning</a>."
        ),
        "home_card": (
            "Apartments, townhouses and family homes. Say if the unit is new, empty or furnished, "
            "and whether you want one visit or a regular schedule."
        ),
        "business_card": (
            "Offices, shops and small workplaces. Tell us the rooms, the floor, and when the space can be cleaned."
        ),
        "local_heading": "New buildings and <em>changing tenants.</em>",
        "local_intro": (
            "Ruiru is in Kiambu County, next to Nairobi and Thika Road. "
            "Kiambu County reports that Ruiru Municipality had 490,120 people in the 2019 census, "
            "and much of the former coffee land is now apartments, gated estates and new houses. "
            "A new unit often needs cleaning after the builders leave, or before furniture arrives. "
            "Name the estate, the block, and whether the unit is empty or furnished."
        ),
        "local_cards": (
            (
                "After builders leave",
                "A new apartment can still hold fine dust, paint marks and sticker residue. "
                "That is post-construction cleaning. A photo of the dustiest room helps us quote it.",
            ),
            (
                "Move-in and move-out",
                "Rentals change hands often. Send the bedroom count, whether the unit is empty, and the date the keys change.",
            ),
            (
                "Estates people name",
                "Membley, Kamakis, Mwihoko and Githurai 45 are already listed for this town. "
                "If your court is not there, write the name you would give a driver.",
            ),
        ),
        "about_heading": "What helps us <em>quote properly.</em>",
        "about_lead": "The quote follows the rooms, the condition and the type of clean. This page does not list prices.",
        "about_text": (
            "Send the estate, the block or house number if you have it, whether the unit is empty or furnished, "
            "the service and a preferred date. If someone else will open the door, say who."
        ),
        "process": (
            ("Describe the property", "Name the service, the estate, and whether the unit is empty or furnished."),
            ("We confirm and quote", "We check the address, then talk through the quote and a time that can work."),
            ("You confirm the visit", "A WhatsApp message is only an enquiry. The visit is booked after you agree the details."),
        ),
        "coverage": (
            "Write the estate and the service. We check that we can reach the address before a visit is agreed."
        ),
        "faqs": (
            (
                "What should I send for a quote?",
                "The estate, the type of property, whether it is empty or furnished, the service you want and a preferred date.",
            ),
            (
                "What does a house clean cover?",
                "The rooms you name, usually the kitchen, bathrooms, floors and dusting. Cupboards and inside the oven are included when you ask for them.",
            ),
            (
                "Is a new apartment a normal house clean?",
                "Not always. If builders have just left, ask for post-construction cleaning. Dust, paint marks and residue are a heavier job than a lived-in clean.",
            ),
            (
                "Can I book a move-in clean?",
                "Yes. Send the bedroom count, whether the unit is empty or furnished, and the date you need it done.",
            ),
            (
                "Is a WhatsApp message a booking?",
                "No. It is an enquiry. We reply to confirm availability and the next step. You can also call +254 740 292662.",
            ),
            (
                "What if the property is outside Ruiru?",
                "Juja, Kikuyu, Kiambu and Karuri each have their own page. Name the town so we check the right place.",
            ),
        ),
        "fumigation_href": "/fumigation/ruiru/",
        "fumigation_note": "Pest control for homes and businesses. Ruiru fumigation details",
    },
}


def _service_list(copy: dict) -> str:
    fumigation_small = html.escape(copy["fumigation_note"])
    if copy["fumigation_href"] == "/fumigation/":
        fumigation_small = (
            "Pest control for homes and businesses. "
            '<a href="/fumigation/mombasa/">Fumigation services in Mombasa</a>'
        )
    elif copy["fumigation_href"] != "/fumigation/":
        fumigation_small = (
            "Pest control for homes and businesses. "
            f'<a href="{copy["fumigation_href"]}">{html.escape(copy["fumigation_note"].split(". ", 1)[1])}</a>'
        )
    rows = [
        ("01", "/house-cleaning/", "House cleaning", "Homes, apartments and regular upkeep"),
        ("02", "/office-cleaning/", "Office cleaning", "Workplaces, shops and studios"),
        ("03", "/deep-cleaning/", "Deep cleaning", "A heavier clean of kitchens, bathrooms and floors"),
        ("04", "/move-in-move-out-cleaning/", "Move-in and move-out", "Handover cleans when keys change"),
        ("05", "/carpet-cleaning/", "Carpet cleaning", "Rugs and fitted carpets"),
        ("06", "/sofa-cleaning/", "Sofa cleaning", "Sofas, cushions and mattresses"),
        ("07", "/fumigation/", "Fumigation", fumigation_small),
        ("08", "/parapet-cleaning/", "Parapet cleaning", "Exterior parapet walls"),
        ("09", "/post-construction-cleaning/", "Post-construction cleaning", "Dust and residue after building work"),
        ("10", "/mattress-cleaning/", "Mattress cleaning", "Stains, dust and odour"),
    ]
    parts = []
    for number, href, label, small in rows:
        small_html = small if label == "Fumigation" else html.escape(small)
        parts.append(
            f'<div><span>{number}</span><a href="{href}">{html.escape(label)}</a><small>{small_html}</small></div>'
        )
    return "".join(parts)


def _areas_block(page: str) -> str:
    blocks = []
    for heading in ("Neighbourhoods in and around", "Nearby towns", "Main towns"):
        match = re.search(
            rf'<div class="areas-block"><h3>{re.escape(heading)}.*?</ul>(?:<p class="areas-note">.*?</p>)?</div>',
            page,
        )
        if match:
            blocks.append(match.group(0))
    return "".join(blocks)


def rewrite_sample_town_page(page: str, slug: str) -> str:
    if slug not in SAMPLE_COPY:
        return page
    copy = SAMPLE_COPY[slug]
    town_match = re.search(r"<span aria-current=\"page\">(.*?)</span>", page)
    town = html.unescape(town_match.group(1)) if town_match else slug.title()

    page = re.sub(
        r'<p class="hero-description">.*?</p>',
        f'<p class="hero-description">{html.escape(copy["hero"])}</p>',
        page,
        count=1,
    )

    services = (
        '<section class="section services-section" id="services">'
        '<div class="section-heading"><div>'
        '<p class="eyebrow"><span class="eyebrow-line"></span> SERVICES</p>'
        "<h2>Which clean <em>fits the property.</em></h2></div>"
        f'<p class="section-intro">{copy["services_intro"]}</p></div>'
        '<div class="service-grid">'
        '<article class="service-card service-home"><img class="service-photo photo-home" src="/Assets/home.webp" width="1000" height="1500" alt="Cleaning team refreshing a modern apartment living room" loading="lazy"><div class="service-content"><span class="service-number">01 / RESIDENTIAL</span><h3>Homes and rentals</h3>'
        f'<p>{html.escape(copy["home_card"])}</p><a class="arrow-link" href="/house-cleaning/">House cleaning <span>↗</span></a></div></article>'
        '<article class="service-card service-business"><img class="service-photo photo-business" src="/Assets/work.webp" width="1400" height="915" alt="Commercial cleaning staff at work" loading="lazy"><div class="service-content"><span class="service-number">02 / COMMERCIAL</span><h3>Offices and shops</h3>'
        f'<p>{html.escape(copy["business_card"])}</p><a class="arrow-link" href="/office-cleaning/">Office cleaning <span>↗</span></a></div></article>'
        "</div>"
        f'<div class="service-list">{_service_list(copy)}</div>'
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

    cards = "".join(
        f'<article class="need-card"><h3>{html.escape(title)}</h3><p>{html.escape(text)}</p></article>'
        for title, text in copy["local_cards"]
    )
    local = (
        '<section class="section local-section" id="local"><div class="section-heading"><div>'
        '<p class="eyebrow"><span class="eyebrow-line"></span> LOCAL NOTES</p>'
        f'<h2>{copy["local_heading"]}</h2></div>'
        f'<p class="section-intro">{html.escape(copy["local_intro"])}</p></div>'
        f'<div class="need-grid">{cards}</div>'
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
        '<p class="eyebrow eyebrow-light"><span class="eyebrow-line"></span> BEFORE YOU ENQUIRE</p>'
        f'<h2>{copy["about_heading"]}</h2>'
        f'<p class="about-lead">{html.escape(copy["about_lead"])}</p>'
        f'<p>{html.escape(copy["about_text"])}</p>'
        '<a class="button button-light" href="#booking">Send the details <span>↗</span></a></div></section>'
    )
    page = re.sub(
        r'<section class="about-section" id="about">.*?</section>',
        about,
        page,
        count=1,
        flags=re.S,
    )

    steps = copy["process"]
    process = (
        '<section class="section process-section" id="process"><div class="center-heading">'
        '<p class="eyebrow"><span class="eyebrow-line"></span> HOW BOOKING WORKS</p>'
        "<h2>Three steps,<br><em>then a confirmed visit.</em></h2></div><div class=\"process-grid\">"
        f'<article><span class="process-no">01</span><div class="process-icon">⌕</div><h3>{html.escape(steps[0][0])}</h3><p>{html.escape(steps[0][1])}</p></article>'
        f'<article><span class="process-no">02</span><div class="process-icon">☏</div><h3>{html.escape(steps[1][0])}</h3><p>{html.escape(steps[1][1])}</p></article>'
        f'<article><span class="process-no">03</span><div class="process-icon">✳</div><h3>{html.escape(steps[2][0])}</h3><p>{html.escape(steps[2][1])}</p></article>'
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
        r'(<section class="coverage">.*?<div class="coverage-copy"><p>).*?(</p>)',
        rf'\1{html.escape(copy["coverage"])}\2',
        page,
        count=1,
        flags=re.S,
    )

    faq_html = "".join(
        f"<details><summary>{html.escape(question)}</summary><p>{html.escape(answer)}</p></details>"
        for question, answer in copy["faqs"]
    )
    faq_section = (
        '<section class="section faq-section" id="faq"><div class="center-heading">'
        '<p class="eyebrow"><span class="eyebrow-line"></span> GOOD TO KNOW</p>'
        f"<h2>Questions about <em>booking.</em></h2></div>"
        f'<div class="faq-list">{faq_html}</div></section>'
    )
    page = re.sub(
        r'<section class="section faq-section" id="faq">.*?</section>',
        faq_section,
        page,
        count=1,
        flags=re.S,
    )
    schema = faq_ld(list(copy["faqs"]), f"/cleaning-services/{slug}/")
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
    if town and f"Cleaning services<br><em>in {html.escape(town)}.</em>" not in page:
        raise SystemExit(f"{slug} rewrite dropped the H1.")
    return page
