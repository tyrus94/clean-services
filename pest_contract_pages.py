"""Commercial, restaurant and apartment pest-control pages."""
from page_chrome import IMG_HOME, IMG_WORK, PHONE_DISPLAY

from pest_pages import _area, _page, _trust

PHONE = PHONE_DISPLAY
WORK_ALT = "Commercial cleaning staff at work"
HOME_ALT = "Cleaning team refreshing a modern apartment living room"

CONTRACT_PAGES = [
    _page(
        slug="commercial-pest-control",
        path="/commercial-pest-control/",
        crumb="Commercial pest control",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Commercial", "/commercial-pest-control/")],
        title="Commercial Pest Control in Kenya | Cleaning Services Kenya",
        description=(
            "Commercial pest control in Kenya for offices, restaurants, hotels and "
            f"Airbnb hosts. Monthly or quarterly rounds. Call or WhatsApp {PHONE}."
        ),
        eyebrow="COMMERCIAL PEST CONTROL",
        h1_html="Commercial pest control<br><em>on a contract.</em>",
        slogan_html="Monthly or quarterly visits for workplaces, not one-off house jobs.",
        lead=(
            "Offices, restaurants, hotels and short-stay hosts need a repeating visit, not a single Saturday call. "
            "Choose the commercial contract on the form so the lead is flagged."
        ),
        image=IMG_WORK,
        image_alt=WORK_ALT,
        schema_name="Commercial pest control in Kenya",
        service_type="Commercial pest control",
        contract_default="commercial",
        whatsapp_text="Hello Cleaning Services Kenya, I would like a commercial pest control contract.",
        booking_intro=(
            "The commercial option is already selected. Add monthly or quarterly, and the business type. "
            f"Your message opens in WhatsApp for you to send. Call {PHONE} if you prefer."
        ),
        location_placeholder="Town and building",
        locations="listed",
        locations_eyebrow="WORKPLACES",
        locations_h2_html="Offices, kitchens<br><em>and short stays.</em>",
        location_links_heading="Contract pages",
        locations_note="A contract is agreed per site. A second branch is a second line on the quote.",
        location_links=(
            ("/pest-control/", "Pest control overview"),
            ("/pest-control/restaurants-and-hotels/", "Restaurants and hotels"),
            ("/pest-control/apartments-and-airbnbs/", "Apartments and Airbnbs"),
            ("/office-cleaning/", "Office cleaning"),
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/fumigation/", "Fumigation"),
        ),
        cta_em="a commercial contract",
        trust_items=_trust("Workplaces in Kenya"),
        area_served=[
            {"@type": "Country", "name": "Kenya"},
            _area("Nairobi", "Nairobi County, Kenya"),
            _area("Mombasa", "Mombasa County, Kenya"),
        ],
        area_names=["Kenya", "Nairobi", "Mombasa"],
        required_hrefs=[
            "/pest-control/",
            "/pest-control/restaurants-and-hotels/",
            "/pest-control/apartments-and-airbnbs/",
            "/office-cleaning/",
            "/office-cleaning/nairobi/",
            "/fumigation/",
            "/pest-control/cockroach-control/",
            "/pest-control/rodent-control/",
        ],
        required_anchors=[
            ("/pest-control/restaurants-and-hotels/", "restaurants and hotels"),
            ("/pest-control/apartments-and-airbnbs/", "apartments and Airbnbs"),
            ("/office-cleaning/", "office cleaning"),
            ("/pest-control/", "pest control across Kenya"),
            ("/fumigation/", "fumigation services"),
        ],
        sections=[
            {
                "id": "contract",
                "eyebrow": "A REPEATING ROUND",
                "h2_html": "Monthly or quarterly,<br><em>agreed in writing.</em>",
                "paragraphs": [
                    "A commercial pest-control contract is a visit that comes back. Offices want it before staff arrive. Restaurants want it after the last service. Hotels want guest rooms done between stays, and a kitchen done when the pass is quiet. The form asks for Monthly, Quarterly, a one-off commercial visit, or Not sure yet. Pick the closest one. We confirm the rhythm in the reply.",
                    "The same form asks for a business type: Office, Restaurant, Hotel, Airbnb / short stay, Apartment block, or Other commercial. That line is what flags the lead. A Westlands office and a family house in the same inbox should not look the same, and they will not, once the contract type is selected.",
                    "One-off homes stay on <a href=\"/pest-control/\">pest control across Kenya</a> with Residential — One-off. The treatment visit, when you are ready for the day itself, is <a href=\"/fumigation/\">fumigation services</a>.",
                    "Say who approves the visit. In a managed building that is often a property manager rather than the person who noticed the pest. Give their name in the notes if they must sign the team in. A contract that starts with one floor and later adds a canteen should be written that way from the first message, so the second room is not a surprise.",
                ],
            },
            {
                "id": "sites",
                "eyebrow": "WHICH SITE",
                "h2_html": "Tell us the rooms<br><em>that matter.</em>",
                "paragraphs": [
                    "A contract is only as clear as the room list. Name the kitchen, the store, the bin area, the reception and any staff quarters. A floor of desks with no food is a different round from a canteen. Say how many floors and whether a caretaker or a security desk has to sign the team in.",
                ],
                "cards": [
                    ("Offices", "Reception, tea station, store and washrooms. Say the hour the floor is empty."),
                    ("Restaurants and hotels", "Kitchen, dry store, waste area and guest rooms. Use the dedicated page if that is the whole brief."),
                    ("Airbnb and blocks", "Units between guests, plus shared drains and a refuse room if the caretaker allows it."),
                    ("More than one branch", "List each town. A second site is quoted on its own line."),
                ],
            },
            {
                "id": "where-next",
                "eyebrow": "MATCH THE BUILDING",
                "h2_html": "Kitchens, beds<br><em>and office floors.</em>",
                "paragraphs": [
                    "If the property is a kitchen or a guest wing, continue to <a href=\"/pest-control/restaurants-and-hotels/\">restaurants and hotels</a>. If it is a block or a short-stay unit, continue to <a href=\"/pest-control/apartments-and-airbnbs/\">apartments and Airbnbs</a>. A clean of the same office, separate from the pest round, is <a href=\"/office-cleaning/\">office cleaning</a>, including <a href=\"/office-cleaning/nairobi/\">office cleaning in Nairobi</a> when the building is in the city.",
                    "Cockroaches in a kitchen are <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. A store with night activity is <a href=\"/pest-control/rodent-control/\">rodent control</a>. Name both if both are true, and we will keep them as separate lines.",
                ],
            },
            {
                "id": "first-message",
                "eyebrow": "THE FIRST MESSAGE",
                "h2_html": "What a contract<br><em>enquiry includes.</em>",
                "paragraphs": [
                    "Send this and the reply can be specific. Leave out a room and it will not be assumed.",
                ],
                "bullets": [
                    "Town, building and floor",
                    "Business type and how often you want the visit",
                    "Kitchen, store, bin area, guest rooms or only the office floor",
                    "The hour those rooms are empty",
                    "Who signs the team in",
                    "Any second branch, with its own town",
                    "A photo of droppings or insect activity if you have one",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi and Mombasa are the cities named most often for contracts. Kisumu, Nakuru, Eldoret, Thika and the Nairobi satellite towns can ask from the same form. Write the town.",
            "We do not keep a public counter. The round happens at your building.",
        ],
        steps=[
            ("Describe the site", "Business type, frequency, rooms and the empty hour."),
            ("We confirm the contract", "You see the rhythm and the sites before anything repeats."),
            ("The round starts", "The first visit follows that list. A change of day is agreed, not assumed."),
        ],
        faqs=[
            ("What is a commercial pest-control contract?", "A repeating visit, usually monthly or quarterly, for a workplace rather than a single home job."),
            ("Can I ask for one commercial visit only?", "Yes. Choose One-off commercial visit under frequency. The lead still stays on the commercial flag."),
            ("Do restaurants and offices use the same form?", "Yes. The business-type field is what separates them in the message."),
            ("Can several branches sit on one enquiry?", "Yes. List each town. Each site is confirmed on its own."),
            ("Will a home job be mixed into this inbox?", "Not if the form is set to Commercial — Monthly/Quarterly Contract. Home jobs use Residential — One-off."),
            ("Do you publish a tariff for contracts?", "No. The quote follows the rooms, the sites and how often you want the visit."),
        ],
    ),
    _page(
        slug="pest-control-restaurants-and-hotels",
        path="/pest-control/restaurants-and-hotels/",
        crumb="Restaurants and hotels",
        crumbs=[
            ("Home", "/"),
            ("Pest control", "/pest-control/"),
            ("Restaurants and hotels", "/pest-control/restaurants-and-hotels/"),
        ],
        title="Restaurant & Hotel Pest Control | Cleaning Services Kenya",
        description=(
            "Pest control for restaurants and hotels in Kenya. Kitchens, stores and "
            f"guest rooms, on a monthly or quarterly round. Call or WhatsApp {PHONE}."
        ),
        eyebrow="RESTAURANTS AND HOTELS",
        h1_html="Pest control for restaurants<br><em>and hotels.</em>",
        slogan_html="Kitchens after service, guest rooms between stays.",
        lead=(
            "A restaurant kitchen and a hotel wing need a time when guests and cooks are out of the way. "
            "Tell us which rooms, and whether you want a monthly or quarterly contract."
        ),
        image=IMG_WORK,
        image_alt=WORK_ALT,
        schema_name="Pest control for restaurants and hotels",
        service_type="Commercial pest control",
        contract_default="commercial",
        whatsapp_text="Hello Cleaning Services Kenya, I would like pest control for a restaurant or hotel.",
        booking_intro=(
            "Commercial is already selected. Choose Restaurant or Hotel, and monthly or quarterly. "
            f"Review the WhatsApp message before you send it, or call {PHONE}."
        ),
        location_placeholder="Town and property name",
        locations="listed",
        locations_eyebrow="RELATED BRIEFS",
        locations_h2_html="Kitchens, stores<br><em>and guest rooms.</em>",
        location_links_heading="Continue to",
        locations_note="A lodging and a restaurant in the same building can be one enquiry if you list both.",
        location_links=(
            ("/commercial-pest-control/", "Commercial contracts"),
            ("/pest-control/cockroach-control/", "Cockroach control"),
            ("/pest-control/rodent-control/", "Rodent control"),
            ("/pest-control/bed-bug-treatment/", "Bed bug treatment"),
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/fumigation/", "Fumigation"),
        ),
        cta_em="a kitchen or a hotel",
        trust_items=_trust("Kitchens and guest rooms"),
        area_served=[{"@type": "Country", "name": "Kenya"}, _area("Nairobi", "Nairobi County, Kenya")],
        area_names=["Kenya", "Nairobi"],
        required_hrefs=[
            "/commercial-pest-control/",
            "/pest-control/cockroach-control/",
            "/pest-control/rodent-control/",
            "/pest-control/bed-bug-treatment/",
            "/pest-control/",
            "/fumigation/",
            "/office-cleaning/",
        ],
        required_anchors=[
            ("/commercial-pest-control/", "commercial pest control"),
            ("/pest-control/cockroach-control/", "cockroach control"),
            ("/pest-control/rodent-control/", "rodent control"),
            ("/pest-control/bed-bug-treatment/", "bed bug treatment"),
            ("/pest-control/", "pest control across Kenya"),
        ],
        sections=[
            {
                "id": "service-gap",
                "eyebrow": "AFTER SERVICE",
                "h2_html": "A visit that fits<br><em>the kitchen clock.</em>",
                "paragraphs": [
                    "Restaurants in Nairobi, Mombasa and the towns between them usually want the team after the last plates leave, or before prep starts. Hotels want guest rooms while they are empty and the kitchen on a different hour. Write both windows if both parts of the building are in the brief. A visit during service is not something we will guess.",
                    "Name the dry store, the cold room door area, the waste cage and the staff changing room if those are part of what you have seen. A bar store is easy to forget and often the place packets are gnawed. The prep surfaces themselves should be clear before anyone arrives.",
                    "This is a contract conversation. The parent page is <a href=\"/commercial-pest-control/\">commercial pest control</a>. A one-off home is <a href=\"/pest-control/\">pest control across Kenya</a>, and the day of treatment is <a href=\"/fumigation/\">fumigation services</a>.",
                    "A hotel in Mombasa and a restaurant in Westlands do not share a routine just because both serve food. The coast property may need guest rooms in the morning and the kitchen later. The Nairobi restaurant may only have a gap after the last sitting. Write the gap you actually have. If a bar store is locked by a different manager, say who opens it.",
                ],
            },
            {
                "id": "kitchen-pests",
                "eyebrow": "KITCHEN AND ROOMS",
                "h2_html": "What hotels and<br><em>kitchens report.</em>",
                "paragraphs": [
                    "Say which of these you have seen. A photo of a drain, a store corner or a mattress seam is enough.",
                ],
                "cards": [
                    ("Cockroaches", "Drains, the gap behind a water heater, and the pass after dark. Daytime sightings should be said plainly."),
                    ("Rodents", "Gnawed flour, rice or snack packets in the dry store. Say rats or mice if the night guard has seen them."),
                    ("Bed bugs", "Guest rooms and staff quarters. Say how many keys are empty on the day you want."),
                    ("Flying insects", "A bin area or a yard light. Say whether the report is indoors, outdoors, or both."),
                ],
            },
            {
                "id": "flag",
                "eyebrow": "HOW THE LEAD IS READ",
                "h2_html": "Restaurant or hotel,<br><em>not a house.</em>",
                "paragraphs": [
                    "Leave the form on Commercial — Monthly/Quarterly Contract. Under business type, choose Restaurant or Hotel. If you run both in one building, pick the one that covers most rooms and explain the other in the notes. Airbnb hosts who also run a kitchen should look at <a href=\"/pest-control/apartments-and-airbnbs/\">apartments and Airbnbs</a> as well.",
                    "The pest pages to attach are <a href=\"/pest-control/cockroach-control/\">cockroach control</a>, <a href=\"/pest-control/rodent-control/\">rodent control</a> and, for guest beds, <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a>. A follow-up clean of an office or a lobby, once the technician says the rooms can be cleaned, is <a href=\"/office-cleaning/\">office cleaning</a>.",
                ],
            },
            {
                "id": "prep-kitchen",
                "eyebrow": "BEFORE THE ROUND",
                "h2_html": "Clear the line<br><em>you want treated.</em>",
                "paragraphs": [
                    "The team follows the rooms you listed. A cold room that stays locked is not included.",
                ],
                "bullets": [
                    "Kitchen, store, waste area and any guest floor, listed separately",
                    "The hour prep is finished or has not started",
                    "Open food in closed containers, including staff snacks",
                    "A manager who can open the store and the roof access if you asked for it",
                    "How many guest rooms are empty",
                    "Monthly or quarterly, and the town of each outlet",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi restaurants in Westlands, Kilimani and the CBD, and hotels in Mombasa from Nyali to the island, are typical briefs. Kisumu, Nakuru and Eldoret kitchens can use the same form.",
            "Availability is confirmed per property. A group with two towns should name both.",
        ],
        steps=[
            ("List the rooms", "Kitchen, store, waste, guest rooms, and the empty hour."),
            ("We flag it as commercial", "Restaurant or Hotel is written into the WhatsApp message."),
            ("The round is agreed", "Monthly or quarterly, then the first visit follows that list."),
        ],
        faqs=[
            ("Do you treat restaurant kitchens?", "Yes. Offer a time after service or before prep, and list the store and the waste area."),
            ("Can guest rooms and the kitchen be one contract?", "Yes, if you list both and give a time for each. They may be different hours on the same day."),
            ("How should I mark the enquiry?", "Choose Commercial — Monthly/Quarterly Contract, then Restaurant or Hotel."),
            ("What if I only need one visit before an inspection by my own manager?", "Choose One-off commercial visit. There is still no need to send it as a house enquiry."),
            ("Do you cover hotel staff quarters?", "Yes, when you name them. A room that is not on the list is not opened."),
            ("Which pest page should the chef read?", "Cockroach control for the kitchen, rodent control for the store, and bed bug treatment for guest beds."),
        ],
    ),
    _page(
        slug="pest-control-apartments-and-airbnbs",
        path="/pest-control/apartments-and-airbnbs/",
        crumb="Apartments and Airbnbs",
        crumbs=[
            ("Home", "/"),
            ("Pest control", "/pest-control/"),
            ("Apartments and Airbnbs", "/pest-control/apartments-and-airbnbs/"),
        ],
        title="Apartment & Airbnb Pest Control | Cleaning Services Kenya",
        description=(
            "Pest control for apartment blocks and Airbnbs in Kenya. Between guests "
            f"or on a block contract. Call or WhatsApp {PHONE}."
        ),
        eyebrow="APARTMENTS AND AIRBNBS",
        h1_html="Pest control for apartments<br><em>and Airbnbs.</em>",
        slogan_html="Between guests, or a block round the caretaker can open.",
        lead=(
            "Hosts and landlords ask for a visit that fits a checkout, or a contract for a whole block. "
            "Say which one, and name the estate."
        ),
        image=IMG_HOME,
        image_alt=HOME_ALT,
        schema_name="Pest control for apartments and Airbnbs",
        service_type="Commercial pest control",
        contract_default="commercial",
        whatsapp_text="Hello Cleaning Services Kenya, I would like pest control for an apartment or Airbnb.",
        booking_intro=(
            "Commercial is selected because most of these leads are hosts and blocks. "
            f"A single home can switch to Residential — One-off. Call {PHONE} or send the WhatsApp message after you review it."
        ),
        location_placeholder="Estate or building",
        locations="listed",
        locations_eyebrow="BLOCKS AND LETS",
        locations_h2_html="Nairobi blocks<br><em>and coastal lets.</em>",
        location_links_heading="Related pages",
        locations_note="A host with one unit and a landlord with a block should not send the same brief.",
        location_links=(
            ("/commercial-pest-control/", "Commercial contracts"),
            ("/pest-control/bed-bug-treatment/", "Bed bug treatment"),
            ("/pest-control/cockroach-control/", "Cockroach control"),
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/house-cleaning/", "House cleaning"),
            ("/cleaning-services/kilimani/", "Kilimani"),
            ("/cleaning-services/kileleshwa/", "Kileleshwa"),
        ),
        cta_em="an apartment or an Airbnb",
        trust_items=_trust("Blocks and short stays"),
        area_served=[
            {"@type": "Country", "name": "Kenya"},
            _area("Nairobi", "Nairobi County, Kenya"),
            _area("Mombasa", "Mombasa County, Kenya"),
        ],
        area_names=["Kenya", "Nairobi", "Mombasa"],
        required_hrefs=[
            "/commercial-pest-control/",
            "/pest-control/bed-bug-treatment/",
            "/pest-control/cockroach-control/",
            "/pest-control/",
            "/house-cleaning/",
            "/cleaning-services/kilimani/",
            "/cleaning-services/kileleshwa/",
            "/fumigation/nairobi/",
            "/guides/bed-bugs-and-cockroaches-kenya/",
        ],
        required_anchors=[
            ("/pest-control/bed-bug-treatment/", "bed bug treatment"),
            ("/pest-control/cockroach-control/", "cockroach control"),
            ("/commercial-pest-control/", "commercial pest control"),
            ("/house-cleaning/", "house cleaning"),
            ("/pest-control/", "pest control across Kenya"),
        ],
        sections=[
            {
                "id": "between-guests",
                "eyebrow": "CHECK-OUT TO CHECK-IN",
                "h2_html": "A gap between<br><em>guests or tenants.</em>",
                "paragraphs": [
                    "Kilimani, Kileleshwa, Westlands and South C lets often need a visit on the day a guest leaves, before the next one arrives. Send both times and the number of beds. A one-bedroom and a three-bedroom in the same building are not the same length of job. Say which floor and whether the lift is working.",
                    "A landlord with several units should list the door numbers, not just the block name. If only one unit has reported bed bugs, say so. If the caretaker thinks the shaft is involved, say that too. We will not assume the whole block from a single mattress.",
                    "Coastal Airbnbs in Mombasa, Shanzu and toward Mtwapa use the same idea: a gap in the calendar, a key with someone who will stay, and a note about humidity in the store. Inland hosts in Nakuru and Kisumu can use this page as well.",
                ],
            },
            {
                "id": "block-or-unit",
                "eyebrow": "UNIT OR BLOCK",
                "h2_html": "One key,<br><em>or a caretaker round.</em>",
                "paragraphs": [
                    "Choose Apartment block when the caretaker will open shared areas or several doors on a monthly or quarterly round. Choose Airbnb / short stay when the job is a furnished unit between guests. If you are the owner of one family flat and this is a single visit, switch the form to Residential — One-off so it is not flagged as a contract.",
                    "Bed bugs in lets are <a href=\"/pest-control/bed-bug-treatment/\">bed bug treatment</a>. Cockroaches in the kitchen and the shared drain are <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. The contract overview is <a href=\"/commercial-pest-control/\">commercial pest control</a>. Signs you can check yourself are in the guide to <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">bed bugs and cockroaches</a>.",
                ],
                "cards": [
                    ("One Airbnb", "Checkout, next check-in, number of beds, floor, and who holds the key."),
                    ("A block", "How many doors, whether the caretaker agrees, and if the refuse room is included."),
                    ("A handover", "Tenant out, next tenant in. Say if furniture stays."),
                    ("Shared drains", "Mention them when several kitchens on one stack have the same complaint."),
                ],
            },
            {
                "id": "after",
                "eyebrow": "AFTER THE VISIT",
                "h2_html": "Then the clean,<br><em>if you want one.</em>",
                "paragraphs": [
                    "A pest visit and a house clean are different jobs. Once you are told the rooms can be cleaned, book <a href=\"/house-cleaning/\">house cleaning</a> for the turnover. In Nairobi the treatment visit is also described on <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a>. The national overview remains <a href=\"/pest-control/\">pest control across Kenya</a>.",
                    "Do not deep-clean the edges of a treated room before the technician says so. Hosts who wipe a mattress seam the same afternoon can undo the point of the visit. Ask that question when you book, not after the guest is already on the way.",
                ],
            },
            {
                "id": "host-list",
                "eyebrow": "WHAT TO SEND",
                "h2_html": "A host's<br><em>first message.</em>",
                "paragraphs": [
                    "These details are enough to tell a contract lead from a one-off home.",
                ],
                "bullets": [
                    "Estate or building, and the town",
                    "Airbnb / short stay or Apartment block",
                    "Checkout and next check-in, or the day the tenant leaves",
                    "Number of beds and whether furniture stays",
                    "Caretaker's name if a shared area is included",
                    "Monthly, quarterly, or a single gap between guests",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi blocks in Kilimani, Kileleshwa, Westlands, Parklands, South B and South C are the usual short-stay briefs. Mombasa lets in Nyali, Bamburi and Shanzu are the coastal ones. Other towns can write the estate in the form.",
            "We come to the unit. Send the door number and who will open it.",
        ],
        steps=[
            ("Send the gap", "Dates, beds, estate, and block or single unit."),
            ("We flag the lead", "Airbnb, apartment block, or a one-off home if you switched the toggle."),
            ("Someone opens the door", "A host, a caretaker or a cleaner with the key."),
        ],
        faqs=[
            ("Can an Airbnb be treated between guests?", "Yes. Send the checkout and the next check-in, plus the number of beds."),
            ("How do I flag a block contract?", "Choose Commercial — Monthly/Quarterly Contract and business type Apartment block."),
            ("What if I only own one flat?", "Switch the form to Residential — One-off so it is not read as a commercial contract."),
            ("Should the caretaker be told first?", "Yes, if you want a duct, a refuse room or a second door opened. A surprised caretaker may refuse access."),
            ("Do neighbouring units matter?", "They can. Say if the next flat has reported the same pest. Each door still has to be named."),
            ("Can the unit be cleaned the same day?", "Ask. Treatment and a house clean are separate lines, and the clean waits until the rooms can be wiped."),
        ],
    ),
]
