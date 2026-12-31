"""Five-county focus copy and page patches.

Far-region town pages are left alone except the shared Main towns links
written by generate_pages.py. This module rewrites Nairobi-area pages,
county pages and the hand-written estate pages.
"""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

from page_chrome import (
    KIAMBU_AREA_PAGES,
    NAIROBI_AREA_PAGES,
    PHONE_DISPLAY,
    SITE_URL,
    faq_ld,
    organization_ref,
)

FOCUS_COUNTIES = (
    "Nairobi County",
    "Kiambu County",
    "Kajiado County",
    "Machakos County",
    "Murang'a County",
)

FOCUS_TOWN_SLUGS = {
    "nairobi",
    "ruiru",
    "kikuyu",
    "thika",
    "karuri",
    "juja",
    "kitengela",
    "kiambu",
    "mlolongo",
    "ngong",
    "limuru",
    "athi-river",
    "kiserian",
    "machakos",
    "githunguri",
    "ongata-rongai",
    "kenol",
    "muranga",
    "kangundo",
    "matuu",
    "isinya",
    "kangari",
    "ruaka",
}

COUNTY_ENTRY = {
    "Nairobi": ("nairobi", "Nairobi"),
    "Kiambu": ("kiambu", "Kiambu"),
    "Kajiado": ("kitengela", "Kitengela"),
    "Machakos": ("machakos", "Machakos"),
    "Murang'a": ("muranga", "Murang'a"),
    "Murang’a": ("muranga", "Murang'a"),
}

COUNTY_LINK = {
    "nairobi": (
        "This is the city page. For a home in Westlands, Karen or Kasarani, "
        'open that estate page, or start from <a href="/house-cleaning/nairobi/">house cleaning in Nairobi</a>.'
    ),
    "kiambu": (
        'Kiambu town is the entry page for the county. Nearby pages cover '
        '<a href="/cleaning-services/ruiru/">homes along Thika Road in Ruiru</a>, '
        '<a href="/cleaning-services/thika/">Thika</a> and '
        '<a href="/cleaning-services/limuru/">Limuru</a>.'
    ),
    "thika": (
        'Thika sits in Kiambu County. The county overview is '
        '<a href="/cleaning-services/kiambu/">cleaning services in Kiambu</a>. '
        'Ruiru and Juja are the next towns back toward Nairobi on Thika Road.'
    ),
    "ruiru": (
        'Ruiru is in Kiambu County, on Thika Road. See '
        '<a href="/cleaning-services/kiambu/">the Kiambu county page</a> for the other towns, '
        'or <a href="/cleaning-services/juja/">Juja</a> if the gate is further along the highway.'
    ),
    "juja": (
        'Juja is a Kiambu town between Ruiru and Thika. Start with '
        '<a href="/cleaning-services/kiambu/">cleaning in Kiambu County</a> if you are comparing towns, '
        'then name Kalimoni or Witeithie in the message.'
    ),
    "kikuyu": (
        'Kikuyu is in Kiambu County, west of Nairobi. The county page is '
        '<a href="/cleaning-services/kiambu/">cleaning services in Kiambu</a>. '
        'Kinoo and Thogoto are the names people usually send with the estate.'
    ),
    "kitengela": (
        'Kitengela is the Kajiado entry page on this site. Ngong, Ongata Rongai, Kiserian and Isinya '
        'have their own pages. Athi River, Syokimau and Mlolongo sit just across in Machakos County.'
    ),
    "ongata-rongai": (
        'Ongata Rongai is in Kajiado County, on Magadi Road. Use '
        '<a href="/cleaning-services/kitengela/">Kitengela</a> for the county overview, '
        'or stay on this page if the flat is in Tuala, Nkoroi, Gataka or Kware.'
    ),
    "machakos": (
        'Machakos town is the entry page for Machakos County. Athi River, Mlolongo, Kangundo and Matuu '
        'have their own pages. Availability is confirmed for the address before a visit is booked.'
    ),
    "athi-river": (
        'Athi River is in Machakos County, next to Kitengela. The county page is '
        '<a href="/cleaning-services/machakos/">cleaning services in Machakos</a>. '
        'Say whether the job is a flat, a house, a shop or an office.'
    ),
    "mlolongo": (
        'Mlolongo is in Machakos County, on Mombasa Road. Syokimau is covered on this page. '
        'The county overview is <a href="/cleaning-services/machakos/">cleaning services in Machakos</a>.'
    ),
    "muranga": (
        'Murang\'a town is the entry page for Murang\'a County. Kenol and Kangari have their own pages, '
        'and Thika is the nearest large town to the south.'
    ),
    "kenol": (
        'Kenol is in Murang\'a County, on the road toward Murang\'a town. '
        'See <a href="/cleaning-services/muranga/">cleaning services in Murang\'a</a> for the county page.'
    ),
    "kangari": (
        'Kangari is in Murang\'a County. The town page for the county is '
        '<a href="/cleaning-services/muranga/">cleaning services in Murang\'a</a>.'
    ),
}

