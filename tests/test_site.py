#!/usr/bin/env python3
"""Dependency-free structural, factual and publication checks for the Don Feloh site."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
HTML = (ROOT / "index.html").read_text(encoding="utf-8")
CSS = (ROOT / "assets/css/site.css").read_text(encoding="utf-8")


class SiteParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.hrefs = []
        self.h1 = 0
        self.dock = False
        self.dock_links = []
        self.in_dock = False
        self.scripts = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.hrefs.append(attrs["href"])
            if self.in_dock:
                self.dock_links.append(attrs["href"])
        if tag == "h1":
            self.h1 += 1
        if tag == "script":
            self.scripts += 1
        if tag == "nav" and attrs.get("class") == "floating-dock":
            self.dock = True
            self.in_dock = True

    def handle_endtag(self, tag):
        if tag == "nav" and self.in_dock:
            self.in_dock = False


class PublicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parser = SiteParser()
        cls.parser.feed(HTML)

    def test_one_page_and_semantic_identity(self):
        self.assertEqual(1, len(list(ROOT.glob("*.html"))))
        self.assertIn('<html lang="en">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(1, self.parser.h1)
        self.assertIn('<span class="brand-name">NAKEBUSEN</span>', HTML)
        self.assertIn('<span class="brand-powered">WARENA POWERED</span>', HTML)
        self.assertIn('<span class="brand-sub lang-en" lang="en">GRACE · GRIT · GLORY</span>', HTML)
        self.assertIn("Thoughtful loc care, reties and styling — shaped around your hair, your preferences and your way.", HTML)
        self.assertIn("Loc care in", HTML)
        self.assertIn("Enquire on WhatsApp", HTML)
        self.assertIn("Explore services &amp; prices", HTML)
        self.assertIn("Beside King's Square · Kisumu Road · Eldoret Town, Kenya", HTML)
        self.assertIn("WARENA provides technical capability.", HTML)
        self.assertIn("IKAI is reflective-computing research; GENJE is creative practice.", HTML)
        self.assertIn("NAKEBUSEN · WARENA POWERED", HTML)
        self.assertIn("WARENA POWERED", HTML)
        self.assertIn("GRACE — NAKEBUSEN", HTML)
        self.assertIn("GRIT — WARENA", HTML)
        self.assertIn("AUTHORSHIP · DON FELOH", HTML)
        self.assertIn("GLORY — GENJE / GENJENESS", HTML)
        self.assertIn("Creative expression", HTML)
        self.assertIn("@donfelohke · #HisGenjeness", HTML)
        self.assertIn("GENJE ZA WARENA", HTML)
        self.assertIn("BEAUTIFUL ROOTS. SOVEREIGN SYSTEMS.", HTML)
        self.assertIn("GRACE · GRIT · GLORY", HTML)
        self.assertIn("Beautiful roots.", HTML)
        self.assertIn("Sovereign systems.", HTML)
        self.assertIn("Loc care in Eldoret", HTML)
        self.assertIn("Enquire directly with NAKEBUSEN", HTML)
        self.assertIn("Retouch &amp; Styling and Sisterlocs Retie are starting prices;", HTML)
        self.assertIn("Need GNU/Linux, computer or network support?", HTML)
        self.assertNotIn("Practical GNU/Linux, computer and network support is also available through WARENA.", HTML)
        self.assertIn("PUBLISHED PRICES", HTML)
        self.assertIn("Retouch &amp; Styling and Sisterlocs Retie are starting prices.", HTML)
        self.assertIn("Bei za Retouch &amp; Styling na Sisterlocs Retie ni za kuanzia.", HTML)
        self.assertIn("KES 700", HTML)
        self.assertIn("KES 1,500", HTML)
        self.assertIn("KES 3,500", HTML)
        self.assertIn("Utunzaji wa loc, kukaza upya na mitindo — kwa umakini, kwa kuzingatia nywele zako na mapendeleo yako.", HTML)
        self.assertIn("Uliza kupitia WhatsApp", HTML)
        self.assertIn("Practical GNU/Linux, computer and network support for individuals, homes, businesses and organisations.", HTML)
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))
        self.assertIn("Founder, NAKEBUSEN · Founder &amp; CTO, WARENA · Loctician · Creative Technologist", HTML)
        self.assertIn("Reuse first", HTML)
        self.assertIn("Human decisions remain authoritative.", HTML)
        self.assertIn("E-Genge", HTML)

    def test_fragment_integrity(self):
        ids = self.parser.ids
        self.assertEqual(len(ids), len(set(ids)), "HTML IDs must be unique")
        required = {
            "top", "main", "nakebusen", "services", "crown", "service-retouch",
            "service-sisterlocs", "service-artificial", "booking", "code", "digital",
            "don-feloh", "ikai", "genje", "feloh-corpus",
            "kiswahili", "connect", "footer",
        }
        self.assertTrue(required.issubset(set(ids)))
        for href in self.parser.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], ids, f"Unresolved fragment: {href}")

    def test_hero_prioritises_loc_care_and_preserves_the_wider_work_route(self):
        self.assertIn('class="button button-primary" href="https://wa.me/254719635415?text=Hello%20NAKEBUSEN.%20I%20would%20like%20to%20enquire%20about%20loc%20care%20in%20Eldoret."', HTML)
        self.assertIn('class="text-link" href="#services">Explore services &amp; prices', HTML)
        self.assertIn('class="button button-primary" href="https://wa.me/254719635415?text=Habari%20NAKEBUSEN.%20Ningependa%20kuulizia%20huduma%20za%20loc%20Eldoret."', HTML)
        self.assertIn('class="text-link" href="#services">Tazama huduma na bei', HTML)
        self.assertIn("Beautiful roots.", HTML)
        self.assertIn("Sovereign systems.", HTML)
        self.assertIn("YOUR BEAUTY ° YOUR WAY.", HTML)
        self.assertIn('<title>NAKEBUSEN | Loc Care in Eldoret · WARENA Powered</title>', HTML)
        self.assertIn('<meta property="og:title" content="NAKEBUSEN | Loc Care in Eldoret · WARENA Powered">', HTML)
        self.assertIn('<span class="brand-name">NAKEBUSEN</span>', HTML)
        self.assertIn('<span class="brand-powered">WARENA POWERED</span>', HTML)
        self.assertIn("Availability, scope, feasibility, schedule and cost are agreed per engagement through NAKEBUSEN.", HTML)
        self.assertIn("Artificial Locs Installation is fixed at KES 3,500.", HTML)
        self.assertIn('href="https://wa.me/254719635415"', HTML)

    def test_nakebusen_anchor_targets_the_commercial_section(self):
        self.assertIn('<section class="hero section hero-identity" id="home">', HTML)
        self.assertIn('<section class="section locs-section" id="services">', HTML)
        self.assertIn('<span id="nakebusen" class="anchor-point" aria-hidden="true"></span>', HTML)
        self.assertGreater(HTML.index('id="nakebusen"'), HTML.index('id="services"'))

    def test_mobile_navigation_is_exactly_three_items(self):
        self.assertTrue(self.parser.dock)
        self.assertEqual(["#crown", "#code", "#connect"], self.parser.dock_links)
        self.assertIn("grid-template-columns:repeat(3,minmax(0,1fr))", CSS)
        dock_rule = next(line for line in CSS.splitlines() if line.startswith(".floating-dock{"))
        self.assertIn("grid-template-columns:repeat(3,minmax(0,1fr))", dock_rule)
        self.assertNotIn("repeat(4", dock_rule)

    def test_language_switch_is_static_and_bilingual(self):
        self.assertIn('id="language-en"', HTML)
        self.assertIn('id="language-sw"', HTML)
        self.assertIn('lang="sw"', HTML)
        self.assertIn('lang="en"', HTML)
        self.assertIn("#language-sw:checked~main .lang-en", CSS)
        self.assertIn("#language-sw:checked~main .lang-sw", CSS)
        self.assertIn("#language-sw:checked~footer .lang-en", CSS)
        self.assertIn("#language-sw:checked~footer .lang-sw", CSS)
        self.assertIn("#language-sw:checked~header .lang-sw", CSS)
        self.assertIn("#language-sw:checked~.floating-dock .lang-sw", CSS)
        self.assertIn("#language-sw:checked~.skip-link .lang-sw", CSS)
        self.assertIn("Ruka hadi kwenye maudhui", HTML)
        self.assertIn("Choose language / Chagua lugha", HTML)
        self.assertNotIn("<script", HTML.lower())
        self.assertEqual(0, self.parser.scripts)

    def test_digital_section_uses_engagement_framing(self):
        self.assertIn("PRACTICAL ENGAGEMENTS", HTML)
        self.assertIn("HUDUMA NA UWEZO", HTML)
        self.assertIn("Availability, scope, feasibility, schedule and cost are agreed per engagement through NAKEBUSEN.", HTML)
        self.assertIn("Upatikanaji, upeo wa kazi, uwezekano, ratiba na gharama hukubaliwa kwa kila kazi kupitia NAKEBUSEN.", HTML)
        self.assertNotIn("CAPABILITY AREAS", HTML)
        self.assertNotIn("These are capability areas, not a guarantee", HTML)
        self.assertIn(
            "https://github.com/donfelohke/feloh-corpus",
            HTML,
        )
        self.assertNotIn("FELOH-FOUNDATIONAL-CASE-AND-EVIDENCE-PROGRAMME", HTML)

    def test_service_prices_match_current_starting_and_fixed_prices(self):
        webcopy = (ROOT / "docs/WEBCOPY.md").read_text(encoding="utf-8")
        for amount in ("KES 700", "KES 1,500", "KES 3,500"):
            self.assertIn(amount, HTML)
            self.assertIn(amount, webcopy)
        self.assertIn("KES 700", HTML + webcopy)
        self.assertIn("KES 1,500", HTML + webcopy)
        self.assertIn("KES 700+", HTML + webcopy)
        self.assertIn("KES 1,500+", HTML + webcopy)
        self.assertNotIn("KES 3,500+", HTML + webcopy)
        self.assertIn("PUBLISHED PRICES", HTML)
        self.assertIn("BEI ZILIZOCHAPISHWA", HTML)
        self.assertNotIn("Published prices are indicative", HTML)
        self.assertNotIn("Bei zilizochapishwa ni za kuanzia", HTML)
        self.assertIn("Enquire directly with NAKEBUSEN", HTML)

    def test_biography_and_business_history_are_separate(self):
        self.assertNotIn("My roots are in Kanamkemer", HTML)
        self.assertNotIn("Mizizi yangu ni Kanamkemer", HTML)
        self.assertNotIn("My roots are in Lodwar", HTML)
        self.assertIn("NAKEBUSEN began in Lodwar, Turkana County, and its loc-care practice continues in Eldoret.", HTML)
        self.assertIn("NAKEBUSEN ilianza Lodwar", HTML)
        self.assertIn("I’m Felix Lwova, known as Don Feloh. I founded NAKEBUSEN and WARENA; my work spans loc care, GNU/Linux systems and creative technology.", HTML)
        self.assertIn("Mimi ni Mkenya. Ninaitwa Felix Lwova, Don Feloh. Kazi yangu inahusisha utunzaji wa loc, mifumo ya GNU/Linux na teknolojia ya ubunifu.", HTML)
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))

    def test_service_scope_has_no_unapproved_inclusions(self):
        self.assertIn("For maintenance and styling of locs you already have.", HTML)
        self.assertIn("For retightening an established Sisterlocs installation.", HTML)
        self.assertNotIn("Onyesha upya", HTML)
        self.assertIn("Matengenezo na upangaji wa loc", HTML)
        self.assertNotIn("MAWAZO NA TAFAKARI", HTML)
        self.assertNotIn("Misingi ya", HTML)
        self.assertNotIn("Vishawishi", HTML)
        self.assertNotIn("Worldview", HTML)
        self.assertNotIn("Opinion", HTML)
        self.assertNotIn("Influences", HTML)
        self.assertNotIn("Wash, retouch", HTML)
        self.assertNotIn("Wash, crocheted retie", HTML)
        self.assertNotIn("Kuosha, kukaza upya kwa crochet", HTML)

    def test_service_enquiry_links_are_distinct(self):
        hrefs = re.findall(r'<a class="service-link" href="([^"]+)"', HTML)
        self.assertEqual(6, len(hrefs))
        messages = [unquote(h.split("text=", 1)[1]) for h in hrefs]
        self.assertEqual(6, len(set(messages)))
        self.assertTrue(any("Retouch & Styling" in m for m in messages))
        self.assertTrue(any("Sisterlocs Retie" in m for m in messages))
        self.assertTrue(any("Artificial Locs Installation" in m for m in messages))
        self.assertTrue(all(h.startswith("https://wa.me/254719635415?text=") for h in hrefs))

    def test_business_payment_and_support_boundaries(self):
        for phrase in (
            "Beside King's Square", "Kisumu Road", "F743+R35", "wider Eldoret Town service area",
            "https://maps.app.goo.gl/QE9MTjQAUSx4DXGe6", "+254719635415", "mela9ine@proton.me",
            "3511456", "FELIX LWOVA", "Never share your M-PESA PIN",
            "This page does not confirm a booking or payment.", "Support Us",
            "separate from NAKEBUSEN service payments",
        ):
            self.assertIn(phrase, HTML)

    def test_public_research_and_creative_work_are_described_plainly(self):
        for phrase in (
            "GNU/Linux, computers", "FREEDOM IS A SYSTEM", "WARENA", "IKAI", "a Turkana female name meaning “home” in the founder-provided naming context", "independent linguistic and community validation remains a research question",
            "jina la kike la Kiturkana lenye maana ya “nyumbani”",
            "GENJE", "Genge-rooted creative practice", "E-Genge", "livecoding",
            "FELOH Corpus", "RESEARCH &amp; CREATIVE PRACTICE", "Research &amp;<br><em>creative practice.</em>",
        ):
            self.assertIn(phrase, HTML)
        for removed_phrase in (
            "ONE AUTHOR / FOUR PRACTICES", "Different purposes. Shared ground.",
            "Freedom is lived through human agency",
            "Knowledge must answer to evidence", "Dignity requires consent",
            "Sovereignty is the capacity", "Creative work should deepen life",
        ):
            self.assertNotIn(removed_phrase, HTML)

    def test_selected_research_records_are_linked_with_maturity_boundaries(self):
        research = HTML.split('<section class="section corpus-section"', 1)[1].split("</section>", 1)[0]
        self.assertEqual(3, research.count('<article class="research-detail-card"'))
        self.assertIn("IKAI · MIRROR · RESEARCH / WORK IN PROGRESS", research)
        self.assertIn("GENJE · EXPRESSION · CREATIVE PRACTICE", research)
        self.assertIn("FELOH CORPUS · GOVERNANCE · PROVENANCE", research)
        self.assertIn("https://github.com/donfelohke/Ikai", research)
        self.assertIn("https://github.com/donfelohke/Genje", research)
        self.assertIn("https://github.com/donfelohke/feloh-corpus", research)
        self.assertNotIn("donfelohke/Gallery", research)
        self.assertNotIn("IKAI-M1-OPTICAL-AND-DISPLAY-BENCH-ADDENDUM", research)
        self.assertNotIn("GENJE-MOVEMENT-NOTATION-AND-INTEROPERABILITY-VALIDATION", research)
        self.assertIn("no completed benchmark is claimed", HTML)

    def test_language_control_has_visible_keyboard_focus(self):
        self.assertIn("#language-en:focus-visible~header label[for=language-en]", CSS)
        self.assertIn("#language-sw:focus-visible~header label[for=language-sw]", CSS)
        self.assertIn("min-width:2.75rem;min-height:2.75rem", CSS)

    def test_homepage_avoids_repeated_identity_publications_and_contact_copy(self):
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))
        self.assertNotIn("I am Don Feloh, the human author behind these distinct practices.", HTML)
        self.assertNotIn("Mimi ni Don Feloh — mwanzilishi", HTML)
        self.assertNotIn("PRACTICE ARCHITECTURE", HTML)
        self.assertIn("hero-price-panel", HTML)
        self.assertNotIn("ONE AUTHOR · DISTINCT PRACTICES", HTML)
        self.assertNotIn("hero-signature", HTML)
        self.assertNotIn("Start with a", HTML)
        self.assertNotIn("Connected<br><em>practices.</em>", HTML)
        self.assertNotIn("Practical GNU/Linux, computer and network support is also available through WARENA.", HTML)
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))
        self.assertNotIn("hero-copy-secondary", HTML)
        self.assertNotIn("class=" + '"publications"', HTML)
        self.assertNotIn("SELECTED RESEARCH &amp; SOURCE RECORDS", HTML)
        self.assertNotIn("RESEARCH DOSSIER", HTML)
        self.assertNotIn("CREATIVE PRACTICE REPOSITORY", HTML)
        self.assertNotIn("Loc-care home calls may be arranged across the wider Eldoret Town service area, subject to confirmation", HTML)
        footer = HTML.split('<footer class="site-footer"', 1)[1].split("</footer>", 1)[0]
        self.assertNotIn('class="footer-business"', HTML)
        self.assertNotIn("Beside King's Square", footer)
        self.assertNotIn("F743+R35", footer)
        self.assertNotIn("+254 719 635 415", footer)
        self.assertNotIn("mela9ine@proton.me", footer)
        self.assertEqual(1, footer.count('href="https://github.com/donfelohke"'))
        connect = HTML.split('<section class="section connect-section"', 1)[1].split("</section>", 1)[0]
        self.assertIn("F743+R35", connect)
        self.assertIn("+254 719 635 415", connect)
        self.assertIn("mela9ine@proton.me", connect)

    def test_current_brand_palette_and_hybrid_surfaces(self):
        for token in (
            "--canvas:#F2EFEA", "--ink:#111111", "--forest:#123B2D",
            "--forest-deep:#033500", "--brand-ochre:#D4AF37",
            "--brand-terracotta:#E2725B", "--glass-blur:28px",
            "--glass-saturation:180%",
        ):
            self.assertIn(token, CSS)
        self.assertIn("background:var(--surface)", CSS)
        self.assertIn("background:var(--soft)", CSS)
        self.assertIn("animation:glass-drift 32s", CSS)
        self.assertIn("animation:glass-drift 36s", CSS)

    def test_glass_terminal_visual_system(self):
        self.assertIn("backdrop-filter:blur(var(--glass-blur)) saturate(var(--glass-saturation))", CSS)
        self.assertIn("--glass-top:rgba(18,59,45,.82)", CSS)
        self.assertIn("--glass-dock:rgba(17,17,17,.84)", CSS)
        self.assertIn("@keyframes glass-drift", CSS)
        self.assertIn("animation:glass-drift", CSS)
        self.assertIn("Cormorant Garamond", CSS)
        self.assertIn(".hero h1{max-width:9ch;color:#F2EFEA", CSS)
        self.assertIn(".hero .location{color:rgba(242,239,234,.82)}", CSS)
        self.assertIn(".hero-price-panel{", CSS)
        self.assertIn("background:#214B3B", CSS)
        self.assertNotIn(".hero:before", CSS)
        self.assertNotIn("radial-gradient(ellipse at 82% 18%", CSS)
        self.assertNotRegex(CSS, r"\.hero-price-panel\{[^}]*backdrop-filter")
        self.assertIn("background:var(--surface)", CSS)
        self.assertIn("background:var(--soft)", CSS)
        self.assertNotIn("rgba(255,253,248,.78)", CSS)
        self.assertNotIn("rgba(230,218,194,.62)", CSS)
        self.assertNotIn("rgba(233,225,211,.82)", CSS)
        self.assertNotIn("rgba(27,34,28,.97)", CSS)
        self.assertIn("PUBLISHED PRICES", HTML)
        self.assertNotIn(".hero-glass-panel", CSS)
        self.assertIn(".hero .brand-lockup{", CSS)
        self.assertIn(".brand-powered{", CSS)
        self.assertIn(".brand-architecture{", CSS)
        self.assertIn(".brand-grit{", CSS)
        self.assertIn(".brand-glory{", CSS)
        self.assertIn("backdrop-filter:none;", CSS)
        self.assertIn("JetBrains Mono", CSS)
        self.assertIn("min-width:2.75rem;min-height:2.75rem", CSS)
        self.assertIn("prefers-reduced-transparency:reduce", CSS)
        self.assertIn("prefers-reduced-motion:reduce", CSS)

    def test_accessibility_and_responsive_design(self):
        self.assertIn('class="skip-link"', HTML)
        self.assertIn('aria-label="Primary navigation / Urambazaji mkuu"', HTML)
        self.assertIn("min-height:44px", CSS)
        self.assertIn(":focus-visible", CSS)
        self.assertIn("@media(prefers-reduced-motion:reduce)", CSS)
        self.assertIn("@media(prefers-reduced-transparency:reduce)", CSS)
        self.assertIn("env(safe-area-inset-bottom)", CSS)
        self.assertIn("@media(max-width:760px)", CSS)
        self.assertNotIn("fonts.googleapis.com", CSS)
        self.assertNotIn("@import", CSS)
        self.assertNotIn("googletagmanager", CSS.lower())
        self.assertFalse((ROOT / "package.json").exists())
        self.assertTrue((ROOT / "LICENSE").exists())

    def test_footer_language_parity_and_payment_safety(self):
        for phrase in (
            "MALIPO YA HUDUMA KWA MKONO · M-PESA", "Buy Goods",
            "GitHub repositories · @donfelohke",
            "Nambari ya Till", "Jina la akaunti / mfanyabiashara",
            "Usishiriki PIN yako ya M-PESA",
            "KAZI HURU · MSAADA WA HIARI", "Tuunge Mkono",
            "Uliza kuhusu kusaidia kazi",
        ):
            self.assertIn(phrase, HTML)
        self.assertIn('class="lang-en" lang="en"', HTML)
        self.assertIn('class="lang-sw" lang="sw"', HTML)
        self.assertEqual(2, HTML.count("<dd>3511456</dd>"))
        footer = HTML.split('<footer class="site-footer"', 1)[1].split("</footer>", 1)[0]
        self.assertNotIn("Beside King's Square", footer)
        self.assertNotIn("F743+R35", footer)
        self.assertEqual(1, footer.count('href="https://github.com/donfelohke"'))
        self.assertIn("grid-template-columns:repeat(2,minmax(0,1fr))", CSS)
        self.assertIn("separate from NAKEBUSEN service payments", HTML)
        self.assertIn("Ni tofauti na malipo ya huduma za NAKEBUSEN", HTML)

    def test_social_metadata_is_accurate_and_has_no_unapproved_image(self):
        for phrase in (
            'property="og:type" content="website"',
            'property="og:site_name" content="NAKEBUSEN · WARENA POWERED"',
            'property="og:title" content="NAKEBUSEN | Loc Care in Eldoret · WARENA Powered"',
            'name="twitter:title" content="NAKEBUSEN | Loc Care in Eldoret · WARENA Powered"',
            'property="og:url" content="https://donfelohke.github.io/"',
            'property="og:locale" content="en_KE"',
            'property="og:locale:alternate" content="sw_KE"',
            'name="twitter:card" content="summary"',
            'name="twitter:description" content="Loc care in Eldoret from NAKEBUSEN, with published prices and direct enquiries. WARENA enables practical technical work."',
            'name="description"',
        ):
            self.assertIn(phrase, HTML)
        self.assertNotIn('property="og:image"', HTML)
        self.assertNotIn('name="twitter:image"', HTML)
        self.assertIn("<title>NAKEBUSEN | Loc Care in Eldoret · WARENA Powered</title>", HTML)
        self.assertIn("Sisterlocs Retie", HTML)
        self.assertIn("Artificial Locs Installation", HTML)
        self.assertIn("https://github.com/donfelohke/feloh-corpus", HTML)
        self.assertNotIn("FELOH-FOUNDATIONAL-CASE-AND-EVIDENCE-PROGRAMME", HTML)
        self.assertIn('class="button button-primary" href="https://wa.me/254719635415?text=Hello%20NAKEBUSEN.%20I%20would%20like%20to%20enquire%20about%20loc%20care%20in%20Eldoret."', HTML)
        self.assertIn('class="text-link" href="#services">Explore services &amp; prices', HTML)
        self.assertIn('class="button button-primary" href="https://wa.me/254719635415?text=Habari%20NAKEBUSEN.%20Ningependa%20kuulizia%20huduma%20za%20loc%20Eldoret."', HTML)
        self.assertIn('class="text-link" href="#services">Tazama huduma na bei', HTML)
        self.assertIn("YOUR BEAUTY ° YOUR WAY.", HTML)
        self.assertIn('media="(prefers-color-scheme: light)"', HTML)
        self.assertIn('media="(prefers-color-scheme: dark)"', HTML)
        self.assertNotIn('rel="icon"', HTML)
        self.assertNotIn("favicon.svg", HTML)

    def test_pages_artifact_uses_explicit_public_allowlist(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("Stage approved public files", workflow)
        self.assertIn("cp index.html _site/index.html", workflow)
        self.assertIn("cp assets/css/site.css _site/assets/css/site.css", workflow)
        self.assertIn("path: _site", workflow)
        self.assertNotIn("path: .", workflow)

    def test_sitemap_is_one_page(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertEqual(1, sitemap.count("<loc>"))

    def test_publication_register_table_is_well_formed(self):
        register = (ROOT / "docs/PUBLICATION-REGISTER.md").read_text(encoding="utf-8")
        self.assertNotIn("|-------------|n|", register)
        self.assertIn("Research dossier", register)
        self.assertIn("Creative-practice source repository", register)

    def test_public_facts_register_records_business_origin_separately(self):
        register = (ROOT / "docs/PUBLIC-FACTS-REGISTER.md").read_text(encoding="utf-8")
        self.assertIn("| PF-034 | NAKEBUSEN began in Lodwar", register)
        self.assertLess(register.index("| PF-034 |"), register.index("## Publication controls"))
        self.assertIn("keep distinct from founder biography", register)


    def test_content_depth_and_operational_boundaries(self):
        for phrase in (
            "Not sure which service", "Retightening", "established Sisterlocs installation",
            "What to include in your message", "exact work is agreed after we discuss their condition.",
            "A responsible technical engagement", "Discover", "Change &amp; verify",
            "Handover", "Do not send passwords, private keys, PINs or one-time codes",
            "Permission is required before anyone accesses, copies, moves or deletes client data.",
            "IKAI · MIRROR · RESEARCH / WORK IN PROGRESS", "A mirror, not a judge.",
            "No released mirror, validated sensor pipeline or deployed beauty-tech system is claimed.",
            "GENJE · EXPRESSION · CREATIVE PRACTICE", "Choreohacking",
            "FELOH CORPUS · GOVERNANCE · PROVENANCE", "One corpus. Many views.",
        ):
            self.assertIn(phrase, HTML)
        self.assertIn("Huhitaji kujitambua mwenyewe", HTML)
        self.assertIn("Usitume nywila, funguo za siri, PIN", HTML)
        self.assertIn("Hakuna kazi au gharama ya ziada inayopaswa kudhaniwa.", HTML)
        self.assertIn(".service-guide{", CSS)
        self.assertIn(".digital-method{", CSS)
        self.assertIn(".research-detail-grid{", CSS)
        self.assertIn("grid-template-columns:repeat(4,minmax(0,1fr))", CSS)
        self.assertNotIn("KES 400", HTML)
        self.assertNotIn("Manicure &amp; pedicure", HTML)
        self.assertNotIn("guaranteed outcome", HTML)
        self.assertIn("not proof of a released performance system, motion-capture pipeline or completed work.", HTML)
        self.assertEqual(1, HTML.count("ONLY NAKEBUSEN TRANSACTS."))


    def test_faq_privacy_and_customer_boundaries(self):
        for phrase in (
            'id="service-faq"', "Does an enquiry confirm an appointment?",
            "Are additional materials or work automatically included?",
            "Is Sisterlocs Retie a new installation?", "Can I request a home call?",
            "No standard duration is published.", "Your image is yours",
            "A photo shared to discuss a service is not permission to publish it.",
            "NAKEBUSEN does not diagnose scalp or medical conditions",
            "This page does not confirm a booking or payment.",
        ):
            self.assertIn(phrase, HTML)
        self.assertIn("Huduma nyingine za urembo au kucha zimeorodheshwa hapa?", HTML)
        self.assertIn("Picha unayotuma kujadili huduma si ruhusa ya kuichapisha.", HTML)
        self.assertIn(".faq-grid{", CSS)
        self.assertIn(".customer-care-grid{", CSS)
        self.assertNotIn("No API", HTML)
        self.assertNotIn("STK push", HTML)


    def test_page_hierarchy_and_customer_journey(self):
        self.assertIn('class="page-index"', HTML)
        for target in ("#services", "#code", "#connect", "#don-feloh"):
            self.assertIn(f'href="{target}"', HTML)
        self.assertIn("Loc care &amp; prices", HTML)
        self.assertIn("Contact &amp; location", HTML)
        self.assertIn("How an appointment", HTML)
        self.assertIn("<strong>Choose:</strong>", HTML)
        self.assertIn("<strong>Describe:</strong>", HTML)
        self.assertIn("<strong>Agree:</strong>", HTML)
        self.assertIn("<strong>Confirm:</strong>", HTML)
        self.assertIn("An enquiry does not confirm a booking.", HTML)
        self.assertIn("Availability and final terms are agreed directly.", HTML)
        order = [HTML.index('id="services"'), HTML.index('id="code"'), HTML.index('id="connect"'), HTML.index('id="don-feloh"'), HTML.index('id="projects"')]
        self.assertEqual(order, sorted(order))
        self.assertIn("Research &amp;<br><em>creative practice.</em>", HTML)
        self.assertIn("Utafiti na<br><em>ubunifu.</em>", HTML)
        self.assertIn(".page-index-inner{", CSS)
        self.assertIn("page-index a:focus-visible", CSS)



    def test_static_delivery_has_no_javascript_or_remote_embeds(self):
        self.assertNotRegex(HTML, r"(?is)<script\b")
        self.assertNotRegex(HTML, r"(?i)\son[a-z]+\s*=")
        self.assertNotRegex(HTML, r"(?i)href\s*=\s*['\"]javascript:")
        self.assertNotRegex(HTML, r"(?is)<iframe\b")
        self.assertNotRegex(CSS, r"(?i)@import\s+url")

    def test_starting_and_fixed_public_prices_match_all_authoritative_publication_records(self):
        catalogue = (ROOT / "docs/SERVICE-CATALOG.md").read_text(encoding="utf-8")
        facts = (ROOT / "docs/PUBLIC-FACTS-REGISTER.md").read_text(encoding="utf-8")
        webcopy = (ROOT / "docs/WEBCOPY.md").read_text(encoding="utf-8")
        publication_records = "\n".join((HTML, catalogue, facts, webcopy))

        for service, amount in (
            ("Retouch & Styling", "700+"),
            ("Sisterlocs Retie", "1,500+"),
            ("Artificial Locs Installation", "3,500"),
        ):
            self.assertIn(service, catalogue)
            self.assertIn(f"| {service} | **{amount}** |", catalogue)

        for fact in (
            "| PF-017 | Retouch & Styling starting price KES 700+",
            "| PF-018 | Sisterlocs Retie starting price KES 1,500+",
            "| PF-019 | Artificial Locs Installation published price KES 3,500",
        ):
            self.assertIn(fact, facts)

        for amount in ("KES 700", "KES 1,500", "KES 3,500"):
            self.assertIn(amount, publication_records)
        self.assertIsNone(
            re.search(r"KES\s+3,500\+", publication_records),
            "Artificial Locs Installation is fixed and must not carry a plus sign.",
        )

if __name__ == "__main__":
    unittest.main(verbosity=2)
