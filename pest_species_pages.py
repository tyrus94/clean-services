"""Pest-specific transactional pages."""
from page_chrome import IMG_HOME, IMG_TEAM, PHONE_DISPLAY

from pest_pages import _page, _trust

PHONE = PHONE_DISPLAY
HOME_ALT = "Cleaning team refreshing a modern apartment living room"
TEAM_ALT = "A team of professional cleaners ready to work"


def _species(**kwargs):
    kwargs.setdefault("image", IMG_HOME)
    kwargs.setdefault("image_alt", HOME_ALT)
    kwargs.setdefault("service_type", "Pest control")
    kwargs.setdefault("locations", "listed")
    kwargs.setdefault("locations_eyebrow", "WHERE TO GO NEXT")
    kwargs.setdefault("locations_h2_html", "Cities, contracts<br><em>and the other pests.</em>")
    kwargs.setdefault("location_links_heading", "Related pages")
    kwargs.setdefault("locations_note", "Pick the town if you know it. Otherwise write it in the form.")
    return _page(**kwargs)


SPECIES_PAGES = [
    _species(
        slug="pest-control-bed-bug-treatment",
        path="/pest-control/bed-bug-treatment/",
        crumb="Bed bug treatment",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Bed bugs", "/pest-control/bed-bug-treatment/")],
        title="Bed Bug Treatment in Kenya | Cleaning Services Kenya",
        description=(
            "Bed bug treatment in Kenya for homes, rentals and guest rooms. Tell us "
            f"how many beds and the town. Call or WhatsApp {PHONE}."
        ),
        eyebrow="BED BUG TREATMENT",
        h1_html="Bed bug treatment<br><em>for Kenyan homes.</em>",
        slogan_html="Mattress seams, bed frames and the sofa beside them.",
        lead=(
            "Bed bugs hide in the bed and the nearest furniture, then travel in luggage and second-hand sofas. "
            "Say how many rooms, and whether a guest or a new tenant is due."
        ),
        schema_name="Bed bug treatment in Kenya",
        whatsapp_text="Hello Cleaning Services Kenya, I would like bed bug treatment.",
        booking_intro=(
            "Say how many beds, the town, and whether this is a home or a short-stay. "
            f"The form opens WhatsApp. You can also call {PHONE}."
        ),
        location_placeholder="Town and estate",
        cta_em="bed bug treatment",
        trust_items=_trust("Homes and guest rooms"),
        area_served={"@type": "Country", "name": "Kenya"},
        area_names=["Kenya"],
        required_hrefs=[
            "/pest-control/",
            "/guides/bed-bugs-and-cockroaches-kenya/",
            "/guides/how-to-prepare-for-fumigation/",
            "/fumigation/",
            "/fumigation/nairobi/",
            "/pest-control/apartments-and-airbnbs/",
            "/pest-control/cockroach-control/",
            "/sofa-cleaning/",
        ],
        required_anchors=[
            ("/guides/bed-bugs-and-cockroaches-kenya/", "bed bugs and cockroaches"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
            ("/pest-control/", "pest control across Kenya"),
            ("/fumigation/nairobi/", "fumigation in Nairobi"),
            ("/pest-control/apartments-and-airbnbs/", "apartments and Airbnbs"),
        ],
        location_links=(
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/pest-control/kisumu/", "Kisumu"),
            ("/pest-control/nakuru/", "Nakuru"),
            ("/pest-control/apartments-and-airbnbs/", "Apartments and Airbnbs"),
            ("/guides/bed-bugs-and-cockroaches-kenya/", "Signs guide"),
        ),
        sections=[
            {
                "id": "signs",
                "eyebrow": "WHAT TO LOOK FOR",
                "h2_html": "Seams, frames<br><em>and dark spots.</em>",
                "paragraphs": [
                    "Start at the mattress seam, the piping and the wooden frame. Dark spots, shed skins and live insects in the joints are the signs people in Kenyan rentals describe. The sofa next to the bed is the second place, especially a second-hand settee that came from a friend or a roadside seller. A bite alone is not enough to name the pest, so send a photo of the seam if you can.",
                    "Flats in Nairobi pass bed bugs along shared walls and borrowed furniture more often than a detached house does. Holiday lets on the coast pass them between guests. Either way, say how many beds and whether the sofa is included. The comparison with cockroaches is in the guide to <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">bed bugs and cockroaches</a>.",
                    "This page is the booking brief. The morning of the visit is covered in <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>, and the visit itself can start from <a href=\"/fumigation/\">fumigation services</a> or <a href=\"/fumigation/nairobi/\">fumigation in Nairobi</a> when the flat is in the city.",
                    "If you moved house recently, say whether the bed, the sofa or a suitcase came from the previous place. That is often how a rental in Nairobi or a holiday let on the coast picks them up. A child's bed and an SQ count as rooms even when they are small.",
                ],
            },
            {
                "id": "rooms",
                "eyebrow": "WHICH ROOMS",
                "h2_html": "Beds, sofas<br><em>and the next room.</em>",
                "paragraphs": [
                    "List every bed, including a child's bed and an SQ if someone sleeps there. Say if luggage from a trip is still on the floor. A follow-up visit is common because eggs can hatch after the first treatment. Ask about that follow-up when you enquire, and do not throw a mattress away before anyone has looked.",
                ],
                "cards": [
                    ("A family home", "How many beds, and whether the living-room sofa is in the same room."),
                    ("A rental handover", "The day the tenant leaves and whether furniture stays."),
                    ("An Airbnb", "Checkout, next check-in, and who holds the key."),
                    ("A hotel room", "How many keys are empty, and whether staff quarters are included."),
                ],
            },
            {
                "id": "not-a-clean",
                "eyebrow": "NOT A SOFA WASH",
                "h2_html": "Treatment first,<br><em>cleaning after.</em>",
                "paragraphs": [
                    "A sofa wash does not replace treatment. Once the technician says the furniture can be cleaned, a <a href=\"/sofa-cleaning/\">sofa cleaning</a> visit can reach the crevices. Hosts with a string of units should use <a href=\"/pest-control/apartments-and-airbnbs/\">apartments and Airbnbs</a> and pick Airbnb / short stay so the lead is flagged as commercial.",
                    "If what you are seeing is actually in the kitchen after dark, it may be cockroaches rather than bed bugs. That brief is <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. The overview for every pest is <a href=\"/pest-control/\">pest control across Kenya</a>.",
                ],
            },
            {
                "id": "prepare-beds",
                "eyebrow": "BEFORE THE VISIT",
                "h2_html": "Leave the bed<br><em>where it is.</em>",
                "paragraphs": [
                    "Do not drag the mattress to the balcony before the visit. The team needs to see where it was. Reduce clutter around the frame so the joints can be reached.",
                ],
                "bullets": [
                    "How many beds, and which rooms",
                    "Whether the sofa or a headboard is included",
                    "A photo of spots or skins in the seam",
                    "The town and the estate",
                    "Guest or tenant dates if the room must be free",
                    "Pets, and which room they can wait in",
                    "Residential one-off, or a commercial short-stay if you are a host",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi rentals, Mombasa holiday lets, and guest rooms in Kisumu and Nakuru are all booked from this page. Write the town if it is somewhere else.",
            "We come to the room. There is no workshop the mattress has to be sent to.",
        ],
        steps=[
            ("Show us the bed", "Rooms, photos, and home or short-stay."),
            ("We confirm the address", "Including whether a follow-up should be planned."),
            ("The room is treated", "You are told when it can be used again."),
        ],
        faqs=[
            ("How do I describe bed bugs in the enquiry?", "Say how many beds, send a photo of the seam if you can, and name the town."),
            ("Should I throw the mattress away first?", "No. Many mattresses are treated in place. Ask before you discard one."),
            ("Will one visit be the end of it?", "Often a follow-up is needed because eggs can hatch later. Ask about that when you book."),
            ("Can an Airbnb be done between guests?", "Yes. Send both dates. Choose the commercial option if you are a host rather than a resident."),
            ("Is this the same as cockroach control?", "No. Bed bugs are a bedroom brief. Cockroaches are usually a kitchen and drain brief."),
            ("Where do I read the signs in more detail?", "In the bed bugs and cockroaches guide, then come back here to request the visit."),
        ],
    ),
    _species(
        slug="pest-control-cockroach-control",
        path="/pest-control/cockroach-control/",
        crumb="Cockroach control",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Cockroaches", "/pest-control/cockroach-control/")],
        title="Cockroach Control in Kenya | Cleaning Services Kenya",
        description=(
            "Cockroach control in Kenya for home kitchens, restaurants and shared "
            f"drains in flats. Call or WhatsApp {PHONE}."
        ),
        eyebrow="COCKROACH CONTROL",
        h1_html="Cockroach control<br><em>for kitchens and drains.</em>",
        slogan_html="Behind the fridge, under the sink, and along a shared drain.",
        lead=(
            "Cockroaches in Kenyan homes show up after dark in the kitchen, then along the drain that serves the whole stack. "
            "Say whether a restaurant sits under the flat."
        ),
        schema_name="Cockroach control in Kenya",
        whatsapp_text="Hello Cleaning Services Kenya, I would like cockroach control.",
        booking_intro=(
            "Say kitchen, drain or restaurant, and the town. "
            f"Choose a one-off home or a commercial contract. Call {PHONE} or continue on WhatsApp."
        ),
        location_placeholder="Town and kitchen location",
        cta_em="cockroach control",
        trust_items=_trust("Kitchens and drains"),
        area_served={"@type": "Country", "name": "Kenya"},
        area_names=["Kenya"],
        required_hrefs=[
            "/pest-control/",
            "/pest-control/restaurants-and-hotels/",
            "/guides/bed-bugs-and-cockroaches-kenya/",
            "/fumigation/",
            "/pest-control/rodent-control/",
            "/pest-control/nairobi/",
            "/pest-control/mombasa/",
        ],
        required_anchors=[
            ("/pest-control/restaurants-and-hotels/", "restaurants and hotels"),
            ("/guides/bed-bugs-and-cockroaches-kenya/", "bed bugs and cockroaches"),
            ("/pest-control/", "pest control across Kenya"),
            ("/fumigation/", "fumigation services"),
            ("/pest-control/rodent-control/", "rodent control"),
        ],
        location_links=(
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/pest-control/kisumu/", "Kisumu"),
            ("/pest-control/restaurants-and-hotels/", "Restaurants and hotels"),
            ("/commercial-pest-control/", "Commercial contracts"),
        ),
        sections=[
            {
                "id": "kitchen",
                "eyebrow": "THE KITCHEN",
                "h2_html": "Night activity<br><em>around the sink.</em>",
                "paragraphs": [
                    "People notice cockroaches when the light comes on: along the sink, behind the fridge, inside the cupboard under the gas cylinder, and around a floor drain. Daytime sightings are worth saying, because they usually mean the hiding places are crowded. A photo is useful. A guess about the whole estate is not.",
                    "In apartment blocks the drain is shared. Treating one kitchen and ignoring the stack often means the same insects are back. Tell the caretaker if you want a refuse room or a duct mentioned. Blocks in Nairobi, and humid kitchens in Mombasa, both follow that pattern. The city pages are <a href=\"/pest-control/nairobi/\">pest control in Nairobi</a> and <a href=\"/pest-control/mombasa/\">pest control in Mombasa</a>.",
                    "Read the signs beside bed bugs in <a href=\"/guides/bed-bugs-and-cockroaches-kenya/\">bed bugs and cockroaches</a> if you are not sure which you have. The visit is arranged as <a href=\"/fumigation/\">fumigation services</a>. Every other pest starts from <a href=\"/pest-control/\">pest control across Kenya</a>.",
                    "A leaking pipe under the sink and a bin without a lid are worth mentioning because they keep feeding the same kitchen. You do not have to finish the repair before the visit. Say that the leak is there so nobody is surprised. In a block, the floor number matters: a ground-floor kitchen next to a refuse room is a different brief from a top-floor flat with one drain. Add the estate name even when the town is already obvious to you.",
                ],
            },
            {
                "id": "food-business",
                "eyebrow": "HOMES AND KITCHENS THAT SERVE",
                "h2_html": "A flat kitchen,<br><em>or a restaurant.</em>",
                "paragraphs": [
                    "A family kitchen is Residential — One-off. A restaurant, a hotel kitchen or a canteen is Commercial — Monthly/Quarterly Contract, with business type Restaurant or Hotel. That split is the point of the toggle. Open <a href=\"/pest-control/restaurants-and-hotels/\">restaurants and hotels</a> if the whole brief is a food business.",
                    "A store with gnawed packets is a different pest. Use <a href=\"/pest-control/rodent-control/\">rodent control</a> for that, and mention cockroaches as well if both are true. Kisumu and Nakuru kitchens can book from this page by writing the town.",
                ],
                "cards": [
                    ("Home kitchen", "Sink, fridge gap, and the cupboard with the cylinder."),
                    ("Shared drain", "Which floor, and whether neighbours have said the same."),
                    ("Restaurant", "After service, plus the dry store and the waste area."),
                    ("Staff tea station", "An office kitchenette. Say the hour the floor is empty."),
                ],
            },
            {
                "id": "after-kitchen",
                "eyebrow": "AFTER THE VISIT",
                "h2_html": "Keep food closed<br><em>while you watch.</em>",
                "paragraphs": [
                    "Some activity for a short while can continue, especially insects leaving hiding places. Keep food closed and tell us if it goes on. Do not wash the treated edges until you are told the rooms can be cleaned. A deep clean of the kitchen comes after that, not before.",
                    "Fix a leaking pipe and a lidless bin if those are what invited the insects back. Mention the leak in the enquiry so it is not a surprise on the day.",
                ],
            },
            {
                "id": "prep-kitchen-home",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Clear the counters<br><em>you want treated.</em>",
                "paragraphs": [
                    "The under-sink cupboard is the one people forget. Empty it if you can.",
                ],
                "bullets": [
                    "Town, estate and floor",
                    "Daytime or night-only sightings",
                    "Home kitchen or a food business",
                    "Open food in closed containers",
                    "A note if the drain is shared",
                    "A time a restaurant is not in service",
                    "Someone who can open the kitchen and the store",
                ],
            },
        ],
        place_paragraphs=[
            "Nairobi flats, Mombasa kitchens and town restaurants in Kisumu and Nakuru are the usual messages. Any other town can be written in the form.",
            "The work is at the property. Name the building rather than a landmark alone.",
        ],
        steps=[
            ("Describe the kitchen", "Home or restaurant, day or night, and the town."),
            ("We confirm the address", "Including a shared drain if you asked for it."),
            ("The rooms you listed are treated", "You are told when they can be used again."),
        ],
        faqs=[
            ("Do you offer cockroach control for homes?", "Yes. Choose Residential — One-off and describe the kitchen and the drain."),
            ("Can a restaurant book a monthly round?", "Yes. Choose the commercial contract and business type Restaurant."),
            ("Why do I still see them after a visit?", "Some activity for a short while can be normal. Keep food closed and tell us if it continues."),
            ("Should neighbours be told?", "If you share a drain, yes. A caretaker who can open a refuse room should be asked first."),
            ("Is this the same as bed bug treatment?", "No. Cockroaches are a kitchen and drain brief. Bed bugs are a bed and sofa brief."),
            ("What if the store has gnawed packets too?", "Add rodent control in the same message. The two are quoted as separate lines."),
        ],
    ),
    _species(
        slug="pest-control-termite-control",
        path="/pest-control/termite-control/",
        crumb="Termite control",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Termites", "/pest-control/termite-control/")],
        title="Termite Control in Kenya | Cleaning Services Kenya",
        description=(
            "Termite control in Kenya for timber doors, frames and roof members. "
            f"Send a photo of mud or wings. Call or WhatsApp {PHONE}."
        ),
        eyebrow="TERMITE CONTROL",
        h1_html="Termite control<br><em>for timber and walls.</em>",
        slogan_html="Mud on a wall, wings on a sill, timber that sounds thin.",
        lead=(
            "Termites are a timber and wall brief, not a kitchen brief. "
            "Name the door, the frame or the roof member, and send a photo."
        ),
        image=IMG_TEAM,
        image_alt=TEAM_ALT,
        schema_name="Termite control in Kenya",
        whatsapp_text="Hello Cleaning Services Kenya, I would like termite control.",
        booking_intro=(
            "Describe the timber or the mud, and the town. "
            f"A house is usually a one-off. A lodge or a block can choose a contract. Call {PHONE} or use WhatsApp."
        ),
        location_placeholder="Town and property",
        cta_em="termite control",
        trust_items=_trust("Houses and timber"),
        area_served={"@type": "Country", "name": "Kenya"},
        area_names=["Kenya"],
        required_hrefs=[
            "/pest-control/",
            "/fumigation/",
            "/pest-control/nakuru/",
            "/pest-control/mombasa/",
            "/guides/how-to-prepare-for-fumigation/",
            "/pest-control/cockroach-control/",
        ],
        required_anchors=[
            ("/pest-control/", "pest control across Kenya"),
            ("/fumigation/", "fumigation services"),
            ("/pest-control/nakuru/", "pest control in Nakuru"),
            ("/pest-control/mombasa/", "pest control in Mombasa"),
            ("/guides/how-to-prepare-for-fumigation/", "how to prepare for fumigation"),
        ],
        location_links=(
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/mombasa/", "Mombasa"),
            ("/pest-control/nakuru/", "Nakuru"),
            ("/fumigation/eldoret/", "Eldoret"),
            ("/guides/how-to-prepare-for-fumigation/", "Preparation guide"),
        ),
        sections=[
            {
                "id": "signs-timber",
                "eyebrow": "WHAT TO PHOTOGRAPH",
                "h2_html": "Mud tubes<br><em>and thin timber.</em>",
                "paragraphs": [
                    "Wings on a windowsill after rain, a mud line on an outside wall, and a door frame that sounds hollow when you tap it are the signs Kenyan houses report. Do not scrape the mud off before the photo. The line shows where to look. Say whether the timber is a door, a window frame, a ceiling or part of a makuti roof structure.",
                    "Coastal houses and up-country houses both ask, for different timber. Mombasa reports frames and makuti. Nakuru and the highland towns report older ceilings and doors in bungalows. Nairobi maisonettes in Karen, Runda and Lavington mention garden-facing timber. Use <a href=\"/pest-control/mombasa/\">pest control in Mombasa</a> or <a href=\"/pest-control/nakuru/\">pest control in Nakuru</a> if you want the city page as well.",
                    "This is not a cockroach job. Kitchens go to <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. The overview is <a href=\"/pest-control/\">pest control across Kenya</a>, and the visit is <a href=\"/fumigation/\">fumigation services</a>. Prepare the rooms with <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                    "If a carpenter has already replaced one door, say which rooms are still original timber. Treating a new door and ignoring the old ceiling is how the same house calls again. A compound with a main house and an SQ should list both if both have timber, including a mabati store with a timber door. Garden sheds count only when you name them.",
                    "Schools and lodges sometimes want several blocks on one day. List the blocks and the hour each one is empty. A family house should not use that wording. Switch the form to a commercial contract only when more than a single home is involved. A single door in a bungalow can still be the whole job if that is all you have seen, so say so plainly.",
                ],
            },
            {
                "id": "which-timber",
                "eyebrow": "NAME THE TIMBER",
                "h2_html": "A door is not<br><em>the whole plot.</em>",
                "paragraphs": [
                    "The quote follows the timber you name. A single door is different from a roof void and a store. If a contractor has already opened a ceiling, say so. If nobody has looked above the brandering, say that too.",
                ],
                "cards": [
                    ("Doors and frames", "Which rooms, and whether the frame is soft."),
                    ("Ceilings", "Which rooms have a timber ceiling, and if there is a hatch."),
                    ("Makuti and coast roofs", "The structure that sounds thin, not the whole compound."),
                    ("A lodge or block", "How many units, and whether a contract is wanted."),
                ],
            },
            {
                "id": "home-or-lodge",
                "eyebrow": "ONE HOUSE OR SEVERAL",
                "h2_html": "A bungalow,<br><em>or a lodge contract.</em>",
                "paragraphs": [
                    "Most termite messages are Residential — One-off for a house. A lodge, a school block or a row of rentals that wants a return visit should switch to Commercial — Monthly/Quarterly Contract. The WhatsApp message will say which, so a lodge is not booked as a family house.",
                    "We do not sell timber or publish a repair. If a carpenter has to replace a frame, that is your arrangement. The visit we quote is the treatment of the areas you listed.",
                ],
            },
            {
                "id": "prep-timber",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Leave the evidence<br><em>where you found it.</em>",
                "paragraphs": [
                    "Move stored boxes only if they block the wall you want looked at. Leave the mud until the visit.",
                ],
                "bullets": [
                    "A photo of wings, mud or the timber",
                    "Which rooms, and indoor or outdoor",
                    "Whether there is a ceiling hatch",
                    "The town and the estate",
                    "Pets and where they can wait",
                    "Home, or a lodge or block on a contract",
                ],
            },
        ],
        place_paragraphs=[
            "Coast, Nairobi and the highland towns are all in range. Write the town. A photo matters more than the neighbourhood name.",
            "The work is at the building. Point to the timber when we arrive.",
        ],
        steps=[
            ("Show the timber", "Photos, rooms, and home or lodge."),
            ("We confirm the property", "The quote follows the timber you named."),
            ("Those areas are treated", "A carpenter, if you need one, is separate from this visit."),
        ],
        faqs=[
            ("What should I send for termites?", "A photo of mud, wings or the timber, the town, and which rooms."),
            ("Should I wash the mud off first?", "No. Leave it so the line can be seen, then send the photo."),
            ("Is a coastal makuti roof the same brief as a Nakuru ceiling?", "Both are termite enquiries, but name the timber. The buildings are not the same visit."),
            ("Can a lodge put this on a contract?", "Yes. Choose the commercial option and describe how many units."),
            ("Do you replace damaged timber?", "No. We treat the areas you list. Replacement is arranged by you."),
            ("Where is the preparation list?", "In the guide on how to prepare for fumigation."),
        ],
    ),
    _species(
        slug="pest-control-rodent-control",
        path="/pest-control/rodent-control/",
        crumb="Rodent control",
        crumbs=[("Home", "/"), ("Pest control", "/pest-control/"), ("Rodents", "/pest-control/rodent-control/")],
        title="Rodent Control in Kenya | Cleaning Services Kenya",
        description=(
            "Rodent control in Kenya for homes, shops and stores. Tell us what was "
            f"gnawed and the town. Call or WhatsApp {PHONE}."
        ),
        eyebrow="RODENT CONTROL",
        h1_html="Rodent control<br><em>for stores and homes.</em>",
        slogan_html="Droppings, gnawed packets and scratching after dark.",
        lead=(
            "Rats and mice show up where food is stored: a shop store, a kitchen cupboard, or a ceiling above a duka. "
            "Say which, and whether you have seen them or only the signs."
        ),
        image=IMG_TEAM,
        image_alt=TEAM_ALT,
        schema_name="Rodent control in Kenya",
        whatsapp_text="Hello Cleaning Services Kenya, I would like rodent control.",
        booking_intro=(
            "Say rats or mice if you know, what was gnawed, and the town. "
            f"A shop should choose the commercial option. Call {PHONE} or send the WhatsApp message."
        ),
        location_placeholder="Town and store or house",
        cta_em="rodent control",
        trust_items=_trust("Stores and houses"),
        area_served={"@type": "Country", "name": "Kenya"},
        area_names=["Kenya"],
        required_hrefs=[
            "/pest-control/",
            "/pest-control/restaurants-and-hotels/",
            "/pest-control/cockroach-control/",
            "/fumigation/",
            "/pest-control/kisumu/",
            "/commercial-pest-control/",
            "/guides/how-to-prepare-for-fumigation/",
        ],
        required_anchors=[
            ("/pest-control/", "pest control across Kenya"),
            ("/pest-control/restaurants-and-hotels/", "restaurants and hotels"),
            ("/pest-control/cockroach-control/", "cockroach control"),
            ("/fumigation/", "fumigation services"),
            ("/commercial-pest-control/", "commercial pest control"),
        ],
        location_links=(
            ("/pest-control/nairobi/", "Nairobi"),
            ("/pest-control/kisumu/", "Kisumu"),
            ("/pest-control/nakuru/", "Nakuru"),
            ("/fumigation/eldoret/", "Eldoret"),
            ("/pest-control/restaurants-and-hotels/", "Restaurants and hotels"),
        ),
        sections=[
            {
                "id": "signs-rodent",
                "eyebrow": "SIGNS, NOT GUESSES",
                "h2_html": "Droppings, packets<br><em>and night noise.</em>",
                "paragraphs": [
                    "Droppings along a store wall, flour torn open, and scratching in a ceiling after the shop has closed are the reports we can plan from. Say rats or mice if you have seen the animal. If you have only heard it, say that. A photo of the packet or the droppings is better than a name you are unsure of.",
                    "Shops near markets in Kisumu, Nakuru, Eldoret and Mombasa Old Town ask often, and so do ground-floor kitchens in Nairobi. A house with a store at the back should mention both the kitchen and the store. The Kisumu overview is <a href=\"/pest-control/kisumu/\">pest control in Kisumu</a>. Every town can still start at <a href=\"/pest-control/\">pest control across Kenya</a>.",
                    "The visit is <a href=\"/fumigation/\">fumigation services</a> when you are ready to book the day. Preparation is in <a href=\"/guides/how-to-prepare-for-fumigation/\">how to prepare for fumigation</a>.",
                    "Market days make stores busier, so a duka in Kisumu, Nakuru or Eldoret should offer a quiet morning rather than the hour the stall is full. A house in a Nairobi estate should say if the noise is in the ceiling above the kitchen or only in a store at the back. Those are different walls, and the message should pick one or list both. A night guard's note is more useful than a neighbour's guess, so include it when you have one. Say which night it happened.",
                ],
            },
            {
                "id": "shop-or-house",
                "eyebrow": "DUKA OR NYUMBA",
                "h2_html": "A home store,<br><em>or a shop contract.</em>",
                "paragraphs": [
                    "A family house is Residential — One-off. A duka, a restaurant store or a warehouse bay is Commercial — Monthly/Quarterly Contract. Choose the business type so a shop lead is flagged apart from a home. Food businesses should also open <a href=\"/pest-control/restaurants-and-hotels/\">restaurants and hotels</a>. A repeating round for several shops is <a href=\"/commercial-pest-control/\">commercial pest control</a>.",
                    "Cockroaches in the same kitchen are <a href=\"/pest-control/cockroach-control/\">cockroach control</a>. Mention both. They are not one job with two names.",
                ],
                "cards": [
                    ("Home store", "Which room, and whether the ceiling is involved."),
                    ("Shop", "Dry goods, and the hour the shutter is down."),
                    ("Restaurant store", "After service, plus the waste cage."),
                    ("Several dukas", "Each town on its own line."),
                ],
            },
            {
                "id": "access",
                "eyebrow": "ENTRY POINTS",
                "h2_html": "Say where they<br><em>seem to enter.</em>",
                "paragraphs": [
                    "A gap under a door, a broken air brick, or a ceiling hatch that never quite closes are useful notes. You do not have to block them before the visit. Mention them so the plan includes the right wall. Keep food in closed containers from the day you enquire, including staff snacks in a shop.",
                    "Pets should be in a room that is not part of the list, and someone should know where that room is. A night guard who has seen the animal is a better witness than a second-hand story. Put that in the message.",
                ],
            },
            {
                "id": "prep-rodent",
                "eyebrow": "BEFORE WE ARRIVE",
                "h2_html": "Close the food,<br><em>open the store.</em>",
                "paragraphs": [
                    "The store has to be reachable. A padlock only the owner holds means the owner should be there.",
                ],
                "bullets": [
                    "Rats, mice, or signs only",
                    "What was gnawed, and a photo",
                    "Home or shop, and the town",
                    "Ceiling, store, kitchen or yard",
                    "The hour a shop can close",
                    "Food already in closed containers",
                    "Who can open the store",
                ],
            },
        ],
        place_paragraphs=[
            "Market-side shops and home stores across Kenya use this page. Nairobi, Mombasa, Kisumu, Nakuru and Eldoret are named most often.",
            "Write the street area you would give a delivery rider. We still confirm the exact property before a visit.",
        ],
        steps=[
            ("Describe the signs", "Droppings or gnawing, home or shop, town."),
            ("We confirm the store", "Including the hour a shutter can be down."),
            ("The areas you named are treated", "A second visit is a new agreement if you want one."),
        ],
        faqs=[
            ("Do you offer rodent control for shops?", "Yes. Choose the commercial contract, say what was gnawed, and the hour the shop can close."),
            ("What if I have only heard scratching?", "Say that. A photo of droppings or torn packets still helps."),
            ("Can a house and a shop on the same plot be one enquiry?", "Yes, if you list both. They may be separate lines on the quote."),
            ("Should I block the holes first?", "You can note them. Do not start a repair that hides the entry before the visit unless you have to."),
            ("Is this the same as cockroach control?", "No. Rodents are a store and entry-point brief. Cockroaches are a kitchen and drain brief."),
            ("Do restaurants use this page?", "Yes, for the store. The kitchen contract page is restaurants and hotels."),
        ],
    ),
]