FOCUS_COPY = {
    "nairobi": None,  # full hub rewrite below
    "kiambu": {
        "hero": (
            "Kiambu town is the place to start if the property is in Kiambu County. "
            "Send the town and the estate. We confirm the address before a visit is booked."
        ),
        "local": (
            "Kiambu town sits just north of Nairobi, on the roads that run out to Limuru, "
            "Banana and Ruiru. Homes here are a mix of older houses, new apartments and "
            "small offices near the town centre. A clean in Kiambu town is not the same "
            "booking as a flat in Ruiru or a shop in Thika, so name the town first."
        ),
        "extra": """
        <div class="copy">
          <p>Use this page when you are not sure which Kiambu town page to open. The county splits naturally by road.</p>
          <p><strong>Thika Road.</strong> <a href="/cleaning-services/ruiru/">Ruiru</a>, <a href="/cleaning-services/juja/">Juja</a> and <a href="/cleaning-services/thika/">Thika</a> follow the highway north. Apartments and maisonettes are the usual brief.</p>
          <p><strong>Kiambu Road.</strong> The <a href="/cleaning-services/kiambu-road/">Kiambu Road</a> page covers the stretch leaving Nairobi. Karuri and <a href="/cleaning-services/ruaka/">Ruaka</a> sit on that side of the county.</p>
          <p><strong>Waiyaki Way and Limuru Road.</strong> <a href="/cleaning-services/kikuyu/">Kikuyu</a> is west of the city. <a href="/cleaning-services/limuru/">Limuru</a> and <a href="/cleaning-services/githunguri/">Githunguri</a> are further out. Name the road if two estates share a name.</p>
          <p>Nairobi itself is the <a href="/cleaning-services/nairobi/">Nairobi cleaning page</a>. House, office and carpet jobs in the city have their own pages: <a href="/house-cleaning/nairobi/">house cleaning in Nairobi</a>, <a href="/office-cleaning/nairobi/">office cleaning in Nairobi</a> and <a href="/carpet-cleaning/nairobi/">carpet cleaning in Nairobi</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "Is Kiambu town the same as Kiambu County?",
                "No. This page is the county entry. Ruiru, Thika, Juja, Kikuyu, Limuru and the other Kiambu towns have their own pages. Name the town in the first message.",
            ),
            (
                "Can I book a clean in Ruaka or Karuri from this page?",
                "Yes. Say Ruaka or Karuri, plus the estate. Those places are in Kiambu County, not in Nairobi.",
            ),
            (
                "Do you clean offices in Kiambu town?",
                "Yes, when the rooms can be free and someone can open them. Send the rough size and the hours that suit the workplace.",
            ),
            (
                "How do I ask for a quote?",
                f"Call {PHONE_DISPLAY} or WhatsApp the town, the estate, the service and a day that suits you. A message is an enquiry, not a booking.",
            ),
        ),
    },
    "thika": {
        "hero": (
            "We clean homes, shops and offices in Thika. Name Makongeni, Section 9, "
            "Landless or Ngoingwa if that is where the property sits."
        ),
        "local": (
            "Thika is an industrial town at the end of the Thika Superhighway. "
            "Unpaved roads and building work leave dust indoors. A town office or a shop "
            "on the industrial edge is a different job from a family house in Ngoingwa."
        ),
        "extra": """
        <div class="copy">
          <p>A house in Makongeni or Section 9 is usually a kitchen, bathrooms and the rooms you live in. Landless and Ngoingwa follow the same idea, with a gate someone in the family can open. Say if the house faces a murram road, or if builders have just left.</p>
          <p>A shop or a small office in town needs a time when the shutter can stay down or the staff are out. List the rooms, including a store if that is part of the clean. A factory floor is not assumed. If you only need the office rooms, say so.</p>
          <p>Ruiru and Juja are back down Thika Road. Murang'a is further north. Open those pages if the gate is there: <a href="/cleaning-services/ruiru/">Ruiru</a>, <a href="/cleaning-services/juja/">Juja</a>, <a href="/cleaning-services/muranga/">Murang'a</a>. The county page is <a href="/cleaning-services/kiambu/">Kiambu</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "Do you clean both homes and shops in Thika?",
                "Yes. Say which one it is. A house and a shop are quoted from different details: rooms and condition for a home, floor area and hours for a workplace.",
            ),
            (
                "Which Thika estates should I name?",
                "Makongeni, Section 9, Landless and Ngoingwa are the names already used on this page. If yours is another estate, write it as people on that road say it.",
            ),
            (
                "Is Thika covered from the Kiambu page?",
                "Yes. Kiambu is the county page. This page is for a property in Thika itself.",
            ),
            (
                "How do I book?",
                f"WhatsApp the estate, whether it is a home or a workplace, and the service. You can also call {PHONE_DISPLAY}.",
            ),
        ),
    },
    "ruiru": {
        "hero": (
            "Ruiru cleans are mostly apartments and maisonettes. Name Membley, Kamakis, "
            "Mwihoko or Githurai 45, and say how the gate or the caretaker works."
        ),
        "local": (
            "Ruiru sits on Thika Road, in Kiambu County. Much of the old coffee land is now "
            "apartments and new houses. A unit that builders have just left often needs a "
            "clean before anyone moves in. Say if the place is empty or furnished."
        ),
        "extra": """
        <div class="copy">
          <p>Membley and Kamakis are mostly courts and apartments. Send the court name, the door number and whether a caretaker has to be called before the gate opens. A developer name on its own can cover dozens of doors.</p>
          <p>Mwihoko is more houses than towers. Say if there is a store or an SQ in the compound. Githurai 45 sits closer to the Nairobi boundary, so write the building name people on that road actually use.</p>
          <p>If nobody will be home, name the person who will open the door and stay. We do not collect keys from a neighbour unless you have already arranged that and told us.</p>
          <p>Carpet in a Ruiru flat can be booked with the house clean or on its own. Nearby towns are <a href="/cleaning-services/juja/">Juja</a> and <a href="/cleaning-services/thika/">Thika</a>. The county page is <a href="/cleaning-services/kiambu/">Kiambu</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "What if the estate gate is closed?",
                "Tell us how visitors usually get in: a guard, a caretaker, or a resident who will meet us. We confirm that arrangement before the visit.",
            ),
            (
                "Do you clean new apartments in Ruiru?",
                "Yes. Say if the unit is empty after builders, or already lived in. Those are different cleans.",
            ),
            (
                "Can I book carpet cleaning in Ruiru on its own?",
                "Yes. Say how many rooms, and whether the carpet is fitted or a loose rug.",
            ),
            (
                "How do I request a quote?",
                f"WhatsApp the estate, the service and a preferred day, or call {PHONE_DISPLAY}.",
            ),
        ),
    },
    "kitengela": {
        "hero": (
            "Kitengela is the Kajiado page to start from. Homes and apartments here sit "
            "close to Athi River, Syokimau and Mlolongo, so name the town as well as the estate."
        ),
        "local": (
            "Kitengela is a commuter town in Kajiado County, on Namanga Road. New courts, "
            "family houses and small shops share the same roads. Directions fail when they "
            "stop at the town name. Add the estate or the court."
        ),
        "extra": """
        <div class="copy">
          <p>A Kitengela booking is often a house in a new court, or a flat near the town. Send the stage, then the estate, then who will open the gate. An empty new build needs the person with the key and a note about which rooms are finished.</p>
          <p>Athi River, Syokimau and Mlolongo are close enough that people mix the names. Those places are in Machakos County. Use <a href="/cleaning-services/athi-river/">Athi River</a> or <a href="/cleaning-services/mlolongo/">Mlolongo</a> if the gate is there. Syokimau is covered on the Mlolongo page.</p>
          <p>Other Kajiado towns with pages: <a href="/cleaning-services/ngong/">Ngong</a>, <a href="/cleaning-services/ongata-rongai/">Ongata Rongai</a>, <a href="/cleaning-services/kiserian/">Kiserian</a> and <a href="/cleaning-services/isinya/">Isinya</a>. Kajiado town itself has no page. If the property is there, write Kajiado town and we will confirm whether the visit can be arranged.</p>
          <p>Nairobi is the <a href="/cleaning-services/nairobi/">city page</a> if the property is still inside the county boundary.</p>
        </div>
        """,
        "faqs": (
            (
                "Is Kitengela the page for all of Kajiado?",
                "It is the county entry on this site. Ngong, Ongata Rongai, Kiserian and Isinya still have their own pages. Name the town.",
            ),
            (
                "Do you cover Athi River from the Kitengela page?",
                "Athi River has its own page. Use that if the property is in Athi River, even when people treat the two towns as one area.",
            ),
            (
                "Can you clean a new court in Kitengela?",
                "Yes. Say if the unit is empty, and who holds the key. We confirm the gate before booking.",
            ),
            (
                "How do I ask?",
                f"WhatsApp the town, the estate and the service, or call {PHONE_DISPLAY}.",
            ),
        ),
    },
    "machakos": {
        "hero": (
            "Machakos town is the county page for homes and workplaces in Machakos. "
            "Athi River, Mlolongo, Kangundo and Matuu have their own pages."
        ),
        "local": (
            "Machakos town sits southeast of Nairobi, in Machakos County. Enquiries here "
            "are usually a family house, a town office or a shop. The towns nearer Nairobi, "
            "such as Athi River and Mlolongo, are different journeys, so name the town."
        ),
        "extra": """
        <div class="copy">
          <p>If the property is in Machakos town, send the estate or the road, whether it is a home or a workplace, and the service. Availability is confirmed for that address before a visit is booked.</p>
          <p>Open the nearer page when the gate is not in town: <a href="/cleaning-services/athi-river/">Athi River</a>, <a href="/cleaning-services/mlolongo/">Mlolongo</a> (including Syokimau), <a href="/cleaning-services/kangundo/">Kangundo</a> and <a href="/cleaning-services/matuu/">Matuu</a>.</p>
          <p>Kitengela is across the county line in Kajiado. Use the <a href="/cleaning-services/kitengela/">Kitengela page</a> for that town. Nairobi is the <a href="/cleaning-services/nairobi/">Nairobi hub</a>.</p>
          <p>Carpet cleaning in Machakos can be booked on its own. Say if the carpet is fitted or loose, and how many rooms.</p>
        </div>
        """,
        "faqs": (
            (
                "Should I use this page for Athi River?",
                "No. Athi River has its own page. Use this page for Machakos town, or as the county starting point.",
            ),
            (
                "Do you confirm Machakos visits before booking?",
                "Yes. Every address is confirmed before a visit is booked. A WhatsApp message is an enquiry.",
            ),
            (
                "Can a shop in Machakos town request a clean?",
                "Yes. Send the rough size, the rooms and a time when the shop can be closed or quiet.",
            ),
            (
                "How do I get a quote?",
                f"Call {PHONE_DISPLAY} or WhatsApp the town, the service and a day that suits you.",
            ),
        ),
    },
    "athi-river": {
        "hero": (
            "Athi River bookings are apartments, houses, shops and offices. "
            "Say which one it is, and whether the clean is after building work."
        ),
        "local": (
            "Athi River is in Machakos County, beside the Nairobi Expressway and the old "
            "Mombasa Road. Flats, family houses and workplaces sit close together, so the "
            "first useful detail is the type of building, not only the town name."
        ),
        "extra": """
        <div class="copy">
          <p>An apartment clean needs the court or the building, the floor, and whether the lift works. A house needs the estate and the bedroom count. Say if the unit is empty for a handover.</p>
          <p>An office or a shop needs the rooms, the washrooms and a time when customers or staff are not using the floor. Do not describe a shop as a house. The hours and the quote follow different details.</p>
          <p>If builders have just left, ask for post-construction cleaning and list the rooms with dust on the tracks and the floors. That is heavier than a lived-in clean.</p>
          <p>Nearby pages: <a href="/cleaning-services/mlolongo/">Mlolongo and Syokimau</a>, <a href="/cleaning-services/kitengela/">Kitengela</a> and the county page for <a href="/cleaning-services/machakos/">Machakos</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "Is Athi River the same as Kitengela?",
                "No. They sit next to each other, but Athi River is in Machakos County and Kitengela is in Kajiado. Use the page for the town where the gate is.",
            ),
            (
                "Can I book an office clean in Athi River?",
                "Yes. Send the floor or the room count, the washrooms and the hours the rooms can be empty.",
            ),
            (
                "Do you clean after building work in Athi River?",
                "Yes. Say that builders have left, and list the rooms. That visit is quoted as post-construction cleaning.",
            ),
            (
                "How do I enquire?",
                f"WhatsApp the building type, the estate and the service, or call {PHONE_DISPLAY}.",
            ),
        ),
    },
    "muranga": {
        "hero": (
            "This page is for homes and town shops in Murang'a. Kenol and Kangari have "
            "their own pages if the property is in one of those towns."
        ),
        "local": (
            "Murang'a town is the county headquarters, north of Thika. Enquiries here are "
            "usually a family house or a shop in town. Name the estate or the street, and "
            "say whether the rooms are lived in or being handed over."
        ),
        "extra": """
        <div class="copy">
          <p>A house clean in Murang'a town follows the rooms you name: kitchen, bathrooms, floors and the bedrooms that need doing. A shop needs a time when the shutter can stay down, and a list of the rooms behind it.</p>
          <p>Carpet and sofa cleaning can be booked on their own. Say if the carpet is fitted or loose, and how many seats the sofa has.</p>
          <p>If the property is in Kenol or Kangari, use those pages: <a href="/cleaning-services/kenol/">Kenol</a> and <a href="/cleaning-services/kangari/">Kangari</a>. Thika is the nearest large town to the south: <a href="/cleaning-services/thika/">cleaning services in Thika</a>.</p>
          <p>Nairobi readers who landed here by mistake should start at the <a href="/cleaning-services/nairobi/">Nairobi page</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "Do you clean shops in Murang'a town?",
                "Yes. Send the rough size, the rooms and a time when the shop can be closed.",
            ),
            (
                "Should Kenol use this page?",
                "Kenol has its own page. Use this page for Murang'a town, or as the county starting point.",
            ),
            (
                "Can I book carpet cleaning in Murang'a?",
                "Yes. Say how many rooms, and whether the carpet is fitted or a loose rug.",
            ),
            (
                "How do I ask for a visit?",
                f"WhatsApp the town, the service and a preferred day, or call {PHONE_DISPLAY}.",
            ),
        ),
    },
    "juja": {
        "hero": (
            "Juja cleans are often student rentals and family houses around Kalimoni "
            "and Witeithie. Say which, and whether the rooms are empty."
        ),
        "local": (
            "Juja is in Kiambu County, between Ruiru and Thika. Rentals turn over around "
            "term dates, and family houses sit further into Kalimoni and Witeithie. "
            "Name the estate, and say if the clean is a handover."
        ),
        "extra": """
        <div class="copy">
          <p>A student rental is often a bedsitter or a small flat. Send the court, the room count and the date the keys change. A family house in Kalimoni or Witeithie needs the estate and the bedroom count.</p>
          <p>Nearby pages: <a href="/cleaning-services/ruiru/">Ruiru</a>, <a href="/cleaning-services/thika/">Thika</a> and the county page for <a href="/cleaning-services/kiambu/">Kiambu</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "Do you clean student rentals in Juja?",
                "Yes. Send the court, whether the rooms are empty, and the date you need them ready.",
            ),
            (
                "Is Juja covered from the Kiambu page?",
                "Yes. Kiambu is the county page. This page is for a property in Juja.",
            ),
            (
                "How do I book?",
                f"WhatsApp the estate and the service, or call {PHONE_DISPLAY}.",
            ),
            (
                "Can I book a move-out clean?",
                "Yes. Send the bedroom count, whether the place is furnished, and the key date.",
            ),
        ),
    },
    "kikuyu": {
        "hero": (
            "Kikuyu bookings are houses and rentals around Thogoto, Kinoo and Gikambura. "
            "Name the estate, not only the town."
        ),
        "local": (
            "Kikuyu is in Kiambu County, west of Nairobi on the road toward Naivasha. "
            "Thogoto, Kinoo and Gikambura are the names already listed for this town. "
            "A house in Kinoo and a rental near Thogoto are different directions."
        ),
        "extra": """
        <div class="copy">
          <p>Send the estate, the bedroom count and whether you want a regular clean, a one-off or a handover. If the road is shared by several courts, add the court name.</p>
          <p>The county page is <a href="/cleaning-services/kiambu/">Kiambu</a>. Nairobi is the <a href="/cleaning-services/nairobi/">city hub</a> if the property is still in the city.</p>
        </div>
        """,
        "faqs": (
            (
                "Which Kikuyu areas should I name?",
                "Thogoto, Kinoo and Gikambura are listed on this page. If yours is another estate, write it as people there say it.",
            ),
            (
                "Do you clean rentals in Kikuyu?",
                "Yes. Say if the clean is for a move-in or a move-out, and the key date if you have one.",
            ),
            (
                "How do I enquire?",
                f"WhatsApp the estate and the service, or call {PHONE_DISPLAY}.",
            ),
            (
                "Is Kikuyu in Nairobi?",
                "No. Kikuyu is in Kiambu County. Name Kikuyu so the reply is for the right town.",
            ),
        ),
    },
    "ongata-rongai": {
        "hero": (
            "Ongata Rongai cleans are often apartments in Tuala, Nkoroi, Gataka and Kware. "
            "Say the court, and whether the clean is between tenants."
        ),
        "local": (
            "Ongata Rongai is in Kajiado County, on Magadi Road. Many local roads are "
            "unpaved, so dust gets indoors in the dry months. Apartment courts turn over "
            "between tenants, and those handovers need the key date."
        ),
        "extra": """
        <div class="copy">
          <p>Tuala and Nkoroi are mostly apartments and townhouses. Nkoroi and Gataka courts should include the door number. A court name alone can match too many gates. Kware is further along, so write it as Kware rather than only Rongai.</p>
          <p>If the clean is between tenants, send the date the keys change and whether the flat will be empty. The county entry page is <a href="/cleaning-services/kitengela/">Kitengela</a>. Ngong and Kiserian have their own pages.</p>
        </div>
        """,
        "faqs": (
            (
                "Which Rongai areas should I name?",
                "Tuala, Nkoroi, Gataka and Kware are the names used on this page. Add the court and the door if you have them.",
            ),
            (
                "Do you do cleans between tenants in Rongai?",
                "Yes. Send the key date and whether the flat is empty or still furnished.",
            ),
            (
                "How do I book?",
                f"WhatsApp the court and the service, or call {PHONE_DISPLAY}.",
            ),
            (
                "Is Rongai in Nairobi?",
                "No. Ongata Rongai is in Kajiado County. Name Rongai so the reply is for the right town.",
            ),
        ),
    },
    "mlolongo": {
        "hero": (
            "Mlolongo and Syokimau share this page. Name which of the two the property "
            "is in, plus the court or the road."
        ),
        "local": (
            "Mlolongo is in Machakos County, on Mombasa Road. Syokimau sits beside it, "
            "closer to the Nairobi boundary, and Katani is the other name already listed "
            "here. A flat in Syokimau and a house in Mlolongo are different gates."
        ),
        "extra": """
        <div class="copy" id="syokimau">
          <h3>Syokimau</h3>
          <p>Syokimau does not have its own page. If the property is in Syokimau, say Syokimau in the first line, then the court or the road. Many bookings here are apartments and maisonettes. Send the floor, whether the lift works, and whether the unit is empty for a handover.</p>
          <p>Do not write only Mombasa Road. Several estates share that road, and the team still comes to the gate. If a caretaker controls the court, say how visitors are announced.</p>
          <p>Nearby pages: <a href="/cleaning-services/athi-river/">Athi River</a>, <a href="/cleaning-services/kitengela/">Kitengela</a> and <a href="/cleaning-services/machakos/">Machakos</a>.</p>
        </div>
        """,
        "faqs": (
            (
                "Do you cover Syokimau?",
                "Yes. Syokimau is covered on this Mlolongo page. Name Syokimau, the court and the service.",
            ),
            (
                "Is Mlolongo in Nairobi?",
                "No. Mlolongo is in Machakos County. Syokimau is covered here as well.",
            ),
            (
                "Can I book a move-out clean in Syokimau?",
                "Yes. Send the bedroom count, whether the flat is empty, and the key date.",
            ),
            (
                "How do I enquire?",
                f"WhatsApp Syokimau or Mlolongo, the court and the service, or call {PHONE_DISPLAY}.",
            ),
        ),
    },
}


