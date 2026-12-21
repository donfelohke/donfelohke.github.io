#!/usr/bin/env python3
"""Dependency-free regression checks for the dual-purpose FELOH public homepage."""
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

    def test_semantic_static_document(self):
        self.assertIn('<html lang="en-KE">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertEqual(2, self.parser.scripts)
        self.assertIn('<script type="application/ld+json">', HTML)
        self.assertEqual(1, len(re.findall(r"<script(?! type=)", HTML)))
        self.assertEqual(0, self.parser.forms)
        self.assertEqual(0, self.parser.media)
        self.assertIn('class="skip" href="#main"', HTML)
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], self.parser.ids, href)

    def test_top_bar_identity_is_three_line_stack(self):
        identity = '<a class="wordmark top-right" href="#practices"><strong class="mono">F3L0H</strong><small>@donfelohke</small><small>#HisGenjeness</small></a>'
        self.assertIn(identity, HTML)
        self.assertNotIn('@donfelohke · #HisGenjeness', HTML)
        self.assertIn('GRACE · GRIT · GLORY', HTML)
        self.assertIn('The Black Pearl', HTML)
        self.assertIn('class="call call-icon" id="call-nakebusen"', HTML)

    def test_stylesheet_is_one_coherent_system(self):
        self.assertEqual(1, HTML.count('<style>'))
        self.assertEqual(1, HTML.count(':root{'))
        self.assertIn('grid-template-columns:minmax(0,1fr) auto auto auto', HTML)
        self.assertIn('@media(prefers-reduced-motion:reduce)', HTML)
        self.assertIn('@media(forced-colors:active)', HTML)

    def test_dual_purpose_positioning_and_metadata(self):
        for phrase in ("F3L0H", "NAKEBUSEN", "GRACE · GRIT · GLORY", "#HisGenjeness",
                       "Beautiful Roots.", "Considered Loc Care.",
                       "NAKEBUSEN · LOCS · ELDORET, KENYA",
                       'property="og:title"', 'rel="canonical"'):
            self.assertIn(phrase, HTML)
        self.assertIn("<title>NAKEBUSEN | Loc Care, Eldoret Kenya</title>", HTML)
        self.assertIn("NAKEBUSEN is an Eldoret loc-care practice", HTML)
        self.assertIn("WARENA", HTML)
        self.assertIn("GENJE", HTML)
        description = re.search(r'<meta name="description" content="([^"]+)"', HTML).group(1)
        self.assertLessEqual(len(description), 155)

    def test_local_business_structured_data_matches_published_services(self):
        match = re.search(r'<script type="application/ld\+json">(.*?)</script>', HTML, re.S)
        self.assertIsNotNone(match)
        data = json.loads(match.group(1))
        self.assertEqual("HairSalon", data["@type"])
        self.assertEqual("NAKEBUSEN", data["name"])
        self.assertEqual("Eldoret", data["areaServed"]["name"])
        offers = data["hasOfferCatalog"]["itemListElement"]
        self.assertEqual(
            [("Retouch & Styling", "700"), ("Sisterlocs Retie", "1500"),
             ("Artificial Locs Installation", "3500")],
            [(offer["itemOffered"]["name"], offer["price"]) for offer in offers],
        )
        self.assertTrue(all(offer["priceCurrency"] == "KES" for offer in offers))

    def test_loc_practice_and_services_are_distinct(self):
        self.assertIn('id="locs"', HTML)
        self.assertIn("THE BLACK PEARL · NAKEBUSEN", HTML)
        loc_section = HTML.split('id="locs"', 1)[1].split('id="nakebusen"', 1)[0]
        for phrase in ("See the price first.", "Agree the work.",
                       "A person confirms.", "No surprise additions to the agreed scope.",
                       "Length, suitability and any work outside the listed service are discussed before proceeding."):
            self.assertIn(phrase, loc_section)
        self.assertNotIn("Retouch &amp; Styling", loc_section)
        self.assertNotIn("Sisterlocs Retie", loc_section)
        self.assertNotIn("Artificial Locs", loc_section)
        self.assertIn('id="nakebusen"', HTML)
        self.assertIn("SERVICES · SCOPE &amp; PRICING", HTML)
        self.assertIn("Choose your", HTML)
        self.assertLess(HTML.index('id="locs"'), HTML.index('id="nakebusen"'))


    def test_loc_conversion_precedes_portfolio_discovery(self):
        order = ("home", "nakebusen", "practices", "digital-creative", "work", "github")
        positions = [HTML.index(f'id="{anchor}"') for anchor in order]
        self.assertEqual(positions, sorted(positions))

    def test_two_distinct_user_journeys(self):
        for anchor in ("home", "practices", "nakebusen", "digital-creative",
                       "work", "github", "contact"):
            self.assertIn(f'id="{anchor}"', HTML)
        self.assertIn('href="#nakebusen"', HTML)
        self.assertIn('href="#work"', HTML)
        self.assertIn("Enquire on WhatsApp", HTML)
        self.assertIn("Work you can inspect.", HTML)
        self.assertIn("Only NAKEBUSEN transacts commercially", HTML)

    def test_customer_journey_and_service_faq(self):
        for phrase in ("FROM ENQUIRY TO APPOINTMENT", "Tell us", "Discuss", "Confirm",
                       "An enquiry is not a booking.", "Are the published prices fixed?",
                       "Does a WhatsApp enquiry confirm an appointment?",
                       "Can I send a photo of my locs?"):
            self.assertIn(phrase, HTML)
        steps = HTML.split('<div class="steps">', 1)[1].split('</div>', 1)[0]
        self.assertEqual(3, steps.count('<article><span>'))
        self.assertIn('class="faq-list"', HTML)

    def test_three_practices_and_brand_boundaries(self):
        for phrase in ("GRIT — WARENA", "GLORY — GENJE", "IKAI — RESEARCH",
                       "THE BLACK PEARL · NAKEBUSEN", "GRACE · GRIT · GLORY",
                       "F3L0H connects the work",
                       "Only NAKEBUSEN transacts commercially"):
            self.assertIn(phrase, HTML)
        for repo in ("https://github.com/donfelohke/WARENA",
                     "https://github.com/donfelohke/Genje",
                     "https://github.com/donfelohke/Ikai"):
            self.assertIn(repo, HTML)

    def test_nakebusen_services_and_fixed_prices(self):
        for phrase in ("Beautiful Roots.", "Considered Loc Care.", "Retouch &amp; Styling", "Sisterlocs Retie",
                       "Artificial Locs Installation", "KES 700", "KES 1,500",
                       "KES 3,500", "Mid-back length", "required materials included",
                       "Braiding is available by private enquiry only"):
            self.assertIn(phrase, HTML)
        self.assertEqual(3, HTML.count('<div class="service" id="service-'))
        self.assertNotRegex(HTML, r"(?i)KES\s*[0-9,]+\+")
        self.assertNotIn("starting at", HTML.lower())

    def test_loc_care_conversion_routes_and_human_confirmation(self):
        self.assertIn('href="tel:+254719635415"', HTML)
        self.assertIn('<a class="call call-icon" id="call-nakebusen" href="tel:+254719635415"', HTML)
        self.assertIn('aria-label="Call NAKEBUSEN"', HTML)
        self.assertIn('<svg viewBox="0 0 24 24" aria-hidden="true"', HTML)
        self.assertIn('<small class="power-badge">Powered by WARENA</small>', HTML)
        self.assertIn('href="https://wa.me/254719635415', HTML)
        self.assertIn("Enquire on WhatsApp", HTML)
        self.assertIn("No appointment is held or confirmed automatically", HTML)
        self.assertIn("A person at NAKEBUSEN confirms it", HTML)

    def test_digital_and_creative_capabilities_are_visible(self):
        for phrase in ("DIGITAL · ENGINEERING · CREATIVE", "Build. Connect. Create.",
                       "Linux &amp; systems administration", "Networks &amp; connectivity",
                       "Servers &amp; infrastructure", "Websites &amp; applications",
                       "Business systems &amp; automation", "Backup &amp; recovery",
                       "Deployment &amp; maintenance", "Technical consulting &amp; training",
                       "Genge-rooted sound", "Benga and electronic music research",
                       "Choreography &amp; movement", "Livecoding",
                       "Creative technology", "Engagement scope is discussed directly"):
            self.assertIn(phrase, HTML)

    def test_only_nakebusen_is_commercial_transaction_route(self):
        self.assertIn("Only NAKEBUSEN transacts commercially", HTML)
        self.assertIn("there is no instant checkout or automated booking", HTML)
        self.assertIn("No public rate card", HTML)
        self.assertNotIn("WARENA payment", HTML.lower())
        self.assertNotIn("GENJE checkout", HTML.lower())

    def test_selected_research_records_are_source_linked_and_caveated(self):
        for phrase in ("The Land Before Kenya", "XR &amp; Spatial Computing",
                       "Movement Notation &amp; Interoperability",
                       "Mirror M1 · Research plan",
                       "Not a completed or singular history",
                       "No device qualification or deployment is claimed",
                       "No completed parser or benchmark is claimed",
                       "Not a released product"):
            self.assertIn(phrase, HTML)
        for filename in ("THE-LAND-BEFORE-KENYA-MASTER-SYNTHESIS-2026-12-11.md",
                         "WARENA-XR-SPATIAL-COMPUTING-AND-RSI-UPDATE-2026-12-14.md",
                         "GENJE-MOVEMENT-NOTATION-AND-INTEROPERABILITY-VALIDATION-2026-11-24.md",
                         "IKAI-MIRROR-M1-ENGINEERING-VALIDATION-2026-11-18.md"):
            self.assertIn(filename, HTML)

    def test_github_directory_is_a_single_portfolio_entry_point(self):
        self.assertIn('href="https://github.com/donfelohke"', HTML)
        self.assertIn("This site introduces the work; GitHub holds its source, history and contribution paths", HTML)
        self.assertIn("https://github.com/donfelohke/feloh-corpus/blob/main/docs/THE-LAND-BEFORE-KENYA-MASTER-SYNTHESIS-2026-12-11.md", HTML)
        self.assertNotIn("dwl", HTML.lower())
        self.assertNotIn("engstrand-config", HTML)
        self.assertNotIn("repo-groups", HTML)

    def test_service_payment_is_separate_from_independent_works_support(self):
        self.assertIn("Service payment guidance", HTML)
        self.assertIn("Payment alone does not reserve an appointment", HTML)
        self.assertIn("Service payment instructions are provided after the service, scope and total are agreed", HTML)
        self.assertIn("Independent works support is voluntary", HTML)
        self.assertIn("not a service purchase, booking, investment", HTML)

    def test_independent_works_support_payment_details_are_owner_confirmed(self):
        for phrase in ("INDEPENDENT WORKS · VOLUNTARY SUPPORT",
                       "Payments &amp; Support · M-PESA details", "Tap to reveal",
                       "Till number", "3511456", "Merchant name", "FELIX LWOVA",
                       "Lipa na M-PESA", "Buy Goods and Services",
                       "Never share your M-PESA PIN",
                       "does not purchase a NAKEBUSEN service"):
            self.assertIn(phrase, HTML)
        self.assertIn('id="support"', HTML)
        self.assertIn('href="#support"', HTML)

    def test_support_is_reachable_without_competing_with_primary_navigation(self):
        footer_start = HTML.index('<nav class="foot-links"')
        footer_end = HTML.index("</nav>", footer_start)
        self.assertIn('href="#support"', HTML[footer_start:footer_end])
        self.assertNotIn('href="#support"', HTML[HTML.index('<nav class="top-nav"'):HTML.index("</nav>", HTML.index('<nav class="top-nav"'))])
        self.assertLess(HTML.index('id="support"'), HTML.index('id="contact"'))

    def test_home_visits_are_not_advertised_as_a_public_service(self):
        self.assertNotIn("home visit", HTML.lower())
        self.assertNotIn("home service", HTML.lower())
        self.assertIn("ELDORET · KENYA", HTML)
        self.assertNotIn("WALK-IN · DIRECTIONS BY PHONE", HTML)

    def test_location_and_contact_are_accurate(self):
        for phrase in ("Find NAKEBUSEN in Eldoret.", "Beside King's Square",
                       "Kisumu Road", "Eldoret Town", "Uasin Gishu County",
                       "call if you need help identifying the entrance",
                       "appointments are confirmed directly by a person",
                       "mela9ine@proton.me", "+254719635415"):
            self.assertIn(phrase, HTML)
        visit = HTML.split('id="visit"', 1)[1].split('id="practices"', 1)[0]
        self.assertNotIn("WALK IN", visit)
        self.assertNotIn("Walk in at", visit)
        self.assertIn('class="visit-card visit-location"', visit)
        self.assertNotIn("Lodwar", HTML)
        self.assertNotIn("home visit", HTML.lower())

    def test_accessibility_and_responsive_behaviour(self):
        for phrase in ("focus-visible", "prefers-reduced-motion:reduce",
                       "prefers-reduced-transparency:reduce", "forced-colors:active",
                       "scroll-padding-top", "scroll-padding-bottom", "min-height:44px", "Skip to content",
                       'aria-label="Site identity and primary actions"',
                       'aria-label="Footer navigation"'):
            self.assertIn(phrase, HTML)
        self.assertIn('name="viewport"', HTML)
        self.assertIn("@media(min-width:48rem)", HTML)
        self.assertIn("@media(max-width:22rem)", HTML)
        self.assertIn("scroll-margin-bottom:7rem", HTML)
        self.assertIn(".language-toggle{min-height:44px", HTML)

    def test_no_remote_runtime_dependencies_or_unapproved_media(self):
        lowered = HTML.lower()
        for phrase in ("fonts.googleapis.com", "fonts.gstatic.com", "@import",
                       "googletagmanager", "google-analytics", "cdn.jsdelivr.net",
                       "unpkg.com", "<img", "<picture", "<video", "<canvas"):
            self.assertNotIn(phrase, lowered)
        self.assertEqual(2, len(re.findall(r"<script\b", lowered)))
        self.assertEqual(1, len(re.findall(r"<script(?! type=\"application/ld\+json\")", lowered)))
        self.assertNotRegex(HTML, r'\sstyle="')

    def test_single_mobile_enquiry_action_replaces_persistent_section_dock(self):
        self.assertNotIn('class="dock"', HTML)
        self.assertIn('class="mobile-enquiry"', HTML)
        self.assertIn('href="https://wa.me/254719635415?text=Hello%20NAKEBUSEN.%20I%20would%20like%20to%20enquire%20about%20loc%20care."', HTML)
        self.assertIn("@media(max-width:60rem)", HTML)
        self.assertIn("position:fixed", HTML[HTML.index(".mobile-enquiry{\n    position:fixed"):HTML.index(".mobile-enquiry .button{")])
        self.assertNotIn("booking engine", HTML.lower())
        self.assertNotIn("<form", HTML.lower())
        self.assertNotIn("calendar widget", HTML.lower())

    def test_all_repository_and_research_links_are_https(self):
        for href in self.parser.hrefs:
            if href.startswith("http"):
                self.assertTrue(href.startswith("https://"), href)

    def test_hero_proof_replaces_decorative_art_with_real_offer_evidence(self):
        self.assertIn('class="hero-proof" aria-label="NAKEBUSEN’s three loc-care services"', HTML)
        self.assertIn("THE LOC MENU", HTML)
        for target in ("service-retouch", "service-sisterlocs", "service-artificial"):
            self.assertIn(f'id="{target}"', HTML)
            self.assertIn(f'href="#{target}"', HTML)
        self.assertNotIn("hero-art", HTML)
        self.assertNotIn("@keyframes pearl-breathe", HTML)
        self.assertNotIn("@keyframes pearl-orbit", HTML)
        self.assertIn('href="https://github.com/donfelohke/Gallery"', HTML)
        self.assertIn('href="https://github.com/donfelohke/donfelohke"', HTML)
        self.assertNotIn("Governance area · Repository link not yet published", HTML)


    def test_editorial_conversion_hierarchy_and_single_price_source(self):
        order = ("home", "locs", "nakebusen", "visit", "practices", "work")
        positions = [HTML.index(f'id="{anchor}"') for anchor in order]
        self.assertEqual(positions, sorted(positions))
        self.assertIn("Three clearly scoped services", HTML)
        self.assertIn("NAKEBUSEN’s three loc-care services", HTML)
        self.assertNotIn("<b>700</b>", HTML)
        self.assertIn("Maintenance &amp; styling for established locs", HTML)
        self.assertEqual(1, HTML.count('<span class="price">KES 700</span>'))
        self.assertEqual(1, HTML.count('<span class="price">KES 1,500</span>'))
        self.assertEqual(1, HTML.count('<span class="price">KES 3,500</span>'))
        self.assertIn("01 / ESTABLISHED LOCS", HTML)
        self.assertIn("02 / SISTERLOCKS", HTML)
        self.assertIn("03 / NEW INSTALLATION", HTML)

    def test_pages_build_uses_one_canonical_text_only_document(self):
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp index.html _site/index.html", workflow)
        self.assertNotIn("cp assets/css/site.css", workflow)
        self.assertFalse((ROOT / "assets" / "css" / "site.css").exists())
        self.assertNotIn('<link rel="stylesheet"', HTML)
        self.assertEqual(1, HTML.count("<style>"))

    def test_show_dont_tell_proof_points_are_visible_and_specific(self):
        section = HTML.split('id="locs"', 1)[1].split('id="nakebusen"', 1)[0]
        self.assertIn("See the price first.", section)
        self.assertIn("Agree the work.", section)
        self.assertIn("A person confirms.", section)
        self.assertIn("No surprise additions to the agreed scope.", section)
        self.assertIn("A WhatsApp enquiry is not a booking.", section)

    def test_founder_portfolio_is_not_misrepresented_as_loc_client_work(self):
        work = HTML.split('id="work"', 1)[1].split('id="github"', 1)[0]
        self.assertIn("not loc-care client examples", work)
        self.assertIn("Work you can inspect.", work)



    def test_bilingual_page_toggle_is_complete_local_and_accessible(self):
        self.assertIn('<html lang="en-KE">', HTML)
        self.assertIn('class="language-toggle"', HTML)
        self.assertIn('aria-pressed="false"', HTML)
        self.assertGreaterEqual(HTML.count("data-sw="), 150)
        self.assertIn('page.lang = language === "sw" ? "sw-KE" : "en-KE"', HTML)
        self.assertIn('toggle.setAttribute("aria-pressed", String(language === "sw"))', HTML)
        self.assertIn('node.textContent = language === "sw" ? node.dataset.sw : node.dataset.en;', HTML)
        self.assertIn('window.localStorage.getItem("nakebusen-language")', HTML)
        self.assertIn('window.localStorage.setItem("nakebusen-language", language)', HTML)
        self.assertNotIn('id="practices" lang="en"', HTML)
        self.assertNotIn('id="digital-creative" lang="en"', HTML)
        self.assertNotIn('id="work" lang="en"', HTML)
        self.assertNotIn('id="github" lang="en"', HTML)
        self.assertNotIn('class="support-payment" lang="en"', HTML)
        self.assertIn('data-sw-aria-label=', HTML)
        self.assertNotIn("fetch(", HTML)

    def test_warena_signature_is_unboxed_and_hero_uses_service_evidence(self):
        self.assertIn("background:transparent;color:var(--jade);box-shadow:none", HTML)
        self.assertIn("PUBLISHED SERVICE SCOPE", HTML)
        self.assertIn("HUMAN CONFIRMATION", HTML)
        self.assertNotIn("DIGNITY · CRAFT · CLARITY", HTML)
        self.assertNotIn("background:#080a08;color:#fff", HTML)

    def test_mobile_focus_clearance_and_language_control_are_visible(self):
        self.assertIn("scroll-padding-bottom:7rem", HTML)
        self.assertIn("scroll-margin-bottom:7rem", HTML)
        self.assertIn(".language-toggle{", HTML)
        self.assertIn("min-height:44px", HTML)
        self.assertIn("prefers-reduced-motion:reduce", HTML)


    def test_pages_build_creates_staging_directory_without_legacy_stylesheet(self):
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("mkdir -p _site", workflow)
        self.assertIn("cp index.html _site/index.html", workflow)
        self.assertNotIn("mkdir -p _site/assets/css", workflow)
        self.assertNotIn("cp assets/css/site.css", workflow)
        self.assertFalse((ROOT / "assets" / "css" / "site.css").exists())


    def test_tablet_uses_same_single_enquiry_action_and_navigation_as_mobile(self):
        self.assertIn("@media(min-width:48rem) and (max-width:60rem)", HTML)
        tablet = HTML.split("@media(min-width:48rem) and (max-width:60rem)", 1)[1].split("@media(max-width:22rem)", 1)[0]
        self.assertIn("@media(max-width:60rem)", HTML)
        self.assertIn(".primary-nav>summary{display:flex}", HTML)
        self.assertIn(".primary-nav:not([open])>.top-nav{display:none}", HTML)
        self.assertIn(".top{grid-template-columns:minmax(0,1fr) auto auto auto", tablet)
        self.assertNotIn('class="dock"', HTML)
        self.assertIn(".mobile-enquiry", HTML)
        self.assertIn("width:100%;min-height:52px", HTML)

    def test_mobile_navigation_is_native_and_preserves_desktop_destinations(self):
        self.assertIn('<details class="primary-nav"><summary data-sw="Menyu">Menu</summary>', HTML)
        self.assertIn(".primary-nav[open]>.top-nav", HTML)
        self.assertIn("position:absolute;top:calc(100% + .55rem)", HTML)
        self.assertIn("min-height:44px;padding:.65rem .75rem", HTML)
        start = HTML.index('<nav class="top-nav"')
        end = HTML.index("</nav>", start)
        nav = HTML[start:end]
        footer_start = HTML.index('<nav class="foot-links"')
        footer_end = HTML.index("</nav>", footer_start)
        footer = HTML[footer_start:footer_end]
        for target in ("#locs", "#nakebusen", "#visit", "#work"):
            self.assertIn(f'href="{target}"', nav)
            self.assertIn(f'href="{target}"', footer)
        self.assertEqual(1, HTML.count('<nav class="top-nav"'))
        self.assertNotIn('class="dock"', HTML)
        self.assertIn("summary:focus-visible", HTML)
        self.assertIn("@media(max-width:28rem)", HTML)
        self.assertIn(".top-right-group .top-right{display:flex;flex-direction:row;align-items:center;gap:.4rem;padding:.25rem .5rem}", HTML)
        self.assertNotIn("@media(max-width:28rem){\n  .top-right-group .top-right{display:none}", HTML)

    def test_mobile_enquiry_action_has_safe_area_and_reserved_clearance(self):
        self.assertIn("bottom:max(.65rem,env(safe-area-inset-bottom))", HTML)
        self.assertIn("width:min(calc(100% - 2rem),24rem)", HTML)
        self.assertIn("width:100%;min-height:52px", HTML)
        self.assertIn("body{padding-bottom:7rem}", HTML)
        self.assertIn("scroll-padding-bottom:7rem", HTML)
        self.assertIn("footer{padding-bottom:7rem}", HTML)
        self.assertIn("@media(max-width:60rem) and (max-height:34rem)", HTML)
        short = HTML.split("@media(max-width:60rem) and (max-height:34rem)", 1)[1].split("@media(max-width:47.99rem)", 1)[0]
        self.assertIn(".mobile-enquiry{position:static;transform:none", short)
        self.assertIn("body{padding-bottom:0}", short)
        self.assertIn("footer{padding-bottom:calc(2rem + env(safe-area-inset-bottom))}", short)


    def test_navigation_and_footer_are_complementary(self):
        top_start = HTML.index('<nav class="top-nav"')
        top_end = HTML.index("</nav>", top_start)
        primary = HTML[top_start:top_end]
        for target in ('#locs', '#nakebusen', '#visit', '#work'):
            self.assertIn(f'href="{target}"', primary)
        self.assertEqual(4, primary.count("<a "))
        self.assertIn('class="foot-group"', HTML)
        self.assertIn("Work &amp; practices", HTML)
        self.assertIn("Support &amp; contact", HTML)
        self.assertIn("Approach", HTML)

    def test_document_has_unique_ids_valid_internal_targets_and_one_primary_heading(self):
        ids = re.findall(r'\bid="([^"]+)"', HTML)
        self.assertEqual(len(ids), len(set(ids)), "Duplicate HTML id attributes")
        targets = set(ids)
        for target in re.findall(r'href="#([^"]+)"', HTML):
            self.assertIn(target, targets, f"Missing internal target: #{target}")
        self.assertEqual(1, len(re.findall(r"<h1\b", HTML, re.IGNORECASE)))

if __name__ == "__main__":
    unittest.main(verbosity=2)
