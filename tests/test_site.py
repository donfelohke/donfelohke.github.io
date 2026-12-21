#!/usr/bin/env python3
"""Dependency-free regression checks for the current FELOH / NAKEBUSEN public page."""
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs = [], []
        self.h1 = self.scripts = self.forms = self.media = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.hrefs.append(attrs["href"])
        self.h1 += tag == "h1"
        self.scripts += tag == "script"
        self.forms += tag == "form"
        self.media += tag in ("img", "picture", "video", "canvas")


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = PageParser()
        cls.parser.feed(HTML)
        match = re.search(r'<script type="application/ld\+json">(.*?)</script>', HTML, re.S)
        cls.structured = json.loads(match.group(1)) if match else None

    def test_document_semantics_and_fragment_integrity(self):
        self.assertIn('<html lang="en">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], self.parser.ids, href)
        self.assertIn('class="skip" href="#main"', HTML)

    def test_brand_hierarchy_and_transaction_boundary(self):
        for phrase in ("GRACE · GRIT · GLORY", "The Black Pearl", "F3L0H",
                       "@donfelohke", "#HisGenjeness", "GRIT — WARENA",
                       "GLORY — GENJE", "Only NAKEBUSEN transacts commercially"):
            self.assertIn(phrase, HTML)
        self.assertIn("IKAI", HTML)
        self.assertIn("Powered by WARENA", HTML)

    def test_loc_care_conversion_and_published_services(self):
        for phrase in ("Beautiful Roots.", "Services &amp; prices.",
                       "Retouch &amp; Styling", "Sisterlocs Retie",
                       "Artificial Locs Installation", "KES 700",
                       "KES 1,500", "KES 3,500", "Enquire on WhatsApp",
                       "Call NAKEBUSEN", "Walk in", "Walk in"):
            self.assertIn(phrase, HTML)
        self.assertEqual(3, HTML.count('<div class="service" id="service-'))
        self.assertIn("A person at NAKEBUSEN confirms", HTML)
        self.assertIn("Braiding is a separate on-request service", HTML)

    def test_commercial_and_portfolio_paths_are_distinct(self):
        for anchor in ("nakebusen", "visit", "practices", "digital-creative",
                       "work", "github", "contact", "support"):
            self.assertIn(f'id="{anchor}"', HTML)
        self.assertIn('href="#github"', HTML)
        self.assertIn("GitHub portfolio", HTML)
        self.assertIn("This site introduces the work", HTML)
        self.assertIn("Only NAKEBUSEN transacts commercially", HTML)

    def test_ecosystem_roles_and_research_maturity_are_explicit(self):
        for phrase in ("GRIT — WARENA", "GLORY — GENJE", "IKAI",
                       "The Land Before Kenya", "XR &amp; Spatial Computing",
                       "Movement Notation &amp; Interoperability",
                       "Not a released product", "No device qualification or deployment is claimed",
                       "No completed parser or benchmark is claimed"):
            self.assertIn(phrase, HTML)

    def test_structured_data_uses_hair_salon_and_verified_geography(self):
        self.assertIsNotNone(self.structured)
        data = self.structured
        self.assertEqual("HairSalon", data["@type"])
        self.assertEqual("NAKEBUSEN", data["name"])
        self.assertEqual("Eldoret", data["areaServed"]["name"])
        address = data["address"]
        self.assertEqual("Eldoret", address["addressLocality"])
        self.assertEqual("Uasin Gishu County", address["addressRegion"])
        self.assertNotIn("streetAddress", address)
        offers = data["hasOfferCatalog"]["itemListElement"]
        self.assertEqual(
            [("Retouch & Styling", "700"), ("Sisterlocs Retie", "1500"),
             ("Artificial Locs Installation", "3500")],
            [(item["itemOffered"]["name"], item["price"]) for item in offers],
        )
        self.assertTrue(all(item["priceCurrency"] == "KES" for item in offers))

    def test_location_copy_does_not_overstate_the_entrance(self):
        for phrase in ("Beside King’s Square", "Kisumu Road", "Eldoret Town",
                       "Uasin Gishu County", "exact entrance details are confirmed directly",
                       "Call to confirm the entrance"):
            self.assertIn(phrase, HTML)
        self.assertNotIn("home visit", HTML.lower())
        self.assertNotIn("Lodwar", HTML)

    def test_no_unapproved_support_payment_route(self):
        self.assertIn("Service payment guidance", HTML)
        self.assertIn("Payment alone does not reserve an appointment", HTML)
        self.assertNotIn("3511456", HTML)
        self.assertNotIn("FELIX LWOVA", HTML)
        self.assertNotIn('id="support"', HTML)
        self.assertNotIn("Independent works · Voluntary support", HTML)

    def test_accessibility_and_responsive_basics(self):
        for phrase in ("focus-visible", "prefers-reduced-motion:reduce",
                        "scroll-padding-top",
                       "min-height:44px", "Skip to content",
                       'aria-label="Site identity and primary actions"',
                       'aria-label="Footer navigation"'):
            self.assertIn(phrase, HTML)
        self.assertIn('name="viewport"', HTML)
        self.assertIn("@media(max-width:47.99rem)", HTML)

    def test_no_remote_runtime_dependencies_or_unapproved_media(self):
        lowered = HTML.lower()
        for phrase in ("fonts.googleapis.com", "fonts.gstatic.com", "@import",
                       "googletagmanager", "google-analytics", "cdn.jsdelivr.net",
                       "unpkg.com", "<img", "<picture", "<video", "<canvas"):
            self.assertNotIn(phrase, lowered)
        self.assertEqual(1, len(re.findall(r"<script\b", lowered)))
        self.assertNotRegex(lowered, r'<script(?! type="application/ld\+json")')
        self.assertNotIn("Cormorant Garamond", HTML)
        self.assertNotIn("JetBrains Mono", HTML)
        self.assertEqual(1, HTML.count(":root{"))
        self.assertEqual(1, HTML.count("<style>"))

    def test_links_use_https_and_no_fake_booking_controls(self):
        for href in self.parser.hrefs:
            if href.startswith("http"):
                self.assertTrue(href.startswith("https://"), href)
        self.assertEqual(0, self.parser.forms)
        self.assertEqual(0, self.parser.media)
        self.assertIn("WhatsApp", HTML)
        self.assertNotIn("calendar widget", HTML.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
