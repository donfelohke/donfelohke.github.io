#!/usr/bin/env python3
"""Regression checks for the customer-first static homepage."""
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
        self.tags = {}
        self.translations = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] = self.tags.get(tag, 0) + 1
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and "href" in attrs:
            self.hrefs.append(attrs["href"])
        if "data-sw" in attrs:
            self.translations += 1

class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.page = PageParser()
        cls.page.feed(HTML)

    def test_static_semantics(self):
        self.assertIn('<html lang="en-KE">', HTML)
        self.assertIn('<main id="main">', HTML)
        self.assertEqual(self.page.tags.get("h1"), 1)
        self.assertEqual(len(self.page.ids), len(set(self.page.ids)))
        self.assertEqual(self.page.tags.get("form", 0), 0)
        self.assertEqual(self.page.tags.get("script"), 2)
        self.assertIn('application/ld+json', HTML)
        self.assertIn('class="skip" href="#main"', HTML)
        for href in self.page.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], self.page.ids)

    def test_customer_journey(self):
        for phrase in ("Beautiful Roots.", "Retouch &amp; Styling · Sisterlocs Retie · Artificial Locs Installation.",
                       "Three loc-care services in Eldoret.", "Published prices.",
                       "Scope and the final total are agreed before work begins."):
            self.assertIn(phrase, HTML)
        self.assertIn('href="nakebusen.html"', HTML)
        services = (ROOT / "nakebusen.html").read_text(encoding="utf-8")
        visit = (ROOT / "visit.html").read_text(encoding="utf-8")
        self.assertIn("An enquiry is not a booking", services)
        self.assertIn("Start with a conversation.", visit)
        self.assertIn("F743+R35", visit)


    def test_service_prices_and_routes(self):
        services = (ROOT / "nakebusen.html").read_text(encoding="utf-8")
        visit = (ROOT / "visit.html").read_text(encoding="utf-8")
        for price, service in (("KES 700", "Retouch &amp; Styling"),
                               ("KES 1,500", "Sisterlocs Retie"),
                               ("KES 3,500", "Artificial Locs Installation")):
            self.assertIn(price, services)
            self.assertIn(service, services)
        self.assertIn("tel:+254719635415", services)
        self.assertIn("FELIX LWOVA", services)
        self.assertIn("3511456", services)
        self.assertIn("https://maps.app.goo.gl/iPBc4XQnNwXvuC2w8?g_st=ac", visit)
        self.assertIn("F743+R35", visit)
        self.assertIn("Eldoret", visit)
        self.assertIn("Eldoret–Kapsabet Road", visit)
        self.assertIn("King's Square Apartments", visit)
        self.assertIn("BECALYNE Hardware", visit)
        self.assertIn("Rift Valley Feed and Care", visit)
        self.assertIn("home-visit request", visit.lower())
        self.assertIn("materials included", services)
        self.assertIn("NAKEBUSEN does not offer braiding", services)
        self.assertNotIn("Braiding is available by private enquiry only", services)


    def test_navigation_and_portfolio(self):
        self.assertIn('class="action-dock"', HTML)
        self.assertIn('class="header-whatsapp"', HTML)
        work = (ROOT / "work.html").read_text(encoding="utf-8")
        for phrase in ("The Land Before Kenya", "XR &amp; Spatial Computing",
                       "Movement Notation &amp; Interoperability", "Compute Mirror",
                       "Support independent work", "ONLY NAKEBUSEN TRANSACTS commercially."):
            self.assertIn(phrase, work)
        self.assertIn("No device qualification or deployment is claimed", work)
        self.assertIn("It is not a completed or singular history", work)
        combined = "".join((ROOT / p).read_text(encoding="utf-8") for p in
                           ("index.html", "about.html", "nakebusen.html", "practices.html",
                            "work.html", "research.html", "visit.html"))
        for repo in ("WARENA-Digital", "GENJE-Digital-Natives", "Black-Afrika",
                     "NAKEBUSEN-The-Black-Pearl", "IKAI-Reflective-Computing"):
            self.assertIn("https://github.com/donfelohke/" + repo, combined)


    def test_language_and_accessibility(self):
        self.assertGreater(self.page.translations, 10)
        self.assertIn('class="language-toggle"', HTML)
        self.assertIn('aria-pressed="false"', HTML)
        self.assertIn('data-sw-aria-label=', HTML)
        self.assertIn('page.lang = language', HTML)
        css = (ROOT / "assets" / "css" / "site.css").read_text(encoding="utf-8")
        self.assertIn('focus-visible', css)
        self.assertIn('prefers-reduced-motion', css)
        self.assertIn('safe-area-inset-bottom', css)


    def test_eye_candy_copy_system(self):
        for phrase in ("Three loc-care services in Eldoret.", "Retouch & Styling", "Beautiful Roots.",
                       "Work you can inspect.", "Source first. Status visible.",
                       "Sound. Movement. Live code.", "Support the work. Keep transactions distinct.",
                       "BEAUTY × TECH × CREATIVE"):
            source = HTML + (ROOT / "work.html").read_text(encoding="utf-8") + (ROOT / "docs" / "FELOH-EYE-CANDY-COPY-DOCTRINE-2026-12-23.md").read_text(encoding="utf-8")
            self.assertIn(phrase, source)
        self.assertIn("NAKEBUSEN | Loc Care in Eldoret", HTML)
        self.assertNotIn("99.4%", HTML)
        self.assertNotIn("4,200+", HTML)

    def test_stylesheet_is_local_and_staged(self):
        stylesheet = ROOT / "assets" / "css" / "site.css"
        self.assertTrue(stylesheet.is_file())
        self.assertIn('<link rel="stylesheet" href="assets/css/site.css">', HTML)
        self.assertIn('<link rel="stylesheet" href="assets/css/designcopy-2026-12-29.css">', HTML)
        self.assertTrue((ROOT / "assets" / "css" / "designcopy-2026-12-29.css").is_file())
        self.assertNotIn("<style>", HTML)
        css = stylesheet.read_text(encoding="utf-8")
        self.assertNotIn("@import", css)
        self.assertNotIn("fonts.googleapis.com", css)
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp assets/css/site.css _site/assets/css/site.css", workflow)
        self.assertIn("cp assets/css/designcopy-2026-12-29.css _site/assets/css/designcopy-2026-12-29.css", workflow)

    def test_pages_build(self):
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp *.html _site/", workflow)
        self.assertIn("cp assets/css/multipage-2026-12-29.css _site/assets/css/multipage-2026-12-29.css", workflow)
        self.assertTrue((ROOT / "research.html").is_file())
        research = (ROOT / "research.html").read_text(encoding="utf-8")
        self.assertIn("Research Atlas · FELOH", research)
        self.assertIn("Before Africa", research)
        self.assertIn("Africa Today", research)
        self.assertIn("Becoming Africa", research)
        self.assertIn('id="outputs"', research)
        self.assertIn('id="contribute"', research)
        self.assertNotIn("github.com/donfelohke/feloh-corpus", research)
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        self.assertIn("https://donfelohke.github.io/research.html", sitemap)
        for page in ("about", "nakebusen", "practices", "work", "visit"):
            self.assertIn("https://donfelohke.github.io/" + page + ".html", sitemap)

    def test_page_by_page_editorial_blueprint(self):
        blueprint = ROOT / "docs" / "FELOH-PAGE-BY-PAGE-EDITORIAL-BLUEPRINT-2026-12-23.md"
        self.assertTrue(blueprint.is_file())
        blueprint_text = blueprint.read_text(encoding="utf-8")
        self.assertIn("Conversion hierarchy", blueprint_text)
        self.assertIn("Portfolio integrity", blueprint_text)
        self.assertIn("Independent work & collaboration", blueprint_text)
        self.assertIn("NAKEBUSEN | Loc Care in Eldoret", HTML)
        work = (ROOT / "work.html").read_text(encoding="utf-8")
        self.assertIn("BLACK-AFRIKA · SYNTHESIS IN PROGRESS", work)
        self.assertIn("WARENA · ARCHITECTURE STUDY", work)
        self.assertIn("GENJE · PROPOSED VALIDATION PROTOCOL", work)
        self.assertIn("IKAI · RESEARCH PLAN · NOT RELEASED", work)
        self.assertIn("Discuss a non-financial WARENA collaboration", work)
        self.assertIn("Discuss a non-financial GENJE collaboration", work)


    def test_multi_page_experience(self):
        expected = {
            "about.html": ("One authorship. Distinct responsibilities.", "Five specialist repositories"),
            "nakebusen.html": ("Beautiful Roots.", "KES 700"),
            "practices.html": ("Five practices. Clear boundaries.", "WARENA"),
            "work.html": ("Work you can inspect.", "Compute Mirror"),
            "visit.html": ("Start with a conversation.", "F743+R35"),
            "research.html": ("Research is a practice of making claims answerable.", "Before Africa"),
        }
        for filename, phrases in expected.items():
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn('<html lang="en-KE">', page, filename)
            self.assertIn('<main id="main"', page, filename)
            self.assertEqual(page.count("<h1"), 1, filename)
            self.assertIn('assets/css/multipage-2026-12-29.css', page, filename)
            self.assertIn('class="action-dock"', page, filename)
            for phrase in phrases:
                self.assertIn(phrase, page, filename)
        css = ROOT / "assets" / "css" / "multipage-2026-12-29.css"
        self.assertTrue(css.is_file())
        self.assertNotIn("@import", css.read_text(encoding="utf-8"))
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp *.html _site/", workflow)
        self.assertIn("cp assets/css/multipage-2026-12-29.css", workflow)
        for page in ("about.html", "nakebusen.html", "practices.html", "work.html", "visit.html"):
            content = (ROOT / page).read_text(encoding="utf-8")
            self.assertIn('aria-current="page"', content, page)


    def test_social_metadata_for_all_routes(self):
        canonical = {
            "index.html": "https://donfelohke.github.io/",
            "about.html": "https://donfelohke.github.io/about.html",
            "nakebusen.html": "https://donfelohke.github.io/nakebusen.html",
            "practices.html": "https://donfelohke.github.io/practices.html",
            "work.html": "https://donfelohke.github.io/work.html",
            "research.html": "https://donfelohke.github.io/research.html",
            "visit.html": "https://donfelohke.github.io/visit.html",
        }
        for filename, url in canonical.items():
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn(f'<link rel="canonical" href="{url}">', page, filename)
            self.assertIn('property="og:site_name" content="FELOH"', page, filename)
            self.assertIn(f'property="og:url" content="{url}"', page, filename)
            self.assertIn('property="og:locale" content="en_KE"', page, filename)
            self.assertIn('name="twitter:card" content="summary"', page, filename)
            self.assertIn('name="twitter:title"', page, filename)
            self.assertIn('name="twitter:description"', page, filename)
            self.assertIn('property="og:description"', page, filename)
            if filename != "index.html":
                self.assertNotIn('property="og:locale:alternate"', page, filename)
        practices = (ROOT / "practices.html").read_text(encoding="utf-8")
        self.assertIn("The triad expresses three central practices.", practices)
        self.assertNotIn("Four distinct practices", practices)

    def test_all_pages_preserve_canonical_ecosystem_and_image_free_boundary(self):
        canonical_repositories = {
            "donfelohke", "donfelohke.github.io", "Black-Afrika",
            "NAKEBUSEN-The-Black-Pearl", "WARENA-Digital",
            "GENJE-Digital-Natives", "IKAI-Reflective-Computing", "Gallery",
        }
        pages = ("index.html", "about.html", "nakebusen.html", "practices.html",
                 "work.html", "research.html", "visit.html")
        for filename in pages:
            source = (ROOT / filename).read_text(encoding="utf-8")
            self.assertNotRegex(source, r'<(?:img|svg|iframe)\b', filename)
            self.assertNotRegex(source, r'fonts[.](?:googleapis|gstatic)|cdn[.]|googletagmanager|google-analytics|gtag[(]', filename)
            destinations = re.findall(r'https://github[.]com/donfelohke/([A-Za-z0-9_.-]+)', source)
            for repository in destinations:
                self.assertIn(repository, canonical_repositories, f"{filename}: non-canonical repository {repository}")

    def test_ecosystem_register_uses_exact_repository_slugs(self):
        register = (ROOT / "docs" / "ECOSYSTEM.md").read_text(encoding="utf-8")
        canonical = (
            "donfelohke", "donfelohke.github.io", "Black-Afrika",
            "NAKEBUSEN-The-Black-Pearl", "WARENA-Digital",
            "GENJE-Digital-Natives", "IKAI-Reflective-Computing", "Gallery",
        )
        for slug in canonical:
            self.assertIn("https://github.com/donfelohke/" + slug, register)
        self.assertIn("FELOH-REPOSITORY-METADATA-STANDARD-2026-12-29.md", register)
        self.assertIn("ONLY NAKEBUSEN TRANSACTS", register)
        self.assertIn("Exact repository slug", register)

if __name__ == "__main__":
    unittest.main()
