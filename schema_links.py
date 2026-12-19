"""@id-linked JSON-LD helpers and a post-pass for hand-written pages."""
from __future__ import annotations

import json
import re
from pathlib import Path

from page_chrome import SITE_URL, json_ld_script, organization_ref

ORG_ID = f"{SITE_URL}/#organization"
WEBSITE_ID = f"{SITE_URL}/#website"
LD_RE = re.compile(
    r'<script type="application/ld\+json">(.*?)</script>',
    re.S,
)


def page_url(path: str) -> str:
    if not path.startswith("/"):
        path = "/" + path
    if path != "/" and not path.endswith("/"):
        path += "/"
    return SITE_URL + path


def website_node():
    return {
        "@type": "WebSite",
        "@id": WEBSITE_ID,
        "name": "Cleaning Services Kenya",
        "url": f"{SITE_URL}/",
        "inLanguage": "en-KE",
        "publisher": {"@id": ORG_ID},
    }


def organization_node(extra=None):
    node = {"@context": "https://schema.org", **organization_ref()}
    node["@id"] = ORG_ID
    if extra:
        node.update(extra)
    return node


def breadcrumb_node(items, path: str):
    url = page_url(path)
    return {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "@id": f"{url}#breadcrumb",
        "name": "Breadcrumb",
        "isPartOf": {"@id": WEBSITE_ID},
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": index + 1,
                "name": name,
                "item": SITE_URL + item_path,
            }
            for index, (name, item_path) in enumerate(items)
        ],
    }


def faq_node(faqs, path: str):
    url = page_url(path)
    return {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "@id": f"{url}#faq",
        "url": url,
        "isPartOf": {"@id": WEBSITE_ID},
        "about": {"@id": ORG_ID},
        "publisher": {"@id": ORG_ID},
        "mainEntity": [
            {
                "@type": "Question",
                "name": question,
                "acceptedAnswer": {"@type": "Answer", "text": answer},
            }
            for question, answer in faqs
        ],
    }


def _canonical_from_html(html_text: str, fallback: str) -> str:
    match = re.search(r'<link rel="canonical" href="([^"]+)">', html_text)
    return match.group(1) if match else fallback


def _ensure_ids(node: dict, canonical: str) -> dict:
    kind = node.get("@type")
    if kind in {"ProfessionalService", "Organization", "LocalBusiness"}:
        node.setdefault("@id", ORG_ID)
    if kind == "WebSite":
        node["@id"] = WEBSITE_ID
        node.setdefault("publisher", {"@id": ORG_ID})
        node.setdefault("url", f"{SITE_URL}/")
    if kind == "BreadcrumbList":
        node["@id"] = f"{canonical}#breadcrumb"
        node["isPartOf"] = {"@id": WEBSITE_ID}
    if kind == "FAQPage":
        node["@id"] = f"{canonical}#faq"
        node["url"] = canonical
        node["isPartOf"] = {"@id": WEBSITE_ID}
        node["about"] = {"@id": ORG_ID}
        node["publisher"] = {"@id": ORG_ID}
    if kind == "Service":
        node.setdefault("@id", f"{canonical}#service")
        provider = node.get("provider")
        if isinstance(provider, dict):
            provider["@id"] = ORG_ID
        node["isPartOf"] = {"@id": WEBSITE_ID}
    if kind == "Article":
        node.setdefault("@id", f"{canonical}#article")
        node["isPartOf"] = {"@id": WEBSITE_ID}
        publisher = node.get("publisher")
        if isinstance(publisher, dict):
            publisher["@id"] = ORG_ID
        author = node.get("author")
        if isinstance(author, dict):
            author["@id"] = ORG_ID
    if kind == "CollectionPage":
        node["isPartOf"] = {"@id": WEBSITE_ID}
        node["publisher"] = {"@id": ORG_ID}
    return node


def _graph_has(graph, kind: str) -> bool:
    return any(item.get("@type") == kind for item in graph if isinstance(item, dict))


def link_json_ld(html_text: str, fallback_path: str = "/") -> str:
    canonical = _canonical_from_html(html_text, page_url(fallback_path))

    def replace(match):
        raw = match.group(1).strip()
        if raw.startswith("<!--"):
            return match.group(0)
        data = json.loads(raw)
        if isinstance(data, dict) and "@graph" in data:
            graph = []
            for item in data["@graph"]:
                if isinstance(item, dict):
                    graph.append(_ensure_ids(item, canonical))
                else:
                    graph.append(item)
            if not _graph_has(graph, "WebSite"):
                graph.insert(0, website_node())
            if not _graph_has(graph, "ProfessionalService") and not _graph_has(graph, "Organization"):
                org = organization_ref()
                org["@id"] = ORG_ID
                graph.insert(0, org)
            data["@graph"] = graph
        elif isinstance(data, dict):
            data = _ensure_ids(data, canonical)
        dumped = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
        return f'<script type="application/ld+json">{dumped}</script>'

    updated = LD_RE.sub(replace, html_text)
    if '"@type": "WebSite"' not in updated and '"@type":"WebSite"' not in updated:
        website = website_node()
        website["@context"] = "https://schema.org"
        block = json_ld_script(website)
        updated = updated.replace("</head>", f"  {block}\n</head>", 1)
    return updated


def path_from_file(root: Path, file_path: Path) -> str:
    rel = file_path.relative_to(root).as_posix()
    if rel == "index.html":
        return "/"
    if rel.endswith("/index.html"):
        return "/" + rel[: -len("index.html")]
    return "/" + rel


def link_site_json_ld(base_dir: Path) -> int:
    changed = 0
    for file_path in base_dir.rglob("*.html"):
        if any(part in {".git", "node_modules"} for part in file_path.parts):
            continue
        if file_path.name == "town-template.html":
            continue
        original = file_path.read_text(encoding="utf-8")
        if "{{schema_json}}" in original:
            continue
        updated = link_json_ld(original, path_from_file(base_dir, file_path))
        if updated != original:
            file_path.write_text(updated, encoding="utf-8")
            changed += 1
    return changed
