"""Pest-control hub, city, contract and fumigation-town pages.

Each URL has its own title, description, H1, FAQs and local detail.
No prices are published. Work is at the customer's property.
"""
from page_chrome import IMG_HOME, IMG_TEAM, IMG_WORK, NAIROBI_AREA_PAGES, PHONE_DISPLAY

NAIROBI_LINKS = tuple(
    (f"/cleaning-services/{slug}/", name) for slug, name in NAIROBI_AREA_PAGES
)
TEAM_ALT = "A team of professional cleaners ready to work"
HOME_ALT = "Cleaning team refreshing a modern apartment living room"
WORK_ALT = "Commercial cleaning staff at work"
PHONE = PHONE_DISPLAY


def _page(**kwargs):
    kwargs.setdefault("path", f"/{kwargs['slug']}/")
    kwargs.setdefault("form_service", "Fumigation & pest control")
    kwargs.setdefault("service_type", "Pest control")
    kwargs.setdefault("image", IMG_TEAM)
    kwargs.setdefault("image_alt", TEAM_ALT)
    kwargs.setdefault("contract_default", "residential")
    kwargs.setdefault("business_default", "")
    return kwargs


def _area(name, county):
    return {
        "@type": "City",
        "name": name,
        "containedInPlace": {
            "@type": "AdministrativeArea",
            "name": county,
        },
    }


def _trust(place):
    return (
        ("01", "Phone or WhatsApp"),
        ("02", "We confirm the property"),
        ("03", "We come to you"),
        ("04", place),
    )