def _faq_html(faqs):
    items = "".join(
        f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>"
        for q, a in faqs
    )
    return (
        '<section class="section faq-section" id="faq"><div class="center-heading">'
        '<p class="eyebrow"><span class="eyebrow-line"></span> GOOD TO KNOW</p>'
        "<h2>A few <em>questions.</em></h2></div>"
        f'<div class="faq-list">{items}</div></section>'
    )


def _replace_faq(page: str, faqs, path: str) -> str:
    page = re.sub(
        r'<section class="section faq-section" id="faq">.*?</section>',
        _faq_html(faqs),
        page,
        count=1,
        flags=re.S,
    )
    schema = faq_ld(list(faqs), path)
    tag = (
        '<script type="application/ld+json">'
        + json.dumps(schema, ensure_ascii=False).replace("</", "<\\/")
        + "</script>"
    )
    page = re.sub(
        r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "FAQPage".*?</script>',
        tag,
        page,
        count=1,
        flags=re.S,
    )
    return page


def _insert_county_link(page: str, slug: str) -> str:
    text = COUNTY_LINK.get(slug)
    if not text:
        county = None
        # generic line for other focus towns
        return page
    block = f'<p class="hero-description">{text}</p>'
    if block in page:
        return page
    return page.replace(
        '<div class="hero-actions">',
        block + '\n        <div class="hero-actions">',
        1,
    )


