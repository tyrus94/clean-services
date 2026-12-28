"""Central service, quote-factor and citation facts for Cleaning Services Kenya.

llms.txt, homepage reference tables and service-page quote tables are built
from this module plus towns.csv, town_profiles.json and testimonials.csv.
Copy stays evergreen: no calendar years, and no invented KES tariffs.
The live site quotes each property after the details below are known.
"""

SITE_NAME = "Cleaning Services Kenya"

# National service pages. Paths match the published URLs.
CORE_SERVICES = [
    {
        "id": "sofa",
        "name": "Sofa cleaning",
        "path": "/sofa-cleaning/",
        "summary": "Fabric and leather sofas, sofa sets, cushions and dining chairs, cleaned at the property.",
        "scope": [
            "Fabric sofas, couches and full sofa sets, including L-shaped suites and 7-seaters",
            "Leather couches, quoted separately from fabric because the work is different",
            "Loose cushions and fabric dining chairs when they are part of the same visit",
            "On-site cleaning in the living room; furniture is not taken to a shop",
        ],
        "quote_inputs": "Seat count, material (fabric or leather) and staining",
        "quote_note": "A mattress adds its own line. Photos help. No single sofa price is published.",
    },
    {
        "id": "carpet",
        "name": "Carpet cleaning",
        "path": "/carpet-cleaning/",
        "summary": "Fitted carpets and loose rugs in homes and offices, cleaned in place.",
        "scope": [
            "Wall-to-wall carpet in living rooms, bedrooms, hallways and offices",
            "Loose rugs cleaned where they lie, including size and fringe notes",
            "Stain work for tea, juice, ink, mud or unnamed marks, after a photo if possible",
            "Move-in carpet cleans that can be paired with a house clean",
        ],
        "quote_inputs": "Area, soil level and any stain work",
        "quote_note": "Fibre type (wool, polypropylene or blend) changes how the carpet takes water. No rate card is published.",
    },
    {
        "id": "mattress",
        "name": "Mattress cleaning",
        "path": "/mattress-cleaning/",
        "summary": "Mattress cleaning on its own or with a sofa visit. Bed size and mattress count are required.",
        "scope": [
            "Mattress cleaning as a standalone visit or as an add-on to sofa cleaning",
            "Bed size and number of mattresses collected in the enquiry",
            "Stain, dust and odour refresh; bed-bug cases start as a fumigation enquiry",
        ],
        "quote_inputs": "Number of mattresses and bed sizes",
        "quote_note": "Quoted as its own line. No mattress tariff is published.",
    },
    {
        "id": "deep-house",
        "name": "Deep house cleaning",
        "path": "/deep-cleaning/",
        "summary": "A heavier one-off clean of kitchens, bathrooms, skirtings and details a weekly visit may miss.",
        "scope": [
            "Bathrooms, kitchen grease, skirtings, fans and missed corners",
            "Inside cupboards only when the client asks for storage to be opened",
            "Lived-in homes before visitors, or homes that have gone a long time between cleans",
            "Distinct from post-construction cleaning after painters or builders",
        ],
        "quote_inputs": "Number of rooms, condition and type of clean",
        "quote_note": "Deep cleaning is still a house-cleaning enquiry. No flat house-cleaning price is published.",
    },
    {
        "id": "office",
        "name": "Office cleaning",
        "path": "/office-cleaning/",
        "summary": "Offices, studios and shops: desks, washrooms, kitchenettes and regular or one-off visits.",
        "scope": [
            "Reception, workstations, meeting rooms, kitchenette, washrooms and bins",
            "Daily, weekly or one-off cleans, including after-hours windows when they can be staffed",
            "Shops and studios with counters, floors and washrooms",
            "Carpet, parapet or fumigation quoted as separate lines when requested",
        ],
        "quote_inputs": "Floor area, number of washrooms and visits per week",
        "quote_note": "A one-room shop is a different quote from a full floor. No printed office tariff is published.",
    },
    {
        "id": "post-construction",
        "name": "Post-construction cleaning",
        "path": "/post-construction-cleaning/",
        "summary": "Cleaning after building or renovation work: builders' dust, paint marks, stickers and debris.",
        "scope": [
            "Fine dust on surfaces, cupboard tops, door frames and sliding-door tracks",
            "Paint and cement splashes on tiles, glass, frames and sanitary ware",
            "Sticker and label residue on new panes, appliances and fittings",
            "Single homes, renovated rooms, office fit-outs and multi-unit handovers",
        ],
        "quote_inputs": "Property size, amount of residue left and access",
        "quote_note": "Photos of the dustiest room, glass and sanitary ware help. Carpet dust is an extra line.",
    },
    {
        "id": "move-in-out",
        "name": "Move-in / move-out cleaning",
        "path": "/move-in-move-out-cleaning/",
        "summary": "Handover cleans so an empty or nearly empty home is ready for the next occupant.",
        "scope": [
            "Move-in cleans before a tenant or owner unpacks",
            "Move-out and end-of-tenancy cleans before keys change",
            "Bedroom count, furnished or empty status, and the handover date",
            "Carpets, sofas and pests named separately when those jobs are also needed",
        ],
        "quote_inputs": "Bedroom count, furnished or empty status, and the key date",
        "quote_note": "Quoted as a house-cleaning job. No move-out tariff is published.",
    },
]

