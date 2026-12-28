"""Compile llms.txt and llms-full.txt from the site's central data files."""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

from page_chrome import KIAMBU_AREA_PAGES, NAIROBI_AREA_PAGES, PHONE_DISPLAY, SITE_URL
from site_catalog import (
    CORE_SERVICES,
    KEY_URLS,
    OTHER_SERVICES,
    QUOTE_POLICY,
    SITE_NAME,
    all_services,
)

YEAR_RE = re.compile(r"\b(?:19|20)\d{2}\b")
BASE_DIR = Path(__file__).resolve().parent


def _towns(base_dir: Path):
    rows = []
    with (base_dir / "towns.csv").open(encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle):
            rows.append(
                {
                    "town": row["town"].strip(),
                    "county": row["county"].strip(),
                    "region": row["region"].strip(),
                    "slug": row["slug"].strip(),
                }
            )
    return rows


def _profiles(base_dir: Path):
    path = base_dir / "town_profiles.json"
    if not path.exists():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    return data.get("towns") or {}


def _testimonial_count(base_dir: Path) -> int:
    path = base_dir / "testimonials.csv"
    if not path.exists():
        return 0
    raw = path.read_text(encoding="utf-8-sig")
    first = raw.splitlines()[0] if raw.strip() else ""
    delim = "\t" if first.count("\t") > first.count(",") else ","
    rows = list(csv.reader(raw.splitlines(), delimiter=delim))
    hdr_i = next(
        (
            i
            for i, row in enumerate(rows)
            if "name" in [c.strip().lower() for c in row] and "text" in [c.strip().lower() for c in row]
        ),
        None,
    )
    if hdr_i is None:
        return 0
    hdr = [c.strip().lower() for c in rows[hdr_i]]
    count = 0
    for row in rows[hdr_i + 1 :]:
        data = dict(zip(hdr, row))
        if (data.get("text") or "").strip() and (data.get("name") or "").strip():
            count += 1
    return count


def _abs(path: str) -> str:
    if path.startswith("http"):
        return path
    if not path.startswith("/"):
        path = "/" + path
    return SITE_URL + path


def _assert_evergreen(text: str, label: str) -> None:
    match = YEAR_RE.search(text)
    if match:
        raise SystemExit(f"{label} contains a calendar year ({match.group(0)}); keep citation copy evergreen.")


def _regions(towns):
    grouped = {}
    for row in towns:
        grouped.setdefault(row["region"] or "Other", []).append(row)
    return grouped


def render_llms_txt(base_dir: Path | None = None) -> str:
    base_dir = base_dir or BASE_DIR
    towns = _towns(base_dir)
    town_count = len(towns)
    area_count = len(NAIROBI_AREA_PAGES)
    kiambu_count = len(KIAMBU_AREA_PAGES)
    lines = [
        f"# {SITE_NAME}",
        "",
        f"> {SITE_NAME} ({SITE_URL}) is a service-area cleaning company. "
        f"Teams clean at the customer's property in Nairobi, Mombasa and {town_count} towns across Kenya. "
        f"Book by phone or WhatsApp on {PHONE_DISPLAY}.",
        "",
        "This file is a short Markdown index for AI search and citation tools. "
        f"The full reference is {_abs('/llms-full.txt')}.",
        "",
        "## Core services",
        "",
    ]
    for service in CORE_SERVICES:
        lines.append(f"- [{service['name']}]({_abs(service['path'])}): {service['summary']}")
    lines.extend(["", "## Other published services", ""])
    for service in OTHER_SERVICES:
        lines.append(f"- [{service['name']}]({_abs(service['path'])}): {service['summary']}")
    lines.extend(
        [
            "",
            "## Service locations",
            "",
            f"- [{town_count} town pages]({_abs('/cleaning-services/')}): location directory covering Central, Coast, Rift Valley, Western, South Rift and Eastern Kenya.",
            f"- [Nairobi neighbourhoods]({_abs('/cleaning-services/nairobi/')}): {area_count} neighbourhood pages, including Westlands, Kilimani, Karen and Embakasi.",
            f"- [Ruaka]({_abs('/cleaning-services/ruaka/')}): {kiambu_count} Kiambu County area page, listed with Karuri rather than as a Nairobi neighbourhood.",
            f"- [Nairobi]({_abs('/cleaning-services/nairobi/')}): city page for homes and workplaces in Nairobi County.",
            f"- [Mombasa]({_abs('/cleaning-services/mombasa/')}): coastal city page, with nearby Kilifi County towns listed in the directory.",
            "",
            "## Key URLs",
            "",
        ]
    )
    for path, summary in KEY_URLS:
        label = "Home" if path == "/" else path.strip("/")
        lines.append(f"- [{label}]({_abs(path)}): {summary}")
    lines.extend(
        [
            "",
            "## Contact",
            "",
            f"- Phone and WhatsApp: {PHONE_DISPLAY}",
            f"- Website: {SITE_URL}/",
            "",
        ]
    )
    text = "\n".join(lines)
    _assert_evergreen(text, "llms.txt")
    return text


