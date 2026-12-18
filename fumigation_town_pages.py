"""Fumigation pages for towns that do not already have one.

Nairobi and Mombasa fumigation pages already exist and are not redefined here.
"""
from page_chrome import IMG_TEAM, PHONE_DISPLAY

from pest_pages import _area, _page, _trust

PHONE = PHONE_DISPLAY
TEAM_ALT = "A team of professional cleaners ready to work"


def _town(**kwargs):
    kwargs.setdefault("image", IMG_TEAM)
    kwargs.setdefault("image_alt", TEAM_ALT)
    kwargs.setdefault("service_type", "Fumigation")
    kwargs.setdefault("form_service", "Fumigation & pest control")
    kwargs.setdefault("locations", "listed")
    return _page(**kwargs)


TOWN_PAGES = [
    _town(
        slug="fumigation-nakuru",
        path="/fumigation/nakuru/",
        crumb="Nakuru",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Nakuru", "/fumigation/nakuru/")],
        title="Fumigation Services in Nakuru | Cleaning Services Kenya",
        description=(
            "Fumigation in Nakuru for Section 58, Milimani, Lanet and town properties. "
            f"We confirm the address first. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN NAKURU",
        h1_html="Fumigation services<br><em>in Nakuru.</em>",
        slogan_html="A treatment visit for one Nakuru property.",
        lead=(
            "Cleaning Services Kenya arranges fumigation in Nakuru at the house, flat or shop you name. "
            "Send the estate, the pest and the rooms."
        ),
        schema_name="Fumigation in Nakuru",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Nakuru.",
        booking_intro=(
            "Name the estate and the pest. Choose a one-off home or a shop contract. "
            f"The message opens in WhatsApp for you to send, or call {PHONE}."
        ),
        location_placeholder="Nakuru estate",
        locations_eyebrow="NAKURU AND NEARBY",
        locations_h2_html="Estates in Nakuru<br><em>and the next town.</em>",
        location_links_heading="Related pages",
        locations_note="Naivasha is not included in a Nakuru booking.",
        location_links=(
            ("/cleaning-services/nakuru/", "Nakuru cleaning"),
            ("/pest-control/nakuru/", "Nakuru pest control"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/fumigation/nairobi/", "Nairobi fumigation"),
            ("/cleaning-services/naivasha/", "Naivasha"),
            ("/guides/how-to-prepare-for-fumigation/", "Preparation guide"),
        ),
        cta_em="fumigation in Nakuru",
        trust_items=_trust("Across Nakuru"),
        area_served=_area("Nakuru", "Nakuru County, Kenya"),
        area_names=["Nakuru"],
        area_county="Nakuru County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/pest-control/nakuru/",
            "/cleaning-services/nakuru/",
            "/cleaning-services/naivasha/",
            "/guides/how-to-prepare-for-fumigation/",
            "/pest-control/termite-control/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/pest-control/nakuru/", "pest control in Nakuru"),
            ("/cleaning-services/nakuru/", "Nakuru cleaning page"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        sections=[
            {
                "id": "visit",
                "eyebrow": "THE VISIT",
                "h2_html": "One property<br><em>in Nakuru.</em>",
                "paragraphs": [
                    "Fumigation in Nakuru is booked for the address you send, not for a whole estate. Section 58 flats, Milimani bungalows, Lanet houses, Pipeline rentals and Free Area homes each need their own note: the rooms, the pest, and a person who can open the door. A town shop adds the hour the shutter can stay down.",
                    "Cooler highland air does not change the list. Kitchens, timber ceilings and shop stores are still the rooms people forget to mention. If you have seen wings on a sill in Milimani, say which room. If the report is a kitchen in Section 58, say whether the block shares a drain.",
                    "Choosing the service, as opposed to the day of the visit, is <a href=\"/pest-control/nakuru/\">pest control in Nakuru</a>. Other towns use <a href=\"/fumigation/\">fumigation across Kenya</a>. A general clean is the <a href=\"/cleaning-services/nakuru/\">Nakuru cleaning page</a>. The morning checklist is <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                ],
            },
            {
                "id": "nakuru-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "What the visit<br><em>follows.</em>",
                "paragraphs": [
                    "Someone opens the rooms you named. A ceiling hatch, a store and an SQ are included only if they were in the message. You are told which rooms were treated and when they can be used again. A later visit is a new enquiry.",
                    "Timber in older Nakuru houses is a frequent extra. Photograph mud or a hollow-sounding frame and add <a href=\"/pest-control/termite-control/\">termite control</a> if that is the main problem. Do not scrape the mud away before the photo.",
                ],
                "cards": [
                    ("Section 58", "Floor, kitchen, and whether the caretaker knows."),
                    ("Milimani", "Bungalow rooms and any timber ceiling."),
                    ("Lanet and Free Area", "The house plus a store or an outdoor kitchen."),
                    ("Town shops", "The hour the door can close, and the dry goods."),
                ],
            },
            {
                "id": "nakuru-local",
                "eyebrow": "HOW NAKURU BUILDINGS DIFFER",
                "h2_html": "A flat, a bungalow<br><em>or a town duka.</em>",
                "paragraphs": [
                    "Nakuru sits between the lake and the farms, and the buildings show that mix. A Section 58 flat may only need the kitchen and the corridor cupboard. A Milimani bungalow may need the ceiling as well as the bedrooms. Pipeline rentals often want the visit while the furniture is still in the room, because the next tenant has a date. Write that date if you have it. Lanet and Free Area houses should mention an outdoor kitchen if one was added later.",
                    "Shops near the market close at different times. A hardware duka and a food store should not be described the same way. Say what is on the shelves. Gnawed grain belongs with a note that the pest may be rodents. Wings on a sill belong with timber. If you are unsure, send both photos and the reply can split the lines.",
                    "The contract toggle matters. A single bungalow is Residential — One-off. A lodging with several rooms, or a row of dukas under one landlord, is Commercial — Monthly/Quarterly Contract. Pick Hotel, Restaurant or Other commercial. The WhatsApp message then carries the commercial flag instead of a home lead.",
                    "After the visit, leave the skirting until you are told the rooms can be cleaned. A house clean can follow from the Nakuru cleaning page once that is allowed. If the gate is actually in Naivasha, send that town instead. It is not the same booking as a Nakuru estate.",
                ],
            },
            {
                "id": "nakuru-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Prepare the<br><em>Nakuru property.</em>",
                "paragraphs": [
                    "The same short list works for a flat and a bungalow. A shop adds the closing time.",
                ],
                "bullets": [
                    "Estate name and the pest",
                    "Rooms, including a store or ceiling if you want them",
                    "Open food in closed containers",
                    "Pets in a room that is not on the list",
                    "A person who can open every door",
                    "Home one-off, or a shop on a commercial contract",
                ],
            },
        ],
        place_paragraphs=[
            "Nakuru County is the area on this page. Naivasha has its own cleaning page and is confirmed separately. Nairobi fumigation is a different city.",
            "We come to the property. Write the estate the way you would give directions to a relative.",
        ],
        steps=[
            ("Send the estate", "Pest, rooms, and home or shop."),
            ("We confirm Nakuru", "Nothing is booked until that address is accepted."),
            ("We treat the listed rooms", "Someone on site opens them."),
        ],
        faqs=[
            ("Do you offer fumigation in Nakuru?", "Yes. Send the estate, the pest and the property type. We confirm the address first."),
            ("Which estates can enquire?", "Section 58, Milimani, Lanet, Pipeline and Free Area are common. Other Nakuru estates can ask."),
            ("Is this the same as the pest-control page?", "The pest-control page helps you choose the brief. This page is the treatment visit."),
            ("Can a town shop close for the visit?", "Yes. Send the hour the shutter can be down and choose the commercial option."),
            ("Does Nakuru include Naivasha?", "No. Naivasha is its own enquiry."),
            ("How should we prepare?", "Close up open food, list every room, and have someone there to open them. The preparation guide has the longer list."),
        ],
    ),
    _town(
        slug="fumigation-kisumu",
        path="/fumigation/kisumu/",
        crumb="Kisumu",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Kisumu", "/fumigation/kisumu/")],
        title="Fumigation Services in Kisumu | Cleaning Services Kenya",
        description=(
            "Fumigation in Kisumu for Milimani, Kondele, Nyalenda, Mamboleo and "
            f"lakeside kitchens. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN KISUMU",
        h1_html="Fumigation services<br><em>in Kisumu.</em>",
        slogan_html="A treatment visit beside the lake, for one building.",
        lead=(
            "Kisumu fumigation is arranged at the property. Damp ground-floor rooms and lakeside kitchens need the area and the pest named clearly."
        ),
        schema_name="Fumigation in Kisumu",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Kisumu.",
        booking_intro=(
            "Name the area and the pest. A hotel or restaurant should choose the commercial contract. "
            f"Call {PHONE} or review the message in WhatsApp before you send it."
        ),
        location_placeholder="Kisumu area",
        locations_eyebrow="KISUMU AREAS",
        locations_h2_html="Milimani to Kibuye,<br><em>and the lake.</em>",
        location_links_heading="Kisumu pages",
        locations_note="A property outside Kisumu needs its own town in the message.",
        location_links=(
            ("/cleaning-services/kisumu/", "Kisumu cleaning"),
            ("/pest-control/kisumu/", "Kisumu pest control"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/fumigation/nakuru/", "Nakuru fumigation"),
            ("/fumigation/eldoret/", "Eldoret fumigation"),
            ("/guides/how-to-prepare-for-fumigation/", "Preparation guide"),
        ),
        cta_em="fumigation in Kisumu",
        trust_items=_trust("Across Kisumu"),
        area_served=_area("Kisumu", "Kisumu County, Kenya"),
        area_names=["Kisumu"],
        area_county="Kisumu County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/pest-control/kisumu/",
            "/cleaning-services/kisumu/",
            "/pest-control/cockroach-control/",
            "/guides/how-to-prepare-for-fumigation/",
            "/guides/bed-bugs-and-cockroaches-kenya/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/pest-control/kisumu/", "pest control in Kisumu"),
            ("/cleaning-services/kisumu/", "Kisumu cleaning page"),
            ("/pest-control/cockroach-control/", "cockroach control"),
        ],
        sections=[
            {
                "id": "lake-visit",
                "eyebrow": "ONE BUILDING",
                "h2_html": "Fumigation in Kisumu<br><em>for one building.</em>",
                "paragraphs": [
                    "Milimani houses, Kondele rentals, Nyalenda rooms, Mamboleo homes and places around Kibuye are not one route on one ticket. Tell us the area, whether the floor is on the ground, and if a yard holds water after rain. Lakeside kitchens and stores are the rooms that come up most often, because the air stays moist.",
                    "A guest wing needs empty keys. A family nyumba needs someone who lives there or holds the key. Write which. The service overview is <a href=\"/pest-control/kisumu/\">pest control in Kisumu</a>. National bookings use <a href=\"/fumigation/\">fumigation across Kenya</a>. A clean of the same rooms, after you are told they can be cleaned, starts on the <a href=\"/cleaning-services/kisumu/\">Kisumu cleaning page</a>.",
                    "If the kitchen is the whole story, read <a href=\"/pest-control/cockroach-control/\">cockroach control</a> as well. Bedroom signs are in <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">bed bugs and cockroaches</a>. Prepare with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                ],
            },
            {
                "id": "kisumu-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "Rooms you named,<br><em>and no others.</em>",
                "paragraphs": [
                    "The visit follows the list. A store behind a lakeside restaurant is included only when you wrote it down. You are told when the kitchen or the guest room can be used again. Washing the edges before that can undo the visit.",
                    "Nairobi's page, if the property is actually there, is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. Do not send a Kisumu address to that page.",
                ],
                "cards": [
                    ("Milimani", "House rooms and any ground-floor store."),
                    ("Kondele rentals", "How many rooms, and the handover day."),
                    ("Kibuye shops", "The hour the shutter is down."),
                    ("Lakeside kitchens", "After service, plus the dry store."),
                ],
            },
            {
                "id": "kisumu-local",
                "eyebrow": "LAKESIDE DETAIL",
                "h2_html": "Damp rooms,<br><em>guest wings and rentals.</em>",
                "paragraphs": [
                    "Kisumu's lake keeps ground floors damp long after a shower has passed. Say if the report started after the rains, and whether a yard still holds water. A Milimani house with a dry upper floor and a wet store is a different list from a Kondele rental where every room is on one level. Nyalenda and Mamboleo should be named as themselves, not as 'near town'.",
                    "Hotels and restaurants along the lake need two clocks. Guest rooms are easier in the morning, when keys are empty. Kitchens are easier after the last service. Write both if both are in the brief. A Kibuye shop should say when the shutter can stay down, and whether the goods are food. Gnawed packets in a food store are a rodent note. Insects along a drain are a kitchen note.",
                    "Choose Residential — One-off for a family nyumba. Choose the commercial contract for a lodging, a restaurant or a host with more than one key. The message will say COMMERCIAL CONTRACT, so the lead is not read as a house call. Someone must still be on site to open the rooms you named.",
                    "Do not mop the treated edges the same afternoon. When you are told the rooms can be cleaned, the Kisumu cleaning page is the place to ask for that second job. A property in Nakuru or Eldoret should use those fumigation pages instead of stretching a Kisumu booking across the region. Name the estate even if you think the lake is landmark enough.",
                ],
            },
            {
                "id": "kisumu-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Open the rooms<br><em>by the lake.</em>",
                "paragraphs": [
                    "Have one person who can stay and open each door on the list.",
                ],
                "bullets": [
                    "Area and pest",
                    "Kitchen, store, guest rooms or the yard",
                    "Open food packed away",
                    "Guest dates if a room must be empty",
                    "Commercial contract for a hotel or restaurant",
                    "Residential one-off for a family home",
                ],
            },
        ],
        place_paragraphs=[
            "Kisumu County is the county for this page. Nakuru and Eldoret have their own fumigation pages if that is where the building actually sits.",
            "We visit the property. Send a landmark only as a way to find the gate, and still name the estate.",
        ],
        steps=[
            ("Name the area", "Pest, rooms, home or business."),
            ("We confirm the address", "A yes or no for that part of Kisumu."),
            ("We come to the building", "The listed rooms are opened."),
        ],
        faqs=[
            ("Do you offer fumigation in Kisumu?", "Yes. Send the area, the pest and the property type. We confirm the property before booking."),
            ("Which areas are common?", "Milimani, Kondele, Nyalenda, Mamboleo and Kibuye. Other Kisumu estates can ask."),
            ("Can a lakeside hotel book?", "Yes. Choose the commercial contract and select Hotel."),
            ("Is the pest-control page different?", "Yes. That page is the overview. This page is the treatment visit."),
            ("Do I need the preparation guide?", "It helps. Use it on the morning of the visit."),
            ("Will a Nairobi booking cover Kisumu?", "No. Each city is confirmed on its own."),
        ],
    ),
    _town(
        slug="fumigation-eldoret",
        path="/fumigation/eldoret/",
        crumb="Eldoret",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Eldoret", "/fumigation/eldoret/")],
        title="Fumigation Services in Eldoret | Cleaning Services Kenya",
        description=(
            "Fumigation in Eldoret for Elgon View, Pioneer, Kapsoya, Kimumu and "
            f"Langas, plus town stores. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN ELDORET",
        h1_html="Fumigation services<br><em>in Eldoret.</em>",
        slogan_html="Highland houses, student rentals and grain-town stores.",
        lead=(
            "Eldoret mixes family houses, rented rooms and stores that hold food. "
            "Fumigation is booked for the one you name, in Uasin Gishu."
        ),
        schema_name="Fumigation in Eldoret",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Eldoret.",
        booking_intro=(
            "Name Elgon View, Pioneer, Kapsoya, Kimumu, Langas or another estate, and the pest. "
            f"A store should choose the commercial option. Call {PHONE} or use WhatsApp."
        ),
        location_placeholder="Eldoret estate",
        locations_eyebrow="ELDORET ESTATES",
        locations_h2_html="Elgon View to Langas,<br><em>and the stores.</em>",
        location_links_heading="Eldoret pages",
        locations_note="A farm outside town should still name the nearest estate you would give a driver.",
        location_links=(
            ("/cleaning-services/eldoret/", "Eldoret cleaning"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/fumigation/nakuru/", "Nakuru fumigation"),
            ("/fumigation/kisumu/", "Kisumu fumigation"),
            ("/pest-control/", "Pest control"),
            ("/pest-control/rodent-control/", "Rodent control"),
        ),
        cta_em="fumigation in Eldoret",
        trust_items=_trust("Across Eldoret"),
        area_served=_area("Eldoret", "Uasin Gishu County, Kenya"),
        area_names=["Eldoret"],
        area_county="Uasin Gishu County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/cleaning-services/eldoret/",
            "/pest-control/",
            "/pest-control/rodent-control/",
            "/guides/how-to-prepare-for-fumigation/",
            "/fumigation/nakuru/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/cleaning-services/eldoret/", "Eldoret cleaning page"),
            ("/pest-control/rodent-control/", "rodent control"),
            ("/pest-control/", "pest control across Kenya"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        sections=[
            {
                "id": "eldoret-visit",
                "eyebrow": "A HIGHLAND TOWN",
                "h2_html": "Fumigation in Eldoret<br><em>by estate.</em>",
                "paragraphs": [
                    "Elgon View houses, Pioneer rentals, Kapsoya homes, Kimumu and Langas rooms do not share a visit. Student rentals turn over often, so say if furniture stays and when the room is empty. Family houses should mention a store or a timber ceiling if that is where you have seen activity.",
                    "Eldoret's stores and market-side shops report gnawed bags more often than a quiet estate does. If that is the job, say rats or mice if you know, and read <a href=\"/pest-control/rodent-control/\">rodent control</a>. The national page is <a href=\"/pest-control/\">pest control across Kenya</a>, and fumigation for other towns is <a href=\"/fumigation/\">fumigation across Kenya</a>.",
                    "A general clean of the same house is the <a href=\"/cleaning-services/eldoret/\">Eldoret cleaning page</a>. Prepare the rooms with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>. If the building is in Nairobi, use <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a> instead.",
                ],
            },
            {
                "id": "eldoret-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "Rentals, houses<br><em>and a closed store.</em>",
                "paragraphs": [
                    "The person with the key should know the room list. A rental with a landlord who lives elsewhere still needs someone on site. A shop needs the shutter down for the time you offered.",
                    "You are told which rooms were treated. A follow-up, if the pest needs one, is agreed in the reply rather than assumed.",
                ],
                "cards": [
                    ("Elgon View", "Family house, and any ceiling you want included."),
                    ("Pioneer and Langas", "Rented rooms, furniture that stays, and the empty day."),
                    ("Kapsoya and Kimumu", "The house plus a kitchen or a store."),
                    ("Town stores", "What was gnawed, and the hour the door can close."),
                ],
            },
            {
                "id": "eldoret-local",
                "eyebrow": "HOUSES, ROOMS AND STORES",
                "h2_html": "What Eldoret<br><em>messages leave out.</em>",
                "paragraphs": [
                    "Eldoret rentals turn over with the academic calendar, and Pioneer and Langas rooms are the ones that mention a mattress left by the last tenant. Say if the bed stays. Elgon View houses are more often a family brief: a kitchen, a store and sometimes a timber ceiling. Kapsoya and Kimumu should say which of those they are, because a rented room and a family house are not the same length of visit.",
                    "Stores in this town hold grain, flour and shop stock. If the night guard has seen an animal, quote the guard rather than a rumour. Say rats or mice if the animal was seen, or 'signs only' if you have droppings and torn packets. A ceiling above a duka is a different wall from a store at the back of a house. List the one you mean, or list both.",
                    "The form should match the building. Residential — One-off is the family house and the single rented room. Commercial — Monthly/Quarterly Contract is the shop, the lodging or a landlord with several doors. Pick the business type so the WhatsApp line shows a commercial lead. A second shop in another estate is a second line, not a footnote.",
                    "Pack food into closed containers before the day, including staff snacks in a store. Have the person with the padlock on site. After the visit, wait to hear which rooms can be cleaned. The Eldoret cleaning page is for that later job, not a substitute for the treatment.",
                ],
            },
            {
                "id": "eldoret-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "What Eldoret<br><em>enquiries should include.</em>",
                "paragraphs": [
                    "The estate name places the job. The pest places the method.",
                ],
                "bullets": [
                    "Estate and pest",
                    "House, rental or store",
                    "Rooms, including a ceiling if you have looked",
                    "Food in closed containers",
                    "The day a rental is empty",
                    "Residential one-off or a commercial store contract",
                ],
            },
        ],
        place_paragraphs=[
            "Uasin Gishu is the county. Nakuru and Kisumu fumigation pages are for those towns, not for an Eldoret estate.",
            "We come to the property. There is no town-centre counter.",
        ],
        steps=[
            ("Describe the building", "Estate, pest, rental or store."),
            ("We confirm Eldoret", "You hear whether that address can be taken."),
            ("The listed rooms are treated", "Someone there opens them."),
        ],
        faqs=[
            ("Do you offer fumigation in Eldoret?", "Yes. Send the estate, the pest and the property type. We confirm the address first."),
            ("Which estates can ask?", "Elgon View, Pioneer, Kapsoya, Kimumu and Langas are the usual names. Others in Eldoret can enquire."),
            ("Can a rented room be done between tenants?", "Yes. Say the empty day and whether the furniture stays."),
            ("Do stores use a different option on the form?", "Yes. Choose Commercial — Monthly/Quarterly Contract for a shop or a repeating round."),
            ("Is rodent control a separate page?", "Yes. Use it when gnawed packets are the main sign, and still book the visit here or from that page."),
            ("How do we prepare?", "Follow the preparation guide, pack food away, and have someone to open the rooms."),
        ],
    ),
    _town(
        slug="fumigation-thika",
        path="/fumigation/thika/",
        crumb="Thika",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Thika", "/fumigation/thika/")],
        title="Fumigation Services in Thika | Cleaning Services Kenya",
        description=(
            "Fumigation in Thika for Makongeni, Section 9, Landless and Ngoingwa "
            f"homes and workplaces. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN THIKA",
        h1_html="Fumigation services<br><em>in Thika.</em>",
        slogan_html="Homes and workplaces in an industrial town.",
        lead=(
            "Thika mixes family houses with workshops and small factories. "
            "Fumigation is for the building you name, in Kiambu County."
        ),
        schema_name="Fumigation in Thika",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Thika.",
        booking_intro=(
            "Name Makongeni, Section 9, Landless, Ngoingwa or another estate, plus the pest. "
            f"A workplace should choose the commercial contract. Call {PHONE} or WhatsApp."
        ),
        location_placeholder="Thika estate",
        locations_eyebrow="THIKA AND THE ROAD",
        locations_h2_html="Thika estates<br><em>and nearby towns.</em>",
        location_links_heading="Nearby pages",
        locations_note="Juja and Ruiru are separate towns.",
        location_links=(
            ("/cleaning-services/thika/", "Thika cleaning"),
            ("/fumigation/ruiru/", "Ruiru fumigation"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/fumigation/nairobi/", "Nairobi fumigation"),
            ("/cleaning-services/juja/", "Juja"),
            ("/pest-control/", "Pest control"),
        ),
        cta_em="fumigation in Thika",
        trust_items=_trust("Across Thika"),
        area_served=_area("Thika", "Kiambu County, Kenya"),
        area_names=["Thika"],
        area_county="Kiambu County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/fumigation/ruiru/",
            "/cleaning-services/thika/",
            "/cleaning-services/juja/",
            "/pest-control/",
            "/guides/how-to-prepare-for-fumigation/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/cleaning-services/thika/", "Thika cleaning page"),
            ("/fumigation/ruiru/", "fumigation in Ruiru"),
            ("/pest-control/", "pest control across Kenya"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        sections=[
            {
                "id": "thika-visit",
                "eyebrow": "AN INDUSTRIAL TOWN",
                "h2_html": "A house or a<br><em>workplace in Thika.</em>",
                "paragraphs": [
                    "Makongeni, Section 9, Landless and Ngoingwa are the estates people name. A family house and a small factory on the same road are different bookings. For a house, list the kitchen, any SQ and a store. For a workplace, list the canteen, the changing room and the bay where staff eat, and offer an hour those rooms are empty.",
                    "Thika is close enough to Nairobi that people sometimes write the wrong city. If the gate is in Thika, use this page. If it is in Ruiru, use <a href=\"/fumigation/ruiru/\">fumigation in Ruiru</a>. Nairobi is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. Everything else can start at <a href=\"/fumigation/\">fumigation across Kenya</a>.",
                    "The pest overview is <a href=\"/pest-control/\">pest control across Kenya</a>. A general clean is the <a href=\"/cleaning-services/thika/\">Thika cleaning page</a>. Juja has its own cleaning page and is not part of a Thika visit. Prepare with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                ],
            },
            {
                "id": "thika-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "Empty rooms,<br><em>then the visit.</em>",
                "paragraphs": [
                    "Workplaces should have a supervisor who can open the canteen and the store. Homes should have someone who can open the kitchen and the SQ. The visit does not add a room at the door.",
                    "Choose Residential — One-off for the house. Choose Commercial — Monthly/Quarterly Contract for a factory, a workshop office or a row of shops that wants a return visit.",
                ],
                "cards": [
                    ("Makongeni and Section 9", "House rooms and any shared drain."),
                    ("Landless and Ngoingwa", "The kitchen, the store and who opens the gate."),
                    ("Workplaces", "Canteen, store and the hour the shift is out."),
                    ("Shops", "The shutter time and what is stored."),
                ],
            },
            {
                "id": "thika-local",
                "eyebrow": "HOUSES AND WORKPLACES",
                "h2_html": "Thika is not<br><em>only a residential town.</em>",
                "paragraphs": [
                    "A house in Makongeni or Section 9 is usually a kitchen, a store and sometimes an SQ. Landless and Ngoingwa follow the same idea, with a gate someone in the family can open. A workplace on the industrial edge is a canteen, a changing room and a bay where people eat, and it needs an hour when the shift is out. If you send only the word 'Thika', the reply has to ask which of those buildings you mean.",
                    "Small factories sometimes have a separate office with a tea station and a production floor that should not be entered. Say so. A row of shops under one roof should list which shutters are yours. Food shops and hardware shops on the same plot still need their own notes, because what is stored changes the brief.",
                    "Use Residential — One-off for the family house. Use Commercial — Monthly/Quarterly Contract for the workplace, and pick Office, Restaurant or Other commercial. That flag is what keeps a factory lead out of the home inbox. Juja and Ruiru are close on the map and still not included. If the gate is in one of those towns, use their pages.",
                    "Have a supervisor or a resident who can stay for the visit. Open food, including a staff lunch in a canteen, should be in closed containers. When the rooms can be cleaned afterwards, ask from the Thika cleaning page. Do not wash the treated edges the same day unless you have been told to. A photo of the canteen or the kitchen helps the reply.",
                ],
            },
            {
                "id": "thika-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "A Thika list<br><em>for the first message.</em>",
                "paragraphs": [
                    "These points are enough to tell a house from a workplace.",
                ],
                "bullets": [
                    "Estate or workplace name",
                    "Pest and rooms",
                    "Home or commercial contract",
                    "The hour a canteen is empty",
                    "Food packed away",
                    "A person who can open every door",
                ],
            },
        ],
        place_paragraphs=[
            "Thika sits in Kiambu County. Ruiru and Juja are neighbours with their own pages. Do not assume one booking covers the next town along the road.",
            "We come to the building you name.",
        ],
        steps=[
            ("House or workplace", "Estate, pest, and the empty hour if people work there."),
            ("We confirm Thika", "A yes or no for that address."),
            ("The listed rooms are treated", "A supervisor or a resident opens them."),
        ],
        faqs=[
            ("Do you offer fumigation in Thika?", "Yes. Send the estate or workplace, the pest and the property type."),
            ("Which estates are on the list?", "Makongeni, Section 9, Landless and Ngoingwa. Other parts of Thika can ask."),
            ("Can a factory canteen be included?", "Yes, if you name it and give an hour it is empty. Choose the commercial contract."),
            ("Is Ruiru part of this page?", "No. Ruiru has its own fumigation page."),
            ("Is Juja included?", "No. Use the Juja cleaning page and say that you need fumigation."),
            ("How do we prepare?", "Use the preparation guide, pack food away, and have someone to open the rooms."),
        ],
    ),
    _town(
        slug="fumigation-ruiru",
        path="/fumigation/ruiru/",
        crumb="Ruiru",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Ruiru", "/fumigation/ruiru/")],
        title="Fumigation Services in Ruiru | Cleaning Services Kenya",
        description=(
            "Fumigation in Ruiru for Membley, Kamakis, Mwihoko and Githurai 45 "
            f"apartments and houses. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN RUIRU",
        h1_html="Fumigation services<br><em>in Ruiru.</em>",
        slogan_html="New apartments and family houses on the commuter side of Nairobi.",
        lead=(
            "Ruiru keeps adding flats and townhouses. Fumigation is booked for one of them, not for a whole court of houses."
        ),
        schema_name="Fumigation in Ruiru",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Ruiru.",
        booking_intro=(
            "Name Membley, Kamakis, Mwihoko, Githurai 45 or the court, plus the pest. "
            f"Call {PHONE} or send the WhatsApp message after you check the contract type."
        ),
        location_placeholder="Ruiru estate",
        locations_eyebrow="RUIRU ESTATES",
        locations_h2_html="Membley, Kamakis<br><em>and the bypass.</em>",
        location_links_heading="Ruiru pages",
        locations_note="Thika and Nairobi are different bookings.",
        location_links=(
            ("/cleaning-services/ruiru/", "Ruiru cleaning"),
            ("/fumigation/thika/", "Thika fumigation"),
            ("/fumigation/nairobi/", "Nairobi fumigation"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/pest-control/nairobi/", "Nairobi pest control"),
            ("/guides/how-to-prepare-for-fumigation/", "Preparation guide"),
        ),
        cta_em="fumigation in Ruiru",
        trust_items=_trust("Across Ruiru"),
        area_served=_area("Ruiru", "Kiambu County, Kenya"),
        area_names=["Ruiru"],
        area_county="Kiambu County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/fumigation/thika/",
            "/cleaning-services/ruiru/",
            "/pest-control/",
            "/pest-control/cockroach-control/",
            "/guides/how-to-prepare-for-fumigation/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/cleaning-services/ruiru/", "Ruiru cleaning page"),
            ("/fumigation/thika/", "fumigation in Thika"),
            ("/pest-control/", "pest control across Kenya"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        sections=[
            {
                "id": "ruiru-visit",
                "eyebrow": "A COMMUTER TOWN",
                "h2_html": "Fumigation in Ruiru<br><em>for one home.</em>",
                "paragraphs": [
                    "Membley, Kamakis, Mwihoko and Githurai 45 are full of new apartments and townhouses. People leave early and get back late, which is why the visit has to be booked for a day someone can actually open the door. Tell us the court or the estate, the floor, and whether a caretaker holds a spare key.",
                    "New kitchens still share drains. If the flat above has mentioned cockroaches, say so. The brief for that pest is <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. The overview is <a href=\"/pest-control/\">pest control across Kenya</a>. Other towns use <a href=\"/fumigation/\">fumigation across Kenya</a>.",
                    "Thika is the next large town and has <a href=\"/fumigation/thika/\">fumigation in Thika</a>. Nairobi is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. A general clean is the <a href=\"/cleaning-services/ruiru/\">Ruiru cleaning page</a>. Prepare with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                ],
            },
            {
                "id": "ruiru-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "A key, a floor<br><em>and the rooms.</em>",
                "paragraphs": [
                    "Apartments need the floor and a working lift noted in the message. Townhouses need the rooms that actually have activity, not every bedroom by default. You are told when those rooms can be used again.",
                    "A short-stay unit in a new court should send the gap between guests and can choose the commercial option with Airbnb / short stay. A family home stays on Residential — One-off.",
                ],
                "cards": [
                    ("Membley and Kamakis", "Apartment floor, or the townhouse rooms."),
                    ("Mwihoko", "The house and any store at the back."),
                    ("Githurai 45", "The building name and who opens the gate."),
                    ("A new court", "Door number, not just the developer name."),
                ],
            },
            {
                "id": "ruiru-local",
                "eyebrow": "NEW COURTS",
                "h2_html": "Door numbers,<br><em>not just the developer.</em>",
                "paragraphs": [
                    "Ruiru courts are often known by a developer name that covers dozens of doors. The visit needs the door number, the floor and whether the lift is working. Membley and Kamakis apartments should say if a caretaker must be called before the gate opens. Mwihoko houses should say if there is a store at the back. Githurai 45 should include the building name people on the road actually use.",
                    "New kitchens share drains even when the paint is fresh. If the flat above has the same complaint, say so, and say whether that neighbour wants their own door on the list. A townhouse with three floors should name which floors have activity. An empty unit that has never been occupied is a different job from a family that moved in last month. Say which.",
                    "Commuters need a day someone is home, or a relative with the key who will stay. A short-stay unit in a new court should send the gap between guests and choose the commercial option with Airbnb / short stay. A family home stays on Residential — One-off. Mixing those up is how a host's lead is read as a one-off house call.",
                    "Thika and Kasarani are nearby and have their own pages. Do not send a Ruiru court as a Nairobi CBD job. After the visit, wait for the word on when the rooms can be cleaned, then use the Ruiru cleaning page if you want that second booking. Include a phone number for the person who will actually open the door that day, and say if the lift is out of use or the gate code has changed.",
                ],
            },
            {
                "id": "ruiru-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "What to send<br><em>from Ruiru.</em>",
                "paragraphs": [
                    "Commuter households should pick a day someone is home, or name the person with the key.",
                ],
                "bullets": [
                    "Estate or court, and the floor",
                    "Pest and rooms",
                    "Caretaker, if a shared drain is included",
                    "Food packed away",
                    "Pets and where they wait",
                    "One-off home or a short-stay contract",
                ],
            },
        ],
        place_paragraphs=[
            "Ruiru is in Kiambu County, on the commuter side of Nairobi. A house in Thika or a flat in Kasarani should use those pages instead.",
            "We come to the court. Send the door number.",
        ],
        steps=[
            ("Name the court", "Estate, floor, pest, home or short stay."),
            ("We confirm Ruiru", "Nothing is booked until that address is accepted."),
            ("Someone opens the door", "You, a relative or the caretaker."),
        ],
        faqs=[
            ("Do you offer fumigation in Ruiru?", "Yes. Send the estate, the pest and the property type. We confirm the address first."),
            ("Which areas are common?", "Membley, Kamakis, Mwihoko and Githurai 45. Other Ruiru courts can ask."),
            ("Can a new apartment block enquire?", "Yes. Give the door numbers you want, not only the name of the court."),
            ("Is Thika included?", "No. Thika has its own fumigation page."),
            ("Is this Nairobi?", "No. Nairobi fumigation is a separate page, even though many Ruiru residents work in the city."),
            ("How do we prepare?", "Use the preparation guide and have someone who can open the flat."),
        ],
    ),
    _town(
        slug="fumigation-kitengela",
        path="/fumigation/kitengela/",
        crumb="Kitengela",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Kitengela", "/fumigation/kitengela/")],
        title="Fumigation Services in Kitengela | Cleaning Services Kenya",
        description=(
            "Fumigation in Kitengela, Kajiado, for houses and new builds along "
            f"Namanga Road. Tell us the stage or estate. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN KITENGELA",
        h1_html="Fumigation services<br><em>in Kitengela.</em>",
        slogan_html="Houses and new builds along Namanga Road.",
        lead=(
            "Kitengela addresses are often a stage on Namanga Road plus an estate name. "
            "Send both, and the pest, so the visit can be confirmed."
        ),
        schema_name="Fumigation in Kitengela",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Kitengela.",
        booking_intro=(
            "Tell us the stage or the estate, and the pest. "
            f"A one-off home is the usual choice. Call {PHONE} or continue on WhatsApp."
        ),
        location_placeholder="Kitengela stage or estate",
        locations_eyebrow="KITENGELA AND NEIGHBOURS",
        locations_h2_html="Namanga Road,<br><em>Athi River and Rongai.</em>",
        location_links_heading="Nearby pages",
        locations_note="Athi River, Isinya and Ongata Rongai are confirmed separately.",
        location_links=(
            ("/cleaning-services/kitengela/", "Kitengela cleaning"),
            ("/cleaning-services/athi-river/", "Athi River"),
            ("/cleaning-services/isinya/", "Isinya"),
            ("/fumigation/ongata-rongai/", "Ongata Rongai fumigation"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/fumigation/nairobi/", "Nairobi fumigation"),
        ),
        cta_em="fumigation in Kitengela",
        trust_items=_trust("Across Kitengela"),
        area_served=_area("Kitengela", "Kajiado County, Kenya"),
        area_names=["Kitengela"],
        area_county="Kajiado County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/fumigation/ongata-rongai/",
            "/cleaning-services/kitengela/",
            "/cleaning-services/athi-river/",
            "/cleaning-services/isinya/",
            "/pest-control/",
            "/guides/how-to-prepare-for-fumigation/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/cleaning-services/kitengela/", "Kitengela cleaning page"),
            ("/fumigation/ongata-rongai/", "fumigation in Ongata Rongai"),
            ("/pest-control/", "pest control across Kenya"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        sections=[
            {
                "id": "kitengela-visit",
                "eyebrow": "NAMANGA ROAD",
                "h2_html": "Fumigation in Kitengela<br><em>starts with the stage.</em>",
                "paragraphs": [
                    "People in Kitengela give directions by the stage along Namanga Road, then the estate or the court. Put both in the message. Dust from the road gets into houses, but a pest visit is not a dusting. Tell us the pest: kitchen insects, bed signs, timber, or a store. A new build should say if it is already occupied or still empty after the contractor left.",
                    "Kajiado County is the county. Athi River and Isinya are close and have cleaning pages, and they are not covered by a Kitengela booking. Ongata Rongai, on the other side of the southern suburbs, is <a href=\"/fumigation/ongata-rongai/\">fumigation in Ongata Rongai</a>. Nairobi is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>.",
                    "Other towns use <a href=\"/fumigation/\">fumigation across Kenya</a>. The pest overview is <a href=\"/pest-control/\">pest control across Kenya</a>. A general clean is the <a href=\"/cleaning-services/kitengela/\">Kitengela cleaning page</a>. Prepare with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                ],
            },
            {
                "id": "kitengela-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "A gate someone<br><em>can open.</em>",
                "paragraphs": [
                    "New courts sometimes have a gate that a caretaker controls. Say so. An occupied house needs the rooms listed. An empty new build needs the person with the key and a note about which rooms are finished.",
                    "Choose Residential — One-off for a home. A row of shops or a hostel that wants a return visit should choose the commercial contract and the business type.",
                ],
                "cards": [
                    ("By the stage", "Which stage, then the estate or court name."),
                    ("A new build", "Occupied or still empty, and who holds the key."),
                    ("A family house", "Kitchen, bedrooms and any store."),
                    ("Shops", "The hour the door can close."),
                ],
            },
            {
                "id": "kitengela-local",
                "eyebrow": "FINDING THE GATE",
                "h2_html": "Stage, estate<br><em>and who is waiting.</em>",
                "paragraphs": [
                    "Kitengela directions fail when they stop at 'Namanga Road'. Add the stage, then the estate or the court, then the person at the gate. A new build that is not yet occupied needs the contractor or the owner with the key, and a note about which rooms are finished. A lived-in house needs the kitchen and the bedrooms where you have seen activity, plus a store if one sits in the compound.",
                    "Dust on the windowsill is not the pest. Say whether you have seen insects, wings, mud on a wall, or gnawed packets. A hostel or a row of shops should choose the commercial contract. A family house should stay on Residential — One-off. If you run furnished rooms for visitors, pick Airbnb / short stay so the lead is flagged as a host, not a resident.",
                    "Athi River and Isinya are close enough that people mix the names. If the gate is in one of those towns, use their cleaning pages and say you need fumigation. Ongata Rongai is a different road and a different page. Nairobi is a different city again, even if you work there during the week.",
                    "Pack food away if the kitchen is already in use. In an empty new house there may be no food, and you should say that. Someone must still open the gate and walk the rooms with the list. After the visit, ask before you wipe surfaces. The Kitengela cleaning page is for a later clean, not for the same hour.",
                ],
            },
            {
                "id": "kitengela-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Directions that<br><em>find the gate.</em>",
                "paragraphs": [
                    "A stage name plus a court name is the local way to be found. Add a phone for the person at the gate.",
                ],
                "bullets": [
                    "Stage and estate or court",
                    "Pest and rooms",
                    "New build or a lived-in house",
                    "Food packed away if the kitchen is in use",
                    "Who opens the gate",
                    "Home or commercial contract",
                ],
            },
        ],
        place_paragraphs=[
            "Kitengela is in Kajiado County along Namanga Road. Athi River, Isinya and Ongata Rongai are the neighbours people confuse with it. Name the right one.",
            "We come to the property. The stage is how we find the area, and the court name is how we find the gate.",
        ],
        steps=[
            ("Send the stage", "Estate, pest, and home or shop."),
            ("We confirm Kitengela", "A yes or no for that address."),
            ("Someone opens the gate", "The rooms you listed are the ones treated."),
        ],
        faqs=[
            ("Do you offer fumigation in Kitengela?", "Yes. Send the stage or estate, the pest and the property type."),
            ("How should I give the address?", "The Namanga Road stage and the estate or court name, plus who opens the gate."),
            ("Are Athi River and Isinya included?", "No. They have their own cleaning pages and are confirmed separately."),
            ("Is Ongata Rongai the same town?", "No. It has its own fumigation page."),
            ("Can a new empty house be treated?", "Yes. Say that it is not yet occupied and who has the key."),
            ("How do we prepare?", "Use the preparation guide. If the kitchen is already in use, pack food away."),
        ],
    ),
    _town(
        slug="fumigation-ongata-rongai",
        path="/fumigation/ongata-rongai/",
        crumb="Ongata Rongai",
        crumbs=[("Home", "/"), ("Fumigation", "/fumigation/"), ("Ongata Rongai", "/fumigation/ongata-rongai/")],
        title="Fumigation in Ongata Rongai | Cleaning Services Kenya",
        description=(
            "Fumigation in Ongata Rongai for Tuala, Nkoroi, Gataka and Kware "
            f"houses and flats. Call or WhatsApp {PHONE}."
        ),
        eyebrow="FUMIGATION IN ONGATA RONGAI",
        h1_html="Fumigation services<br><em>in Ongata Rongai.</em>",
        slogan_html="Townhouses and flats on the Magadi Road side of Nairobi.",
        lead=(
            "Ongata Rongai is a satellite town of townhouses and apartments. "
            "Fumigation is booked for one of them, in Kajiado County."
        ),
        schema_name="Fumigation in Ongata Rongai",
        whatsapp_text="Hello Cleaning Services Kenya, I would like fumigation in Ongata Rongai.",
        booking_intro=(
            "Name Tuala, Nkoroi, Gataka, Kware or another estate, and the pest. "
            f"Call {PHONE} or review the WhatsApp message before you send it."
        ),
        location_placeholder="Ongata Rongai estate",
        locations_eyebrow="RONGAI ESTATES",
        locations_h2_html="Tuala, Nkoroi,<br><em>Gataka and Kware.</em>",
        location_links_heading="Rongai pages",
        locations_note="Kitengela and Nairobi are separate bookings.",
        location_links=(
            ("/cleaning-services/ongata-rongai/", "Ongata Rongai cleaning"),
            ("/fumigation/kitengela/", "Kitengela fumigation"),
            ("/fumigation/nairobi/", "Nairobi fumigation"),
            ("/fumigation/", "Fumigation across Kenya"),
            ("/pest-control/nairobi/", "Nairobi pest control"),
            ("/cleaning-services/ngong/", "Ngong"),
        ),
        cta_em="fumigation in Ongata Rongai",
        trust_items=_trust("Across Ongata Rongai"),
        area_served=_area("Ongata Rongai", "Kajiado County, Kenya"),
        area_names=["Ongata Rongai"],
        area_county="Kajiado County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/fumigation/kitengela/",
            "/cleaning-services/ongata-rongai/",
            "/cleaning-services/ngong/",
            "/pest-control/",
            "/pest-control/bed-bug-treatment/",
            "/guides/how-to-prepare-for-fumigation/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/cleaning-services/ongata-rongai/", "Ongata Rongai cleaning page"),
            ("/fumigation/kitengela/", "fumigation in Kitengela"),
            ("/pest-control/bed-bug-treatment/", "bed bug treatment"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        sections=[
            {
                "id": "rongai-visit",
                "eyebrow": "A SATELLITE TOWN",
                "h2_html": "Fumigation in Ongata Rongai<br><em>for one home.</em>",
                "paragraphs": [
                    "Tuala, Nkoroi, Gataka and Kware are the areas the cleaning pages already use, and they are the ones to name here. Townhouses sit close together. A kitchen complaint in one house and bed bugs in the next are not the same visit, even on the same court. Tell us the estate, the door, and the pest.",
                    "Many residents work in Nairobi and want the visit on a day someone is actually home. Say that day. If the caretaker of a flat court has a key, name them. Shared drains in a court of townhouses belong in the message when more than one kitchen has reported the same thing.",
                    "Kitengela is <a href=\"/fumigation/kitengela/\">fumigation in Kitengela</a>. Nairobi is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. Other towns use <a href=\"/fumigation/\">fumigation across Kenya</a>. The pest overview is <a href=\"/pest-control/\">pest control across Kenya</a>. Bed signs go to <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a>. A general clean is the <a href=\"/cleaning-services/ongata-rongai/\">Ongata Rongai cleaning page</a>. Prepare with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                ],
            },
            {
                "id": "rongai-day",
                "eyebrow": "ON THE DAY",
                "h2_html": "Townhouse, flat<br><em>or a single room.</em>",
                "paragraphs": [
                    "A townhouse visit lists the kitchen and the bedrooms you have seen activity in. A flat lists the floor. A single rented room lists that door, not the whole house, unless the landlord wants every room and says so.",
                    "Choose Residential — One-off for a family home. A host with several furnished units should choose the commercial contract and Airbnb / short stay so the lead is flagged.",
                ],
                "cards": [
                    ("Tuala and Nkoroi", "Townhouse rooms and who is home."),
                    ("Gataka and Kware", "The court name and the door."),
                    ("A flat court", "Floor, lift, and the caretaker."),
                    ("A short stay", "Checkout and the next check-in."),
                ],
            },
            {
                "id": "rongai-local",
                "eyebrow": "COURTS AND COMMUTES",
                "h2_html": "A day someone<br><em>is actually home.</em>",
                "paragraphs": [
                    "Ongata Rongai townhouses in Tuala and Nkoroi are often empty on weekdays because the household is in Nairobi. The visit still needs a person at the door. Say which day that is. Gataka and Kware courts should include the door number. A court name alone matches too many gates. If a caretaker holds keys for several furnished units, list the doors and choose Airbnb / short stay on the commercial contract.",
                    "Townhouses share walls. A kitchen complaint in one house does not automatically include the neighbour, even when you are sure the drain is shared. Name the other door only if that household wants it and someone can open it. Bed bugs in a rental room should say whether the mattress stays. That brief also sits on the bed bug treatment page if you want the signs explained first.",
                    "Residential — One-off is the family house. Commercial — Monthly/Quarterly Contract is the host or the landlord with several keys. The WhatsApp message shows which, so a Rongai host is not booked as a one-off home. Ngong is a different town. Kitengela is a different road. Use their pages if the gate is there.",
                    "Keep food closed from the day you enquire. Do not pull furniture into the court before the visit, because the team needs to see where it stood. When you are told the rooms can be cleaned, the Ongata Rongai cleaning page is the next step. A same-day scrub of the edges is how a visit gets undone.",
                ],
            },
            {
                "id": "rongai-prep",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "A clear door<br><em>in Rongai.</em>",
                "paragraphs": [
                    "Close food away and leave the rooms on the list reachable. Ngong is a different town if that is actually where the house sits.",
                ],
                "bullets": [
                    "Tuala, Nkoroi, Gataka, Kware, or the estate name",
                    "Pest and rooms",
                    "A day someone is home",
                    "Caretaker, if the court needs one",
                    "Food packed away",
                    "Home or short-stay contract",
                ],
            },
        ],
        place_paragraphs=[
            "Ongata Rongai is in Kajiado County, on the Magadi Road side of Nairobi. Ngong has its own cleaning page. Kitengela is further along the southern road and has its own fumigation page.",
            "We come to the door you name. A court name without a door number is not enough.",
        ],
        steps=[
            ("Name the estate", "Door, pest, and the day someone is home."),
            ("We confirm Rongai", "A yes or no for that address."),
            ("The listed rooms are treated", "You are told when they can be used again."),
        ],
        faqs=[
            ("Do you offer fumigation in Ongata Rongai?", "Yes. Send the estate, the pest and the property type. We confirm the address first."),
            ("Which areas can enquire?", "Tuala, Nkoroi, Gataka and Kware are the usual names. Other estates in Ongata Rongai can ask."),
            ("Is this a Nairobi page?", "No. Nairobi has its own fumigation page. Rongai is confirmed on its own, even though many residents commute."),
            ("Can a short-stay host book?", "Yes. Choose the commercial contract and Airbnb / short stay, and send the gap between guests."),
            ("Is Kitengela included?", "No. Kitengela has its own fumigation page."),
            ("How do we prepare?", "Use the preparation guide, pack food away, and be home or leave a key with someone who will stay."),
        ],
    ),
]
