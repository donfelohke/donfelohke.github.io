#!/usr/bin/env python3
"""Dependency-free regression checks for the NAKEBUSEN static homepage."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs = [], []
        self.h1 = self.scripts = self.forms = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.hrefs.append(attrs["href"])
        self.h1 += tag == "h1"
        self.scripts += tag == "script"
        self.forms += tag == "form"


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = PageParser()
        cls.parser.feed(HTML)

    def test_semantic_static_bilingual_document(self):
        self.assertIn('<html lang="en">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertEqual(0, self.parser.scripts)
        self.assertEqual(0, self.parser.forms)
        self.assertIn('id="language-en"', HTML)
        self.assertIn('id="language-sw"', HTML)
        self.assertIn('lang="sw"', HTML)
        self.assertIn('class="skip-link"', HTML)
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))

    def test_customer_navigation_and_fragments(self):
        for anchor in ("services", "approach", "process", "payments", "visit"):
            self.assertIn(f'href="#{anchor}"', HTML)
            self.assertIn(anchor, self.parser.ids)
        self.assertIn("enquire", self.parser.ids)
        self.assertIn("https://wa.me/254719635415", HTML)
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], self.parser.ids, href)

    def test_three_fixed_price_services_and_scope(self):
        for phrase in ("Retouch &amp; Styling", "Sisterlocs Retie", "Artificial Locs Installation"):
            self.assertIn(phrase, HTML)
        for price in ("KES <strong>700</strong>", "KES <strong>1,500</strong>", "KES <strong>3,500</strong>"):
            self.assertIn(price, HTML)
        self.assertEqual(3, HTML.count('<article class="service-row">'))
        self.assertIn("finished mid-back length", HTML)
        self.assertIn("Required installation materials are included", HTML)
        self.assertIn("Longer lengths", HTML)
        self.assertNotRegex(HTML, r"(?i)KES\s*[0-9,]+\+")
        self.assertNotIn("starting at", HTML.lower())

    def test_payment_integrity_and_separation(self):
        for phrase in ("3511456", "FELIX LWOVA", "Never share your PIN", "one-time code",
                       "Payment does not book or confirm an appointment",
                       "An enquiry is not a booking"):
            self.assertIn(phrase, HTML)
        self.assertIn("Lipa na M-PESA", HTML)
        self.assertIn("verify", HTML.lower())
        self.assertIn("Voluntary support is separate from NAKEBUSEN service payments", HTML)
        self.assertIn("The service-payment Till is not a support route", HTML)
        self.assertNotIn("Paybill:", HTML)

    def test_eldoret_location_and_contact_facts(self):
        for phrase in ("Beside King's Square", "Kisumu Road", "Eldoret Town",
                       "Uasin Gishu County", "exact entrance", "+254 719 635 415",
                       "mela9ine@proton.me", "wAYL1wGaq2jzgAtz7"):
            self.assertIn(phrase, HTML)
        self.assertIn("Kanamkemer, Lodwar", HTML)
        self.assertIn("sole current operating base", HTML.lower())

    def test_customer_journey_and_booking_boundary(self):
        for phrase in ("Discover", "Enquire", "Agree", "Care",
                       "An enquiry is not a booking",
                       "availability", "approved before proceeding"):
            self.assertIn(phrase, HTML)

    def test_faq_covers_real_customer_questions(self):
        for phrase in ("Are the published prices fixed?",
                       "What is included in Artificial Locs Installation?",
                       "Is washing, detox or repair included?",
                       "Does a WhatsApp enquiry confirm an appointment?",
                       "Can I send a photo of my locs?",
                       "Are home visits a published service?"):
            self.assertIn(phrase, HTML)
        self.assertIn("Identifiable client images require separate, explicit permission before publication", HTML)
        self.assertIn("Home visits are not an approved public service", HTML)

    def test_founder_and_three_pillar_identity_are_preserved(self):
        for phrase in ("Don Feloh", "Founder · CTO · Loctician · Creative Technologist",
                       "NAKEBUSEN · WARENA POWERED", "GRACE", "GRIT", "GLORY",
                       "GENJE ZA WARENA", "@donfelohke", "#HisGenjeness",
                       "Only NAKEBUSEN transacts", "WARENA is a separate technology practice"):
            self.assertIn(phrase, HTML)
        self.assertIn("https://github.com/donfelohke/Genje", HTML)
        self.assertNotIn("IKAI", HTML)

    def test_no_fabricated_portfolio_or_unsupported_promises(self):
        for phrase in ("No portfolio imagery", "no fabricated", "guaranteed results"):
            self.assertNotIn(phrase.lower(), HTML.lower())
        for phrase in ("Opening hours", "certified loctician", "100% guaranteed", "same-day appointments"):
            self.assertNotIn(phrase.lower(), HTML.lower())

    def test_design_accessibility_and_mobile_reflow(self):
        for phrase in ("focus-visible", "min-width:2.75rem", "min-height:2.75rem",
                       "prefers-reduced-motion:reduce", "prefers-reduced-transparency:reduce",
                       "forced-colors:active", "backdrop-filter:blur", "@media(max-width:420px)",
                       "@media(max-width:720px)"):
            self.assertIn(phrase, CSS)
        self.assertIn('name="viewport"', HTML)
        self.assertIn("overflow-x:auto", CSS)

    def test_no_remote_runtime_dependencies(self):
        combined = (HTML + CSS).lower()
        for phrase in ("fonts.googleapis.com", "fonts.gstatic.com", "@import",
                       "googletagmanager", "google-analytics", "cdn.jsdelivr.net",
                       "unpkg.com", "<script"):
            self.assertNotIn(phrase.lower(), combined)

    def test_metadata_and_local_business_accuracy(self):
        for phrase in ('rel="canonical"', 'property="og:locale"', 'content="en_KE"',
                       'content="sw_KE"', "Considered Loc Care", "Eldoret"):
            self.assertIn(phrase, HTML)
        self.assertNotIn("Opening hours:", HTML)
        self.assertNotIn("verified entrance", HTML.lower())

    def test_colour_contrast_tokens(self):
        def luminance(value):
            channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            channels = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in channels]
            return sum(v * weight for v, weight in zip(channels, (0.2126, 0.7152, 0.0722)))

        def contrast(foreground, background):
            high, low = sorted((luminance(foreground), luminance(background)), reverse=True)
            return (high + 0.05) / (low + 0.05)

        self.assertGreaterEqual(contrast("#172019", "#849181"), 4.5)
        self.assertGreaterEqual(contrast("#202421", "#849181"), 4.5)
        self.assertGreaterEqual(contrast("#8F4D37", "#F0EBDD"), 4.5)
        self.assertGreaterEqual(contrast("#F0EBDD", "#202421"), 4.5)

    def test_single_source_css_and_no_duplicate_test_methods(self):
        self.assertEqual(1, len(re.findall(r"(?m)^:root\s*\{", CSS)))
        names = re.findall(r"(?m)^    def (test_[A-Za-z0-9_]+)", Path(__file__).read_text())
        self.assertEqual(len(names), len(set(names)))


if __name__ == "__main__":
    unittest.main(verbosity=2)
