#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Release-gate contracts for the isolated FELOH flagship preview."""
from html.parser import HTMLParser
from pathlib import Path
import csv
import hashlib
import json
import re
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "preview"
PAGES = (
    "index.html", "ecosystem.html", "about.html", "work.html",
    "research.html", "contact.html", "black-afrika.html", "warena.html",
    "genje.html", "ikai.html", "nakebusen.html", "practices.html", "visit.html",
)


class PreviewParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ids = []
        self.hrefs = []
        self.srcs = []
        self.tags = {}
        self.meta = []
        self.title_text = []
        self.in_title = False

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] = self.tags.get(tag, 0) + 1
        if attrs.get("id"):
            self.ids.append(attrs["id"])
        if attrs.get("href"):
            self.hrefs.append(attrs["href"])
        if attrs.get("src"):
            self.srcs.append(attrs["src"])
        if tag == "meta":
            self.meta.append(attrs)
        if tag == "title":
            self.in_title = True

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False

    def handle_data(self, data):
        if self.in_title:
            self.title_text.append(data)


class FlagshipPreviewContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sources = {page: (PREVIEW / page).read_text(encoding="utf-8")
                       for page in PAGES}
        cls.parsers = {}
        for page, source in cls.sources.items():
            parser = PreviewParser()
            parser.feed(source)
            parser.close()
            cls.parsers[page] = parser

    def test_every_preview_route_has_document_and_accessibility_basics(self):
        for page, source in self.sources.items():
            parser = self.parsers[page]
            with self.subTest(page=page):
                self.assertIn('<html lang="en-KE">', source)
                self.assertEqual(parser.tags.get("main", 0), 1)
                self.assertEqual(parser.tags.get("h1", 0), 1)
                self.assertEqual(parser.tags.get("title", 0), 1)
                self.assertTrue("".join(parser.title_text).strip())
                self.assertIn('class="skip" href="#main"', source)
                self.assertIn('aria-label="Primary navigation"', source)
                self.assertIn('aria-label="Quick navigation"', source)
                self.assertRegex(source, r'<nav class="dock"[^>]*>.*?<a href="index.html"(?: aria-current="page")?>Home</a>.*?<a href="nakebusen.html"(?: aria-current="page")?>Services</a>.*?<a href="visit.html"(?: aria-current="page")?>Visit</a>.*?<a href="work.html"(?: aria-current="page")?>Work</a>.*?<a href="https://wa.me/254719635415" aria-label="WhatsApp NAKEBUSEN">WhatsApp</a></nav>')
                self.assertEqual(len(parser.ids), len(set(parser.ids)),
                                 "IDs must be unique within each document.")
                self.assertEqual(parser.tags.get("img", 0), 0,
                                 "The public website is intentionally image-free.")

    def test_homepage_has_unique_triad_and_four_institutional_proof_records(self):
        home = self.sources["index.html"]
        self.assertEqual(home.count("Three expressions.<br><em>One coherent canon.</em>"), 1)
        self.assertIn("GENJE · CREATIVE PRACTICE", home)
        self.assertIn("Read the GENJE practice record", home)
        self.assertIn("Read the IKAI research record", home)
        self.assertIn('href="nakebusen.html">NAKEBUSEN · Services &amp; prices', home)

    def test_nakebusen_navigation_identifies_the_current_destination(self):
        page = self.sources["nakebusen.html"]
        nav = re.search(r'<nav class="nav"[^>]*>(.*?)</nav>', page, re.S).group(1)
        dock = re.search(r'<nav class="dock"[^>]*>(.*?)</nav>', page, re.S).group(1)
        self.assertNotRegex(nav, r'<a href="ecosystem.html"[^>]*aria-current="page"')
        self.assertRegex(dock, r'<a href="nakebusen.html"[^>]*aria-current="page"')

    def test_dock_marks_current_route_on_primary_destinations(self):
        expected = {
            "index.html": "index.html", "nakebusen.html": "nakebusen.html",
            "visit.html": "visit.html", "work.html": "work.html",
        }
        for page, source in self.sources.items():
            dock = re.search(r'<nav class="dock"[^>]*>(.*?)</nav>', source, re.S).group(1)
            for href in expected.values():
                with self.subTest(page=page, href=href):
                    marked = bool(re.search(rf'<a href="{re.escape(href)}"[^>]*aria-current="page"', dock))
                    self.assertEqual(marked, expected.get(page) == href)

    def test_preview_metadata_is_complete_and_stays_in_preview_namespace(self):
        for page, source in self.sources.items():
            with self.subTest(page=page):
                self.assertRegex(source, r'<meta name="description" content="[^"]+">')
                self.assertRegex(source, r'<meta property="og:title" content="[^"]+">')
                canonical = re.search(r'<link rel="canonical" href="([^"]+)"', source)
                self.assertIsNotNone(canonical)
                expected = "https://donfelohke.github.io/preview/" if page == "index.html" else f"https://donfelohke.github.io/preview/{page}"
                self.assertEqual(canonical.group(1), expected)

    def test_all_local_links_and_assets_resolve_inside_preview(self):
        for page, parser in self.parsers.items():
            for raw in parser.hrefs + parser.srcs:
                parsed = urlsplit(raw)
                if parsed.scheme or parsed.netloc or raw.startswith("#"):
                    continue
                path = parsed.path
                if not path:
                    continue
                target = (PREVIEW / path).resolve()
                with self.subTest(page=page, target=raw):
                    self.assertTrue(target.is_relative_to(PREVIEW.resolve()),
                                    "Local paths must not escape preview/.")
                    self.assertTrue(target.exists(), "Broken preview link or asset.")

    def test_in_page_fragments_resolve(self):
        for page, parser in self.parsers.items():
            ids = set(parser.ids)
            for href in parser.hrefs:
                if href.startswith("#") and len(href) > 1:
                    with self.subTest(page=page, href=href):
                        self.assertIn(href[1:], ids)

    def test_every_page_loads_the_shared_local_stylesheet_and_script(self):
        for page, source in self.sources.items():
            with self.subTest(page=page):
                self.assertIn('href="assets/site.css"', source)
                self.assertIn('src="assets/site.js"', source)
        self.assertTrue((PREVIEW / "assets/site.css").is_file())
        self.assertTrue((PREVIEW / "assets/site.js").is_file())

    def test_institutional_and_commercial_boundaries_remain_explicit(self):
        all_pages = "\n".join(self.sources.values())
        for repo in (
            "Black-Afrika", "WARENA-Digital", "GENJE-Digital-Natives",
            "IKAI-Reflective-Computing", "NAKEBUSEN-The-Black-Pearl",
        ):
            self.assertIn(repo, all_pages)
        self.assertIn("Only NAKEBUSEN transacts", all_pages)
        self.assertIn("Grace = NAKEBUSEN", (PREVIEW / "MIGRATION-MAP.md").read_text(encoding="utf-8"))
        self.assertIn("3511456", self.sources["nakebusen.html"])
        self.assertIn("FELIX LWOVA", self.sources["nakebusen.html"])
        self.assertIn("Payment does not confirm", self.sources["nakebusen.html"])


    def test_keyboard_and_assistive_technology_contracts(self):
        css = (PREVIEW / "assets/site.css").read_text(encoding="utf-8")
        js = (PREVIEW / "assets/site.js").read_text(encoding="utf-8")
        self.assertIn(":focus-visible", css)
        self.assertIn("prefers-reduced-motion:reduce", css)
        self.assertIn("forced-colors:active", css)
        self.assertIn("overflow-x:auto", css)
        self.assertIn("keyboard reachable", js)
        for page, source in self.sources.items():
            with self.subTest(page=page):
                self.assertIn('<main id="main">', source)
                self.assertIn('<a class="skip" href="#main">', source)
                self.assertIn('<nav class="nav" aria-label="Primary navigation">', source)
                self.assertIn('<nav class="dock" aria-label="Quick navigation">', source)
                self.assertIn('href="tel:+254719635415"', source)
                self.assertIn('<div class="language-status"', source)
                self.assertIn("SW · DRAFT", source)
                self.assertIn('<a class="powered" href="warena.html">', source)
                self.assertIn("POWERED BY", source)
                self.assertIn("<strong>WARENA</strong>", source)
                self.assertIn('<div class="identity">', source)
                self.assertIn("F3L0H", source)
                self.assertIn("@donfelohke", source)
                self.assertIn("#HisGenjeness", source)
                self.assertNotIn('class="menu"', source)
                self.assertIn('href="nakebusen.html"', source)
                self.assertIn("NAKEBUSEN</a>", source)
                self.assertIn('<html lang="en-KE">', source)

    def test_core_text_palette_meets_wcag_aa_normal_text_contrast(self):
        css = (PREVIEW / "assets/site.css").read_text(encoding="utf-8")
        variables = dict(re.findall(r'--(bg|ink|muted|pearl|earth):(#(?:[0-9a-fA-F]{6}))', css))
        self.assertEqual(set(variables), {"bg", "ink", "muted", "pearl", "earth"})
        def luminance(hex_color):
            channels = [int(hex_color[i:i+2], 16) / 255 for i in (1, 3, 5)]
            linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
            return sum(c * w for c, w in zip(linear, (0.2126, 0.7152, 0.0722)))
        background = luminance(variables["bg"])
        for name in ("ink", "muted", "pearl", "earth"):
            foreground = luminance(variables[name])
            lighter, darker = max(foreground, background), min(foreground, background)
            ratio = (lighter + 0.05) / (darker + 0.05)
            with self.subTest(color=name, contrast=ratio):
                self.assertGreaterEqual(ratio, 4.5)

    def test_structured_data_is_valid_and_commercial_schema_is_scoped(self):
        import json
        index = self.sources["index.html"]
        nakebusen = (PREVIEW / "nakebusen.html").read_text(encoding="utf-8")
        website_json = re.search(r'<script type="application/ld\+json">(.*?)</script>', index, re.S)
        salon_json = re.search(r'<script type="application/ld\+json">(.*?)</script>', nakebusen, re.S)
        self.assertIsNotNone(website_json)
        self.assertIsNotNone(salon_json)
        website_data = json.loads(website_json.group(1))
        salon_data = json.loads(salon_json.group(1))
        self.assertEqual(website_data["@type"], "WebSite")
        self.assertEqual(website_data["url"], "https://donfelohke.github.io/preview/")
        self.assertEqual(salon_data["@type"], "HairSalon")
        self.assertEqual(salon_data["telephone"], "+254719635415")
        self.assertEqual(salon_data["email"], "mela9ine@proton.me")
        self.assertEqual([offer["price"] for offer in salon_data["hasOfferCatalog"]["itemListElement"]], ["700", "1500", "3500"])
        self.assertTrue(all(offer["priceCurrency"] == "KES" for offer in salon_data["hasOfferCatalog"]["itemListElement"]))
        for page in ("ecosystem.html", "about.html", "work.html", "research.html",
                     "contact.html", "black-afrika.html", "warena.html", "genje.html", "ikai.html"):
            with self.subTest(page=page):
                self.assertNotIn('"@type": "HairSalon"', self.sources[page])

    def test_business_details_match_verified_live_site_record(self):
        nakebusen = (PREVIEW / "nakebusen.html").read_text(encoding="utf-8")
        contact = self.sources["contact.html"]
        self.assertIn("+254719635415", nakebusen)
        self.assertIn("mela9ine@proton.me", contact)
        self.assertIn("3511456", nakebusen)
        self.assertIn("FELIX LWOVA", nakebusen)
        self.assertIn("KES 700", nakebusen)
        self.assertIn("KES 1,500", nakebusen)
        self.assertIn("KES 3,500", nakebusen)
        self.assertIn("Malel", nakebusen)
        self.assertIn("iPBc4XQnNwXvuC2w8", nakebusen)
        self.assertIn("not been independently verified", nakebusen)


    def test_legacy_routes_and_candidate_root_sitemap_are_preserved(self):
        migration = (PREVIEW / "MIGRATION-MAP.md").read_text(encoding="utf-8")
        sitemap = (PREVIEW / "sitemap-root-migration.xml").read_text(encoding="utf-8")
        for route in ("/", "/about.html", "/nakebusen.html", "/practices.html",
                      "/work.html", "/research.html", "/visit.html"):
            with self.subTest(route=route):
                self.assertIn(route if route == "/" else route.lstrip("/"), migration)
                self.assertIn(f"https://donfelohke.github.io{route}", sitemap)
        self.assertIn("ecosystem.html", migration)
        self.assertIn("Do not publish it while the preview is under", migration)
        self.assertNotIn("/preview/", sitemap)
        self.assertEqual(sitemap.count("<url>"), 13)

    def test_legacy_compatibility_pages_have_real_content(self):
        practices = self.sources["practices.html"]
        visit = self.sources["visit.html"]
        self.assertIn("Five institutions.", practices)
        self.assertIn("Only NAKEBUSEN transacts", practices)
        self.assertIn("legacy URL", practices)
        self.assertIn("not a sixth institution", practices)
        self.assertIn("Malel", visit)
        self.assertIn("iPBc4XQnNwXvuC2w8", visit)
        self.assertIn("+254719635415", visit)

    def test_all_translation_drafts_track_current_source_and_shared_header(self):
        register_path = ROOT / "translations" / "route-register.csv"
        with register_path.open(encoding="utf-8", newline="") as handle:
            routes = list(csv.DictReader(handle))
        self.assertEqual(len(routes), 13)
        shared_keys = {
            "nav.nakebusen", "header.call", "header.brand.name",
            "header.brand.descriptor", "header.language.current",
            "header.language.pending", "header.language.accessible",
            "header.powered.label", "header.powered.name",
            "header.identity.name", "header.identity.handle",
            "header.identity.tag", "header.call.accessible",
            "accessibility.headerTools", "meta.title", "meta.description",
            "meta.ogTitle", "meta.ogDescription", "meta.twitterTitle",
            "meta.twitterDescription",
        }
        for route in routes:
            with self.subTest(route=route["route"]):
                source_path = ROOT / route["source_file"]
                translation_path = ROOT / route["translation_file"]
                raw = source_path.read_bytes()
                git_blob = hashlib.sha1(
                    f"blob {len(raw)}\0".encode("utf-8") + raw
                ).hexdigest()
                self.assertEqual(route["status"], "DRAFT")
                self.assertEqual(route["source_revision"], git_blob)
                data = json.loads(translation_path.read_text(encoding="utf-8"))
                self.assertEqual(data["_meta"]["status"], "DRAFT")
                self.assertEqual(data["_meta"]["source_revision"], git_blob)
                self.assertTrue(shared_keys.issubset(data.keys()))
                self.assertLessEqual(len(data["meta.title"]), 60)
                self.assertLessEqual(len(data["meta.description"]), 155)
                self.assertNotIn("nav.menu", data)
                self.assertEqual(data["_meta"]["parity_audit"], "IN_PROGRESS")
                self.assertEqual(data["_meta"]["editor"], "PENDING_FLUENT_KISWAHILI_REVIEW")
                self.assertEqual(data["_meta"]["owner_signoff"], "PENDING")

    def test_translation_glossary_preserves_locked_feloh_canon(self):
        glossary_path = ROOT / "translations" / "glossary.en-sw.csv"
        with glossary_path.open(encoding="utf-8", newline="") as handle:
            terms = list(csv.DictReader(handle))
        self.assertGreaterEqual(len(terms), 40)
        names = [row["term_en"] for row in terms]
        self.assertEqual(len(names), len(set(names)), "Glossary terms must be unique.")
        by_name = {row["term_en"]: row for row in terms}
        locked = {
            "FELOH": "LOCKED_PROPER_NAME",
            "F3L0H": "LOCKED_PROPER_NAME",
            "NAKEBUSEN": "LOCKED_PROPER_NAME",
            "WARENA": "LOCKED_PROPER_NAME",
            "GENJE": "LOCKED_PROPER_NAME",
            "GENJEness": "LOCKED_COINED_TERM",
            "IKAI": "LOCKED_PROPER_NAME",
            "Black-Afrika": "LOCKED_PROPER_NAME",
            "Gallery": "LOCKED_PROPER_NAME",
            "Retouch & Styling": "LOCKED_SERVICE_LABEL",
            "Sisterlocs Retie": "LOCKED_SERVICE_LABEL",
            "Artificial Locs Installation": "LOCKED_SERVICE_LABEL",
            "Buy Goods": "LOCKED_PAYMENT_LABEL",
            "Till": "LOCKED_PAYMENT_LABEL",
            "FELIX LWOVA": "LOCKED_PAYMENT_DETAIL",
            "Eldoret": "LOCKED_PLACE_NAME",
            "Lodwar": "LOCKED_PLACE_NAME",
        }
        for term, status in locked.items():
            with self.subTest(term=term):
                self.assertIn(term, by_name)
                self.assertEqual(by_name[term]["status"], status)
        self.assertEqual(by_name["WARENA"]["term_sw_candidate"], "WARENA")
        self.assertIn("do not use in customer-facing copy", by_name["Buy Goods"]["usage_rule"].lower())
        self.assertNotIn("Warna", names)
        self.assertEqual(by_name["Only NAKEBUSEN transacts"]["status"], "DRAFT_REVIEW_REQUIRED")
        self.assertIn("high-risk", by_name["Only NAKEBUSEN transacts"]["usage_rule"].lower())

    def test_homepage_has_two_clear_conversion_paths_and_keeps_portfolio_visible(self):
        home = self.sources["index.html"]
        self.assertIn("I preserve what matters.", home)
        self.assertIn("Explore FELOH work", home)
        self.assertIn("NAKEBUSEN · Services &amp; prices", home)
        self.assertIn('class="commercial-quickpath"', home)
        self.assertIn("Retouch &amp; Styling", home)
        self.assertIn("KES 700", home)
        self.assertIn("Sisterlocs Retie", home)
        self.assertIn("KES 1,500", home)
        self.assertIn("Artificial Locs Installation", home)
        self.assertIn("KES 3,500", home)
        self.assertLess(home.index('class="commercial-quickpath"'), home.index('class="section proof-section"'))
        self.assertLess(home.index('class="section proof-section"'), home.index('class="institution-list"'))
        for institution in ("Black-Afrika", "WARENA-Digital", "GENJE-Digital-Natives",
                            "IKAI-Reflective-Computing", "NAKEBUSEN"):
            with self.subTest(institution=institution):
                self.assertIn(institution, home)

    def test_about_distinguishes_f3l0h_authorship_from_feloh_identity(self):
        page = self.sources["about.html"]
        self.assertIn("I am F3L0H.", page)
        self.assertIn("I author FELOH.", page)
        self.assertNotIn("I am FELOH.", page)
        dictionary = json.loads((ROOT / "translations" / "sw" / "about.json").read_text(encoding="utf-8"))
        self.assertEqual(dictionary["unit.about-0025"], "Mimi ni F3L0H.")
        self.assertEqual(dictionary["unit.about-0026"], "Mimi ndiye mwandishi wa FELOH.")

    def test_nakebusen_service_prices_and_booking_sequence_are_explicit(self):
        page = self.sources["nakebusen.html"]
        for detail in ("Retouch &amp; Styling", "KES 700", "Sisterlocs Retie",
                       "KES 1,500", "Artificial Locs Installation", "KES 3,500",
                       "Three steps. No assumed booking.", "preferred day or time",
                       "An enquiry is not an appointment.", "Payment alone does not confirm a booking.",
                       "3511456", "FELIX LWOVA", "Never share your PIN"):
            with self.subTest(detail=detail):
                self.assertIn(detail, page)
        self.assertGreaterEqual(page.count("wa.me/254719635415?text="), 5)
        self.assertNotIn("Buy Goods", page)
        self.assertIn("M-PESA Till payment option", page)
        dictionary = json.loads((ROOT / "translations" / "sw" / "nakebusen.json").read_text(encoding="utf-8"))
        self.assertNotIn("Buy Goods", dictionary["payment.before"])
        self.assertNotIn("Buy Goods", dictionary["unit.nakebusen-0059"])
        self.assertNotIn("Independent-work support", page)
        self.assertNotIn("unrelated contributions", page)
        self.assertIn("Independent-work correspondence is non-financial", page)
        self.assertIn("has no payment route", page)
        self.assertNotIn("Msaada wa kazi huru", dictionary["payment.confirm"])
        self.assertIn("hayana njia ya malipo", dictionary["payment.confirm"])

    def test_visit_page_routes_to_services_and_marks_parent_navigation_active(self):
        page = self.sources["visit.html"]
        self.assertIn('href="nakebusen.html">Services &amp; prices', page)
        self.assertIn('<a href="nakebusen.html" aria-current="page">NAKEBUSEN</a>', page)
        self.assertIn("An enquiry is not a booking.", page)

    def test_all_routes_keep_metadata_and_single_primary_heading_with_valid_lengths(self):
        for page, source in self.sources.items():
            with self.subTest(page=page):
                title = re.search(r"<title>(.*?)</title>", source, re.S).group(1)
                description = re.search(r'<meta name="description" content="([^"]*)"', source).group(1)
                self.assertLessEqual(len(title), 60)
                self.assertLessEqual(len(description), 155)
                self.assertEqual(len(re.findall(r"<h1\b", source)), 1)
                nav = re.search(r'<nav class="nav"[^>]*>(.*?)</nav>', source, re.S).group(1)
                self.assertEqual(len(re.findall(r'\baria-current="(?:page|location)"', nav)), 1)

    def test_source_inventory_is_route_complete_and_revision_pinned(self):
        inventory_path = ROOT / "translations" / "source-inventory.csv"
        with inventory_path.open(encoding="utf-8", newline="") as handle:
            units = list(csv.DictReader(handle))
        with (ROOT / "translations" / "route-register.csv").open(
                encoding="utf-8", newline="") as handle:
            routes = list(csv.DictReader(handle))

        self.assertEqual(len(units), 988)
        status_counts = {}
        for unit in units:
            status_counts[unit["status"]] = status_counts.get(unit["status"], 0) + 1
        self.assertEqual(status_counts, {
            "MAPPED_DRAFT": 733,
            "LOCKED_TERM": 255,
        })
        self.assertFalse(
            [unit["unit_id"] for unit in units
             if unit["route"] == "home" and unit["status"] == "UNMAPPED"],
            "Homepage source inventory must have no unmapped units.",
        )
        self.assertEqual({row["route"] for row in units},
                         {row["route"] for row in routes})
        allowed_types = {
            "document_title", "meta_description", "og_title",
            "og_description", "twitter_title", "twitter_description",
            "visible_text", "accessible_name", "title_attribute",
        }
        allowed_statuses = {
            "UNMAPPED", "MAPPED_DRAFT", "LOCKED_TERM", "MISSING_TARGET",
            "EDITOR_REVIEW", "APPROVED", "OWNER_REVIEW",
        }
        for route in routes:
            route_units = [row for row in units if row["route"] == route["route"]]
            with self.subTest(route=route["route"]):
                self.assertGreater(len(route_units), 0)
                self.assertEqual({row["source_file"] for row in route_units},
                                 {route["source_file"]})
                self.assertEqual({row["source_revision"] for row in route_units},
                                 {route["source_revision"]})
                ids = [row["unit_id"] for row in route_units]
                self.assertEqual(len(ids), len(set(ids)))

        dictionaries = {}
        for route in routes:
            dictionary_path = ROOT / route["translation_file"]
            dictionaries[route["route"]] = json.loads(
                dictionary_path.read_text(encoding="utf-8")
            )
            self.assertEqual(dictionaries[route["route"]]["_meta"]["status"],
                             "DRAFT")

        for unit in units:
            with self.subTest(unit=unit["unit_id"]):
                self.assertIn(unit["source_type"], allowed_types)
                self.assertIn(unit["status"], allowed_statuses)
                self.assertTrue(unit["source_text"].strip())
                if unit["status"] == "UNMAPPED":
                    self.assertFalse(unit["target_key"])
                    self.assertFalse(unit["candidate_sw"])
                if unit["status"] == "MAPPED_DRAFT":
                    dictionary = dictionaries[unit["route"]]
                    self.assertIn(unit["target_key"], dictionary)
                    self.assertTrue(unit["candidate_sw"].strip())
                    self.assertEqual(unit["candidate_sw"],
                                     dictionary[unit["target_key"]])
                if unit["status"] == "LOCKED_TERM":
                    self.assertFalse(unit["target_key"])
                    self.assertFalse(unit["candidate_sw"])
                    self.assertTrue(unit["notes"].strip())
                if unit["status"] in {
                    "EDITOR_REVIEW", "APPROVED", "OWNER_REVIEW"
                }:
                    self.assertTrue(unit["target_key"])

    def test_preview_does_not_claim_a_translation_control_it_does_not_have(self):
        for page, source in self.sources.items():
            with self.subTest(page=page):
                self.assertNotRegex(source, r'<button[^>]*\bclass="[^"]*\blang\b')
                self.assertNotIn("data-sw=", source)


if __name__ == "__main__":
    unittest.main()
