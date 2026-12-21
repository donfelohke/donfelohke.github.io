#!/usr/bin/env python3
"""Dependency-free regression checks for the NAKEBUSEN — The Black Pearl homepage."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.hrefs = []
        self.tags = []
        self.buttons = []
        self.h1 = 0
        self.scripts = 0
        self.forms = 0
        self.media = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append(tag)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.hrefs.append(attrs["href"])
        if tag == "button":
            self.buttons.append(attrs)
        self.h1 += tag == "h1"
        self.scripts += tag == "script"
        self.forms += tag == "form"
        self.media += tag in ("img", "picture", "video", "canvas")


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = PageParser()
        cls.parser.feed(HTML)

    def test_semantic_static_document_and_fragment_integrity(self):
        self.assertIn('<html lang="en">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertEqual(0, self.parser.scripts)
        self.assertEqual(0, self.parser.forms)
        self.assertEqual(0, self.parser.media)
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], self.parser.ids, href)

    def test_identity_masthead_and_literal_call_button(self):
        for phrase in ("NAKEBUSEN", "The Black Pearl", "F3L0H",
                       "#HisGenjeness", "Powered by WARENA",
                       "Beautiful Roots.", "Considered Loc Care."):
            self.assertIn(phrase, HTML)
        self.assertIn('<header class="mast"', HTML)
        self.assertIn('<button class="call" id="call-nakebusen" type="button"', HTML)
        self.assertIn("onclick=\"window.location.href='tel:+254719635415'\"", HTML)
        self.assertNotRegex(HTML, r'<a[^>]+class="call"')
        self.assertEqual(1, sum(1 for button in self.parser.buttons
                                if button.get("id") == "call-nakebusen"))

    def test_services_and_fixed_prices(self):
        for phrase in ("Retouch &amp; Styling", "Sisterlocs Retie",
                       "Artificial Locs Installation", "KES 700",
                       "KES 1,500", "KES 3,500", "Mid-back length",
                       "required materials included"):
            self.assertIn(phrase, HTML)
        self.assertNotRegex(HTML, r"(?i)KES\s*[0-9,]+\+")
        self.assertNotIn("starting at", HTML.lower())

    def test_contact_location_and_human_booking_safeguards(self):
        for phrase in ("Eldoret Town", "Uasin Gishu County, Kenya",
                       "Beside King's Square", "Kisumu Road",
                       "Request the exact entrance", "Lodwar is where NAKEBUSEN, in honour, begins",
                       "mela9ine@proton.me", "tel:+254719635415",
                       "wa.me/254719635415", "A person confirms your appointment",
                       "does not reserve a time"):
            self.assertIn(phrase, HTML)
        self.assertNotIn("lodwar branch", HTML.lower())

    def test_manual_payment_safeguards(self):
        for phrase in ("Buy Goods Till", "3511456", "FELIX LWOVA",
                       "agreeing the service and exact total",
                       "Verify the merchant and amount",
                       "Never share your PIN or one-time code",
                       "Payment does not confirm an appointment"):
            self.assertIn(phrase, HTML)

    def test_dock_and_footer_complement_the_masthead(self):
        self.assertIn('<nav class="dock" aria-label="Quick navigation">', HTML)
        self.assertIn('<nav class="footnav" aria-label="Footer">', HTML)
        self.assertIn('<footer>', HTML)
        self.assertIn('href="#services"', HTML)
        self.assertIn('href="#visit"', HTML)
        self.assertIn('href="#about"', HTML)
        dock = HTML.split('<nav class="dock"', 1)[1].split("</nav>", 1)[0]
        self.assertNotIn("tel:", dock)

    def test_accessibility_responsive_and_reduced_motion(self):
        for phrase in ("focus-visible", "prefers-reduced-motion:no-preference",
                       "min-height:44px", "Skip to content",
                       "aria-label=\"Site identity and primary actions\"",
                       "aria-label=\"Quick navigation\"", "@media(min-width:48rem)",
                       "@media(max-width:30rem)", "@media print"):
            self.assertIn(phrase, HTML)
        self.assertIn('name="viewport"', HTML)

    def test_no_false_repository_ownership_or_remote_runtime(self):
        for phrase in ("github.com/donfelohke/dwl-guile",
                       "github.com/donfelohke/home-service-dwl-guile",
                       "fonts.googleapis.com", "googletagmanager",
                       "google-analytics", "cdn.jsdelivr.net", "unpkg.com"):
            self.assertNotIn(phrase, HTML.lower())
        self.assertNotIn("<script", HTML.lower())
        self.assertNotIn("ten-repository", HTML.lower())


if __name__ == "__main__":
    unittest.main(verbosity=2)