def rewrite_nairobi_hub(page: str) -> str:
    page = page.replace(
        '<p class="hero-description">For cleaning services across Kenya, start at the '
        '<a href="/">Cleaning Services Kenya homepage</a>.</p>\n        ',
        "",
        1,
    )
    page = re.sub(
        r'<p class="hero-description">We clean homes, apartments and workplaces in Nairobi\..*?</p>',
        '<p class="hero-description">Book a home clean, an office clean, carpet or sofa work, '
        "or a clean after a move or after builders leave. Name the estate. "
        "We confirm the address before a visit is booked.</p>",
        page,
        count=1,
    )
    toc = """
    <nav class="guide-toc" aria-label="On this page">
      <p>ON THIS PAGE</p>
      <ol>
        <li><a href="#choose">Which clean to ask for</a></li>
        <li><a href="#services">Services in Nairobi</a></li>
        <li><a href="#local">Parts of the city</a></li>
        <li><a href="#counties">Nearby counties</a></li>
        <li><a href="#faq">Questions</a></li>
      </ol>
    </nav>
    """
    choose = """
    <section class="section" id="choose">
      <div class="section-heading"><div><p class="eyebrow"><span class="eyebrow-line"></span> CHOOSING A CLEAN</p>
      <h2>Regular, deep, moving<br><em>or after builders.</em></h2></div></div>
      <div class="copy">
        <p>Ask for the clean that matches the state of the rooms. The names below are the ones we use when we reply.</p>
        <table class="guide-table">
          <caption>Pick the closest match. You can name more than one in the same message.</caption>
          <thead><tr><th>Ask for</th><th>When it fits</th><th>Page</th></tr></thead>
          <tbody>
            <tr><td>Regular house cleaning</td><td>A weekly or fortnightly visit that keeps the kitchen, bathrooms and floors in order.</td><td><a href="/house-cleaning/nairobi/">House cleaning in Nairobi</a></td></tr>
            <tr><td>Deep cleaning</td><td>The home has gone a long time, or guests are coming and the usual visit is not enough.</td><td><a href="/deep-cleaning/">Deep cleaning</a></td></tr>
            <tr><td>Move-in or move-out</td><td>Keys are changing hands and the unit needs to be ready for an inspection.</td><td><a href="/move-in-move-out-cleaning/">Move-in and move-out cleaning</a></td></tr>
            <tr><td>Post-construction</td><td>Builders or painters have just left dust on tracks, floors and fittings.</td><td><a href="/post-construction-cleaning/">Post-construction cleaning</a></td></tr>
          </tbody>
        </table>
        <p>Offices use <a href="/office-cleaning/nairobi/">office cleaning in Nairobi</a>. Fitted carpet and loose rugs use <a href="/carpet-cleaning/nairobi/">carpet cleaning in Nairobi</a>. Sofas use <a href="/sofa-cleaning/nairobi/">sofa cleaning in Nairobi</a>.</p>
      </div>
    </section>
    """
    local = """
    <section class="section local-section" id="local">
      <div class="section-heading"><div><p class="eyebrow"><span class="eyebrow-line"></span> PARTS OF THE CITY</p>
      <h2>Where in Nairobi<br><em>the property sits.</em></h2></div>
      <p class="section-intro">Name the estate. A Westlands flat, a Karen house and a Kasarani maisonette are different visits.</p></div>
      <div class="copy">
        <h3>West and central apartments and offices</h3>
        <p><a href="/cleaning-services/westlands/">Westlands</a>, <a href="/cleaning-services/parklands/">Parklands</a>, <a href="/cleaning-services/kilimani/">Kilimani</a>, <a href="/cleaning-services/kileleshwa/">Kileleshwa</a> and the <a href="/cleaning-services/nairobi-cbd/">CBD</a> are mostly flats, small offices and shops. Send the building, the floor and whether the lift works. Office jobs in these areas should say when the rooms can be empty.</p>
        <h3>Larger homes</h3>
        <p><a href="/cleaning-services/karen/">Karen</a>, <a href="/cleaning-services/lavington/">Lavington</a> and <a href="/cleaning-services/runda/">Runda</a> are more often houses, sometimes with a cottage or a DSQ. Say whether that smaller house is included, and who will open the gate.</p>
        <h3>South</h3>
        <p><a href="/cleaning-services/south-b/">South B</a>, <a href="/cleaning-services/south-c/">South C</a> and <a href="/cleaning-services/nairobi-west/">Nairobi West</a> mix flats and maisonettes. The floor and the bedroom count matter more than the estate name on its own.</p>
        <h3>East and northeast</h3>
        <p><a href="/cleaning-services/embakasi/">Embakasi</a> and <a href="/cleaning-services/kasarani/">Kasarani</a> cover a long stretch of estates off the main roads. Roysambu is covered on the Kasarani page. Write the estate as people there say it.</p>
      </div>
      <div class="areas-block" id="counties">
        <h3>Outside Nairobi County</h3>
        <p>Kiambu County starts at <a href="/cleaning-services/kiambu/">Kiambu</a>, with town pages for Thika, Ruiru and Juja. Kajiado starts at <a href="/cleaning-services/kitengela/">Kitengela</a>. Machakos starts at <a href="/cleaning-services/machakos/">Machakos</a>, with Athi River and Mlolongo nearby. Murang'a starts at <a href="/cleaning-services/muranga/">Murang'a</a>.</p>
      </div>
    </section>
    """
    if 'id="choose"' not in page:
        page = page.replace(
            '<section class="section services-section" id="services">',
            toc + choose + '<section class="section services-section" id="services">',
            1,
        )
    page = re.sub(
        r'<section class="section local-section" id="local">.*?</section>',
        local,
        page,
        count=1,
        flags=re.S,
    )
    faqs = (
        (
            "Which clean should I ask for?",
            "Ask for a regular clean for upkeep, a deep clean when the home needs more than that, a move clean when keys are changing, and post-construction cleaning after builders leave.",
        ),
        (
            "Do you clean offices as well as homes in Nairobi?",
            "Yes. Use the Nairobi office page for a workplace, and the Nairobi house page for a home. Name the estate either way.",
        ),
        (
            "Which counties outside Nairobi do you cover?",
            "Kiambu, Kajiado, Machakos and Murang'a, as well as Nairobi. Name the town. Availability is confirmed for the address.",
        ),
        (
            "How do I request a quote?",
            f"Call {PHONE_DISPLAY} or WhatsApp the estate, the service and a day that suits you. A message is an enquiry, not a booking.",
        ),
    )
    return _replace_faq(page, faqs, "/cleaning-services/nairobi/")


