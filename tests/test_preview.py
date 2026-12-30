#!/usr/bin/env python3
"""Release-gate contracts for the isolated FELOH flagship preview."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "preview"
PAGES = (
    "index.html", "ecosystem.html", "about.html", "work.html",
    "research.html", "contact.html", "black-afrika.html", "warena.html",
    "genje.html", "ikai.html", "nakebusen.html",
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
                self.assertEqual(len(parser.ids), len(set(parser.ids)),
                                 "IDs must be unique within each document.")
                self.assertEqual(parser.tags.get("img", 0), 0,
                                 "The public website is intentionally image-free.")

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
        self.assertIn("3511456", self.sources["nakebusen.html"])
        self.assertIn("FELIX LWOVA", self.sources["nakebusen.html"])
        self.assertIn("Payment does not confirm", self.sources["nakebusen.html"])

    def test_preview_does_not_claim_a_translation_control_it_does_not_have(self):
        for page, source in self.sources.items():
            with self.subTest(page=page):
                self.assertNotRegex(source, r'<button[^>]*\bclass="[^"]*\blang\b')
                self.assertNotIn("data-sw=", source)


if __name__ == "__main__":
    unittest.main()
