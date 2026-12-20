"""City pest-control pages. Copy is specific to each city."""
from page_chrome import IMG_HOME, NAIROBI_AREA_PAGES, PHONE_DISPLAY

from pest_pages import _area, _page, _trust

PHONE = PHONE_DISPLAY
HOME_ALT = "Cleaning team refreshing a modern apartment living room"
NAIROBI_LINKS = tuple(
    (f"/cleaning-services/{slug}/", name) for slug, name in NAIROBI_AREA_PAGES
)

CITY_PAGES = [
    _page(
        slug="pest-control-nairobi",
        path="/pest-control/nairobi/",
        crumb="Nairobi",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Nairobi", "/pest-control/nairobi/")],
        title="Pest Control in Nairobi | Cleaning Services Kenya",
        description=(
            "Pest control in Nairobi for flats, maisonettes and workplaces. Name the estate "
            f"and the pest. Call or WhatsApp {PHONE}."
        ),
        eyebrow="PEST CONTROL IN NAIROBI",
        h1_html="Pest control services<br><em>in Nairobi.</em>",
        slogan_html="Flats, maisonettes and offices, confirmed estate by estate.",
        lead=(
            "Cleaning Services Kenya arranges pest control in Nairobi at the property. "
            "Send the neighbourhood, the pest, and whether you want a one-off visit or a contract."
        ),
        image=IMG_HOME,
        image_alt=HOME_ALT,
        schema_name="Pest control in Nairobi",
        whatsapp_text="Hello Cleaning Services Kenya, I would like pest control in Nairobi.",
        booking_intro=(
            "Name the estate, the pest and the property. Choose residential or commercial on the form. "
            f"The message opens in WhatsApp for you to send. You can also call {PHONE}."
        ),
        location_placeholder="Nairobi neighbourhood",
        locations="listed",
        locations_eyebrow="NAIROBI NEIGHBOURHOODS",
        locations_h2_html="Where in the city<br><em>the property sits.</em>",
        location_links_heading="Nairobi areas",
        locations_note="Open an area, say the job is pest control, and we confirm that property.",
        location_links=NAIROBI_LINKS,
        cta_em="pest control in Nairobi",
        trust_items=_trust("Across Nairobi"),
        area_served=_area("Nairobi", "Nairobi County, Kenya"),
        area_names=["Nairobi"],
        area_county="Nairobi County, Kenya",
        required_hrefs=[
            "/pest-control/",
            "/fumigation/nairobi/",
            "/fumigation/",
            "/commercial-pest-control/",
            "/pest-control/bed-bug-treatment/",
            "/pest-control/cockroach-control/",
            "/cleaning-services/nairobi/",
            "/cleaning-services/kilimani/",
            "/cleaning-services/westlands/",
            "/cleaning-services/embakasi/",
            "/cleaning-services/kasarani/",
            "/office-cleaning/nairobi/",
        ],
        required_anchors=[
            ("/pest-control/", "pest control across Kenya"),
            ("/fumigation/nairobi/", "fumigation in Nairobi"),
            ("/commercial-pest-control/", "commercial pest control"),
            ("/pest-control/bed-bug-treatment/", "bed bug treatment"),
            ("/pest-control/cockroach-control/", "cockroach control"),
        ],
        sections=[
            {
                "id": "nairobi-brief",
                "eyebrow": "ONE ADDRESS",
                "h2_html": "Nairobi pest control<br><em>for one address.</em>",
                "paragraphs": [
                    "A pest-control enquiry in Nairobi is for the flat, the maisonette or the office you name. Kilimani and Kileleshwa blocks, a Karen house, a Westlands office and a bedsitter in Embakasi do not share a booking. Tell us the estate, the floor if there is a lift, and the rooms where you have seen activity.",
                    "Shared walls are the detail that changes the plan. In South B, South C, Parklands and Kasarani, cockroaches move along drains and bed bugs turn up in furniture that came from the last tenant. Say whether the caretaker has heard the same thing next door. A refuse room or a corridor duct belongs in the message if you want it included.",
                    "This page is the city overview. The treatment visit is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. Other towns start from <a href=\"/pest-control/\">pest control across Kenya</a>, and a general clean of the same home is the <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning page</a>.",
                ],
            },
            {
                "id": "nairobi-pests",
                "eyebrow": "WHAT NAIROBI ASKS FOR",
                "h2_html": "What shows up<br><em>in city buildings.</em>",
                "paragraphs": [
                    "Most Nairobi messages are about four pests. Describe the signs if you are not sure of the name. A photo in daylight is enough to start.",
                ],
                "cards": [
                    ("Cockroaches in flats", "Kitchens in Kilimani, Kileleshwa and Embakasi, especially where a drain is shared. Say day or night."),
                    ("Bed bugs in rentals", "Mattress seams after a guest or a handover in Kilimani, South C and Nairobi West. Say how many beds."),
                    ("Termites in houses", "Mud on a wall or wings on a sill in Karen, Runda, Lavington and older maisonettes. Name the timber."),
                    ("Rodents near food", "Stores and ground-floor kitchens in the CBD, Eastleigh side streets people reach from the CBD, and shop-houses. Say what was gnawed."),
                ],
            },
            {
                "id": "nairobi-contract",
                "eyebrow": "HOME OR WORKPLACE",
                "h2_html": "A home visit,<br><em>or a city contract.</em>",
                "paragraphs": [
                    "Choose Residential — One-off for a house or a flat. Choose Commercial — Monthly/Quarterly Contract for an office, a restaurant or a block that wants a repeating round. The choice is labelled in the WhatsApp message so a Westlands office is not treated as a one-off house job.",
                    "Offices in Westlands, Upper Hill and the CBD can also start from <a href=\"/office-cleaning/nairobi/\">office cleaning in Nairobi</a> if the rooms need a clean as well as a treatment. A contract for pests belongs on <a href=\"/commercial-pest-control/\">commercial pest control</a>. If the signs are already clear, go to <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a> or <a href=\"/pest-control/cockroach-control/\">cockroach control</a>.",
                ],
            },
            {
                "id": "nairobi-prepare",
                "eyebrow": "BEFORE THE VISIT",
                "h2_html": "What to have ready<br><em>in a Nairobi flat.</em>",
                "paragraphs": [
                    "Apartment blocks need a person who can open the door and, if you asked for it, speak to the caretaker about the duct or the refuse room. Houses in Karen and Lavington should say who opens the gate.",
                ],
                "bullets": [
                    "The estate, the floor and whether the lift is working",
                    "Every room with activity, including the SQ",
                    "Open food packed away, including a balcony store",
                    "A time the rooms can be empty",
                    "Pets and which room they can stay in",
                    "A photo of droppings, wings or mattress spots if you have one",
                ],
            },
        ],
        place_paragraphs=[
            "Westlands, Kilimani, Kileleshwa, Lavington, Karen, Runda, Parklands, South B, South C, Embakasi, Kasarani, Ruaka, Kiambu Road, Nairobi West and the CBD are the neighbourhoods people name most often. An estate that is not on that list can still ask.",
            "Links below open the cleaning page for that neighbourhood. Say in the message that the job is pest control, not a general clean.",
        ],
        steps=[
            ("Name the estate", "Neighbourhood, pest, rooms, and home or contract."),
            ("We confirm the address", "Nothing is booked until that part of Nairobi is accepted."),
            ("We come to the building", "Someone there opens the rooms you listed."),
        ],
        faqs=[
            ("Do you offer pest control in Nairobi?", "Yes. Send the neighbourhood, the pest and the property type. We confirm the address before a visit is booked."),
            ("Can a flat and the next-door unit be done together?", "Ask. Tell us if the caretaker can open a second door or a shared duct. Each unit still needs to be named."),
            ("Do you cover estates outside the main list?", "Yes. Write the estate name. The list below is a shortcut, not a boundary."),
            ("Is a Nairobi office a one-off or a contract?", "Either. A single visit uses Residential only when it is a home. A workplace should choose the commercial contract option and say how often you want the round."),
            ("Can bed bugs in a Kilimani Airbnb be treated between guests?", "Yes. Send the check-out and the next check-in, and the number of beds."),
            ("Where is the treatment visit described?", "On the Nairobi fumigation page. This page is for choosing the pest-control brief and the contract type."),
        ],
    ),
    _page(
        slug="pest-control-mombasa",
        path="/pest-control/mombasa/",
        crumb="Mombasa",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Mombasa", "/pest-control/mombasa/")],
        title="Pest Control in Mombasa | Cleaning Services Kenya",
        description=(
            "Pest control in Mombasa for homes, holiday lets, hotels and shops. Nyali, "
            f"Bamburi, Likoni and Old Town. Call or WhatsApp {PHONE}."
        ),
        eyebrow="PEST CONTROL IN MOMBASA",
        h1_html="Pest control services<br><em>in Mombasa.</em>",
        slogan_html="Coast homes, holiday lets and kitchens, one building at a time.",
        lead=(
            "Humidity, open balconies and a long rainy season shape pest control in Mombasa. "
            "Send the area, the pest and whether the property is a home or a business."
        ),
        image=IMG_HOME,
        image_alt=HOME_ALT,
        schema_name="Pest control in Mombasa",
        whatsapp_text="Hello Cleaning Services Kenya, I would like pest control in Mombasa.",
        booking_intro=(
            "Name the area, from Nyali to Likoni, and the pest. "
            f"Choose a one-off home visit or a commercial contract. Call {PHONE} or continue on WhatsApp."
        ),
        location_placeholder="Mombasa area",
        locations="listed",
        locations_eyebrow="MOMBASA AND THE COAST",
        locations_h2_html="Island, mainland<br><em>and nearby towns.</em>",
        location_links_heading="Coastal pages",
        locations_note="A Mombasa booking does not automatically cover a house further up the coast.",
        location_links=(
            ("/cleaning-services/mombasa/", "Mombasa cleaning"),
            ("/fumigation/mombasa/", "Mombasa fumigation"),
            ("/cleaning-services/mtwapa/", "Mtwapa"),
            ("/cleaning-services/kilifi/", "Kilifi"),
            ("/cleaning-services/ukunda/", "Ukunda"),
            ("/cleaning-services/watamu/", "Watamu"),
            ("/pest-control/", "Pest control across Kenya"),
        ),
        cta_em="pest control in Mombasa",
        trust_items=_trust("Across Mombasa"),
        area_served=_area("Mombasa", "Mombasa County, Kenya"),
        area_names=["Mombasa"],
        area_county="Mombasa County, Kenya",
        required_hrefs=[
            "/pest-control/",
            "/fumigation/mombasa/",
            "/fumigation/",
            "/cleaning-services/mombasa/",
            "/cleaning-services/mtwapa/",
            "/pest-control/cockroach-control/",
            "/pest-control/termite-control/",
            "/commercial-pest-control/",
        ],
        required_anchors=[
            ("/fumigation/mombasa/", "fumigation in Mombasa"),
            ("/pest-control/", "pest control across Kenya"),
            ("/pest-control/cockroach-control/", "cockroach control"),
            ("/pest-control/termite-control/", "termite control"),
            ("/cleaning-services/mombasa/", "Mombasa cleaning page"),
        ],
        sections=[
            {
                "id": "coast-brief",
                "eyebrow": "THE COAST",
                "h2_html": "Humidity changes<br><em>the brief.</em>",
                "paragraphs": [
                    "Mombasa buildings stay open to the air. A Nyali balcony, a Bamburi yard and an Old Town store hold moisture after the rains, and that is often where activity starts. Say whether you are seeing the pest indoors, in a store, or around the compound. A ground-floor restaurant under a flat belongs in the message if that is where it seems to begin.",
                    "Nyali and Bamburi apartments are a frequent request: one kitchen, a store and a balcony, with a caretaker who holds a spare key. Tudor houses and Likoni homes on the south coast are welcome too. Shanzu holiday lets need a gap between guests. Give both the check-out and the check-in.",
                    "The treatment visit is booked as <a href=\"/fumigation/mombasa/\">fumigation in Mombasa</a>. For other towns, use <a href=\"/pest-control/\">pest control across Kenya</a>. A general clean starts on the <a href=\"/cleaning-services/mombasa/\">Mombasa cleaning page</a>.",
                    "Old Town stores and Kisauni shops usually want the visit after the shutters are down. Nyali and Bamburi blocks want a weekday when the caretaker is at the desk. A makuti roof, an outdoor kitchen or a staff quarter is easy to leave off the list, and it will not be added at the door. A hotel with both guest rooms and a kitchen should give a time for each.",
                ],
            },
            {
                "id": "coast-pests",
                "eyebrow": "WHAT THE COAST REPORTS",
                "h2_html": "Kitchens, timber<br><em>and guest rooms.</em>",
                "paragraphs": [
                    "Tell us the signs. The reply is planned from the building you describe, not from a guess about the whole island.",
                ],
                "cards": [
                    ("Cockroaches", "Drains, water heaters and kitchens in Nyali blocks and Old Town shops. Say if a restaurant is below the flat."),
                    ("Bed bugs", "Holiday lets in Shanzu and furnished units toward Mtwapa. Say how many guest rooms and when they must be free."),
                    ("Termites", "Timber doors, frames and makuti structures that sound thin. Name the timber rather than the whole plot."),
                    ("Rodents", "Stores near the port and shops in Old Town. Say rats or mice if you know, and which packets were gnawed."),
                ],
            },
            {
                "id": "coast-contract",
                "eyebrow": "HOMES AND HOTELS",
                "h2_html": "A house, a let,<br><em>or a hotel round.</em>",
                "paragraphs": [
                    "A family house in Tudor or Kisauni is usually Residential — One-off. A hotel, a beach restaurant or a block of holiday lets that wants a repeating visit should choose Commercial — Monthly/Quarterly Contract and name the business type. That flag keeps a hotel lead apart from a one-off nyumba.",
                    "Kitchens that need a plan of their own can continue to <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. Timber and mud tubes belong on <a href=\"/pest-control/termite-control/\">termite control</a>. A monthly round for several outlets starts at <a href=\"/commercial-pest-control/\">commercial pest control</a>.",
                ],
            },
            {
                "id": "coast-prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Opening the rooms<br><em>on the coast.</em>",
                "paragraphs": [
                    "Someone has to be there. A caretaker who was not warned may simply refuse the gate.",
                ],
                "bullets": [
                    "The area: Nyali, Bamburi, Tudor, Likoni, Kisauni, Shanzu or Old Town",
                    "Indoor, store, balcony or compound",
                    "Open food closed up, including a shop store",
                    "Guest dates if the property is a holiday let",
                    "A time a restaurant or hotel kitchen is not in service",
                    "Pets, and which room they can stay in during the visit",
                ],
            },
        ],
        place_paragraphs=[
            "Mombasa Island and the mainland are both in range. Nearby towns have their own cleaning pages: Mtwapa, Kilifi, Ukunda and Watamu. An enquiry from one of those is confirmed on its own.",
            "There is no separate pest-control page for each estate, so the area name in the message is what places the job.",
        ],
        steps=[
            ("Tell us the area", "Nyali to Likoni, the pest, and home or contract."),
            ("We confirm the building", "A yes or no for that part of the coast. Nothing is booked until you accept."),
            ("We come to you", "Someone on site opens the rooms you named."),
        ],
        faqs=[
            ("Do you offer pest control in Mombasa?", "Yes. Send the area, the pest and the property type. We confirm the property before a visit is booked."),
            ("Can a holiday let be done between guests?", "Yes. Send both dates and the number of rooms so the visit fits the gap."),
            ("Do hotels and restaurants use the same form?", "Yes. Choose the commercial contract option and pick Hotel or Restaurant so the lead is flagged."),
            ("Are termites common in coastal timber?", "People do report mud and thin timber in doors, frames and makuti roofs. Name the timber you have seen."),
            ("Does a Mombasa visit cover Mtwapa or Diani?", "Not automatically. Mtwapa, Ukunda, Kilifi and Watamu are confirmed as their own addresses."),
            ("Where is the treatment visit described?", "On the Mombasa fumigation page. Use this page to set the pest and the contract type."),
        ],
    ),
    _page(
        slug="pest-control-kisumu",
        path="/pest-control/kisumu/",
        crumb="Kisumu",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Kisumu", "/pest-control/kisumu/")],
        title="Pest Control in Kisumu | Cleaning Services Kenya",
        description=(
            "Pest control in Kisumu for Milimani homes, Kondele rentals and lakeside "
            f"kitchens. Call or WhatsApp {PHONE}."
        ),
        eyebrow="PEST CONTROL IN KISUMU",
        h1_html="Pest control services<br><em>in Kisumu.</em>",
        slogan_html="Lakeside homes, rentals and kitchens, confirmed by area.",
        lead=(
            "Kisumu's lakeside air stays damp, and that shows up in kitchens, stores and ground-floor rooms. "
            "Send the area, the pest and the kind of property."
        ),
        image=IMG_HOME,
        image_alt=HOME_ALT,
        schema_name="Pest control in Kisumu",
        whatsapp_text="Hello Cleaning Services Kenya, I would like pest control in Kisumu.",
        booking_intro=(
            "Name Milimani, Kondele, Nyalenda, Mamboleo, Kibuye or another area, plus the pest. "
            f"The form opens WhatsApp. You can also call {PHONE}."
        ),
        location_placeholder="Kisumu area",
        locations="listed",
        locations_eyebrow="KISUMU AREAS",
        locations_h2_html="Around the lake<br><em>and in town.</em>",
        location_links_heading="Kisumu pages",
        locations_note="Say the estate. A nearby town is a separate enquiry.",
        location_links=(
            ("/cleaning-services/kisumu/", "Kisumu cleaning"),
            ("/fumigation/kisumu/", "Kisumu fumigation"),
            ("/pest-control/", "Pest control across Kenya"),
            ("/pest-control/nakuru/", "Pest control in Nakuru"),
            ("/fumigation/eldoret/", "Eldoret fumigation"),
            ("/commercial-pest-control/", "Commercial contracts"),
        ),
        cta_em="pest control in Kisumu",
        trust_items=_trust("Across Kisumu"),
        area_served=_area("Kisumu", "Kisumu County, Kenya"),
        area_names=["Kisumu"],
        area_county="Kisumu County, Kenya",
        required_hrefs=[
            "/pest-control/",
            "/fumigation/kisumu/",
            "/cleaning-services/kisumu/",
            "/pest-control/cockroach-control/",
            "/pest-control/rodent-control/",
            "/commercial-pest-control/",
            "/pest-control/nakuru/",
        ],
        required_anchors=[
            ("/fumigation/kisumu/", "fumigation in Kisumu"),
            ("/pest-control/", "pest control across Kenya"),
            ("/cleaning-services/kisumu/", "Kisumu cleaning page"),
            ("/pest-control/cockroach-control/", "cockroach control"),
            ("/pest-control/rodent-control/", "rodent control"),
        ],
        sections=[
            {
                "id": "kisumu-brief",
                "eyebrow": "BY THE LAKE",
                "h2_html": "Kisumu pest control<br><em>starts with the area.</em>",
                "paragraphs": [
                    "Milimani houses, Kondele rentals, Nyalenda flats, Mamboleo homes and rooms around Kibuye do not get one shared visit. The lake keeps the air moist, so ground-floor kitchens and stores are the rooms people mention first. Tell us which floor, whether the yard holds water after rain, and whether a food business sits next door.",
                    "Hotels and restaurants along the lake ask for a different brief from a family nyumba. A guest wing needs a time between bookings. A kitchen needs a time after service. Write those hours in the first message so the quote matches the building.",
                    "The visit itself is <a href=\"/fumigation/kisumu/\">fumigation in Kisumu</a>. The national overview is <a href=\"/pest-control/\">pest control across Kenya</a>. A general clean of the same property starts on the <a href=\"/cleaning-services/kisumu/\">Kisumu cleaning page</a>.",
                    "Many Kisumu messages arrive after the long rains, when a yard has held water and a ground-floor store smells damp. Say if that is what you are seeing, and for how many weeks. A lodging near the lake should add how many guest rooms are empty on the day you want. A rental in Kondele should say whether the furniture belongs to the landlord. Those details change the length of the visit more than the neighbourhood name does. A photo of the drain or the store corner is enough to start the reply.",
                ],
            },
            {
                "id": "kisumu-pests",
                "eyebrow": "WHAT PEOPLE REPORT",
                "h2_html": "Kitchens, rentals<br><em>and lakeside stores.</em>",
                "paragraphs": [
                    "Say what you have seen in the last week. A photo helps more than a long guess.",
                ],
                "cards": [
                    ("Cockroaches", "Kitchen drains and the gap behind a fridge in town and in Milimani. Mention a restaurant if one shares the building."),
                    ("Bed bugs", "Rental rooms in Kondele and guest rooms that turn over often. Say how many beds and when the room is empty."),
                    ("Rodents", "Stores and markets around Kibuye, and packets gnawed in a ground-floor shop. Say rats or mice if you know."),
                    ("Termites", "Older timber in doors and roof members. Mud on a wall is the sign to photograph."),
                ],
            },
            {
                "id": "kisumu-contract",
                "eyebrow": "ONE VISIT OR A ROUND",
                "h2_html": "A home, or a<br><em>lakeside contract.</em>",
                "paragraphs": [
                    "Residential — One-off fits a house or a rental that needs a single visit. Commercial — Monthly/Quarterly Contract fits a hotel, a restaurant or a shop that wants the team back on a rhythm. Pick the business type so a lakeside hotel is flagged apart from a family home.",
                    "Kitchens continue on <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. Stores and night scratching continue on <a href=\"/pest-control/rodent-control/\">rodent control</a>. Several sites on one round start at <a href=\"/commercial-pest-control/\">commercial pest control</a>. Nakuru, if that is actually the town, is <a href=\"/pest-control/nakuru/\">pest control in Nakuru</a>.",
                ],
            },
            {
                "id": "kisumu-prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Have the rooms<br><em>ready to open.</em>",
                "paragraphs": [
                    "The person who opens the gate should know which rooms are on the list. A store that was not mentioned is not added at the door.",
                ],
                "bullets": [
                    "The area: Milimani, Kondele, Nyalenda, Mamboleo, Kibuye or another estate",
                    "Kitchen, store, guest rooms or the yard",
                    "Open food packed away",
                    "Guest or tenant dates if the room must be free",
                    "A photo of droppings, wings or dark spots on a mattress",
                    "Someone on site for the whole visit",
                ],
            },
        ],
        place_paragraphs=[
            "Kisumu County is the area served on this page. Write the estate even if it is not one of the five names above. A property in another town should use that town's page or the national pest-control page.",
            "We come to the property. There is no shop address to visit.",
        ],
        steps=[
            ("Describe the property", "Area, pest, rooms, and home or contract."),
            ("We confirm Kisumu", "You hear whether that address can be taken."),
            ("We treat the rooms you named", "Someone there opens them."),
        ],
        faqs=[
            ("Do you offer pest control in Kisumu?", "Yes. Send the area, the pest and the property type. We confirm the address before booking."),
            ("Which Kisumu areas can ask?", "Milimani, Kondele, Nyalenda, Mamboleo and Kibuye come up most often. Other estates in Kisumu can still enquire."),
            ("Can a hotel by the lake request a quarterly visit?", "Yes. Choose the commercial contract option and select Hotel."),
            ("Do you treat rental rooms between tenants?", "Yes. Send the handover date and the number of rooms."),
            ("Is the fumigation page the same thing?", "The fumigation page is the treatment visit. This page is for the pest-control brief and the contract type."),
            ("Can I add a house clean on the same day?", "Mention it. We will say whether both fit one visit or need two lines on the quote."),
        ],
    ),
    _page(
        slug="pest-control-nakuru",
        path="/pest-control/nakuru/",
        crumb="Nakuru",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Nakuru", "/pest-control/nakuru/")],
        title="Pest Control in Nakuru | Cleaning Services Kenya",
        description=(
            "Pest control in Nakuru for Section 58, Milimani, Lanet and town houses "
            f"and shops. Call or WhatsApp {PHONE}."
        ),
        eyebrow="PEST CONTROL IN NAKURU",
        h1_html="Pest control services<br><em>in Nakuru.</em>",
        slogan_html="Highland homes and town shops, quoted for the address.",
        lead=(
            "Nakuru is cooler than the coast, but flats in Section 58 and shops in town still need a clear pest brief. "
            "Send the estate, the pest and the property type."
        ),
        image=IMG_HOME,
        image_alt=HOME_ALT,
        schema_name="Pest control in Nakuru",
        whatsapp_text="Hello Cleaning Services Kenya, I would like pest control in Nakuru.",
        booking_intro=(
            "Name Section 58, Milimani, Lanet, Pipeline, Free Area or another estate. "
            f"Choose a one-off home visit or a commercial contract. Call {PHONE} or use WhatsApp."
        ),
        location_placeholder="Nakuru estate",
        locations="listed",
        locations_eyebrow="NAKURU ESTATES",
        locations_h2_html="Section 58, Milimani<br><em>and beyond.</em>",
        location_links_heading="Nakuru pages",
        locations_note="Each estate is confirmed on its own.",
        location_links=(
            ("/cleaning-services/nakuru/", "Nakuru cleaning"),
            ("/fumigation/nakuru/", "Nakuru fumigation"),
            ("/pest-control/", "Pest control across Kenya"),
            ("/pest-control/kisumu/", "Pest control in Kisumu"),
            ("/cleaning-services/naivasha/", "Naivasha"),
            ("/commercial-pest-control/", "Commercial contracts"),
        ),
        cta_em="pest control in Nakuru",
        trust_items=_trust("Across Nakuru"),
        area_served=_area("Nakuru", "Nakuru County, Kenya"),
        area_names=["Nakuru"],
        area_county="Nakuru County, Kenya",
        required_hrefs=[
            "/pest-control/",
            "/fumigation/nakuru/",
            "/cleaning-services/nakuru/",
            "/cleaning-services/naivasha/",
            "/pest-control/termite-control/",
            "/pest-control/rodent-control/",
            "/pest-control/cockroach-control/",
            "/commercial-pest-control/",
        ],
        required_anchors=[
            ("/fumigation/nakuru/", "fumigation in Nakuru"),
            ("/pest-control/", "pest control across Kenya"),
            ("/cleaning-services/nakuru/", "Nakuru cleaning page"),
            ("/pest-control/termite-control/", "termite control"),
            ("/pest-control/rodent-control/", "rodent control"),
        ],
        sections=[
            {
                "id": "nakuru-brief",
                "eyebrow": "A HIGHLAND TOWN",
                "h2_html": "Nakuru pest control<br><em>by estate.</em>",
                "paragraphs": [
                    "Section 58 apartments, Milimani houses, Lanet homes, Pipeline rentals and Free Area properties are different buildings. Cooler air does not mean the kitchen or the roof timber can be ignored. Tell us the estate, whether the place is a flat or a bungalow, and which rooms have activity.",
                    "Town shops and small restaurants along the main streets ask for a time after closing. A house in Milimani often adds a store or a timber ceiling. Say if you have seen wings on a windowsill after the rains, or droppings in a shop store.",
                    "Book the treatment visit as <a href=\"/fumigation/nakuru/\">fumigation in Nakuru</a>. The wider service is <a href=\"/pest-control/\">pest control across Kenya</a>. A general clean starts on the <a href=\"/cleaning-services/nakuru/\">Nakuru cleaning page</a>. Naivasha is a separate town: use the <a href=\"/cleaning-services/naivasha/\">Naivasha</a> cleaning page and say if you also need a pest visit there.",
                    "Section 58 flats often share a stack of kitchens, so a cockroach report should say the floor and whether the caretaker has heard the same thing upstairs. Milimani bungalows more often mention a timber ceiling or wings on a sill after rain. Pipeline rentals should say if the bed and the sofa stay for the next tenant. A town lodging that wants the team back every quarter should already be thinking about the commercial option on the form, not a one-off house visit.",
                    "Free Area and Lanet houses sometimes add an outdoor kitchen or a store that was built later. Name it. If you only write the sitting room, the store stays off the list. Photos of droppings, mud or a mattress seam save a second round of questions before anyone travels.",
                ],
            },
            {
                "id": "nakuru-pests",
                "eyebrow": "WHAT NAKURU REPORTS",
                "h2_html": "Flats, timber<br><em>and town stores.</em>",
                "paragraphs": [
                    "The four briefs below are the ones that arrive most often. If yours is different, describe it in the form.",
                ],
                "cards": [
                    ("Cockroaches", "Kitchens in Section 58 and town eateries. Say whether you see them by day."),
                    ("Bed bugs", "Rental rooms in Pipeline and guest beds in town. Say how many rooms change tenants."),
                    ("Termites", "Older houses in Milimani and Lanet: mud on walls and timber that sounds thin."),
                    ("Rodents", "Stores and market-side shops. Gnawed flour or rice packets are the usual clue."),
                ],
            },
            {
                "id": "nakuru-contract",
                "eyebrow": "HOME OR SHOP",
                "h2_html": "One house,<br><em>or a shop contract.</em>",
                "paragraphs": [
                    "A family house is Residential — One-off. A restaurant, a lodging or a row of shops that wants a monthly or quarterly return is Commercial — Monthly/Quarterly Contract. The WhatsApp message carries that label so the team does not read a contract lead as a single home job.",
                    "Timber problems continue on <a href=\"/pest-control/termite-control/\">termite control</a>. Stores continue on <a href=\"/pest-control/rodent-control/\">rodent control</a>. Kitchens can also open <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. A multi-site round starts at <a href=\"/commercial-pest-control/\">commercial pest control</a>.",
                ],
            },
            {
                "id": "nakuru-prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "What to send<br><em>from Nakuru.</em>",
                "paragraphs": [
                    "The estate name is the detail that places the job. A photo of mud tubes, droppings or a mattress seam saves a second round of questions.",
                ],
                "bullets": [
                    "Section 58, Milimani, Lanet, Pipeline, Free Area, or the estate name",
                    "Flat, bungalow, shop or lodging",
                    "Rooms with activity, including a ceiling void if you have looked",
                    "Open food packed away in the house or the shop store",
                    "A time a town shop can close the front door",
                    "Someone who can open every room on the list",
                ],
            },
        ],
        place_paragraphs=[
            "Nakuru County is the county on this page. Estates that are not named can still ask. Write the estate in the form rather than assuming a neighbour's booking covers you.",
            "We visit the property. Do not look for a counter in town.",
        ],
        steps=[
            ("Name the estate", "Pest, rooms, and home or contract."),
            ("We confirm Nakuru", "You get a reply for that address."),
            ("We come to the property", "The rooms you listed are the ones opened."),
        ],
        faqs=[
            ("Do you offer pest control in Nakuru?", "Yes. Send the estate, the pest and the property type. We confirm the address first."),
            ("Which estates are asked about most?", "Section 58, Milimani, Lanet, Pipeline and Free Area. Others in Nakuru can enquire."),
            ("Can a lodging ask for a quarterly visit?", "Yes. Choose the commercial contract option and select Hotel or Other commercial."),
            ("Do termites in a Milimani house need their own note?", "Yes. Say which timber or wall you have seen, and add a photo if you can."),
            ("Is Naivasha included automatically?", "No. Naivasha is confirmed as its own address."),
            ("Where do I read about the treatment visit?", "On the Nakuru fumigation page. This page sets the pest-control brief."),
        ],
    ),
]