# Extra published services that belong on the citation index.
OTHER_SERVICES = [
    {
        "id": "house",
        "name": "House cleaning",
        "path": "/house-cleaning/",
        "summary": "Regular home cleaning for houses, apartments and rentals, including kitchens, bathrooms and floors.",
        "scope": [
            "Regular upkeep of the rooms the client names: typically kitchen, bathrooms, floors and dusting",
            "Hard floors including tile, terrazzo and wood",
            "Apartments, family houses and rentals",
        ],
        "quote_inputs": "Number of rooms, condition and type of clean",
        "quote_note": "Cupboards and inside the oven are included when requested. No flat house-cleaning price is published.",
    },
    {
        "id": "fumigation",
        "name": "Fumigation and pest control",
        "path": "/fumigation/",
        "summary": "Pest treatments for homes and businesses, including cockroaches, bed bugs and other named pests.",
        "scope": [
            "Treatments using a spray, mist or fog chosen for the pest and the building",
            "Cockroaches, bed bugs, ants, fleas, mosquitoes and related requests",
            "Homes, offices, shops and restaurants, booked separately from an ordinary clean",
        ],
        "quote_inputs": "Number of rooms, the pest, how heavy the problem is, and whether a follow-up is wanted",
        "quote_note": "No flat fumigation rate is published. Machines are not sold.",
    },
    {
        "id": "parapet",
        "name": "Parapet cleaning",
        "path": "/parapet-cleaning/",
        "summary": "Exterior cleaning of parapet walls at roof edges and balcony fronts.",
        "scope": [
            "Low walls at roof edges and balcony fronts, and often the exterior band around them",
            "Access planning with the resident or building manager",
        ],
        "quote_inputs": "Area, height and access",
        "quote_note": "No flat national parapet fee is published.",
    },
]

KEY_URLS = [
    ("/", "Homepage for Cleaning Services Kenya, with services, locations and WhatsApp booking."),
    ("/house-cleaning/", "House cleaning, deep cleaning and move-in or move-out cleans."),
    ("/house-cleaning/nairobi/", "House cleaning enquiries for Nairobi neighbourhoods."),
    ("/office-cleaning/", "Office, studio and shop cleaning, regular or one-off."),
    ("/office-cleaning/nairobi/", "Office cleaning enquiries in Nairobi."),
    ("/sofa-cleaning/", "Sofa, upholstery and mattress cleaning, including 7-seater sets."),
    ("/sofa-cleaning/nairobi/", "Sofa cleaning enquiries in Nairobi."),
    ("/carpet-cleaning/", "Fitted carpet and loose rug cleaning in homes and offices."),
    ("/carpet-cleaning/nairobi/", "Carpet cleaning enquiries in Nairobi."),
    ("/post-construction-cleaning/", "After-build and renovation cleaning for homes, units and fit-outs."),
    ("/fumigation/", "Fumigation and pest control for homes and businesses."),
    ("/fumigation/nairobi/", "Fumigation enquiries in Nairobi."),
    ("/fumigation/mombasa/", "Fumigation enquiries in Mombasa."),
    ("/pest-control/", "Pest control for homes and workplaces, including one-off visits and commercial contracts."),
    ("/commercial-pest-control/", "Monthly or quarterly commercial pest-control contracts."),
    ("/pest-control/bed-bug-treatment/", "Bed bug treatment enquiries for homes, rentals and guest rooms."),
    ("/pest-control/cockroach-control/", "Cockroach control for kitchens, drains and restaurants."),
    ("/pest-control/termite-control/", "Termite control for timber doors, frames and roof members."),
    ("/pest-control/rodent-control/", "Rodent control for homes, shops and stores."),
    ("/fumigation/nakuru/", "Fumigation enquiries in Nakuru."),
    ("/fumigation/kisumu/", "Fumigation enquiries in Kisumu."),
    ("/fumigation/eldoret/", "Fumigation enquiries in Eldoret."),
    ("/fumigation/thika/", "Fumigation enquiries in Thika."),
    ("/fumigation/ruiru/", "Fumigation enquiries in Ruiru."),
    ("/fumigation/kitengela/", "Fumigation enquiries in Kitengela."),
    ("/fumigation/ongata-rongai/", "Fumigation enquiries in Ongata Rongai."),
    ("/parapet-cleaning/", "Exterior parapet wall cleaning."),
    ("/cleaning-services/", "Directory of town location pages across Kenya."),
    ("/cleaning-services/nairobi/", "Nairobi city cleaning page."),
    ("/mattress-cleaning/", "Mattress cleaning for stains, dust, odour and steam, on its own or with a sofa visit."),
    ("/deep-cleaning/", "A thorough one-off deep clean for homes, distinct from routine house cleaning."),
    ("/move-in-move-out-cleaning/", "Handover cleaning for tenants, landlords and property managers."),
    ("/guides/", "Practical guides for fumigation, pests, upholstery, move-out cleaning and quote factors."),
    ("/guides/cleaning-services-prices-kenya/", "What changes a cleaning quote for each service. No fixed tariff is published."),
    ("/testimonials/", "Published client testimonials from towns across Kenya."),
    ("/llms.txt", "Short Markdown index for AI search and citation crawlers."),
    ("/llms-full.txt", "Full Markdown reference with service scopes, quote factors and locations."),
]

AI_CRAWLERS = [
    "OAI-SearchBot",
    "ChatGPT-User",
    "GPTBot",
    "PerplexityBot",
    "ClaudeBot",
    "Claude-SearchBot",
    "Google-Extended",
    "Bingbot",
]

INDEXNOW_KEY = "2aa2b1395d2819471b263828252b27a6"

QUOTE_POLICY = (
    "Cleaning Services Kenya does not publish a KES price list or a flat national tariff. "
    "Each quote is confirmed after the property details for that service are known. "
    "Call or WhatsApp +254 740 292662."
)


def all_services():
    return CORE_SERVICES + OTHER_SERVICES
