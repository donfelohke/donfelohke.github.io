#!/usr/bin/env python3
"""Dependency-free publication checks for the NAKEBUSEN-first static site."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")
FACTS = (ROOT / "docs/PUBLIC-FACTS-REGISTER.md").read_text(encoding="utf-8")
NAVIGATION = (ROOT / "docs/NAV-STRUCTURE.md").read_text(encoding="utf-8")
RELEASE = (ROOT / "docs/RELEASE-CHECKLIST.md").read_text(encoding="utf-8")
LINK_AUDIT = (ROOT / "research/NAKEBUSEN-LINKS-AND-NAVIGATION-AUDIT-2026-12-03.md").read_text(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.hrefs = []
        self.h1 = 0
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.hrefs.append(attrs["href"])
        if tag == "h1":
            self.h1 += 1
        if tag == "script":
            self.scripts += 1


class PublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = PageParser()
        cls.parser.feed(HTML)

    def test_single_static_bilingual_page(self):
        self.assertEqual(1, len(list(ROOT.glob("*.html"))))
        self.assertIn('<html lang="en">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertEqual(0, self.parser.scripts)
        self.assertNotRegex(HTML, r"(?is)<script\b")
        self.assertNotRegex(HTML, r"(?i)\son[a-z]+\s*=")
        self.assertIn('id="language-en"', HTML)
        self.assertIn('id="language-sw"', HTML)
        self.assertIn('lang="en"', HTML)
        self.assertIn('lang="sw"', HTML)
        self.assertIn('property="og:locale" content="en_KE"', HTML)
        self.assertIn('property="og:locale:alternate" content="sw_KE"', HTML)
        self.assertIn('name="author" content="Don Feloh · @donfelohke"', HTML)

    def test_public_identity_and_hierarchy(self):
        for phrase in (
            "NAKEBUSEN", "WARENA POWERED", "GRACE · GRIT · GLORY",
            "GENJE ZA WARENA", "BEAUTIFUL ROOTS. SOVEREIGN SYSTEMS.",
            "@donfelohke · #HisGenjeness", "LOCS · LINUX · LIVE", "NAKEBUSEN · LOCS · LODWAR, KENYA",
            "Your locs.", "Your way.", "Beautiful roots. Personal care.", "Considered loc care in Lodwar", "fixed KES prices", "Ready to care", "YOUR BEAUTY ° YOUR WAY.", "Locs are more than a hairstyle.",
            "Clear answers.", "Better conversations.", "GOOD TO KNOW",
        ):
            self.assertIn(phrase, HTML)
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))
        self.assertNotIn("IKAI", HTML)

    def test_only_three_loc_services_are_public(self):
        for phrase in ("Retouch &amp; Styling", "Sisterlocs Retie", "Artificial Locs Installation"):
            self.assertIn(phrase, HTML)
        self.assertEqual(3, HTML.count('class="service-card'))
        for hidden in ("braiding", "nails", "facial", "manicure", "pedicure", "beauty extras"):
            self.assertNotIn(hidden, HTML.lower())
        self.assertNotIn("service-footnotes", HTML)
        self.assertNotIn("footnote", HTML.lower())
        self.assertNotIn("A NOTE ON DISCOVERY", HTML)
        self.assertNotIn("possibility-section", HTML)

    def test_price_values_and_qualifications(self):
        for amount in ("KES 700", "KES 1,500", "KES 3,500"):
            self.assertIn(amount, HTML)
        self.assertNotRegex(HTML, r"KES\s*[0-9,]+\+")
        self.assertNotIn("starting price", HTML.lower())
        self.assertNotIn("huanzia", HTML.lower())
        self.assertIn("All three prices are fixed for their listed service scopes.", HTML)
        self.assertIn("The fixed prices are KES 700 for Retouch &amp; Styling", HTML)
        self.assertIn("Bei zisizobadilika ni KES 700 kwa Retouch &amp; Styling", HTML)

    def test_enquiry_and_booking_boundaries(self):
        for phrase in (
            "Start a WhatsApp enquiry", "Uliza kupitia WhatsApp",
            "An enquiry is not a booking.", "Kuulizia si kuweka miadi.",
            "before an appointment is confirmed.",
            "This page does not confirm a booking or payment.",
            "Pay only after the service and total amount have been agreed directly with NAKEBUSEN.",
        ):
            self.assertIn(phrase, HTML)
        self.assertIn("Start a WhatsApp enquiry", HTML)
        self.assertIn("https://wa.me/254719635415", HTML)
        self.assertIn('class="support-section support-terminal"', HTML)
        self.assertIn("support --voluntary", HTML)
        self.assertIn("Discuss voluntary support", HTML)
        self.assertIn('id="support"', HTML)
        self.assertIn("Ready to care", HTML)
        self.assertIn("Freedom is", HTML)
        self.assertIn("Locs are more than a hairstyle.", HTML)
        self.assertIn("separate from NAKEBUSEN service payments", HTML)
        self.assertIn('id="service-faq"', HTML)
        self.assertEqual(10, HTML.count("<details>"))
        self.assertIn("Identifiable client images require separate, explicit permission", HTML)
        self.assertIn("Loc-care home visits may be arranged within an agreed Lodwar service area", HTML)
        self.assertIn("Huduma za loc nyumbani zinaweza kupangwa ndani ya eneo la huduma lililokubaliwa Lodwar", HTML)
        self.assertIn("Prefer a call?", HTML)
        self.assertIn('rel="icon" type="image/svg+xml"', HTML)
        self.assertIn("tel:+254719635415", HTML)
        self.assertIn("+254 719 635 415", HTML)
        self.assertIn("mailto:mela9ine@proton.me", HTML)
        self.assertIn("footer-international-note", HTML)
        self.assertIn("Kenyan shillings (KES)", HTML)
        self.assertIn("Huduma zilizoorodheshwa zinapatikana Lodwar, Turkana County, Kenya", HTML)

    def test_secondary_practice_sections_are_bilingual_and_scoped(self):
        for phrase in (
            "WARENA develops and evaluates libre-first systems",
            "WARENA hutafiti na kutathmini mifumo ya kompyuta",
            "Sound. Code. Movement.",
            "Sauti. Msimbo. Mwendo.",
            "Explore the wider Beauty × Movement framework",
            "Chunguza mfumo mpana wa Beauty × Movement",
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn("IKAI", HTML)
        self.assertIn("GENJE ZA WARENA", HTML)

    def test_location_and_payment_safeguards(self):
        for phrase in (
            "Lodwar", "Turkana County",
            "Contact NAKEBUSEN directly to confirm the agreed arrival point",
            "no verified shop entrance or map destination is currently published",
            "3511456", "FELIX LWOVA", "Never share your M-PESA PIN",
            "separate from NAKEBUSEN service payments",
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn("QE9MTjQAUSx4DXGe6", HTML)
        self.assertNotIn("F743%2BR35", HTML)
        self.assertNotIn("maps.app.goo.gl/wAYL1wGaq2jzgAtz7", HTML)
        self.assertNotIn("F753+3C", HTML)

    def test_navigation_fragments_are_valid(self):
        ids = self.parser.ids
        self.assertEqual(len(ids), len(set(ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], ids, f"Unresolved fragment: {href}")

    def test_responsive_accessible_static_design(self):
        for phrase in (
            "prefers-reduced-motion:reduce", "prefers-reduced-transparency:reduce",
            "focus-visible", "min-height:44px", "@media(max-width:760px)",
            "Rooted Glass · Editorial Terminal refinement",
            "NAKEBUSEN 2.1 · Customer decision support",
            "faq-list summary", "faq-cta", "topbar-nav", ".process-grid", ".final-enquiry",
            "footer-grid", "footer-social-links", "@media(min-width:761px)",
            ".hero-hook", ".hero-sinker", ".footer-international-note",
        ):
            self.assertIn(phrase, CSS)
        self.assertNotIn("fonts.googleapis.com", CSS)
        self.assertNotIn("@import", CSS)
        self.assertNotIn("googletagmanager", CSS.lower())
        self.assertFalse((ROOT / "package.json").exists())
        self.assertEqual(1, len(re.findall(r"(?m)^:root\s*\{", CSS)))
        for token in (
            "--bg:#080B09", "--forest:#174A34", "--forest-2:#0C2B1D",
            "--clay:#E7A17E", "--ochre:#E9C66E", "--action:#E9BE58",
        ):
            self.assertIn(token, CSS)

    def test_brand_journey_and_navigation_order(self):
        required = (
            '<h1><span class="lang-en" lang="en">Your locs.',
            'id="services"', 'id="approach"', 'id="process"',
            'id="service-faq"', 'id="visit"', 'id="enquire"',
            'id="code"', 'id="don-feloh"', 'id="genje"',
        )
        for phrase in required:
            self.assertIn(phrase, HTML)
        positions = [
            HTML.index('<section class="hero'),
            HTML.index('<section class="section locs-section"'),
            HTML.index('<section class="brand-story'),
            HTML.index('<section class="section process-section"'),
            HTML.index('<section class="section faq-section"'),
            HTML.index('<section class="section connect-section"'),
            HTML.index('<section class="section final-enquiry"'),
            HTML.index('<section class="section digital-section"'),
            HTML.index('<section class="section author-section"'),
            HTML.index('<section class="section corpus-section"'),
        ]
        self.assertEqual(sorted(positions), positions)
        self.assertIn('href="#process"', HTML)
        self.assertIn('href="#visit"', HTML)
        self.assertIn('href="#enquire"', HTML)
        self.assertNotIn('href="#code">', HTML[:HTML.index('<main')])
        self.assertNotIn('href="#genje">', HTML[:HTML.index('<main')])

    def test_artificial_locs_package_is_exact_and_bilingual(self):
        for phrase in (
            "finished mid-back length",
            "Required installation materials and installation labour are included",
            "Longer lengths, non-standard specifications or additional work",
            "urefu wa mwisho hadi mgongoni katikati",
            "Vifaa vinavyohitajika kwa uwekaji pamoja na kazi ya uwekaji vimejumuishwa",
            "The fixed KES 3,500 package covers a finished mid-back length",
            "Kifurushi kisichobadilika cha KES 3,500",
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn("preferred length and style", HTML)
        self.assertNotIn("preferred style%2C%20materials", HTML)

    def test_primary_navigation_is_customer_first(self):
        for phrase in ("SERVICES", "HOW IT WORKS", "VISIT", "ENQUIRE", "PROCESS"):
            self.assertIn(phrase, HTML)
        self.assertNotIn('<a href="#code"><span class="lang-en" lang="en">WARENA', HTML)
        self.assertNotIn('<a href="#genje"><span class="lang-en" lang="en">GENJE', HTML)

    def test_navigation_documentation_and_fact_register_are_well_formed(self):
        for document in (FACTS, NAVIGATION, RELEASE, LINK_AUDIT):
            self.assertNotIn("\\n", document, "Literal backslash-n sequence found in documentation")
        fact_ids = re.findall(r"(?m)^\| PF-(\d{3}) \|", FACTS)
        self.assertEqual(len(fact_ids), len(set(fact_ids)))
        self.assertEqual(list(range(1, len(fact_ids) + 1)), [int(value) for value in fact_ids])
        self.assertIn("PF-024 | Artificial Locs Installation KES 3,500", FACTS)
        self.assertIn("PF-040 is a founder-approved naming decision", FACTS)
        for anchor in ("#services", "#process", "#visit", "#enquire"):
            self.assertIn(anchor, NAVIGATION)
        for gate in ("HOOK → LINE → SINKER", "KES 3,500 mid-back package", "Screen-reader landmarks and heading hierarchy."):
            self.assertIn(gate, RELEASE)

    def test_public_page_contains_no_unapproved_service_claims(self):
        self.assertNotIn("shaving", HTML.lower())
        self.assertNotIn("facial", HTML.lower())
        self.assertNotIn("nail", HTML.lower())
        self.assertNotIn("braid", HTML.lower())
        self.assertIn("GNU/Linux", HTML)
        self.assertIn("GENJE ZA WARENA", HTML)


if __name__ == "__main__":
    unittest.main(verbosity=2)