def apply_focus_town_page(page: str, slug: str, county: str) -> str:
    if slug == "nairobi":
        return rewrite_nairobi_hub(page)
    if slug not in FOCUS_TOWN_SLUGS:
        return page
    page = page.replace(
        '<p class="hero-description">For cleaning services across Kenya, start at the '
        '<a href="/">Cleaning Services Kenya homepage</a>.</p>\n        ',
        "",
        1,
    )
    copy = FOCUS_COPY.get(slug)
    if copy:
        page = re.sub(
            r'<p class="hero-description">We clean homes, apartments and workplaces in .*?</p>',
            f'<p class="hero-description">{html.escape(copy["hero"])}</p>',
            page,
            count=1,
        )
        extra = copy.get("extra") or ""
        kept = []
        for heading in ("Neighbourhoods in and around", "Nearby towns", "Main towns"):
            match = re.search(
                rf'<div class="areas-block"><h3>{re.escape(heading)}.*?</ul>(?:<p class="areas-note">.*?</p>)?</div>',
                page,
                flags=re.S,
            )
            if match:
                kept.append(match.group(0))
        local = (
            '<section class="section local-section" id="local"><div class="section-heading"><div>'
            '<p class="eyebrow"><span class="eyebrow-line"></span> YOUR AREA</p>'
            "<h2>Cleaning in <em>your area.</em></h2></div>"
            f'<p class="section-intro">{html.escape(copy["local"])}</p></div>'
            f"{extra}"
            + "".join(kept)
            + "</section>"
        )
        page = re.sub(
            r'<section class="section local-section" id="local">.*?</section>',
            local,
            page,
            count=1,
            flags=re.S,
        )
        page = _replace_faq(page, copy["faqs"], f"/cleaning-services/{slug}/")
    page = _insert_county_link(page, slug)
    if slug not in COUNTY_LINK:
        entry = COUNTY_ENTRY.get(county)
        if entry and entry[0] != slug:
            line = (
                f'<p class="hero-description">This town is in {html.escape(county)} County. '
                f'The county page is <a href="/cleaning-services/{entry[0]}/">cleaning services in {html.escape(entry[1])}</a>. '
                f'Nairobi is the <a href="/cleaning-services/nairobi/">city page</a>.</p>'
            )
            if line not in page:
                page = page.replace(
                    '<div class="hero-actions">',
                    line + '\n        <div class="hero-actions">',
                    1,
                )
    return page


