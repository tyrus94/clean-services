"""Dedicated pages for mattress, deep, and move-in or move-out cleaning.

Copy stays inside what the site already supports: enquiries by phone or
WhatsApp, availability confirmed per address, and no published prices.
"""
from page_chrome import IMG_DEEP, IMG_MATTRESS, IMG_MOVE, PHONE_DISPLAY


def _page(**kwargs):
    kwargs.setdefault("path", f"/{kwargs['slug']}/")
    return kwargs


EXTRA_PAGES = [
    _page(
        slug="mattress-cleaning",
        crumb="Mattress cleaning",
        title="Mattress Cleaning in Nairobi & Kenya | Cleaning Services Kenya",
        description=(
            "Mattress cleaning in Nairobi and across Kenya for stains, dust, odour and steam cleaning. "
            f"Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="MATTRESS CLEANING",
        h1_html="Mattress cleaning services<br><em>in Nairobi &amp; Kenya.</em>",
        slogan_html="Stains, dust, odour and a steam refresh, done at the bed.",
        lead=(
            "Mattress cleaning is booked on its own or with a sofa visit. "
            "Tell us the bed size, how many mattresses, and whether the issue is a stain, dust, odour or a general refresh."
        ),
        image=IMG_MATTRESS,
        image_alt="A made bed with a mattress, pillows and a patterned runner",
        schema_name="Mattress cleaning",
        service_type="Mattress cleaning",
        form_service="Mattress cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like a mattress cleaning quote.",
        booking_intro=(
            "Send the town, the bed sizes and the number of mattresses. "
            f"A photo of any stain helps. You can also call {PHONE_DISPLAY}."
        ),
        cta_em="the mattress",
        sections=[
            {
                "eyebrow": "WHAT THE VISIT IS FOR",
                "h2_html": "Stains, dust, odour<br><em>and steam cleaning.</em>",
                "paragraphs": [
                    "A mattress collects sweat, dust and the odd spill. Vacuuming the surface does not reach what has soaked in. This page is for cleaning the mattress where it sits, not for taking it to a workshop.",
                    "Steam cleaning is one method we discuss when the fabric and the stain allow it. It is not the right tool for every mattress. Say if the cover is foam, spring, or a pillow-top, and whether the mattress can stand on its side to dry.",
                    "If the reason is bed bugs rather than stains or dust, start with <a href=\"/fumigation/\">fumigation</a> and mention the mattress. A clean and a pest treatment solve different problems. Sofa work in the same home is <a href=\"/sofa-cleaning/\">sofa cleaning</a>.",
                ],
                "cards": [
                    ("Stains", "Tea, juice, urine marks or a spill you cannot name. A photo helps us say what is realistic."),
                    ("Dust and mites", "A dusty mattress, especially after a long gap between cleans. Say if anyone in the house reacts to dust."),
                    ("Odour", "A closed bedroom smell that stays after the sheets are washed. Name the bed and how long it has been there."),
                    ("Steam refresh", "Ask for steam when you want a deeper pass. We confirm whether that mattress can take it."),
                ],
            },
            {
                "id": "mattress-checklist",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "What to prepare<br><em>on the bed.</em>",
                "paragraphs": [
                    "A short list keeps the visit on the mattress you meant, and not on a bed that is still made up.",
                ],
                "checklist": [
                    "Strip sheets, mattress protectors and pillowcases, and keep them off the bed.",
                    "Say the bed size: single, double, queen or king, and whether it is a bunk or a cot.",
                    "Count every mattress, including a guest bed or a child's bed.",
                    "Point out stains and any odour before the work starts.",
                    "Leave a window or a fan free so the mattress can dry in the room.",
                    "Tell us if the mattress is foam, spring, latex or a pillow-top, if you know.",
                ],
            },
            {
                "id": "mattress-quote",
                "eyebrow": "WHAT CHANGES THE QUOTE",
                "h2_html": "Bed size and count<br><em>come first.</em>",
                "paragraphs": [
                    "The quote follows the number of mattresses and the bed sizes. Stain work and a steam pass can add time. There is no mattress tariff on this page.",
                    "A sofa in the same home can be quoted on the same message. The two jobs stay separate lines.",
                ],
                "table": (
                    "Send these details. They are quote inputs, not a price list.",
                    ["Detail", "Why it matters"],
                    [
                        ["Number of mattresses", "Each mattress is its own piece of work."],
                        ["Bed size", "A king takes longer than a single."],
                        ["Stain or odour", "Extra time may be needed on a set-in mark."],
                        ["Steam requested", "Only if the mattress can take that method."],
                        ["Town and access", "The visit is confirmed for that address."],
                    ],
                ),
            },
        ],
        place_paragraphs=[
            "In Nairobi, name the neighbourhood. Our <a href=\"/cleaning-services/nairobi/\">Nairobi page</a> lists the estates that already have their own pages.",
            "Mattress cleaning can also be requested in Mombasa, Kisumu, Nakuru, Eldoret, Thika and the other towns linked below. Write the town in the form so the reply is about the right place.",
            "How often to refresh a mattress, sofa or carpet is covered in the guide on <a href=\"/guides/how-often-to-clean-carpets-sofas-mattresses/\">how often to clean carpets, sofas and mattresses</a>.",
        ],
        steps=[
            ("Describe the beds", "Sizes, count, stains, odour, and whether you want steam."),
            ("We quote that visit", "You get a figure for those mattresses and a yes or no on the location."),
            ("We clean at the bed", "The mattress stays in the room. Drying time is part of the visit."),
        ],
        faqs=[
            ("Do you offer mattress cleaning in Nairobi?", "Yes. Send the neighbourhood, the bed sizes and how many mattresses. We confirm the address before a visit is booked."),
            ("Can mattress cleaning be booked without a sofa clean?", "Yes. It can be a visit on its own, or added when the sofa is already being cleaned."),
            ("Do you steam clean mattresses?", "Steam is discussed when the fabric and the stain allow it. Say if you want steam, and we will confirm whether that mattress can take it."),
            ("Can you remove every stain and smell?", "Not always. Some marks have sat too long. We tell you when a stain or odour looks unlikely to come out fully."),
            ("What if the problem is bed bugs?", "Start with a fumigation enquiry and mention the mattress. Cleaning and pest treatment are different jobs."),
            ("How is a mattress clean quoted?", "The quote follows the number of mattresses and the bed sizes. Stain work can add time. This page does not list a tariff."),
        ],
    ),
    _page(
        slug="deep-cleaning",
        crumb="Deep cleaning",
        title="Deep Cleaning Services for Homes in Kenya | Cleaning Services Kenya",
        description=(
            "Deep cleaning for homes in Kenya: a thorough one-off clean of kitchens, bathrooms and details a weekly visit misses. "
            f"WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="DEEP CLEANING",
        h1_html="Deep cleaning services<br><em>for homes in Kenya.</em>",
        slogan_html="A thorough one-off clean, distinct from routine house cleaning.",
        lead=(
            "Deep cleaning is a heavier reset of a lived-in home. "
            "It is not the weekly visit, and it is not a clean after builders. Tell us the rooms, the condition and the town."
        ),
        image=IMG_DEEP,
        image_alt="A gloved hand cleaning a soapy glass shower screen with a squeegee",
        schema_name="Deep house cleaning",
        service_type="Deep cleaning",
        form_service="Deep cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like a deep cleaning quote for a home.",
        booking_intro=(
            "Send the town, bedrooms, bathrooms and what has been left undone. "
            f"Your message opens in WhatsApp. You can also call {PHONE_DISPLAY}."
        ),
        cta_em="the deep clean",
        sections=[
            {
                "eyebrow": "HOW IT DIFFERS",
                "h2_html": "A reset, not<br><em>the weekly tidy.</em>",
                "paragraphs": [
                    "Routine <a href=\"/house-cleaning/\">house cleaning</a> keeps kitchens, bathrooms and floors in order on a weekly or fortnightly rhythm. Deep cleaning is the one-off pass that reaches grease, skirtings, fans, window tracks and the corners that rhythm skips.",
                    "It suits a home before visitors, a house that has gone a long time between cleans, or a tenant who wants the place reset without treating it as a handover. Move-in and move-out work has its own page: <a href=\"/move-in-move-out-cleaning/\">move-in and move-out cleaning</a>.",
                    "If painters or builders have just left, say so. Dust, paint flecks and residue belong on <a href=\"/post-construction-cleaning/\">post-construction cleaning</a>, which is heavier than a lived-in deep clean.",
                ],
                "cards": [
                    ("Kitchen grease", "Cooker, splashback, cupboard faces and the floor edge under the units."),
                    ("Bathrooms", "Tiles, grout, taps, glass and the corners a quick wipe leaves."),
                    ("Details", "Skirtings, switches, fans, window tracks and door frames."),
                    ("Cupboards on request", "Inside storage only when you ask for it. We do not open cupboards you have not named."),
                ],
            },
            {
                "id": "deep-checklist",
                "eyebrow": "ROOM CHECKLIST",
                "h2_html": "What a deep clean<br><em>usually covers.</em>",
                "paragraphs": [
                    "Use this list when you write. Tick what you want included, and say what should stay closed.",
                ],
                "checklist": [
                    "Kitchen: cooker, oven exterior, sink, splashback, cupboard faces and floor.",
                    "Bathrooms: toilet, basin, shower or bath, tiles, mirror and floor.",
                    "Living areas: floors, skirtings, switches, fans and reachable window tracks.",
                    "Bedrooms: floors, skirtings and dust on furniture surfaces.",
                    "Inside the oven, fridge or cupboards only if you ask for those.",
                    "Balcony or SQ only if you name them in the enquiry.",
                ],
            },
            {
                "id": "deep-quote",
                "eyebrow": "WHAT CHANGES THE QUOTE",
                "h2_html": "Rooms, condition<br><em>and the extras.</em>",
                "paragraphs": [
                    "The quote follows the number of rooms, the condition and whether this is a deep clean rather than regular upkeep. There is no flat house-cleaning figure on this page.",
                ],
                "table": (
                    "These inputs change a deep-clean quote. They are not prices.",
                    ["Input", "What to tell us"],
                    [
                        ["Rooms", "Bedrooms, bathrooms and any extra rooms such as an SQ."],
                        ["Condition", "A home that is kept up, or one that has gone a long time."],
                        ["Extras", "Inside oven, fridge, cupboards, balcony or windows."],
                        ["Access", "Town, estate, and whether someone will be home."],
                    ],
                ),
            },
        ],
        place_paragraphs=[
            "In Nairobi, start with <a href=\"/house-cleaning/nairobi/\">house cleaning in Nairobi</a> or name the estate. Deep cleaning is still confirmed for that address.",
            "The same deep-clean enquiry is open for Mombasa, Kisumu, Nakuru, Eldoret, Thika and the other towns linked below.",
            "What changes a quote across services is explained in <a href=\"/guides/cleaning-services-prices-kenya/\">cleaning prices in Kenya</a>.",
        ],
        steps=[
            ("Describe the home", "Town, rooms, condition, and the extras you want included."),
            ("We confirm and quote", "You hear whether that address can be served and what the deep clean will take."),
            ("The team works the list", "The visit follows the brief you agreed. Extra rooms are a new conversation."),
        ],
        faqs=[
            ("What is deep cleaning?", "A heavier one-off clean of a lived-in home: grease, bathrooms, skirtings, fans and details a weekly visit may miss."),
            ("How is deep cleaning different from regular house cleaning?", "Regular cleaning keeps the named rooms in order. Deep cleaning is the reset when those rooms need more than upkeep."),
            ("Is deep cleaning the same as move-out cleaning?", "No. Move-out cleaning is a handover of an empty or nearly empty home. Deep cleaning is usually a lived-in house that needs a thorough reset."),
            ("Do you clean inside cupboards?", "Only when you ask. Say which storage should be opened."),
            ("Can I book deep cleaning outside Nairobi?", "Yes. Name the town. Availability is confirmed for that address before anything is booked."),
            ("How is a deep clean quoted?", "The quote follows the rooms, the condition and the extras. This page does not publish a flat figure."),
        ],
    ),
    _page(
        slug="move-in-move-out-cleaning",
        crumb="Move-in and move-out cleaning",
        title="Move-In and Move-Out Cleaning in Kenya | Cleaning Services Kenya",
        description=(
            "Move-in and move-out cleaning in Kenya for tenants, landlords and property managers. "
            f"Call or WhatsApp {PHONE_DISPLAY}."
        ),
        eyebrow="MOVE-IN AND MOVE-OUT",
        h1_html="Move-in and move-out<br><em>cleaning in Kenya.</em>",
        slogan_html="Handover cleaning for tenants, landlords and property managers.",
        lead=(
            "This page is for the clean when keys change. "
            "Tell us whether the home is empty or furnished, the bedroom count, and the date the keys move."
        ),
        image=IMG_MOVE,
        image_alt="Hands sealing a cardboard moving box with packing tape",
        schema_name="Move-in and move-out cleaning",
        service_type="Move-in and move-out cleaning",
        form_service="Move-in / move-out cleaning",
        whatsapp_text="Hello Cleaning Services Kenya, I would like a move-in or move-out cleaning quote.",
        booking_intro=(
            "Send the town, bedrooms, whether the home is empty, and the handover date. "
            f"You can also call {PHONE_DISPLAY}."
        ),
        cta_em="the handover",
        sections=[
            {
                "eyebrow": "WHO BOOKS THIS",
                "h2_html": "Tenants, landlords<br><em>and managers.</em>",
                "paragraphs": [
                    "A tenant books a move-out clean so the house can be inspected. A landlord or property manager books a move-in clean so the next occupant walks into a ready home. Both are handover jobs, not a weekly tidy.",
                    "Say who will meet the team and who holds the keys. A caretaker, a tenant and a manager can all enquire. The visit still has to be confirmed for that address.",
                    "The room-by-room list for packing and inspection is the <a href=\"/guides/move-out-cleaning-checklist-kenya/\">move-out cleaning checklist</a>. Use that guide to prepare, then send the enquiry from this page.",
                ],
                "cards": [
                    ("Tenants", "End of tenancy. Share the inspection date if you have one."),
                    ("Landlords", "A clean between occupants, before viewings or a new lease."),
                    ("Property managers", "Several units can be discussed, one address at a time."),
                    ("Move-in", "Clean before boxes fill the rooms, including cupboards you will store food in."),
                ],
            },
            {
                "id": "handover-checklist",
                "eyebrow": "HANDOVER CHECKLIST",
                "h2_html": "What to settle<br><em>before the visit.</em>",
                "paragraphs": [
                    "A handover clean works best when the rooms are clear enough to reach the floors, cupboards and fittings.",
                ],
                "checklist": [
                    "Agree the key date and who will open the house.",
                    "Say whether the home is empty, partly furnished, or still occupied.",
                    "List bedrooms, bathrooms, SQ, store and balcony if those are in scope.",
                    "Name carpets, sofas or mattresses that should be quoted as separate jobs.",
                    "Mention pests if the empty rooms also need a fumigation enquiry.",
                    "Keep rubbish bags out of the rooms the team is asked to clean.",
                ],
            },
            {
                "id": "handover-quote",
                "eyebrow": "WHAT CHANGES THE QUOTE",
                "h2_html": "Bedrooms, furnishing<br><em>and the key date.</em>",
                "paragraphs": [
                    "The quote follows the bedroom count, whether the home is furnished or empty, and the handover date. There is no move-out tariff on this page.",
                    "Fitted carpets are <a href=\"/carpet-cleaning/\">carpet cleaning</a>. Fabric sofas are <a href=\"/sofa-cleaning/\">sofa cleaning</a>. Mattresses are <a href=\"/mattress-cleaning/\">mattress cleaning</a>. A lived-in reset that is not a handover is <a href=\"/deep-cleaning/\">deep cleaning</a>.",
                ],
                "table": (
                    "Handover quote inputs. These are not prices.",
                    ["Input", "Why it matters"],
                    [
                        ["Bedrooms and bathrooms", "The size of the home sets the time."],
                        ["Empty or furnished", "Empty rooms are a different job from a furnished flat."],
                        ["Key date", "The visit has to fit the inspection or the move-in day."],
                        ["Extras", "Carpets, sofas, mattresses or pests are separate lines."],
                    ],
                ),
            },
        ],
        place_paragraphs=[
            "In Nairobi, name the estate. <a href=\"/house-cleaning/nairobi/\">House cleaning in Nairobi</a> is the city hub if you also want a regular clean after you settle in.",
            "Handover cleans can be requested in Mombasa, Kisumu, Nakuru, Eldoret, Thika, Ruiru and the other towns linked below.",
            "Prepare with the <a href=\"/guides/move-out-cleaning-checklist-kenya/\">move-out cleaning checklist</a> before you send the enquiry.",
        ],
        steps=[
            ("Send the handover details", "Town, bedrooms, empty or furnished, and the key date."),
            ("We confirm and quote", "You hear whether that address can be served and what the handover clean covers."),
            ("The team cleans for the keys", "The visit follows that brief. Extra rooms or furniture are agreed, not assumed."),
        ],
        faqs=[
            ("Do you offer move-out cleaning in Kenya?", "Yes. Tell us the town, the bedroom count, whether the home is empty, and the date the keys change."),
            ("Can a landlord or property manager book?", "Yes. Tenants, landlords and managers can all enquire. Say who will open the house."),
            ("Is move-in cleaning different from move-out cleaning?", "The rooms are similar. Move-in is before you unpack. Move-out is before inspection. Say which one you need."),
            ("Should I use the moving checklist guide?", "Yes. The move-out cleaning checklist is the room-by-room list. This page is where you request the team."),
            ("Can carpets and sofas be added?", "Yes. Name them. They are quoted as separate lines from the house clean."),
            ("How is a handover clean quoted?", "The quote follows bedrooms, whether the home is furnished or empty, and the key date. This page does not list a tariff."),
        ],
    ),
]
