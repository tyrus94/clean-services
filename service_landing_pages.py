"""City and post-construction landing pages.

Copy is written for each URL. The phone number is the shared constant in
page_chrome.py, and these pages publish no prices.
"""
from page_chrome import IMG_FLOOR, IMG_HOME, IMG_TEAM, IMG_WORK, NAIROBI_AREA_PAGES, PHONE_DISPLAY

NAIROBI_HREFS = [f"/cleaning-services/{slug}/" for slug, _name in NAIROBI_AREA_PAGES]

NAIROBI_AREA = {
    "@type": "City",
    "name": "Nairobi",
    "containedInPlace": {
        "@type": "AdministrativeArea",
        "name": "Nairobi County, Kenya",
    },
}

NAIROBI_TRUST = (
    ("01", "Phone or WhatsApp"),
    ("02", "We confirm the property"),
    ("03", "We come to you"),
    ("04", "Across Nairobi"),
)


def _page(**kwargs):
    kwargs.setdefault("path", f"/{kwargs['slug']}/")
    return kwargs


LANDING_PAGES = [
    _page(
        slug="carpet-cleaning-nairobi",
        path="/carpet-cleaning/nairobi/",
        crumb="Nairobi",
        crumbs=[
            ("Home", "/"),
            ("Carpet cleaning", "/carpet-cleaning/"),
            ("Nairobi", "/carpet-cleaning/nairobi/"),
        ],
        title="Carpet Cleaning in Nairobi | Cleaning Services Kenya",
        description=(
            "Carpet cleaning in Nairobi for homes and offices: rugs, fitted carpets and stains, "
            f"cleaned at your property. Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="CARPET CLEANING IN NAIROBI",
        h1_html="Carpet cleaning services<br><em>in Nairobi.</em>",
        slogan_html="Rugs, runners and fitted carpet, cleaned in the room.",
        lead=(
            "Cleaning Services Kenya cleans carpets in Nairobi at the property. "
            "Send the neighbourhood, whether the carpet is fitted or loose, and a photo of any stain."
        ),
        image=IMG_FLOOR,
        image_alt="Professional cleaner carefully cleaning a floor",
        schema_name="Carpet cleaning in Nairobi",
        service_type="Carpet cleaning",
        form_service="Carpet cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like to enquire about carpet cleaning in Nairobi.",
        booking_intro=(
            "Send the neighbourhood, the rooms or the rug size, and a photo of any stain. "
            f"Your enquiry opens in WhatsApp for you to review before it is sent. You can also call {PHONE_DISPLAY}."
        ),
        location_placeholder="Nairobi neighbourhood",
        locations="nairobi",
        locations_h2_html="Where in Nairobi<br><em>the property sits.</em>",
        locations_note="Open a neighbourhood, say the job is carpet cleaning, and we confirm that property before a visit is booked.",
        cta_em="your carpets",
        trust_items=NAIROBI_TRUST,
        area_served=NAIROBI_AREA,
        area_names=["Nairobi"],
        area_county="Nairobi County, Kenya",
        required_hrefs=NAIROBI_HREFS + [
            "/carpet-cleaning/",
            "/cleaning-services/nairobi/",
            "/sofa-cleaning/nairobi/",
            "/house-cleaning/nairobi/",
            "/office-cleaning/nairobi/",
        ],
        required_anchors=[
            ("/carpet-cleaning/", "carpet cleaning across Kenya"),
            ("/sofa-cleaning/nairobi/", "sofa cleaning in Nairobi"),
        ],
        sections=[
            {
                "id": "jobs",
                "eyebrow": "WHAT THE VISIT COVERS",
                "h2_html": "From a living-room rug<br><em>to an office floor.</em>",
                "paragraphs": [
                    "A carpet clean in Nairobi might be one loose rug, wall-to-wall carpet in a flat, office carpet tiles, or a stair runner in a maisonette. The work happens where the carpet lies. You do not take it to a shop.",
                    "Name every piece. A loose rug can be cleaned on the same visit as fitted carpet if you list it. A stair runner takes longer than one bedroom, so say how many flights. In an office, say whether the floor is broadloom or carpet tiles.",
                    "If the town is outside Nairobi, start from <a href=\"/carpet-cleaning/\">carpet cleaning across Kenya</a>. When the sofa in the same room needs the same day, ask for <a href=\"/sofa-cleaning/nairobi/\">sofa cleaning in Nairobi</a> and we will say whether both fit one visit.",
                ],
                "cards": [
                    ("Loose rugs", "A centre rug, a set of small rugs, or a rug you can lift but would rather leave down. Give the size if you know it."),
                    ("Fitted carpet", "Wall-to-wall carpet in bedrooms, a living room or a hallway. The room count is enough if you do not have a measurement."),
                    ("Office carpet", "Reception and workstation carpet, including tiles. Tell us the floor and when the room can be empty."),
                    ("Stair runners", "A runner on the stairs and the landing. Common in maisonettes. Say how many flights."),
                ],
            },
            {
                "id": "nairobi-carpets",
                "eyebrow": "WHAT WE ARE ASKED TO LIFT",
                "h2_html": "What Nairobi carpets<br><em>usually need.</em>",
                "paragraphs": [
                    "Nairobi carpets hold what the city walks in. In the rains, red soil from a compound or an unpaved parking bay comes through the door and sits in the pile. A household vacuum takes the loose grit. The grey line along the skirting usually stays until the carpet itself is cleaned. Estates around Kasarani and Embakasi also get a fine dust that settles in the pile even when the windows are only open in the morning.",
                    "Hallways in Westlands and Kilimani apartments take the most foot traffic, so the corridor greys before the bedrooms do. In a rental, the marks that matter are often left before a handover: tea, soda, mud from the gate, or paint from a small repair. Send a photo and say how old the mark is. Some old stains lighten rather than disappear.",
                ],
            },
            {
                "id": "properties",
                "eyebrow": "HOMES AND WORKPLACES",
                "h2_html": "Homes, apartments<br><em>and offices.</em>",
                "paragraphs": [
                    "An apartment is usually a few rooms and a lift. A maisonette in Karen, Runda or Lavington often adds stairs and a landing. An office is planned around the hours the building will allow.",
                    "Short-stay units in Kilimani and Kileleshwa are often wanted between guests. Give the check-out and the next check-in. If the rest of the flat needs a clean, add <a href=\"/house-cleaning/nairobi/\">house cleaning in Nairobi</a>. An office floor can start from <a href=\"/office-cleaning/nairobi/\">office cleaning in Nairobi</a> and list the carpet there.",
                ],
                "cards": [
                    ("Apartments", "One to three bedrooms is the usual brief in Kilimani, Kileleshwa, Parklands and South C. Tell us the floor and whether the lift is working."),
                    ("Maisonettes", "Karen, Runda and Lavington houses with stairs and sometimes a room in the compound. Say which floors have carpet."),
                    ("Offices", "Westlands, Upper Hill and the CBD. Name the floor, the reception, and whether we are in before staff arrive."),
                    ("Short stays", "Furnished lets between guests. Share the gap in the calendar and which rooms have carpet rather than tile."),
                ],
            },
            {
                "id": "photos",
                "eyebrow": "PHOTOS AND SIZE",
                "h2_html": "Send a photo<br><em>and a measurement.</em>",
                "paragraphs": [
                    "Say if the carpet is fitted or loose. Send a room photo and the size, or the room count.",
                ],
            },
            {
                "id": "tell-us",
                "eyebrow": "THE FIRST MESSAGE",
                "h2_html": "Tell us the carpet<br><em>and the mark.</em>",
                "paragraphs": [
                    "The reply follows what you describe, so the first message should be specific. Wool, a synthetic pile and a blend do not all take the same work. If you know the fibre, say so. If a tag was cut off years ago, say that too. A photo of the carpet, and a closer photo of the stain, is enough to start.",
                ],
                "bullets": [
                    "The neighbourhood, estate or building",
                    "Fitted or loose, and how many rooms or rugs",
                    "The size if you know it, or the room count if you do not",
                    "What the mark is, if you know: tea, mud, paint, ink, or a pet",
                    "How old it is, and a photo in daylight if you can",
                    "Which floor the carpet is on, and whether there is a lift",
                    "A handover date if this is a move-out or a check-in",
                ],
            },
            {
                "id": "prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "A short list<br><em>before we arrive.</em>",
                "paragraphs": [
                    "Do this before the visit. If a caretaker has to open the gate, say so when you enquire. The <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning page</a> is there if you also want a general clean of the home.",
                ],
                "bullets": [
                    "Move small stools, shoes and cables off the carpet where you can",
                    "Tell us which heavy furniture has to stay in place",
                    "Leave a clear path from the door to the rooms",
                    "Arrange parking or a gate pass, and someone who can open",
                    "Say if pets live there and which room they can stay in",
                    "Point out any loose tiles or a damp patch before we start",
                ],
            },
        ],
        place_paragraphs=[
            "Name the neighbourhood. Westlands, Kilimani and Lavington come up most often. Karen, Runda, Kileleshwa, Parklands, South B, South C, Embakasi, Kasarani, Ruaka, Kiambu Road, Nairobi West and the CBD are on the same list. An estate that is not named can still ask.",
        ],
        steps=[
            ("Tell us the carpet", "Neighbourhood, fitted or loose, rooms or size, and a photo of any stain."),
            ("We confirm the property", "We reply on whether we can take that part of Nairobi. Nothing is booked until you accept."),
            ("We clean on site", "The carpet stays in the room. Someone there opens the door."),
        ],
        faqs=[
            ("Do you offer carpet cleaning in Nairobi?", "Yes. Send the neighbourhood, the carpet size or rooms, and a photo of any stains. We confirm the property before anything is booked."),
            ("Can you clean fitted carpets as well as rugs?", "Yes. Say which it is. Fitted carpet is cleaned in place, and loose rugs can be cleaned in the same visit if you list them."),
            ("Can an office carpet be done outside working hours?", "Ask for an early or after-hours slot when you enquire. We'll reply on what can be arranged for that building."),
            ("What should I tell you about a stain?", "What it is if you know (tea, mud, paint, pet), how old it is, and send a photo. Some old stains lighten rather than disappear."),
            ("Can carpets be cleaned at a move-out?", "Yes. Mention the handover date so the carpet is done before the inspection. Pair it with a move-out clean from the house cleaning page if needed."),
            ("Which areas can enquire?", "Any estate in Nairobi. The neighbourhood pages below cover the main ones, and others can still ask."),
        ],
    ),
    _page(
        slug="sofa-cleaning-nairobi",
        path="/sofa-cleaning/nairobi/",
        crumb="Nairobi",
        crumbs=[
            ("Home", "/"),
            ("Sofa & upholstery", "/sofa-cleaning/"),
            ("Nairobi", "/sofa-cleaning/nairobi/"),
        ],
        title="Sofa Set Cleaning in Nairobi | Cleaning Services Kenya",
        description=(
            "Sofa set, couch and upholstery cleaning in Nairobi homes and offices, plus mattresses "
            f"on the same visit. Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="SOFA CLEANING IN NAIROBI",
        h1_html="Sofa cleaning services<br><em>in Nairobi.</em>",
        slogan_html="Sofa sets, couches and chairs, cleaned in the living room.",
        lead=(
            "Cleaning Services Kenya cleans sofa sets in Nairobi at the property. "
            "Tell us the neighbourhood, the shape of the set and the fabric, and send a photo."
        ),
        image=IMG_HOME,
        image_alt="Cleaning team refreshing a modern apartment living room",
        schema_name="Sofa cleaning in Nairobi",
        service_type="Upholstery cleaning",
        form_service="Sofa & upholstery cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like to enquire about sofa cleaning in Nairobi.",
        booking_intro=(
            "Send the neighbourhood, the set and a photo. A mattress in the same home can go in the same message. "
            f"You can also call {PHONE_DISPLAY}."
        ),
        location_placeholder="Nairobi neighbourhood",
        locations="nairobi",
        locations_h2_html="Where in Nairobi<br><em>the property sits.</em>",
        locations_note="Open a neighbourhood and say the job is the sofa. We confirm that property before a visit is booked.",
        cta_em="the sofa",
        trust_items=NAIROBI_TRUST,
        area_served=NAIROBI_AREA,
        area_names=["Nairobi"],
        area_county="Nairobi County, Kenya",
        required_hrefs=NAIROBI_HREFS + [
            "/sofa-cleaning/",
            "/carpet-cleaning/nairobi/",
            "/house-cleaning/nairobi/",
            "/cleaning-services/nairobi/",
        ],
        required_anchors=[
            ("/sofa-cleaning/", "sofa cleaning across Kenya"),
        ],
        sections=[
            {
                "id": "sets",
                "eyebrow": "WHAT WE CLEAN",
                "h2_html": "Seat by seat,<br><em>in your living room.</em>",
                "paragraphs": [
                    "The visit is at your property. A 3-2-1 against the wall, an L-shape that turns the corner of the room, a single couch, dining chairs with fabric seats, or a row of office chairs: each one is cleaned where it stands. Nothing is collected and returned later.",
                    "Count the seats, including the ones that look cleaner than the rest. A corner suite hides marks on the inner cushions, and a recliner has seams a straight sofa does not. Office seating is the same idea on a smaller scale: tell us how many chairs, and whether they are fabric or a smooth covering.",
                    "Outside Nairobi, the national page is <a href=\"/sofa-cleaning/\">sofa cleaning across Kenya</a>. If the carpet under the set needs the same day, mention <a href=\"/carpet-cleaning/nairobi/\">carpet cleaning in Nairobi</a> and we will say if both can be done together. A full room reset belongs with <a href=\"/house-cleaning/nairobi/\">house cleaning in Nairobi</a>.",
                ],
                "cards": [
                    ("Sofa sets", "A 3-2-1, a 2-1, or an L-shape. Count every seat, including the chaise."),
                    ("Couches", "One sofa rather than a full set. Say how many seats and whether the cushions come off."),
                    ("Dining chairs", "Fabric seats and backs cleaned with the sofa when you want the room handled together."),
                    ("Office seating", "Reception chairs and workstation chairs. Give the number and a time the room is empty."),
                ],
            },
            {
                "id": "nairobi-sofas",
                "eyebrow": "EVERYDAY WEAR",
                "h2_html": "What Nairobi sofas<br><em>usually need.</em>",
                "paragraphs": [
                    "In the dry months, dust comes through open windows and settles in the back cushions and under the seat. Households with children or pets usually have marks on the seat someone always uses and the arm nearest the door. People also book ahead of Christmas, a ruracio, or family visiting from upcountry.",
                    "Rentals and Airbnb units in Kilimani, Kileleshwa and Westlands need the set presentable between guests. Tell us the check-out, the next arrival, and how many units if you manage more than one.",
                ],
            },
            {
                "id": "fabric",
                "eyebrow": "WHAT TO SEND",
                "h2_html": "Fabric, the set<br><em>and the stain.</em>",
                "paragraphs": [
                    "Say the fabric in the first message. A woven cloth, a suede-type finish and leather are not booked as the same job. If the covers unzip, say so, and say whether you want them cleaned on the sofa or if you will have already removed them. Removable covers that have gone to a laundry are a different request from a set that has to be cleaned in place.",
                    "Send the number of seats, the shape, and a photo of the whole set plus a close-up of any stain. Tea, juice, ink, oil from hair, and mud from a rainy commute all show differently. If you do not know what caused the mark, send the photo anyway and say when you first noticed it.",
                    "We confirm in the reply what can be done for that piece. A pale fabric with an old mark may lighten rather than return to the original colour, and it is better to hear that before the day is agreed.",
                ],
            },
            {
                "id": "mattress-cleaning",
                "eyebrow": "MATTRESSES",
                "h2_html": "Mattresses on<br><em>the same visit.</em>",
                "paragraphs": [
                    "Mattresses can be done on the same visit as the sofa, or on their own when the beds are the reason you wrote. List how many mattresses and their sizes: single, double, queen or king is enough. Say whether the bed can be moved a short way from the wall, and whether a waterproof cover is still on.",
                    "People add the beds when the living room is already being done, especially before guests use the spare room. In a furnished let, the mattresses are often as tired as the sofa. Put both in one message so the reply covers the whole booking.",
                    "If the reason is bed bugs rather than dust or a stain, start with fumigation and mention the mattress there. A clean and a pest visit are different jobs. This section is for dust, marks and a refresh of the sleeping surface.",
                ],
            },
            {
                "id": "prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Before we arrive<br><em>at the property.</em>",
                "paragraphs": [
                    "Clear throws and anything stored under the sofa, and leave space to walk around the set. Have someone there to open the door. Ask, when you book, how soon the sofa can be used again. It depends on the fabric and the weather, and we will tell you for your set.",
                    "The wider city page is the <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning page</a>, if you are still choosing between a sofa visit and a clean of the whole home.",
                ],
            },
        ],
        place_paragraphs=[
            "Sofa enquiries come from across the city. Kilimani, Kileleshwa, Westlands, Lavington, Parklands and the CBD are common for apartments. Karen, Runda and Kiambu Road are common for larger sets in family houses. South B, South C, Embakasi, Kasarani, Ruaka and Nairobi West can ask in the same way.",
            "Open the neighbourhood page if yours is listed, and name the estate in the message either way. The visit is confirmed for that address.",
        ],
        steps=[
            ("Describe the set", "Neighbourhood, shape, number of seats, fabric, and a photo. Add mattresses if you want them."),
            ("We confirm the property", "We reply on whether that part of Nairobi can be booked. Nothing is fixed until you accept."),
            ("We work in the room", "The furniture stays at home. Leave space around it and have someone there."),
        ],
        faqs=[
            ("Do you clean sofa sets in Nairobi?", "Yes. Tell us the neighbourhood and the set, for example a 3-2-1 or an L-shape, and send a photo."),
            ("Is the sofa cleaned at home?", "Yes. The visit is at your property, so leave space around the set and have someone there."),
            ("Can you clean leather or suede-type fabric?", "Say the fabric when you enquire, and include a close-up photo. We confirm in the reply what can be done for that piece."),
            ("Can mattresses be done on the same visit?", "Yes. List the mattress count and sizes with the sofa details."),
            ("Can an office or Airbnb book sofa cleaning?", "Yes. Give the number of seats or units and a time when the space is empty."),
            ("How soon can the sofa be used again?", "Ask when you book. It depends on the fabric and the weather, and we'll tell you for your set."),
        ],
    ),
    _page(
        slug="house-cleaning-nairobi",
        path="/house-cleaning/nairobi/",
        crumb="Nairobi",
        crumbs=[
            ("Home", "/"),
            ("House cleaning", "/house-cleaning/"),
            ("Nairobi", "/house-cleaning/nairobi/"),
        ],
        title="House Cleaning in Nairobi | Cleaning Services Kenya",
        description=(
            "House cleaning in Nairobi: regular upkeep, deep cleans and move-in or move-out cleans "
            f"for flats and family homes. Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="HOUSE CLEANING IN NAIROBI",
        h1_html="House cleaning services<br><em>in Nairobi.</em>",
        slogan_html="A clean planned around the household, not a fixed script.",
        lead=(
            "Cleaning Services Kenya takes house cleaning in Nairobi for flats and family homes. "
            "Send the neighbourhood, the bedrooms and bathrooms, and whether you want upkeep, a deep clean or a move."
        ),
        image=IMG_HOME,
        image_alt="Cleaning team refreshing a modern apartment living room",
        schema_name="House cleaning in Nairobi",
        service_type="House cleaning",
        form_service="House cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like to enquire about house cleaning in Nairobi.",
        booking_intro=(
            "Bedrooms, bathrooms, the neighbourhood and the kind of clean are enough to start. "
            f"Your message opens in WhatsApp. You can also call {PHONE_DISPLAY}."
        ),
        location_placeholder="Nairobi neighbourhood",
        locations="nairobi",
        locations_h2_html="Where in Nairobi<br><em>the house sits.</em>",
        locations_note="Open a neighbourhood or name the estate in your message. We confirm that home before a visit is booked.",
        cta_em="the house",
        trust_items=NAIROBI_TRUST,
        area_served=NAIROBI_AREA,
        area_names=["Nairobi"],
        area_county="Nairobi County, Kenya",
        required_hrefs=NAIROBI_HREFS + [
            "/house-cleaning/",
            "/cleaning-services/nairobi/",
            "/sofa-cleaning/nairobi/",
            "/carpet-cleaning/nairobi/",
            "/post-construction-cleaning/",
            "/fumigation/nairobi/",
        ],
        required_anchors=[
            ("/house-cleaning/", "house cleaning across Kenya"),
            ("/post-construction-cleaning/", "post-construction cleaning"),
        ],
        sections=[
            {
                "id": "planned",
                "eyebrow": "REGULAR OR ONE-OFF",
                "h2_html": "A clean planned<br><em>around the household.</em>",
                "paragraphs": [
                    "Some homes want a weekly or fortnightly visit. Others want a single day because guests are coming or the house has gone too long between cleans. Say which you want.",
                    "If a house help already covers the daily sweep, tell us what they do and what you still want done. This page is for a cleaning visit you book with us.",
                    "Towns outside the city use <a href=\"/house-cleaning/\">house cleaning across Kenya</a>. The city overview, if you are comparing services, is the <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning page</a>.",
                ],
            },
            {
                "id": "compare",
                "eyebrow": "WHICH CLEAN",
                "h2_html": "Regular, deep<br><em>or a moving clean.</em>",
                "paragraphs": [
                    "Use the row that matches the home.",
                ],
                "table": (
                    "A short comparison for a Nairobi flat or house.",
                    ["Ask for", "When it fits", "What to send"],
                    [
                        ["Regular clean", "Weekly or fortnightly upkeep.", "Estate, rooms and a day."],
                        ["Deep clean", "The home needs more than upkeep.", "Rooms that need the heavier work."],
                        ["Moving clean", "Keys are changing hands.", "Key date, empty or furnished, who opens."],
                    ],
                ),
            },
            {
                "id": "homes",
                "eyebrow": "THE BUILDING",
                "h2_html": "Flats, maisonettes<br><em>and compounds.</em>",
                "paragraphs": [
                    "A bedsitter or one-bedroom flat in South B, South C, Kasarani or Ruaka is a short visit if it is tidy, and a longer one if the kitchen has been left. Tell us the floor, whether the lift works, and whether water pressure is a problem we should know about before we plan the bathrooms.",
                    "Maisonettes along Nairobi West and Kiambu Road usually mean two floors, a staircase and more bathrooms than a flat of the same bedroom count. Say if the compound, the balcony or a utility area is included. A bedroom count on its own hides that.",
                    "Large compounds in Karen and Runda often include a main house and a DSQ. Say whether both are in the clean, and who will open each door. A gate pass or a guard who has your name matters more there than it does in a block with a reception desk. Lavington houses sit between those two patterns: family homes with stairs, often without a full compound staff.",
                ],
                "cards": [
                    ("Flats", "Bedsitters and one or two bedrooms in South B, South C, Kasarani and Ruaka. The floor and the lift matter."),
                    ("Maisonettes", "Two-storey homes in Nairobi West and along Kiambu Road. Count the bathrooms as well as the bedrooms."),
                    ("Compounds", "Karen and Runda houses with a DSQ. Say if the smaller house is included."),
                    ("Townhouses", "Lavington and Kileleshwa homes with stairs and a small yard. Say which rooms are carpeted."),
                ],
            },
            {
                "id": "deep-clean",
                "eyebrow": "A HEAVIER RESET",
                "h2_html": "Deep cleans before<br><em>guests or the holidays.</em>",
                "paragraphs": [
                    "A regular clean keeps the week in order. A deep clean goes further: kitchen grease behind the cooker, bathroom build-up, inside cupboards you have asked us to open, window tracks, and balconies that collected dust through the dry season. Say which of those you want. We only open storage you have named.",
                    "People book this before Christmas, before a ruracio weekend, or when family is flying in and the spare room has been shut. It is still a house-cleaning visit. Name it as a deep clean so the reply matches the time on site.",
                    "If builders or painters have just left, that is <a href=\"/post-construction-cleaning/\">post-construction cleaning</a>, not a lived-in deep clean. Dust in the tracks and paint flecks on the tiles are a different job, and it should be booked on that page.",
                ],
            },
            {
                "id": "moving",
                "eyebrow": "KEYS CHANGING HANDS",
                "h2_html": "Moving in or out<br><em>in Nairobi.</em>",
                "paragraphs": [
                    "Landlords, tenants and agents use a move-in or move-out clean so an empty unit is ready for an inspection. Tell us the handover date, whether the flat is empty or still furnished, and who will open it. In many blocks that person is the caretaker or the agent, not you.",
                    "Deposit inspections in Nairobi often look at the kitchen, the bathrooms, the inside of wardrobes and the balcony. An empty-unit clean can cover those if you list them. Keys left with a caretaker are fine when you say so in the enquiry, including the time they are actually on site.",
                    "Fitted carpet in the same flat is <a href=\"/carpet-cleaning/nairobi/\">carpet cleaning in Nairobi</a>. A fabric sofa left for the next tenant is <a href=\"/sofa-cleaning/nairobi/\">sofa cleaning in Nairobi</a>. If the reason for the visit is insects rather than dirt, use <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. Mention them together if you want one conversation and separate lines in the reply.",
                ],
            },
            {
                "id": "tell-us",
                "eyebrow": "THE FIRST MESSAGE",
                "h2_html": "What to tell us<br><em>about the house.</em>",
                "paragraphs": [
                    "These details are enough for a useful reply. Add anything that would surprise a team arriving at the gate.",
                ],
                "bullets": [
                    "Neighbourhood and estate, plus the road if several estates share a name",
                    "Bedrooms and bathrooms, and whether a DSQ is included",
                    "The floors: tile, wood, or carpet you want listed separately",
                    "The floor number and whether there is a working lift",
                    "Parking, a gate pass, or a guard who must be told",
                    "Pets, and which room they can stay in",
                    "The date, and whether it is upkeep, a deep clean or a move",
                ],
            },
        ],
        place_paragraphs=[
            "Use the neighbourhood pages for Westlands, Kilimani, Kileleshwa, Lavington, Karen, Runda, Kiambu Road, the CBD, South B, South C, Embakasi, Parklands, Kasarani, Ruaka and Nairobi West. If your estate is not named, write it in the message.",
            "A house in Karen and a bedsitter in Kasarani are both Nairobi. They are not the same booking, which is why the estate belongs in the first line.",
        ],
        steps=[
            ("Tell us the house", "Neighbourhood, bedrooms, bathrooms, and upkeep, a deep clean or a move."),
            ("We confirm the property", "We reply on whether that address can be taken, and what the visit covers."),
            ("The team comes", "Someone you named opens the door. Extra rooms are agreed, not added at the gate."),
        ],
        faqs=[
            ("Do you offer house cleaning in Nairobi?", "Yes. Send the neighbourhood, the number of bedrooms and bathrooms, and the kind of clean you want."),
            ("Can I book a regular weekly clean?", "Yes. 1 weekly visit is a normal request. Say the day and how often. We confirm in the reply whether that schedule works for your area."),
            ("What is the difference between regular cleaning and a deep clean?", "Regular cleaning keeps the house tidy week to week. A deep clean goes further, into kitchen grease, bathroom build-up, inside cupboards and window tracks. Say which you need."),
            ("Can you clean an empty house before I move in or after I move out?", "Yes. Give the handover date and who will open the unit, for example the caretaker or agent."),
            ("Do I need to be home?", "Someone has to let the team in. If that's a caretaker or a house help, tell us when you enquire."),
            ("Which estates can enquire?", "Anywhere in Nairobi. Use the neighbourhood pages below, or name your estate in the message."),
        ],
    ),
    _page(
        slug="office-cleaning-nairobi",
        path="/office-cleaning/nairobi/",
        crumb="Nairobi",
        crumbs=[
            ("Home", "/"),
            ("Office cleaning", "/office-cleaning/"),
            ("Nairobi", "/office-cleaning/nairobi/"),
        ],
        title="Office Cleaning in Nairobi | Cleaning Services Kenya",
        description=(
            "Office cleaning in Nairobi for offices, shops, clinics and studios: regular or one-off, "
            f"before or after working hours. Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="OFFICE CLEANING IN NAIROBI",
        h1_html="Office cleaning services<br><em>in Nairobi.</em>",
        slogan_html="Desks, washrooms and the kitchenette, around your hours.",
        lead=(
            "Cleaning Services Kenya cleans offices in Nairobi on a regular round or as a one-off. "
            "Send the building, the rough size and the hours the rooms can be empty."
        ),
        image=IMG_WORK,
        image_alt="Commercial cleaning staff at work",
        schema_name="Office cleaning in Nairobi",
        service_type="Commercial cleaning",
        form_service="Office cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like to enquire about office cleaning in Nairobi.",
        booking_intro=(
            "Share the building or neighbourhood, the size and the hours you can give us. "
            f"The form opens WhatsApp with your enquiry ready to send. The phone line is {PHONE_DISPLAY}."
        ),
        location_placeholder="Nairobi neighbourhood",
        locations="nairobi",
        locations_h2_html="Where in Nairobi<br><em>the office sits.</em>",
        locations_note="Start with the CBD, Westlands, Kilimani or Parklands if that is the office. Other estates can still ask.",
        cta_em="the office",
        trust_items=NAIROBI_TRUST,
        area_served=NAIROBI_AREA,
        area_names=["Nairobi"],
        area_county="Nairobi County, Kenya",
        required_hrefs=NAIROBI_HREFS + [
            "/office-cleaning/",
            "/cleaning-services/nairobi/",
            "/carpet-cleaning/nairobi/",
            "/sofa-cleaning/nairobi/",
            "/fumigation/nairobi/",
            "/post-construction-cleaning/",
        ],
        required_anchors=[
            ("/office-cleaning/", "office cleaning across Kenya"),
            ("/fumigation/nairobi/", "fumigation for offices in Nairobi"),
            ("/post-construction-cleaning/", "after an office fit-out"),
        ],
        sections=[
            {
                "id": "scope",
                "eyebrow": "THE USUAL BRIEF",
                "h2_html": "Desks, washrooms<br><em>and the kitchenette.</em>",
                "paragraphs": [
                    "An office clean in Nairobi usually means workstations, floors, washrooms, the kitchenette and reception. A two-room studio is a different visit from a full floor in Upper Hill, so the room count belongs in the first message.",
                    "Say how many washrooms, and whether a cleaner already comes for a midday wipe that we should not duplicate.",
                    "For workplaces outside the city, use <a href=\"/office-cleaning/\">office cleaning across Kenya</a>. The city index is the <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning page</a>.",
                ],
                "cards": [
                    ("Workstations", "Desks, chairs and the floor under them. Say if screens and keyboards are in scope or left alone."),
                    ("Washrooms", "Staff washrooms and a client bathroom. The number changes the visit more than the desk count does."),
                    ("Kitchenette", "The counter, the sink and the cupboard fronts. Tell us if a fridge clean is wanted."),
                    ("Reception", "The desk, the glass and the floor a visitor sees first. Useful before a client day."),
                ],
            },
            {
                "id": "workplaces",
                "eyebrow": "WHERE THE ENQUIRIES COME FROM",
                "h2_html": "Nairobi workplaces<br><em>we hear from.</em>",
                "paragraphs": [
                    "Serviced and open-plan offices in Westlands, Upper Hill and Kilimani often have a shared kitchen and a rule about when contractors may be on the floor. CBD offices in older blocks add a shared lift and a guard at the desk.",
                    "Shops and showrooms on Mombasa Road and along Kiambu Road want the floor and the glass done before they open, or after the last customer. Clinics ask about waiting areas and admin rooms. If a treatment room is involved, say so when you enquire so we can talk about what is in and what is out. Co-working spaces need a time when members are not at the hot desks.",
                    "A home office inside a house is usually house cleaning. Use this page when the space has its own entrance, staff or customers.",
                ],
                "cards": [
                    ("Westlands and Kilimani", "Open-plan floors and smaller suites. Name the building, the floor and whether a shared kitchen is included."),
                    ("Upper Hill and the CBD", "Towers and older blocks with a shared lift. Say which floor, and whether the guard needs a name the day before."),
                    ("Parklands", "Suites near the hospitals and along the main roads. Say if the visit is a clinic waiting room or an office."),
                    ("Shops and clinics", "Showrooms, a shop floor, a waiting room and the admin desk. Say when customers are not there."),
                ],
            },
            {
                "id": "hours",
                "eyebrow": "THE HOURS",
                "h2_html": "Your hours,<br><em>then our reply.</em>",
                "paragraphs": [
                    "Ask for early morning, evening or a weekend if the office cannot be cleaned while people are working. We confirm the slot with you and, if the building requires it, with building management. Some blocks in the CBD and Upper Hill want a security sign-in and a name left at the desk the day before. Send that rule with the enquiry.",
                    "We only agree a time we can keep. If the window is too tight for the floor you described, the reply will say so rather than book a visit that starts late.",
                ],
            },
            {
                "id": "checklist",
                "eyebrow": "ONE-OFF OR RECURRING",
                "h2_html": "A short checklist<br><em>before you write.</em>",
                "paragraphs": [
                    "A one-off clean and a recurring visit are arranged differently.",
                ],
                "checklist": [
                    "One-off: the date, the rooms, and whether this is a move or a reset.",
                    "Recurring: the days, the start time and the rooms on every visit.",
                    "Westlands, CBD and Parklands: the building and the floor.",
                    "Access: whether reception needs a name the day before.",
                ],
            },
            {
                "id": "contract",
                "eyebrow": "HOW OFTEN",
                "h2_html": "Regular contract<br><em>or a one-off.</em>",
                "paragraphs": [
                    "A regular contract is a daily or weekly routine: the same rooms, the same days, adjusted when you tell us the office has changed. A one-off is a single clean. That might be an office move, a clean <a href=\"/post-construction-cleaning/\">after an office fit-out</a>, or an end-of-year reset before the office reopens in January.",
                    "Say which you want in the first message. A weekly visit and a one-day reset are not quoted as the same job, and the access rules are often different too. After a partition goes up in Westlands or Upper Hill, the dust on the desks is closer to a fit-out clean than to a Monday round.",
                ],
            },
            {
                "id": "tell-us",
                "eyebrow": "THE FIRST MESSAGE",
                "h2_html": "What to tell us<br><em>about the office.</em>",
                "paragraphs": [
                    "Floor area or the number of rooms and desks, how many washrooms, which floor, and the access times. Add a carpet or a set of fabric chairs if they need more than a vacuum or a wipe. The detail for those jobs sits on the Nairobi pages for <a href=\"/carpet-cleaning/nairobi/\">carpet cleaning</a> and <a href=\"/sofa-cleaning/nairobi/\">sofa cleaning</a>. List them in the same enquiry if you want them considered together.",
                    "A kitchen or a store with insects is <a href=\"/fumigation/nairobi/\">fumigation for offices in Nairobi</a>, booked as its own visit. Name it if you want both conversations started.",
                ],
                "bullets": [
                    "The building or the neighbourhood, and the floor",
                    "Desks or a rough floor area, and the washroom count",
                    "Daily, weekly, or a single date",
                    "Early morning, evening, weekend, or during the day",
                    "Any sign-in the guard or the manager requires",
                    "Carpet, chairs, or a fit-out that has just finished",
                ],
            },
        ],
        place_paragraphs=[
            "Name the part of the city first. <a href=\"/cleaning-services/nairobi-cbd/\">Nairobi CBD</a>, <a href=\"/cleaning-services/westlands/\">Westlands</a>, <a href=\"/cleaning-services/kilimani/\">Kilimani</a> and <a href=\"/cleaning-services/parklands/\">Parklands</a> are the office enquiries we can place fastest because the landmarks are clear. <a href=\"/cleaning-services/kiambu-road/\">Kiambu Road</a>, <a href=\"/cleaning-services/embakasi/\">Embakasi</a> and <a href=\"/cleaning-services/south-c/\">South C</a> cover showrooms, estate offices and workplaces near Mombasa Road.",
            "Upper Hill has no separate page. Name the building. The other neighbourhood pages below are there if the office is in Karen, Lavington, Kileleshwa, Runda, South B, Kasarani, Ruaka or Nairobi West.",
        ],
        steps=[
            ("Describe the workplace", "Building, size, washrooms and the hours the rooms are empty."),
            ("We confirm the slot", "You get a reply on the timing, including building rules if you sent them."),
            ("The clean starts", "The first visit follows that brief. A change of days is agreed, not assumed."),
        ],
        faqs=[
            ("Do you clean offices in Nairobi?", "Yes. Send the building or neighbourhood, the rough size and when the office can be cleaned."),
            ("Can cleaning happen outside working hours?", "Yes, ask for early morning, evening or weekend. We confirm the slot with you and, if needed, with building management."),
            ("Do you offer regular office cleaning or one-off cleans?", "Both. Say whether you want a daily or weekly routine, or a single clean such as after an office move or refit."),
            ("Can you clean shops, clinics and co-working spaces?", "Yes. Describe the rooms and when they're empty. Clinical treatment areas should be discussed when you enquire."),
            ("Can office carpets and chairs be cleaned too?", "Yes. List them in the enquiry. See the Nairobi carpet and sofa pages for what to include."),
            ("Which parts of Nairobi do you cover?", "Offices across the city, including the CBD, Westlands, Upper Hill, Kilimani and along Mombasa Road. Other areas can ask."),
        ],
    ),
    _page(
        slug="fumigation-mombasa",
        path="/fumigation/mombasa/",
        crumb="Mombasa",
        crumbs=[
            ("Home", "/"),
            ("Fumigation", "/fumigation/"),
            ("Mombasa", "/fumigation/mombasa/"),
        ],
        title="Fumigation Services in Mombasa | Cleaning Services Kenya",
        description=(
            "Fumigation and pest control in Mombasa for homes, apartments and businesses. "
            f"Cockroaches, bed bugs, termites and more. Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="FUMIGATION SERVICES IN MOMBASA",
        h1_html="Fumigation services<br><em>in Mombasa.</em>",
        slogan_html="A visit arranged for one building on the coast.",
        lead=(
            "Cleaning Services Kenya arranges fumigation services in Mombasa for homes, apartments and businesses. "
            "Send the area, the pest and the property type."
        ),
        image=IMG_TEAM,
        image_alt="A team of professional cleaners ready to work",
        schema_name="Fumigation services in Mombasa",
        service_type="Fumigation",
        form_service="Fumigation & pest control",
        whatsapp_text="Hello Cleaning Services Kenya, I would like to enquire about fumigation services in Mombasa.",
        booking_intro=(
            "Send the area, the pest and the type of property. "
            f"Your enquiry opens in WhatsApp for you to review before it is sent. You can also call {PHONE_DISPLAY}."
        ),
        location_placeholder="Mombasa area",
        locations="listed",
        locations_eyebrow="MOMBASA AND THE COAST",
        locations_h2_html="Where in Mombasa<br><em>the property sits.</em>",
        location_links_heading="Coastal towns",
        locations_note="Each property is confirmed in the reply. A nearby town is not booked until we accept that address.",
        location_links=(
            ("/cleaning-services/mombasa/", "Mombasa"),
            ("/cleaning-services/mtwapa/", "Mtwapa"),
            ("/cleaning-services/kilifi/", "Kilifi"),
            ("/cleaning-services/ukunda/", "Ukunda"),
            ("/cleaning-services/watamu/", "Watamu"),
        ),
        cta_em="fumigation in Mombasa",
        trust_items=(
            ("01", "Phone or WhatsApp"),
            ("02", "We confirm the property"),
            ("03", "We come to you"),
            ("04", "Across Mombasa"),
        ),
        area_served={
            "@type": "City",
            "name": "Mombasa",
            "containedInPlace": {
                "@type": "AdministrativeArea",
                "name": "Mombasa County, Kenya",
            },
        },
        area_names=["Mombasa"],
        area_county="Mombasa County, Kenya",
        required_hrefs=[
            "/fumigation/",
            "/fumigation/nairobi/",
            "/cleaning-services/mombasa/",
            "/cleaning-services/mtwapa/",
            "/cleaning-services/ukunda/",
            "/cleaning-services/kilifi/",
            "/cleaning-services/watamu/",
        ],
        required_anchors=[
            ("/fumigation/", "fumigation across Kenya"),
            ("/fumigation/nairobi/", "fumigation in Nairobi"),
        ],
        sections=[
            {
                "id": "enquiry",
                "eyebrow": "ONE BUILDING",
                "h2_html": "A visit arranged<br><em>for one building.</em>",
                "paragraphs": [
                    "Fumigation services in Mombasa are booked for a property you name, not for a whole estate at once. Tell us the area, the pest, the property type and the rooms. A flat in Nyali and a shop in Old Town are both possible. They are not the same visit, because the rooms, the access and the hours are different.",
                    "The coast is humid, and buildings are often open to a balcony or a yard. Say whether the activity is indoors, in a store, or around the compound. A shared drain in an apartment block can matter as much as the kitchen you are looking at. Mention a neighbour or a ground-floor restaurant if that seems to be where it starts.",
                    "This visit is separate from a house clean. For other towns in Kenya, use <a href=\"/fumigation/\">fumigation across Kenya</a>. The inland city page is <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. A general clean in this city starts on the <a href=\"/cleaning-services/mombasa/\">Mombasa cleaning page</a>.",
                ],
            },
            {
                "id": "signs",
                "eyebrow": "WHAT PEOPLE REPORT",
                "h2_html": "What people are seeing<br><em>on the coast.</em>",
                "paragraphs": [
                    "Tell us the signs. The reply is planned from what you have seen, not from a guess about the whole neighbourhood.",
                ],
                "cards": [
                    ("Cockroaches", "Kitchens, drains and the gap behind a fridge or a water heater. Say if you see them by day or only after dark, and whether a restaurant is below the flat."),
                    ("Bed bugs", "Bedrooms and holiday lets: mattress seams, the frame and the nearest sofa. Say how many rooms, and whether guests are due."),
                    ("Termites", "Wings on a sill, mud on a wall, or timber in a frame, a door or a makuti roof structure that sounds thin. Say which timber."),
                    ("Rodents", "Droppings, gnawed packets or scratching at night. Common in stores and shops near the port and in Old Town. Say rats or mice if you know."),
                    ("Mosquitoes", "Activity at dusk on a balcony, or around a compound where water has stood after the long rains. Say if it is indoors, outside, or both."),
                ],
            },
            {
                "id": "properties",
                "eyebrow": "PROPERTY TYPES",
                "h2_html": "Apartments, holiday lets,<br><em>hotels and shops.</em>",
                "paragraphs": [
                    "Nyali and Bamburi apartment blocks are a frequent request: one kitchen, a store and a balcony, with a caretaker who holds a spare key. Say the floor and whether the refuse area is part of what you want looked at. Shanzu holiday homes, and Airbnb units toward Mtwapa, need a time between guests. Give both the check-out and the check-in.",
                    "Old Town and Kisauni shops and stores need a moment when customers are not inside, and a list of the food rooms and the dry store. Restaurants should count the kitchen, the store and the waste area, and offer a time after service. Schools and small hotels can ask in the same way: name the blocks, and pick a time those rooms are empty.",
                    "Tudor houses and Likoni homes on the island side and the south coast are welcome too. Say if a makuti roof, a timber ceiling or an outdoor kitchen is part of the report. We confirm that property before a visit is booked.",
                ],
                "cards": [
                    ("Apartments", "Nyali and Bamburi blocks. Floor, keys, and whether the balcony is included."),
                    ("Holiday lets", "Shanzu, Mtwapa and furnished units between guests. Send both dates."),
                    ("Shops and stores", "Old Town, Kisauni and shops near the port. List the food rooms."),
                    ("Hotels and schools", "Rooms that can be emptied. Name the block and the hour they are free."),
                ],
            },
            {
                "id": "expect",
                "eyebrow": "ON THE DAY",
                "h2_html": "What to expect<br><em>from the visit.</em>",
                "paragraphs": [
                    "Someone has to open the rooms you named. The work follows the enquiry. A store, a roof void or a staff quarter that was not mentioned is not added at the door.",
                    "You are told which rooms were treated. Insects and rodents can show up again where food is left open, water stands, or a shared drain stays in use. A later visit is a new enquiry, not an automatic return. If you want that second visit, write again with what you are seeing then.",
                ],
            },
            {
                "id": "prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "How to prepare<br><em>the property.</em>",
                "paragraphs": [
                    "Do this before the visit so the rooms you listed can actually be opened.",
                ],
                "bullets": [
                    "Clear the kitchen counters and the cupboard under the sink",
                    "Put open food into closed containers, including in a shop store",
                    "List every room where you have seen activity, including the store and the balcony",
                    "For bed bugs, move the bed a short way off the wall if you can",
                    "Say if pets live there and which room they can stay in during the visit",
                    "For a restaurant, a hotel or a school, pick a time those rooms are not in use",
                    "Have someone on site who can open every room on the list",
                ],
            },
        ],
        place_paragraphs=[
            "Mombasa Island and the mainland are both in range, including Nyali, Bamburi, Tudor, Likoni, Kisauni, Shanzu and Old Town. Name the area in the message. There is no separate page for each estate, so the area name is the detail that places the job.",
            "Nearby towns have their own cleaning pages: <a href=\"/cleaning-services/mtwapa/\">Mtwapa</a>, <a href=\"/cleaning-services/kilifi/\">Kilifi</a>, <a href=\"/cleaning-services/ukunda/\">Ukunda</a> and <a href=\"/cleaning-services/watamu/\">Watamu</a>. An enquiry from one of those is confirmed on its own. Do not assume a Mombasa booking covers a house further up the coast.",
        ],
        steps=[
            ("Tell us what you see", "Area, pest, property and rooms. A photo helps."),
            ("We confirm the property", "We reply on whether we can take that part of the coast. Nothing is booked until you accept."),
            ("We come to you", "Someone on site opens the rooms you named."),
        ],
        faqs=[
            ("Do you offer fumigation services in Mombasa?", "Yes. Send the area, the pest and the property type. We confirm the property before a visit is booked."),
            ("Can a holiday let or Airbnb be done between guests?", "Yes. Give the check-out and check-in times and the number of rooms, so the visit fits the gap."),
            ("Which pests can the visit cover?", "Cockroaches, bed bugs, termites, rodents and mosquitoes. Say which, and where you've seen them."),
            ("Can shops, restaurants and hotels request a visit?", "Yes. Offer a time when the rooms aren't in use and list the food and store areas."),
            ("How should we prepare?", "Clear kitchen counters, put open food away, list every room with activity, and have someone there to open them."),
            ("Which areas can enquire?", "Mombasa Island and the mainland, including Nyali, Bamburi, Likoni and Kisauni, and nearby towns such as Mtwapa and Ukunda. Each property is confirmed in the reply."),
        ],
    ),
    _page(
        slug="post-construction-cleaning",
        path="/post-construction-cleaning/",
        crumb="Post-construction cleaning",
        crumbs=[
            ("Home", "/"),
            ("Post-construction cleaning", "/post-construction-cleaning/"),
        ],
        title="Post-Construction Cleaning | Cleaning Services Kenya",
        description=(
            "Post-construction and after-renovation cleaning in Nairobi and across Kenya: "
            f"builders' dust, paint marks and handover cleans. WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="POST-CONSTRUCTION CLEANING",
        h1_html="Post-construction cleaning<br><em>in Nairobi &amp; Kenya.</em>",
        slogan_html="After the builders leave, before the keys are handed over.",
        lead=(
            "Cleaning Services Kenya cleans properties after building work and renovations in Nairobi and across Kenya. "
            "Send the rooms or the number of units, and the date the keys change hands."
        ),
        image=IMG_WORK,
        image_alt="Commercial cleaning staff at work",
        schema_name="Post-construction cleaning",
        service_type="Post-construction cleaning",
        form_service="Post-construction cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like to enquire about post-construction cleaning.",
        booking_intro=(
            "Tell us the town, how many rooms or units, and whether the builders have finished. "
            f"Photos help. You can also call {PHONE_DISPLAY}."
        ),
        location_placeholder="Town / neighbourhood",
        locations="listed",
        locations_eyebrow="WHERE THE BUILDING IS",
        locations_h2_html="Nairobi, and towns<br><em>around the city.</em>",
        location_links_heading="Estates and towns",
        locations_note="Name the estate even if it is not in this list. Each property is confirmed in the reply.",
        location_links=(
            ("/cleaning-services/nairobi/", "Nairobi"),
            ("/cleaning-services/kilimani/", "Kilimani"),
            ("/cleaning-services/kileleshwa/", "Kileleshwa"),
            ("/cleaning-services/ruaka/", "Ruaka"),
            ("/cleaning-services/kiambu-road/", "Kiambu Road"),
            ("/cleaning-services/ruiru/", "Ruiru"),
            ("/cleaning-services/kitengela/", "Kitengela"),
            ("/cleaning-services/athi-river/", "Athi River"),
            ("/cleaning-services/ngong/", "Ngong"),
        ),
        cta_em="the handover",
        trust_items=(
            ("01", "Phone or WhatsApp"),
            ("02", "We confirm the property"),
            ("03", "We come to you"),
            ("04", "Nairobi and beyond"),
        ),
        area_served=[
            {"@type": "Country", "name": "Kenya"},
            NAIROBI_AREA,
        ],
        area_names=["Kenya", "Nairobi"],
        area_county="Nairobi County, Kenya",
        required_hrefs=[
            "/house-cleaning/",
            "/house-cleaning/nairobi/",
            "/office-cleaning/nairobi/",
            "/cleaning-services/nairobi/",
            "/carpet-cleaning/nairobi/",
            "/cleaning-services/ruaka/",
            "/cleaning-services/kiambu-road/",
            "/cleaning-services/kilimani/",
            "/cleaning-services/kileleshwa/",
            "/cleaning-services/ruiru/",
            "/cleaning-services/kitengela/",
            "/cleaning-services/athi-river/",
            "/cleaning-services/ngong/",
        ],
        required_anchors=[
            ("/house-cleaning/nairobi/", "house cleaning in Nairobi"),
            ("/office-cleaning/nairobi/", "office cleaning in Nairobi"),
        ],
        sections=[
            {
                "id": "after-builders",
                "eyebrow": "WHO BOOKS THIS",
                "h2_html": "After the builders,<br><em>before the keys.</em>",
                "paragraphs": [
                    "Post-construction cleaning is the clean after building or renovation work, once the trades have left and before someone moves in, lets the unit or hands over the keys. It is not a weekly house clean. The dust, the stickers and the splashes are the job.",
                    "Homeowners book it after a renovation of a house they are living in, or of a house they are about to move into. Developers book it when a block of new units is ready for buyers to walk through. Landlords book it after a refit between tenants. Offices book it when a fit-out is finished and staff are about to return to the floor.",
                    "If the home is already lived in and you want the ordinary rooms kept up, that is <a href=\"/house-cleaning/\">house cleaning</a>, or <a href=\"/house-cleaning/nairobi/\">house cleaning in Nairobi</a> when the property is in the city. Use this page when the reason is the building work.",
                ],
                "cards": [
                    ("After a renovation", "A homeowner whose kitchen, bathrooms or an extra room have just been finished."),
                    ("New units", "A developer or agent handing several flats to buyers on one date."),
                    ("Between tenants", "A landlord whose refit has left dust in a flat that must be viewed."),
                    ("Office fit-outs", "A floor that has been partitioned and is about to be occupied."),
                ],
            },
            {
                "id": "scope",
                "eyebrow": "WHAT IS REMOVED",
                "h2_html": "What the clean<br><em>covers.</em>",
                "paragraphs": [
                    "The work is the removal of construction residue. Fine dust sits on every surface and inside cupboards, including the tops of door frames and the tracks of sliding doors. Paint and cement splashes mark tiles, glass, window frames and sometimes a bathtub. Window tracks and frames hold grit. Stickers and label residue stay on new panes, appliances and sanitary ware. Floors hold footprints and plaster.",
                    "Say what you can still see. A light dusting after a careful contractor is a smaller job than a flat where the floors were not covered and every room is white with plaster. Photos of the worst room, the windows and the sanitary ware help us reply accurately.",
                    "We do not describe this as anything other than a clean of what the builders left. If fitted carpet was down during the works and is holding dust, list those rooms and see <a href=\"/carpet-cleaning/nairobi/\">carpet cleaning in Nairobi</a> for what to include. Carpet is an extra line, not an assumption.",
                ],
            },
            {
                "id": "nairobi-builds",
                "eyebrow": "NEW BUILDINGS",
                "h2_html": "New apartments and estates<br><em>in Nairobi.</em>",
                "paragraphs": [
                    "Most of these enquiries are in and around Nairobi, where the new blocks are. Multi-unit handovers come from Kilimani and Kileleshwa, from Ruaka and along Kiambu Road, and from Syokimau and Athi River where several units in one court are finished together. A buyer walking through on a Saturday is a different deadline from a tenant collecting keys on a Monday. Send the date.",
                    "Maisonettes in Ruiru, Kitengela and Ngong are the other pattern: one house, two floors, dust on the stairs and paint on the window glass. The town pages are <a href=\"/cleaning-services/ruiru/\">Ruiru</a>, <a href=\"/cleaning-services/kitengela/\">Kitengela</a>, <a href=\"/cleaning-services/athi-river/\">Athi River</a> and <a href=\"/cleaning-services/ngong/\">Ngong</a>. For the city estates, use <a href=\"/cleaning-services/kilimani/\">Kilimani</a>, <a href=\"/cleaning-services/kileleshwa/\">Kileleshwa</a>, <a href=\"/cleaning-services/ruaka/\">Ruaka</a> and <a href=\"/cleaning-services/kiambu-road/\">Kiambu Road</a>.",
                    "The overview for the city is the <a href=\"/cleaning-services/nairobi/\">Nairobi cleaning page</a>. Name the block or the estate even if you also send that link.",
                ],
            },
            {
                "id": "fit-out",
                "eyebrow": "OCCUPIED AND COMMERCIAL",
                "h2_html": "Renovations and<br><em>office fit-outs.</em>",
                "paragraphs": [
                    "A kitchen or bathroom refit in an occupied home is booked room by room. Say which rooms were worked on and where the dust travelled. It often reaches the passage, the bedrooms with open doors, and the inside of nearby cupboards. The household may still be sleeping there, so the date and the hours matter.",
                    "Partitioned offices in Westlands and Upper Hill are the commercial version. After the fit-out, desks arrive and the dust is still on the sills, the new glass and the floor. That clean can sit with <a href=\"/office-cleaning/nairobi/\">office cleaning in Nairobi</a> if you also want a regular round afterwards. The handover clean itself is this page. Tell us whether the floor is still empty or already furnished.",
                ],
            },
            {
                "id": "tell-us",
                "eyebrow": "THE FIRST MESSAGE",
                "h2_html": "What to tell us<br><em>before we reply.</em>",
                "paragraphs": [
                    "These points decide whether we can take the job and how the reply is framed.",
                ],
                "bullets": [
                    "The number of units or rooms, and the town or estate",
                    "Whether the builders have finished, or which trade is still on site",
                    "Whether water and power are on",
                    "The floor, the lift, and who can grant access",
                    "The handover date, or the day a buyer or tenant walks through",
                    "Photos of the dustiest room, the glass and the sanitary ware",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi carries most of the construction enquiries, and the surrounding towns are part of the same conversation. A unit in Kilimani and a maisonette in Kitengela both need the estate named so the reply is about the right gate.",
            "Towns further afield can ask as well. Each property is confirmed in the reply. We do not treat a message that only says Kenya as a booked address.",
        ],
        steps=[
            ("Tell us the building", "Units or rooms, the estate, whether the builders have finished, and the handover date."),
            ("We confirm the property", "We reply on access, water and power, and what the clean covers. Photos make that reply sharper."),
            ("We come before the keys", "The visit is timed before the handover you named, once you accept."),
        ],
        faqs=[
            ("What is post-construction cleaning?", "A clean after building or renovation work. It removes builders' dust, paint and cement marks, and debris left on surfaces, so the property is ready to live in, let or hand over."),
            ("When should the clean be booked?", "Once the builders have finished and water and power are on. Tell us the handover date so the clean happens before it."),
            ("Can you clean several new units in one block?", "Yes. 1 enquiry can cover the block. Give the unit count, sizes and access arrangements."),
            ("Do you clean after a kitchen or bathroom renovation in an occupied home?", "Yes. Say which rooms were worked on and where the dust spread."),
            ("What decides the quote?", "The size of the property, how much residue is left and the access. Photos help us reply accurately."),
            ("Which areas can enquire?", "Nairobi and its surrounding towns, and towns across Kenya. Each property is confirmed in the reply."),
        ],
    ),
]
