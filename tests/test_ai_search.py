#!/usr/bin/env python3
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.cleaningserviceskenya.co.ke"
ORG_ID = f"{SITE}/#organization"
WEBSITE_ID = f"{SITE}/#website"
INDEXNOW = "2aa2b1395d2819471b263828252b27a6"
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
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}\b")


class AiSearchLayerTests(unittest.TestCase):
    def test_llms_files_are_evergreen_and_complete(self):
        short = (ROOT / "llms.txt").read_text(encoding="utf-8")
        full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        for label, text in (("llms.txt", short), ("llms-full.txt", full)):
            self.assertIsNone(YEAR_RE.search(text), f"{label} contains a calendar year")
            self.assertIn(SITE, text)
            self.assertIn("Sofa cleaning", text)
            self.assertIn("Carpet cleaning", text)
            self.assertIn("Mattress cleaning", text)
            self.assertIn("Deep house cleaning", text)
            self.assertIn("Office cleaning", text)
            self.assertIn("Post-construction cleaning", text)
            self.assertIn("Move-in / move-out cleaning", text)
        self.assertIn("## Core services", short)
        self.assertIn("## Service locations", short)
        self.assertIn("/cleaning-services/nairobi/", short)
        self.assertIn("/mattress-cleaning/", short)
        self.assertIn("/deep-cleaning/", short)
        self.assertIn("/move-in-move-out-cleaning/", short)
        self.assertIn("/guides/cleaning-services-prices-kenya/", short)
        self.assertIn("quote inputs", full)
        self.assertIn("Each quote depends on the property details", full)
        self.assertIn("Not published; quoted per property", full)
        self.assertIn("Westlands", full)
        self.assertIn("Mwingi", full)

    def test_robots_allows_ai_crawlers(self):
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("User-agent: *", robots)
        self.assertIn("Allow: /", robots)
        self.assertIn(f"Sitemap: {SITE}/sitemap.xml", robots)
        for agent in AI_CRAWLERS:
            self.assertIn(f"User-agent: {agent}", robots)
            block = robots.split(f"User-agent: {agent}", 1)[1]
            self.assertTrue(block.lstrip().startswith("Allow: /"), agent)

    def test_indexnow_key_file(self):
        text = (ROOT / f"{INDEXNOW}.txt").read_text(encoding="utf-8")
        self.assertEqual(text.strip(), INDEXNOW)
        self.assertEqual(text.replace("\n", ""), INDEXNOW)

    def test_homepage_faq_and_schema_ids(self):
        html = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="faq"', html)
        self.assertIn("guide-table", html)
        self.assertIn("What to tell us", html)
        self.assertIn("Each quote depends on the property details", html)
        blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        graph = None
        for raw in blocks:
            data = json.loads(raw)
            if "@graph" in data:
                graph = data["@graph"]
        self.assertIsNotNone(graph)
        types = {node.get("@type"): node for node in graph}
        self.assertEqual(types["ProfessionalService"]["@id"], ORG_ID)
        self.assertEqual(types["WebSite"]["@id"], WEBSITE_ID)
        self.assertEqual(types["WebSite"]["publisher"]["@id"], ORG_ID)
        self.assertEqual(types["BreadcrumbList"]["@id"], f"{SITE}/#breadcrumb")
        self.assertEqual(types["FAQPage"]["@id"], f"{SITE}/#faq")
        self.assertEqual(types["FAQPage"]["isPartOf"]["@id"], WEBSITE_ID)
        answer = types["FAQPage"]["mainEntity"][2]["acceptedAnswer"]["text"]
        self.assertTrue(answer.startswith("Each quote depends on the property details"))

    def test_service_page_quote_table_and_linked_schema(self):
        html = (ROOT / "sofa-cleaning" / "index.html").read_text(encoding="utf-8")
        self.assertIn('id="quote-reference"', html)
        self.assertIn("7-seater", html)
        blocks = [
            json.loads(raw)
            for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
        ]
        by_type = {block.get("@type"): block for block in blocks if isinstance(block, dict)}
        self.assertEqual(by_type["WebSite"]["@id"], WEBSITE_ID)
        self.assertEqual(by_type["Service"]["provider"]["@id"], ORG_ID)
        self.assertEqual(by_type["BreadcrumbList"]["isPartOf"]["@id"], WEBSITE_ID)
        self.assertEqual(by_type["FAQPage"]["about"]["@id"], ORG_ID)
        cost = next(
            item["acceptedAnswer"]["text"]
            for item in by_type["FAQPage"]["mainEntity"]
            if item["name"].startswith("How much does sofa cleaning")
        )
        self.assertTrue(cost.startswith("3 details"))


if __name__ == "__main__":
    unittest.main()
