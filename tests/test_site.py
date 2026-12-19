#!/usr/bin/env python3
"""Dependency-free regression checks for the FELOH public platform."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")
CONTEXT_CSS = (ROOT / "assets/css/contexts.css").read_text(encoding="utf-8")


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.hrefs, self.images = [], [], 0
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
        self.images += tag in ("img", "picture", "video", "canvas")


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = PageParser()
        cls.parser.feed(HTML)

    def test_semantic_static_document(self):
        self.assertIn('<html lang="en">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertEqual(0, self.parser.scripts)
        self.assertEqual(0, self.parser.forms)
        self.assertEqual(0, self.parser.images)
        self.assertIn('class="skip-link"', HTML)
        self.assertEqual(len(self.parser.ids), len(set(self.parser.ids)))

    def test_fe_loh_identity_and_metadata(self):
        for phrase in ("FELOH", "F3L0H", "@donfelohke", "#HisGenjeness",
                       "GENJE ZA WARENA", "THE BLACK PEARL", "FOUNDER · CTO · LOCTICIAN · CREATIVE TECHNOLOGIST",
                       "ROOTED · SOVEREIGN · OPEN", "GRACE · GRIT · GLORY",
                       'property="og:title"', 'rel="canonical"'):
            self.assertIn(phrase, HTML)
        self.assertIn("<title>FELOH", HTML)
        self.assertNotIn("<title>NAKEBUSEN", HTML)

    def test_narrative_and_primary_navigation(self):
        for anchor in ("about", "practices", "ideas", "projects", "ecosystem",
                       "connect", "nakebusen", "closing"):
            self.assertIn(f'id="{anchor}"', HTML)
        for anchor in ("about", "practices", "ideas", "ecosystem", "connect"):
            self.assertIn(f'href="#{anchor}"', HTML)
        self.assertIn('class="brand-route" href="#nakebusen"', HTML)
        self.assertIn("DISCOVER FELOH", HTML)
        self.assertIn("VIEW LOC CARE + PRICES", HTML)
        self.assertNotIn('class="mobile-dock"', HTML)
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], self.parser.ids, href)

    def test_three_practices_and_brand_boundaries(self):
        for phrase in ("GRACE", "NAKEBUSEN", "GRIT", "WARENA", "GLORY", "GENJE",
                       "GENJE ZA WARENA", "ONLY NAKEBUSEN TRANSACTS",
                       "Distinct by design", "FELOH Corpus"):
            self.assertIn(phrase, HTML)
        self.assertIn("https://github.com/donfelohke/WARENA", HTML)
        self.assertIn("https://github.com/donfelohke/Genje", HTML)
        self.assertIn("https://github.com/donfelohke/feloh-corpus", HTML)
        self.assertIn("WARENA provides the technical foundations behind FELOH projects", HTML)

    def test_repository_directory_has_ten_roles(self):
        repos = ("donfelohke.github.io", "donfelohke</h3>", "NAKEBUSEN",
                 "WARENA", "Genje", "feloh-corpus", "Ikai", "Gallery",
                 "dwl-guile", "home-service-dwl-guile")
        for repo in repos:
            self.assertIn(repo, HTML)
        self.assertIn("ten-repository inventory", HTML)
        self.assertIn("repository roles, not release maturity", HTML)

    def test_research_and_maturity_boundaries(self):
        for phrase in ("IDEAS &amp; PERSPECTIVES", "RESEARCH &amp; INVESTIGATION",
                       "PROJECTS &amp; EXPERIMENTS", "work in progress",
                       "not a released product", "not an automatically published image portfolio",
                       "Each specialist repository is the working authority"):
            self.assertIn(phrase, HTML)

    def test_warena_capabilities_are_scannable_and_bounded(self):
        for phrase in (
            "TECHNOLOGY · ENGINEERING · DIGITAL SERVICES",
            "Linux &amp; systems administration", "Networks &amp; connectivity",
            "Servers &amp; infrastructure", "Websites &amp; applications",
            "Business systems &amp; automation", "Backup &amp; recovery",
            "Deployment &amp; maintenance", "Technical consulting &amp; training",
            "WHO IT SERVES", "Cybercafés", "Schools &amp; TVETs", "SMEs",
            "ENGAGEMENT AREA", "Remote across Kenya", "On-site in Rift Valley by agreement",
            "Service scope is agreed case by case",
            "Discuss a technical enquiry", "Inspect WARENA on GitHub",
            "No Licenses. No Foreign Cloud. You Own Code, Config &amp; Data. Works Offline."
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn("WARENA booking", HTML.lower())
        self.assertNotIn("WARENA payment", HTML.lower())

    def test_nakebusen_services_and_fixed_prices(self):
        for phrase in ("NAKEBUSEN · WARENA POWERED", "Retouch &amp; Styling", "Sisterlocs Retie",
                       "Artificial Locs Installation", "KES <strong>700</strong>",
                       "KES <strong>1,500</strong>", "KES <strong>3,500</strong>",
                       "finished mid-back length", "Required installation materials are included",
                       "Braiding and nail care are private/on-demand enquiries"):
            self.assertIn(phrase, HTML)
        self.assertEqual(3, HTML.count('<article class="service-row">'))
        self.assertNotRegex(HTML, r"(?i)KES\s*[0-9,]+\+")
        self.assertNotIn("starting at", HTML.lower())

    def test_payment_integrity(self):
        for phrase in ("PAYMENT AFTER AGREEMENT",
                       "Buy Goods Till", "3511456", "FELIX LWOVA",
                       "verify that the M-PESA confirmation screen displays merchant",
                       "correct amount", "STOP IF ANY DETAIL DIFFERS",
                       "cancel the transaction", "Never share your M-PESA PIN",
                       "one-time code", "Payment does not book or confirm an appointment",
                       "An enquiry is not a booking"):
            self.assertIn(phrase, HTML)
        self.assertIn("contact NAKEBUSEN directly", HTML)

    def test_location_and_customer_contact(self):
        for phrase in ("Beside King's Square", "Kisumu Road", "Eldoret Town",
                       "Uasin Gishu County", "exact entrance is not verified",
                       "+254719635415", "+254 719 635 415", "mela9ine@proton.me",
                       "Kanamkemer, Lodwar", "sole current operating base"):
            self.assertIn(phrase, HTML)
        self.assertNotIn("ELD0RET", HTML)

    def test_contact_routes_are_contextual(self):
        self.assertIn('href="tel:+254719635415"', HTML)
        self.assertIn('href="https://wa.me/254719635415', HTML)
        self.assertIn('mailto:mela9ine@proton.me?subject=FELOH', HTML)
        self.assertIn("RESEARCHERS &amp; INSTITUTIONS", HTML)
        self.assertIn("OPEN-SOURCE COMMUNITY", HTML)
        self.assertIn("PARTNERS &amp; OTHER IDEAS", HTML)
        self.assertIn("SUPPORT INDEPENDENT WORK", HTML)
        self.assertIn("There are ways to support FELOH without spending", HTML)
        self.assertIn('aria-label="Share FELOH through WhatsApp"', HTML)
        self.assertIn('href="https://wa.me/?text=Explore%20FELOH', HTML)
        self.assertIn("Contribute on GitHub", HTML)
        self.assertIn("Ask about voluntary support", HTML)
        self.assertIn("separate from NAKEBUSEN service payments", HTML)
        self.assertIn("No public support Till or fixed contribution amount is published", HTML)
        self.assertIn("request the current voluntary-support payment instructions directly by email", HTML)
        self.assertIn("Do not use the NAKEBUSEN service-payment instructions for a contribution", HTML)
        self.assertIn("verify the displayed recipient and exact amount", HTML)
        self.assertIn("A contribution does not purchase a NAKEBUSEN service or confirm an appointment", HTML)
        self.assertIn("mailto:mela9ine@proton.me?subject=Voluntary%20support", HTML)
        self.assertIn(".support-actions", CSS)

    def test_no_decorative_or_embedded_graphics(self):
        self.assertNotRegex(HTML.lower(), r"<(img|picture|video|canvas)\b")
        self.assertNotIn("hero-art", HTML)
        self.assertNotIn("art-orbit", CSS)
        self.assertNotIn("repeating-radial-gradient", CSS)

    def test_accessibility_and_mobile_reflow(self):
        for phrase in ("focus-visible", "prefers-reduced-motion:reduce",
                       "prefers-reduced-transparency:reduce", "forced-colors:active",
                       "overflow-x:auto", "backdrop-filter:blur"):
            self.assertIn(phrase, CSS)
        self.assertIn('name="viewport"', HTML)
        self.assertNotIn('class="mobile-dock"', HTML)
        self.assertIn('aria-labelledby="hero-title"', HTML)
        self.assertIn('href="#main"', HTML)
        self.assertIn("@media(max-width:720px)", CSS)
        self.assertIn("@media(max-width:440px)", CSS)

    def test_no_remote_runtime_dependencies_or_tracking(self):
        combined = (HTML + CSS + CONTEXT_CSS).lower()
        for phrase in ("fonts.googleapis.com", "fonts.gstatic.com", "@import",
                       "googletagmanager", "google-analytics", "cdn.jsdelivr.net",
                       "unpkg.com", "<script", "gtag(", "hotjar"):
            self.assertNotIn(phrase, combined)

    def test_palette_contrast_tokens_and_single_root(self):
        self.assertIn("--paper:#F3F0E7", CSS)
        self.assertIn("--ink:#030504", CSS)
        self.assertIn("--forest:#B9D6BE", CSS)
        self.assertIn("color-scheme:dark", CSS)
        self.assertIn("background:#000", CSS)
        self.assertIn("radial-gradient(ellipse at 78% 18%", CSS)
        self.assertIn('href="/assets/css/contexts.css"', HTML)
        self.assertEqual(1, len(re.findall(r"(?m)^:root\s*\{", CSS)))

    def test_seo_metadata_matches_current_positioning(self):
        self.assertIn('<meta name="color-scheme" content="dark">', HTML)
        self.assertIn('<meta name="theme-color" content="#000000">', HTML)
        self.assertIn("GENJE ZA WARENA | The Pursuit of Greatness", HTML)
        description = re.search(r'<meta name="description" content="([^"]+)"', HTML).group(1)
        title = re.search(r"<title>(.*?)</title>", HTML).group(1)
        self.assertLessEqual(len(description), 155)
        self.assertLessEqual(len(title), 60)
        self.assertIn("Better experiences for NAKEBUSEN", HTML)
        self.assertIn("Stronger foundations for FELOH", HTML)


    def test_call_is_primary_nakebusen_action(self):
        self.assertIn('class="brand-route" href="#nakebusen"', HTML)
        self.assertIn('class="call-icon" href="tel:+254719635415"', HTML)
        self.assertIn('aria-label="Call NAKEBUSEN at +254 719 635 415"', HTML)
        self.assertIn("<svg", HTML)
        self.assertIn("Powered by WARENA", HTML)
        self.assertNotIn('class="nav-action"', HTML)
        self.assertIn('href="https://wa.me/254719635415', HTML)
        self.assertIn("ALTERNATIVE · WHATSAPP", HTML)
        self.assertIn(".topbar-actions", CSS)
        self.assertIn("prefers-reduced-transparency:reduce", CSS)

    def test_only_expected_public_language_switch_is_removed(self):
        self.assertNotIn("language-radio", HTML)
        self.assertNotIn("language-switch", HTML)
        self.assertIn("GENJE ZA WARENA", HTML)
        self.assertIn("THE BLACK PEARL", HTML)
        self.assertIn("Digital, powered by WARENA.", HTML)
        self.assertIn("VIEW LOC CARE + PRICES", HTML)




    def test_contexts_have_distinct_visual_grammars(self):
        for token in ("--grace-clay:#D2A17F", "--grit-jade:#9BC7A7",
                      "--glory-iris:#C7A4F0", "--ikai-cyan:#91C9D1",
                      "--archive-ochre:#C8A56C", "pearl-drift",
                      ".practice-grace", ".practice-grit", ".practice-glory",
                      ".nakebusen", "prefers-reduced-motion:reduce",
                      "prefers-reduced-transparency:reduce", "forced-colors:active"):
            self.assertIn(token, CONTEXT_CSS)

    def test_mobile_navigation_uses_footer_not_persistent_dock(self):
        self.assertNotIn('class="mobile-dock"', HTML)
        for href in ('href="#about"','href="#ideas"','href="#ecosystem"','href="#connect"'):
            self.assertIn(href, HTML)
        self.assertIn('id="warena"', HTML)
        self.assertIn('id="genje"', HTML)
        self.assertIn('href="/assets/css/contexts.css"', HTML)
        footer = HTML[HTML.index("<footer"):HTML.index("</footer>")]
        for href in ('href="#about"','href="#ideas"','href="#ecosystem"','href="#connect"'):
            self.assertIn(href, footer)


    def test_service_first_navigation_and_audience_routes(self):
        ordered = ("home", "nakebusen", "about", "practices", "ideas",
                   "projects", "ecosystem", "connect", "closing")
        positions = [HTML.index(f'id="{anchor}"') for anchor in ordered]
        self.assertEqual(positions, sorted(positions))
        header = HTML[HTML.index("<header"):HTML.index("</header>")]
        self.assertIn("ELDORET · KENYA", header)
        self.assertIn('class="call-icon" href="tel:+254719635415"', header)
        self.assertIn('class="brand-route" href="#nakebusen"', header)
        self.assertNotIn("3511456", header)
        footer = HTML[HTML.index("<footer"):HTML.index("</footer>")]
        for phrase in ("NAKEBUSEN · loc care", "Eldoret · service location",
                       "Call NAKEBUSEN", "PARTICIPATE"):
            self.assertIn(phrase, footer)
        for phrase in ("founder-led ecosystem", "primary evidence",
                       "proof of production readiness", "human-confirmed appointment"):
            self.assertIn(phrase, HTML)

    def test_brand_meaning_and_distinct_engagement_routes(self):
        for phrase in ("Beautiful · Formidable · Great",
                       "NAKEBUSEN makes beauty tangible through considered loc care",
                       "WARENA turns collective capability into working systems",
                       "GENJE pursues greatness through creative expression",
                       "#HisGenjeness", "PERSONAL ENGAGEMENTS",
                       "Engage FELOH.", "Contact FELOH directly",
                       "Discuss a GENJE collaboration",
                       "Personal and creative engagements are direct conversations"):
            self.assertIn(phrase, HTML)
        self.assertIn("ONLY NAKEBUSEN TRANSACTS", HTML)

    def test_hero_copy_is_concise_and_audience_led(self):
        hero = HTML[HTML.index('<section class="hero"'):HTML.index('</section>', HTML.index('<section class="hero"'))]
        self.assertIn("@donfelohke", hero)
        self.assertIn("Beautiful · Formidable · Great.", hero)
        self.assertIn('href="#nakebusen">VIEW LOC CARE + PRICES', hero)
        self.assertIn('href="#about">DISCOVER FELOH', hero)
        self.assertNotIn("EVERYTHING ELSE", hero)

    def test_footer_is_a_deeper_directory_not_a_duplicate_header(self):
        footer = HTML[HTML.index("<footer"):HTML.index("</footer>")]
        for phrase in ('aria-label="Discover"', 'aria-label="Practices"',
                       'aria-label="Participate"', 'aria-label="Contact"',
                       "How the ecosystem connects", "Engage FELOH directly",
                       "GENJE creative collaboration", "WhatsApp NAKEBUSEN",
                       "Eldoret · service location", "Back to the beginning"):
            self.assertIn(phrase, footer)
        self.assertEqual(footer.count("<nav "), 4)


    def test_contextual_text_contrast_tokens_meet_wcag_aa(self):
        def luminance(value):
            channels = [int(value[i:i + 2], 16) / 255 for i in (1, 3, 5)]
            linear = [channel / 12.92 if channel <= 0.04045
                      else ((channel + 0.055) / 1.055) ** 2.4
                      for channel in channels]
            return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]

        def contrast(foreground, background):
            values = sorted((luminance(foreground), luminance(background)))
            return (values[1] + 0.05) / (values[0] + 0.05)

        pairs = (
            ("#F3F0E7", "#050706"),
            ("#C4CFC6", "#050706"),
            ("#E5B995", "#211914"),
            ("#B8DCC0", "#101C16"),
            ("#D8BFF6", "#21172B"),
            ("#F0D3B9", "#17130F"),
            ("#D7B77F", "#090E0B"),
            ("#A9DCE1", "#090E0B"),
            ("#E5F0E4", "#090E0B"),
        )
        palette = CSS + CONTEXT_CSS
        for foreground, background in pairs:
            self.assertIn(foreground, palette)
            self.assertIn(background, palette)
            self.assertGreaterEqual(contrast(foreground, background), 4.5,
                                    f"{foreground} on {background}")

    def test_primary_touch_targets_are_at_least_44px(self):
        self.assertIn("width:2.85rem", CSS)
        self.assertIn("height:2.85rem", CSS)
        self.assertIn(".service-cta{min-height:44px", CSS)
        self.assertIn(".footer-links a{min-height:44px}", CONTEXT_CSS)
        self.assertIn(".practice-link{min-height:44px", CSS)

    def test_featured_research_links_and_maturity_are_evidence_bound(self):
        for phrase in (
            "SELECTED RESEARCH RECORDS", "The Land Before Kenya",
            "XR &amp; Spatial Computing", "Movement Notation &amp; Interoperability",
            "IKAI Mirror M1", "RESEARCH · WORKING FRAMEWORK",
            "RESEARCH · ARCHITECTURE UPDATE", "RESEARCH · PROPOSED VALIDATION",
            "No XR device qualification", "No parser, converter",
            "No hardware has been selected, assembled or qualified",
            "LIVE = available in the stated scope", "UNKNOWN = evidence is insufficient"
        ):
            self.assertIn(phrase, HTML)
        for url in (
            "THE-LAND-BEFORE-KENYA-MASTER-SYNTHESIS-2026-12-11.md",
            "WARENA-XR-SPATIAL-COMPUTING-AND-RSI-UPDATE-2026-12-14.md",
            "GENJE-MOVEMENT-NOTATION-AND-INTEROPERABILITY-VALIDATION-2026-11-24.md",
            "IKAI-MIRROR-M1-ENGINEERING-VALIDATION-2026-11-18.md"
        ):
            self.assertIn(url, HTML)

    def test_nakebusen_service_selection_and_booking_sequence(self):
        for phrase in (
            "Choose the closest fit.", "Already wear locs?",
            "Have an established Sisterlocs installation?",
            "Looking for artificial locs?", "A person confirms suitability",
            "NAKEBUSEN confirms the appointment directly",
            "Payment does not confirm an appointment",
            "Make the first message useful."
        ):
            self.assertIn(phrase, HTML)
        self.assertIn('<h3>Confirm</h3>', HTML)
        self.assertNotIn('<h3>Care</h3><p>Your appointment is confirmed directly.', HTML)

    def test_closing_has_two_distinct_audience_routes(self):
        closing = HTML[HTML.index('<section class="closing"'):HTML.index('</section>', HTML.index('<section class="closing"'))]
        self.assertIn("Start where", closing)
        self.assertIn('href="#nakebusen">VIEW LOC CARE + PRICES', closing)
        self.assertIn('href="#ideas">EXPLORE RESEARCH &amp; PROJECTS', closing)

    def test_privacy_copy_does_not_overclaim_no_data_processing(self):
        self.assertIn("details you choose to send are used to respond to your enquiry", HTML)
        self.assertIn("that service's own privacy terms also apply", HTML)
        self.assertNotIn("no data is processed", HTML.lower())

    def test_amoled_surfaces_and_navigation_spacing(self):
        self.assertIn("background:rgba(0,0,0,.92)", CONTEXT_CSS)
        self.assertIn("background:#050706", CONTEXT_CSS)
        self.assertIn(".participate .connect-grid a{color:#E5F0E4}", CONTEXT_CSS)
        self.assertIn(".practices .boundary-note strong{color:#F3F0E7}", CONTEXT_CSS)
        self.assertIn("scroll-padding-bottom:2rem", CSS)
        self.assertNotIn("scroll-padding-bottom:7.4rem", CSS)

    def test_primary_actions_name_the_destination(self):
        for label in ("VIEW LOC CARE + PRICES",
                      "Enquire about Retouch & Styling",
                      "Enquire about Sisterlocs Retie",
                      "Enquire about Artificial Locs Installation",
                      "View loc-care services &amp; prices"):
            self.assertIn(label, HTML)

    def test_mobile_dock_has_four_clear_routes_and_accessible_spacing(self):
        self.assertIn('class="mobile-dock" aria-label="Quick destinations"', HTML)
        for href, label in (("#nakebusen", "LOCS"), ("#warena", "TECH"),
                            ("#ideas", "WORK"), ("#connect", "CONTACT")):
            self.assertIn(f'href="{href}"', HTML)
            self.assertIn(f"<span>{label}</span>", HTML)
        self.assertIn("min-height:50px", CONTEXT_CSS)
        self.assertIn("env(safe-area-inset-bottom)", CONTEXT_CSS)
        self.assertIn("prefers-reduced-transparency:reduce", CONTEXT_CSS)
        self.assertIn("forced-colors:active", CONTEXT_CSS)
        self.assertIn("padding-bottom:calc(7.25rem", CONTEXT_CSS)
        self.assertIn("max-width:720px", CONTEXT_CSS)


    def test_search_and_social_titles_match_visible_positioning(self):
        self.assertIn('<title>FELOH — GENJE ZA WARENA | The Pursuit of Greatness</title>', HTML)
        self.assertIn('<meta property="og:title" content="FELOH — GENJE ZA WARENA | The Pursuit of Greatness">', HTML)
        self.assertIn('<meta name="twitter:title" content="FELOH — GENJE ZA WARENA | The Pursuit of Greatness">', HTML)
        self.assertNotIn('og:title" content="FELOH — GENJE ZA WARENA | The Black Pearl"', HTML)

    def test_payment_details_are_requested_after_human_agreement(self):
        self.assertIn("PAYMENT AFTER AGREEMENT", HTML)
        self.assertIn("Buy Goods Till", HTML)
        self.assertIn("3511456", HTML)
        self.assertIn("FELIX LWOVA", HTML)
        self.assertIn("verify that the M-PESA confirmation screen displays merchant", HTML)
        self.assertIn("correct amount", HTML)
        self.assertIn("Never share your M-PESA PIN or one-time code", HTML)
        self.assertIn("cancel the transaction", HTML)
        self.assertIn("Payment does not book or confirm an appointment", HTML)

    def test_privacy_expectations_are_disclosed(self):
        self.assertIn("no enquiry form or analytics scripts", HTML)
        self.assertIn("that service's own privacy terms also apply", HTML)
        self.assertIn("Photos are optional and are not permission to publish", HTML)
        self.assertIn("Privacy%20request", HTML)

if __name__ == "__main__":
    unittest.main(verbosity=2)