PEST_PAGES = [
    _page(
        slug="pest-control",
        crumb="Pest control",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/")],
        title="Pest Control Services in Kenya | Cleaning Services Kenya",
        description=(
            "Pest control for homes and businesses across Kenya. Cockroaches, bed bugs, "
            f"termites and rodents, quoted per property. Call or WhatsApp {PHONE}."
        ),
        eyebrow="PEST CONTROL ACROSS KENYA",
        h1_html="Pest control for homes<br><em>and workplaces.</em>",
        slogan_html="One property, one pest, one clear quote.",
        lead=(
            "Tell us the town, the pest and whether the job is a one-off home visit or a "
            "monthly or quarterly contract. Cleaning Services Kenya confirms the property before anything is booked."
        ),
        schema_name="Pest control in Kenya",
        whatsapp_text="Hello Cleaning Services Kenya, I would like a pest control quote.",
        booking_intro=(
            "Say if this is a home or a commercial contract, name the pest, and give the town. "
            f"The form opens WhatsApp for you to review. You can also call {PHONE}."
        ),
        location_placeholder="Town or estate",
        locations="listed",
        locations_eyebrow="WHERE TO START",
        locations_h2_html="Cities, towns<br><em>and the pest itself.</em>",
        location_links_heading="Open a page",
        locations_note="Each page is a way in. The visit is still confirmed for the address you send.",
        location_links=(
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/pest-control/kisumu/", "Kisumu"),
            ("/pest-control/nakuru/", "Nakuru"),
            ("/fumigation/eldoret/", "Eldoret fumigation"),
            ("/fumigation/thika/", "Thika fumigation"),
            ("/fumigation/ruiru/", "Ruiru fumigation"),
            ("/fumigation/kitengela/", "Kitengela fumigation"),
            ("/fumigation/ongata-rongai/", "Ongata Rongai fumigation"),
            ("/commercial-pest-control/", "Commercial contracts"),
            ("/pest-control/restaurants-and-hotels/", "Restaurants and hotels"),
            ("/pest-control/apartments-and-airbnbs/", "Apartments and Airbnbs"),
        ),
        cta_em="pest control",
        trust_items=_trust("Nairobi and beyond"),
        area_served=[
            {"@type": "Country", "name": "Kenya"},
            _area("Nairobi", "Nairobi County, Kenya"),
            _area("Mombasa", "Mombasa County, Kenya"),
            _area("Kisumu", "Kisumu County, Kenya"),
            _area("Nakuru", "Nakuru County, Kenya"),
        ],
        area_names=["Kenya", "Nairobi", "Mombasa", "Kisumu", "Nakuru"],
        required_hrefs=[
            "/pest-control/nairobi/",
            "/pest-control/mombasa/",
            "/pest-control/kisumu/",
            "/pest-control/nakuru/",
            "/commercial-pest-control/",
            "/pest-control/restaurants-and-hotels/",
            "/pest-control/apartments-and-airbnbs/",
            "/pest-control/bed-bug-treatment/",
            "/pest-control/cockroach-control/",
            "/pest-control/termite-control/",
            "/pest-control/rodent-control/",
            "/fumigation/",
            "/fumigation/nakuru/",
            "/fumigation/kisumu/",
            "/fumigation/eldoret/",
            "/fumigation/thika/",
            "/fumigation/ruiru/",
            "/fumigation/kitengela/",
            "/fumigation/ongata-rongai/",
            "/guides/how-to-prepare-for-fumigation/",
            "/guides/bed-bugs-and-cockroaches-kenya/",
        ],
        required_anchors=[
            ("/pest-control/nairobi/", "pest control in Nairobi"),
            ("/pest-control/mombasa/", "pest control in Mombasa"),
            ("/pest-control/kisumu/", "pest control in Kisumu"),
            ("/pest-control/nakuru/", "pest control in Nakuru"),
            ("/commercial-pest-control/", "commercial pest control"),
            ("/pest-control/bed-bug-treatment/", "bed bug treatment"),
            ("/pest-control/cockroach-control/", "cockroach control"),
            ("/pest-control/termite-control/", "termite control"),
            ("/pest-control/rodent-control/", "rodent control"),
            ("/fumigation/", "fumigation services"),
        ],
        sections=[
            {
                "id": "one-property",
                "eyebrow": "HOW AN ENQUIRY STARTS",
                "h2_html": "A visit for one<br><em>nyumba or duka.</em>",
                "paragraphs": [
                    "People in Kenya say pest control and fumigation for the same phone call. This page is the front door. A one-off visit for a family home is a different brief from a kitchen that needs a monthly round, so the quote form asks which one you want before the message is written.",
                    "Start with what you have seen, not with a guess about the whole estate. A bedsitter, a maisonette and a shop on the same road can all ask. They do not share one booking. Tell us the town, the rooms, and whether food is stored there. If you already know the city, open <a href=\"/pest-control/nairobi/\">pest control in Nairobi</a>, <a href=\"/pest-control/mombasa/\">pest control in Mombasa</a>, <a href=\"/pest-control/kisumu/\">pest control in Kisumu</a> or <a href=\"/pest-control/nakuru/\">pest control in Nakuru</a>.",
                    "The treatment visit itself, when that is the job you want, is arranged as <a href=\"/fumigation/\">fumigation services</a>. Read <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a> before the day, and <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">bed bugs and cockroaches</a> if you are still naming what you found.",
                ],
            },
            {
                "id": "pests",
                "eyebrow": "WHICH PEST",
                "h2_html": "Name the pest<br><em>before the quote.</em>",
                "paragraphs": [
                    "The first reply follows the pest you name. A bedroom problem and a store problem do not use the same plan, and a timber problem is different again. If you are unsure, describe the signs and send a photo. We would rather start from a careful description than from the wrong label.",
                ],
                "cards": [
                    ("Cockroaches", "Kitchens, drains and the gap behind a fridge. Say if you see them by day or only after dark, and whether a food business is nearby."),
                    ("Bed bugs", "Mattress seams, bed frames and sofa joints. Say how many rooms, and whether guests or a new tenant are due."),
                    ("Termites", "Wings on a sill, mud on a wall, or timber that sounds thin. Say which door, frame or roof member."),
                    ("Rodents", "Droppings, gnawed packets or scratching at night. Say rats or mice if you know, and whether a store is involved."),
                ],
            },
            {
                "id": "home-or-contract",
                "eyebrow": "HOME OR CONTRACT",
                "h2_html": "A one-off home,<br><em>or a contract.</em>",
                "paragraphs": [
                    "On the quote form, choose Residential — One-off when the job is a house, a flat or a bedsitter and you want a single visit. Choose Commercial — Monthly/Quarterly Contract when the property is a workplace and you want a repeating round. The choice is written into the WhatsApp message so an office, a restaurant, a hotel or an Airbnb is not mixed up with a family home.",
                    "Workplaces that want that repeating round should start at <a href=\"/commercial-pest-control/\">commercial pest control</a>. Kitchens and guest rooms have their own page for <a href=\"/pest-control/restaurants-and-hotels/\">restaurants and hotels</a>. Blocks and short stays are under <a href=\"/pest-control/apartments-and-airbnbs/\">apartments and Airbnbs</a>. A home can still mention a shop if both need a look, and we will separate the lines in the reply.",
                ],
            },
            {
                "id": "which-page",
                "eyebrow": "GO STRAIGHT TO THE PEST",
                "h2_html": "If you already<br><em>know the pest.</em>",
                "paragraphs": [
                    "Open the page that matches what you found: <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a>, <a href=\"/pest-control/cockroach-control/\">cockroach control</a>, <a href=\"/pest-control/termite-control/\">termite control</a> or <a href=\"/pest-control/rodent-control/\">rodent control</a>. Each one explains what to tell us and how a home visit differs from a contract.",
                    "Outside the four city pages, fumigation is listed for <a href=\"/fumigation/nakuru/\">fumigation in Nakuru</a>, <a href=\"/fumigation/kisumu/\">fumigation in Kisumu</a>, <a href=\"/fumigation/eldoret/\">fumigation in Eldoret</a>, <a href=\"/fumigation/thika/\">fumigation in Thika</a>, <a href=\"/fumigation/ruiru/\">fumigation in Ruiru</a>, <a href=\"/fumigation/kitengela/\">fumigation in Kitengela</a> and <a href=\"/fumigation/ongata-rongai/\">fumigation in Ongata Rongai</a>. Another town can still ask from this page. Write the town in the form.",
                ],
            },
            {
                "id": "prepare",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "A short list<br><em>for the first visit.</em>",
                "paragraphs": [
                    "Do this once a day is agreed. It is the same idea in a house and in a shop: the rooms you named have to be openable.",
                ],
                "bullets": [
                    "List every room where you have seen activity, including a store or an SQ",
                    "Put open food into closed containers",
                    "Clear the counter and the cupboard under the sink if the kitchen is involved",
                    "For bed bugs, leave the bed where it is and say whether it can be moved",
                    "Say if pets live there and which room they can stay in",
                    "For a business, offer a time when customers or staff are not in those rooms",
                    "Have someone on site who can open every room on the list",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi, Mombasa, Kisumu and Nakuru each have a pest-control page. Eldoret, Thika, Ruiru, Kitengela and Ongata Rongai have fumigation pages because those are the towns people ask about next. A town that is not listed can still be written in the form.",
            "We do not publish a street address. The work happens at your property, and availability is confirmed for that address.",
        ],
        steps=[
            ("Tell us the pest", "Town, rooms, and whether it is a home or a commercial contract."),
            ("We confirm the property", "You get a yes or no for that address, and a quote that matches the brief."),
            ("We come to you", "Someone on site opens the rooms you named."),
        ],
        faqs=[
            ("Do you offer pest control across Kenya?", "Yes. Send the town, the pest and the property type. We confirm that address before a visit is booked."),
            ("Is pest control the same as fumigation?", "In everyday use in Kenya, people use both words for a treatment visit. This page is the overview. The fumigation pages are the visit itself."),
            ("Can I ask for a one-off home visit?", "Yes. Choose Residential — One-off on the form and describe the rooms."),
            ("Can a business ask for a monthly or quarterly round?", "Yes. Choose Commercial — Monthly/Quarterly Contract and add the business type so the lead is flagged correctly."),
            ("Which pests can I name?", "Cockroaches, bed bugs, termites and rodents are the usual briefs. If you are unsure, describe the signs and send a photo."),
            ("Do I need to leave during the visit?", "Usually people step out of the rooms being treated. The technician says when those rooms can be used again."),
        ],
    ),
]

from pest_city_pages import CITY_PAGES
from pest_contract_pages import CONTRACT_PAGES
from pest_species_pages import SPECIES_PAGES
from fumigation_town_pages import TOWN_PAGES

PEST_PAGES.extend(CITY_PAGES)
PEST_PAGES.extend(CONTRACT_PAGES)
PEST_PAGES.extend(SPECIES_PAGES)
PEST_PAGES.extend(TOWN_PAGES)