def organization_area_served():
    return [
        {
            "@type": "AdministrativeArea",
            "name": name if name.endswith("Kenya") else f"{name}, Kenya",
        }
        for name in FOCUS_COUNTIES
    ]


def convert_estate_schema(page: str, slug: str, name: str) -> str:
    """Keep the shared business id, and put the estate on a Service node."""
    path = f"/cleaning-services/{slug}/"
    url = SITE_URL + path
    service = {
        "@context": "https://schema.org",
        "@type": "Service",
        "@id": f"{url}#service",
        "name": f"Cleaning services in {name}",
        "url": url,
        "areaServed": {
            "@type": "AdministrativeArea",
            "name": name,
            "containedInPlace": {"@type": "City", "name": "Nairobi"},
        },
        "provider": organization_ref(),
        "isPartOf": {"@id": f"{SITE_URL}/#website"},
    }
    tag = (
        '<script type="application/ld+json">'
        + json.dumps(service, ensure_ascii=False).replace("</", "<\\/")
        + "</script>"
    )
    page = re.sub(
        r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "ProfessionalService".*?</script>',
        tag,
        page,
        count=1,
        flags=re.S,
    )
    return page


def patch_estate_page(page: str, slug: str) -> str:
    names = dict(NAIROBI_AREA_PAGES)
    names.update(dict(KIAMBU_AREA_PAGES))
    name = names.get(slug)
    if not name:
        return page
    page = convert_estate_schema(page, slug, name)
    page = page.replace('href="/house-cleaning/">House cleaning', 'href="/house-cleaning/nairobi/">House cleaning')
    page = page.replace('href="/office-cleaning/">Office cleaning', 'href="/office-cleaning/nairobi/">Office cleaning')
    page = page.replace('href="/sofa-cleaning/">Sofa cleaning', 'href="/sofa-cleaning/nairobi/">Sofa cleaning')
    if slug in {"westlands", "nairobi-cbd", "parklands"}:
        page = page.replace(
            'href="/house-cleaning/nairobi/">House cleaning <span>',
            'href="/house-cleaning/nairobi/">House cleaning <span>',
        )
        if slug == "westlands" and "apartment and a small office" not in page:
            note = (
                '<p class="section-intro">A Westlands apartment and a small Westlands office are different bookings. '
                'Use <a href="/house-cleaning/nairobi/">house cleaning in Nairobi</a> for a flat, and '
                '<a href="/office-cleaning/nairobi/">office cleaning in Nairobi</a> for a workplace. '
                'The city overview is the <a href="/cleaning-services/nairobi/">Nairobi page</a>.</p>'
            )
            page = page.replace(
                '<section class="section local-section" id="local">',
                note + '\n    <section class="section local-section" id="local">',
                1,
            )
    if slug in {"karen", "runda", "lavington"}:
        page = page.replace(
            'href="/house-cleaning/">House cleaning <span>',
            'href="/house-cleaning/nairobi/">House cleaning <span>',
        )
    if slug == "kasarani" and 'id="roysambu"' not in page:
        block = """
    <section class="section" id="roysambu">
      <div class="section-heading"><div><p class="eyebrow"><span class="eyebrow-line"></span> ROYSAMBU</p>
      <h2>Roysambu flats<br><em>along Thika Road.</em></h2></div></div>
      <div class="copy">
        <p>Roysambu does not have its own page. If the flat is in Roysambu, say Roysambu, then the building or the court. Thika Road Mall is the landmark people use. The visit is still at the estate, not at the mall.</p>
        <p>Most Roysambu bookings are apartments. Send the floor, whether the lift works, and whether the unit is empty for a handover. Mwiki and Zimmerman stay on this Kasarani page as well. The city overview is the <a href="/cleaning-services/nairobi/">Nairobi page</a>. For a home clean, use <a href="/house-cleaning/nairobi/">house cleaning in Nairobi</a>.</p>
      </div>
    </section>
        """
        page = page.replace(
            '<section class="section local-section" id="local">',
            block + '\n    <section class="section local-section" id="local">',
            1,
        )
    if 'href="/cleaning-services/nairobi/"' not in page.split("<main>", 1)[-1][:2500]:
        page = page.replace(
            '<div class="hero-actions">',
            '<p class="hero-description">Back to the <a href="/cleaning-services/nairobi/">Nairobi cleaning page</a> if you are comparing estates.</p>\n        <div class="hero-actions">',
            1,
        )
    return page


def apply_focus_pages(base_dir: Path) -> None:
    towns = {}
    import csv

    with (base_dir / "towns.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            towns[row["slug"]] = row
    for slug, row in towns.items():
        if slug not in FOCUS_TOWN_SLUGS:
            continue
        path = base_dir / "cleaning-services" / slug / "index.html"
        original = path.read_text(encoding="utf-8")
        updated = apply_focus_town_page(original, slug, row["county"])
        if updated != original:
            path.write_text(updated, encoding="utf-8")
    for slug, name in list(NAIROBI_AREA_PAGES) + list(KIAMBU_AREA_PAGES):
        path = base_dir / "cleaning-services" / slug / "index.html"
        original = path.read_text(encoding="utf-8")
        updated = patch_estate_page(original, slug)
        if updated != original:
            path.write_text(updated, encoding="utf-8")