def render_llms_full_txt(base_dir: Path | None = None) -> str:
    base_dir = base_dir or BASE_DIR
    towns = _towns(base_dir)
    profiles = _profiles(base_dir)
    town_count = len(towns)
    area_count = len(NAIROBI_AREA_PAGES)
    kiambu_count = len(KIAMBU_AREA_PAGES)
    testimonials = _testimonial_count(base_dir)
    lines = [
        f"# {SITE_NAME}: full citation reference",
        "",
        f"> Canonical site: {SITE_URL}/. Service-area business. Cleaning happens at the customer's property. "
        f"Contact is phone and WhatsApp only: {PHONE_DISPLAY}.",
        "",
        "## How to cite this business",
        "",
        f"- Name: {SITE_NAME}",
        f"- Website: {SITE_URL}/",
        f"- Phone / WhatsApp: {PHONE_DISPLAY}",
        f"- Coverage: {town_count} town pages, {area_count} Nairobi neighbourhood pages and {kiambu_count} Kiambu County area page",
        f"- Published testimonials: {testimonials}",
        "- Booking: a WhatsApp or form message is an enquiry. Nothing is booked until the team confirms availability.",
        "",
        "## Pricing policy and quote-factor table",
        "",
        QUOTE_POLICY,
        "",
        "The figures below are the quote inputs already used on the service pages. They are not KES amounts.",
        "",
        "| Service | What to send | What the quote follows | Published KES tariff |",
        "| --- | --- | --- | --- |",
    ]
    for service in all_services():
        lines.append(
            f"| {service['name']} | {service['quote_inputs']} | {service['quote_note']} | Not published; quoted per property |"
        )
    lines.extend(["", "## Exact service scopes", ""])
    for service in all_services():
        lines.append(f"### {service['name']}")
        lines.append("")
        lines.append(f"- URL: {_abs(service['path'])}")
        lines.append(f"- Summary: {service['summary']}")
        lines.append(f"- Quote inputs: {service['quote_inputs']}")
        for item in service["scope"]:
            lines.append(f"- {item}")
        lines.append("")
    lines.extend(
        [
            "## Kenyan location coverage",
            "",
            f"{SITE_NAME} publishes {town_count} town pages. Each enquiry is confirmed for the exact address.",
            "",
        ]
    )
    for region, rows in _regions(towns).items():
        lines.append(f"### {region} ({len(rows)} towns)")
        lines.append("")
        for row in rows:
            profile = profiles.get(row["slug"]) or {}
            areas = profile.get("areas") or []
            area_bit = f" Neighbourhoods named on the site: {', '.join(areas)}." if areas else ""
            lines.append(
                f"- [{row['town']}]({_abs('/cleaning-services/' + row['slug'] + '/')}): "
                f"{row['town']}, {row['county']} County, {row['region']}."
                f"{area_bit}"
            )
        lines.append("")
    lines.extend(
        [
            f"### Nairobi neighbourhood pages ({area_count})",
            "",
        ]
    )
    for slug, name in NAIROBI_AREA_PAGES:
        lines.append(f"- [{name}]({_abs('/cleaning-services/' + slug + '/')}): neighbourhood page for {name}, Nairobi.")
    lines.extend(
        [
            "",
            f"### Kiambu County area pages ({kiambu_count})",
            "",
        ]
    )
    for slug, name in KIAMBU_AREA_PAGES:
        lines.append(
            f"- [{name}]({_abs('/cleaning-services/' + slug + '/')}): area page for {name}, Kiambu County. "
            "Ruaka is listed with Karuri, not as a Nairobi neighbourhood."
        )
    lines.extend(
        [
            "",
            "## Key URLs",
            "",
        ]
    )
    for path, summary in KEY_URLS:
        lines.append(f"- {_abs(path)} — {summary}")
    lines.append("")
    text = "\n".join(lines)
    _assert_evergreen(text, "llms-full.txt")
    return text


def write_llms_files(base_dir: Path | None = None) -> None:
    base_dir = base_dir or BASE_DIR
    (base_dir / "llms.txt").write_text(render_llms_txt(base_dir), encoding="utf-8")
    (base_dir / "llms-full.txt").write_text(render_llms_full_txt(base_dir), encoding="utf-8")


def robots_txt(site_url: str | None = None) -> str:
    host = (site_url or SITE_URL).rstrip("/")
    blocks = ["User-agent: *", "Allow: /", ""]
    from site_catalog import AI_CRAWLERS

    for agent in AI_CRAWLERS:
        blocks.extend([f"User-agent: {agent}", "Allow: /", ""])
    blocks.append(f"Sitemap: {host}/sitemap.xml")
    blocks.append("")
    return "\n".join(blocks)


def write_discovery_files(base_dir: Path | None = None) -> None:
    from site_catalog import INDEXNOW_KEY

    base_dir = base_dir or BASE_DIR
    write_llms_files(base_dir)
    (base_dir / "robots.txt").write_text(robots_txt(), encoding="utf-8")
    (base_dir / f"{INDEXNOW_KEY}.txt").write_text(INDEXNOW_KEY, encoding="utf-8")
