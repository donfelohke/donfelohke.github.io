#!/usr/bin/env python3
"""Dependency-free regression checks for the NAKEBUSEN loc-care static site."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")
FACTS = (ROOT / "docs/PUBLIC-FACTS-REGISTER.md").read_text(encoding="utf-8")
CATALOGUE = (ROOT / "docs/SERVICE-CATALOG.md").read_text(encoding="utf-8")
COPY = (ROOT / "docs/WEBCOPY.md").read_text(encoding="utf-8")
NAVIGATION = (ROOT / "docs/NAV-STRUCTURE.md").read_text(encoding="utf-8")
RELEASE = (ROOT / "docs/RELEASE-CHECKLIST.md").read_text(encoding="utf-8")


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
        self.assertIn("Beautiful roots.", HTML)
        self.assertIn("Considered loc care, rooted in skill, individuality and respect.", HTML)

    def test_current_brand_hierarchy(self):
        for phrase in (
            "NAKEBUSEN", "NAKEBUSEN · LOCS · ELDORET, KENYA",
            "Beautiful roots.", "Considered loc care, rooted in skill, individuality and respect.",
            "WARENA POWERED", "GRACE · GRIT · GLORY",
            "GENJE ZA WARENA", "@donfelohke · #HisGenjeness",
            "DIGNITY · CRAFT · CLARITY · CONSISTENCY · INTEGRITY",
            "THE BLACK PEARL", "#THEBLACKPEARL",
            "Black excellence, expressed through", "ROOTED IN LODWAR · OPERATING IN ELDORET",
        ):
            self.assertIn(phrase, HTML)
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))
        self.assertNotIn("IKAI", HTML)
        self.assertNotIn("Your Beauty", HTML)
        self.assertNotIn("Beautiful Roots. Sovereign Systems.", HTML)

    def test_black_pearl_is_nakebusen_editorial_signature(self):
        for phrase in (
            "THE BLACK PEARL", "#THEBLACKPEARL",
            "NAKEBUSEN's editorial signature",
            "not a separate service", "Black excellence",
            "natural expression", "self-definition",
        ):
            self.assertIn(phrase, HTML)
        self.assertIn('class="brand-sub">THE BLACK PEARL</span>', HTML)
        self.assertIn('class="brand-name">NAKEBUSEN</span>', HTML)
        self.assertIn("Beautiful roots.", HTML)
        self.assertIn("Considered loc care, rooted in skill, individuality and respect.", HTML)

    def test_three_public_loc_services_only(self):
        for phrase in ("Retouch &amp; Styling", "Sisterlocs Retie", "Artificial Locs Installation"):
            self.assertIn(phrase, HTML)
        self.assertEqual(3, HTML.count('class="service-card'))
        service_start = HTML.index('<section class="section locs-section" id="services">')
        service_end = HTML.index('<section class="brand-story', service_start)
        service_block = HTML[service_start:service_end].lower()
        for private in ("braiding", "nail care", "facial", "shaving"):
            self.assertNotIn(private, service_block)
        self.assertNotIn("digital-section", HTML)
        self.assertNotIn("GNU/Linux", HTML)
        self.assertNotIn("technology project", HTML.lower())

    def test_fixed_prices_and_scope_boundaries(self):
        for amount in ("KES 700", "KES 1,500", "KES 3,500"):
            self.assertIn(amount, HTML)
        self.assertNotRegex(HTML, r"KES\s*[0-9,]+\+")
        for stale in ("starting price", "starting at", "from KES", "kuanzia"):
            self.assertNotIn(stale, HTML.lower())
        self.assertIn("All three prices are fixed for their listed service scopes.", HTML)
        self.assertIn("required installation materials are included", HTML.lower())
        self.assertNotIn("installation labour are included", HTML)
        self.assertNotIn("wash, retouch", HTML.lower())
        self.assertNotIn("wash, crochet retie", HTML.lower())
        self.assertIn("Is washing, detox or repair included?", HTML)

    def test_four_stage_customer_journey(self):
        start = HTML.index('<ol class="process-grid">')
        end = HTML.index("</ol>", start)
        process = HTML[start:end]
        self.assertEqual(4, process.count("<li>"))
        for phrase in ("Discover.", "Enquire.", "Agree.", "Care."):
            self.assertIn(phrase, process)
        self.assertIn("FOUR CLEAR STAGES", HTML)
        self.assertIn("An enquiry is not a booking.", process)
        self.assertIn("availability, timing and the agreed price", process)
        self.assertIn("Extra work needs your approval.", process)

    def test_faq_and_customer_trust(self):
        self.assertEqual(16, HTML.count("<details>"))
        for phrase in (
            "Are the published prices final?",
            "What is included in Artificial Locs Installation?",
            "Is washing, detox or repair included?",
            "Does a WhatsApp enquiry confirm my appointment?",
            "Can I enquire about braiding or nail care?",
            "Are home visits a published service?",
            "Can I share a photo of my locs?",
            "Is Lodwar a current NAKEBUSEN branch?",
            "Picha iliyotumwa kwa ajili ya kuulizia si ruhusa ya kuichapisha.",
        ):
            self.assertIn(phrase, HTML)
        self.assertIn("Identifiable client images require separate, explicit permission", HTML)
        self.assertIn("Home visits are not an approved public service or standard offer.", HTML)
        self.assertNotIn("Available by arrangement", HTML)
        self.assertNotIn("wider Eldoret Town service area", HTML)

    def test_payment_safety_and_voluntary_support(self):
        for prohibited in ("3511456", "Paybill:"):
            self.assertNotIn(prohibited, HTML)
        self.assertLessEqual(HTML.count("FELIX LWOVA"), 1)
        self.assertIn("FOUNDER · @DONFELOHKE", HTML)
        self.assertNotIn("payment-details", HTML)
        self.assertIn("This website does not publish a verified M-PESA till, paybill or merchant identifier.", HTML)
        self.assertIn("Never share your M-PESA PIN or one-time code.", HTML)
        self.assertIn("This page does not confirm a booking or payment.", HTML)
        self.assertIn('class="support-section support-panel"', HTML)
        self.assertNotIn("donfelohke@warena:", HTML)
        self.assertNotIn("support --voluntary", HTML)
        self.assertIn("Discuss voluntary support", HTML)
        self.assertIn("Voluntary support is separate from NAKEBUSEN service payments", HTML)
        self.assertIn("never assume the service-payment route is the support route.", HTML)

    def test_location_and_contact_integrity(self):
        for phrase in (
            "Beside King's Square", "Kisumu Road", "Eldoret Town",
            "exact entrance directly", "wAYL1wGaq2jzgAtz7",
            "+254 719 635 415", "tel:+254719635415",
            "https://wa.me/254719635415", "mailto:mela9ine@proton.me",
            "Uasin Gishu County, Kenya",
        ):
            self.assertIn(phrase, HTML)
        for obsolete in ("QE9MTjQAUSx4DXGe6", "F743+R35", "F753+3C"):
            self.assertNotIn(obsolete, HTML)

    def test_navigation_fragments_resolve(self):
        ids = self.parser.ids
        self.assertEqual(len(ids), len(set(ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], ids, f"Unresolved fragment: {href}")
        for anchor in ('href="#services"', 'href="#process"', 'href="#visit"', 'href="#enquire"'):
            self.assertIn(anchor, HTML)
        self.assertNotIn('href="#code"', HTML)

    def test_responsive_accessible_static_design(self):
        for phrase in (
            "prefers-reduced-motion:reduce", "prefers-reduced-transparency:reduce",
            "focus-visible", "min-height:44px", "@media(max-width:760px)",
            "faq-list summary", "faq-cta", "topbar-nav", ".process-grid",
            ".final-enquiry", "footer-grid", "footer-social-links",
            ".brand-story-title", "#THEBLACKPEARL",
            "grid-template-columns:repeat(4,minmax(0,1fr))",
            "grid-template-columns:repeat(2,minmax(0,1fr))",
        ):
            self.assertIn(phrase, CSS)
        self.assertNotIn(".digital-section", CSS)
        self.assertNotIn(".digital-panel", CSS)
        self.assertNotIn("fonts.googleapis.com", CSS)
        self.assertNotIn("@import", CSS)
        self.assertNotIn("googletagmanager", CSS.lower())
        self.assertFalse((ROOT / "package.json").exists())
        self.assertEqual(1, len(re.findall(r"(?m)^:root\s*\{", CSS)))
        for token in (
            "--bg:#171A18", "--forest:#284638", "--forest-2:#171A18",
            "--ink:#E9E4D8", "--clay:#A66F4E", "--ochre:#B8A17B", "--action:#E9E4D8",
        ):
            self.assertIn(token, CSS)

    def test_brand_and_information_architecture_docs(self):
        for document in (FACTS, CATALOGUE, COPY, NAVIGATION, RELEASE):
            self.assertNotIn("\\n", document)
        for phrase in (
            "PF-041", "Beautiful Roots.", "Considered loc care, rooted in skill, individuality and respect.",
            "PF-033", "Value intentionally withheld",
            "nakebusen", "Ohta", "African Storybook", "Kinyua",
        ):
            self.assertIn(phrase, FACTS)
        for phrase in (
            "KES 700", "KES 1,500", "KES 3,500",
            "does not publish a verified M-PESA till",
            "mid-back length", "materials included",
        ):
            self.assertIn(phrase, CATALOGUE)
        self.assertIn("four stages", COPY)
        for anchor in ("#services", "#process", "#visit", "#enquire"):
            self.assertIn(anchor, NAVIGATION)
        self.assertIn("No unverified M-PESA till/paybill/merchant identifier appears", RELEASE)

    def test_public_facts_register_is_well_formed(self):
        fact_ids = re.findall(r"(?m)^\| PF-(\d{3}) \|", FACTS)
        self.assertEqual(len(fact_ids), len(set(fact_ids)))
        self.assertEqual(list(range(1, len(fact_ids) + 1)), [int(value) for value in fact_ids])
        self.assertNotIn("3511456", FACTS)
        self.assertIn("PF-043", FACTS)

    def test_artificial_locs_package_is_exact_and_bilingual(self):
        for phrase in (
            "finished mid-back length",
            "Required installation materials are included.",
            "Longer lengths, non-standard specifications or additional work",
            "urefu wa mwisho hadi mgongoni katikati",
            "vifaa vinavyohitajika kwa uwekaji",
            "The fixed KES 3,500 package covers a finished mid-back length",
            "Kifurushi kisichobadilika cha KES 3,500",
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn("installation labour", HTML)
        self.assertNotIn("preferred length and style", HTML)

    def test_primary_navigation_is_customer_first(self):
        for phrase in ("SERVICES", "HOW IT WORKS", "VISIT", "ENQUIRE"):
            self.assertIn(phrase, HTML)
        self.assertIn('href="#visit"', HTML)
        self.assertIn('href="#enquire"', HTML)

    def test_mobile_dock_exposes_four_customer_tasks(self):
        start = HTML.index('<nav class="floating-dock"')
        end = HTML.index("</nav>", start)
        dock = HTML[start:end]
        for fragment in ('href="#services"', 'href="#process"', 'href="#visit"', 'href="#enquire"'):
            self.assertIn(fragment, dock)
        self.assertEqual(dock.count("<a "), 4)
        self.assertIn("Quick navigation / Urambazaji wa haraka", dock)


    def test_location_and_contact_integrity(self):
        for phrase in (
            "Beside King's Square", "Kisumu Road", "Eldoret Town",
            "exact entrance directly", "wAYL1wGaq2jzgAtz7",
            "+254 719 635 415", "tel:+254719635415",
            "https://wa.me/254719635415", "mailto:mela9ine@proton.me",
            "Uasin Gishu County, Kenya",
        ):
            self.assertIn(phrase, HTML)
        for obsolete in ("QE9MTjQAUSx4DXGe6", "F743+R35", "F753+3C"):
            self.assertNotIn(obsolete, HTML)

    def test_navigation_fragments_resolve(self):
        ids = self.parser.ids
        self.assertEqual(len(ids), len(set(ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], ids, f"Unresolved fragment: {href}")
        for anchor in ('href="#services"', 'href="#process"', 'href="#visit"', 'href="#enquire"'):
            self.assertIn(anchor, HTML)
        self.assertNotIn('href="#code"', HTML)

    def test_responsive_accessible_static_design(self):
        for phrase in (
            "prefers-reduced-motion:reduce", "prefers-reduced-transparency:reduce",
            "focus-visible", "min-height:44px", "@media(max-width:760px)",
            "faq-list summary", "faq-cta", "topbar-nav", ".process-grid",
            ".final-enquiry", "footer-grid", "footer-social-links",
            ".brand-story-title", "#THEBLACKPEARL",
            "grid-template-columns:repeat(4,minmax(0,1fr))",
            "grid-template-columns:repeat(2,minmax(0,1fr))",
        ):
            self.assertIn(phrase, CSS)
        self.assertNotIn(".digital-section", CSS)
        self.assertNotIn(".digital-panel", CSS)
        self.assertNotIn("fonts.googleapis.com", CSS)
        self.assertNotIn("@import", CSS)
        self.assertNotIn("googletagmanager", CSS.lower())
        self.assertFalse((ROOT / "package.json").exists())
        self.assertEqual(1, len(re.findall(r"(?m)^:root\s*\{", CSS)))
        for token in (
            "--bg:#171A18", "--forest:#284638", "--forest-2:#171A18",
            "--ink:#E9E4D8", "--clay:#A66F4E", "--ochre:#B8A17B", "--action:#E9E4D8",
        ):
            self.assertIn(token, CSS)

    def test_brand_and_information_architecture_docs(self):
        for document in (FACTS, CATALOGUE, COPY, NAVIGATION, RELEASE):
            self.assertNotIn("\\n", document)
        for phrase in (
            "PF-041", "Beautiful Roots.", "Considered loc care, rooted in skill, individuality and respect.",
            "PF-033", "Value intentionally withheld",
            "nakebusen", "Ohta", "African Storybook", "Kinyua",
        ):
            self.assertIn(phrase, FACTS)
        for phrase in (
            "KES 700", "KES 1,500", "KES 3,500",
            "does not publish a verified M-PESA till",
            "mid-back length", "materials included",
        ):
            self.assertIn(phrase, CATALOGUE)
        self.assertIn("four stages", COPY)
        for anchor in ("#services", "#process", "#visit", "#enquire"):
            self.assertIn(anchor, NAVIGATION)
        self.assertIn("No unverified M-PESA till/paybill/merchant identifier appears", RELEASE)

    def test_public_facts_register_is_well_formed(self):
        fact_ids = re.findall(r"(?m)^\| PF-(\d{3}) \|", FACTS)
        self.assertEqual(len(fact_ids), len(set(fact_ids)))
        self.assertEqual(list(range(1, len(fact_ids) + 1)), [int(value) for value in fact_ids])
        self.assertNotIn("3511456", FACTS)
        self.assertIn("PF-043", FACTS)

    def test_artificial_locs_package_is_exact_and_bilingual(self):
        for phrase in (
            "finished mid-back length",
            "Required installation materials are included.",
            "Longer lengths, non-standard specifications or additional work",
            "urefu wa mwisho hadi mgongoni katikati",
            "vifaa vinavyohitajika kwa uwekaji",
            "The fixed KES 3,500 package covers a finished mid-back length",
            "Kifurushi kisichobadilika cha KES 3,500",
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn("installation labour", HTML)
        self.assertNotIn("preferred length and style", HTML)

    def test_primary_navigation_is_customer_first(self):
        for phrase in ("SERVICES", "HOW IT WORKS", "VISIT", "ENQUIRE"):
            self.assertIn(phrase, HTML)
        self.assertIn('href="#visit"', HTML)
        self.assertIn('href="#enquire"', HTML)

    def test_mobile_dock_exposes_four_customer_tasks(self):
        start = HTML.index('<nav class="floating-dock"')
        end = HTML.index("</nav>", start)
        dock = HTML[start:end]
        for fragment in ('href="#services"', 'href="#process"', 'href="#visit"', 'href="#enquire"'):
            self.assertIn(fragment, dock)
        self.assertEqual(dock.count("<a "), 4)
        self.assertIn("Quick navigation / Urambazaji wa haraka", dock)


    def test_language_controls_meet_44px_class_target(self):
        self.assertIn("min-width:2.75rem;min-height:2.75rem", CSS)
        mobile = CSS[CSS.index("@media(max-width:600px)") :]
        self.assertIn(".language-switch label{min-width:2.75rem;min-height:2.75rem}", mobile)


if __name__ == "__main__":
    unittest.main(verbosity=2)
