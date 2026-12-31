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
        order = ["home", "nakebusen", "visit", "work", "github"]
        positions = [HTML.index('id="' + anchor + '"') for anchor in order]
        self.assertEqual(positions, sorted(positions))
        for phrase in ("Beautiful Roots.", "Considered care for established locs, Sisterlocs and new artificial loc installations.",
                       "Retouch. Retie. Install.", "Enquire on WhatsApp", "Call NAKEBUSEN", "View services &amp; prices",
                       "Explore selected work", "Independent-work collaboration",
                       "An enquiry does not confirm an appointment.",
                       "Your appointment is confirmed directly by NAKEBUSEN.",
                       "Any work outside a listed scope must be discussed and approved before proceeding."):
            self.assertIn(phrase, HTML)
        visit = (ROOT / "visit.html").read_text(encoding="utf-8")
        self.assertIn("Start with a conversation.", visit)
        self.assertIn("Location", visit)
        self.assertIn('href="visit.html"', HTML)

    def test_service_prices_and_routes(self):
        for anchor, price in (("service-retouch", "KES 700"),
                              ("service-sisterlocs", "KES 1,500"),
                              ("service-artificial", "KES 3,500")):
            self.assertIn('id="' + anchor + '"', HTML)
            self.assertEqual(HTML.count('<span class="price">' + price + '</span>'), 1)
        self.assertTrue(any(h.startswith("https://wa.me/254719635415") for h in self.page.hrefs))
        self.assertIn("tel:+254719635415", self.page.hrefs)
        self.assertNotIn("F743+R35", HTML)
        self.assertIn("Malel · Eldoret–Kapsabet / Kisumu Road (C39)", HTML)
        self.assertNotIn("Beside King's Square", HTML)
        self.assertIn("Get directions", HTML)
        self.assertIn("https://maps.app.goo.gl/iPBc4XQnNwXvuC2w8?g_st=ac", HTML)
        self.assertIn("home visit", HTML.lower())
        self.assertIn("materials included", HTML)
        self.assertIn("Braiding is not offered.", HTML)
        self.assertNotIn("Braiding is available on demand", HTML)
        self.assertIn("Huduma ya kusuka haipatikani.", HTML)
        self.assertNotIn("Huduma ya kusuka nywele hupatikana kwa maombi", HTML)
        self.assertNotIn("NAKEBUSEN does not offer braiding", HTML)

    def test_navigation_and_portfolio(self):
        for anchor in ("home", "nakebusen", "visit", "work"):
            self.assertIn("#" + anchor, self.page.hrefs)
        self.assertIn('class="action-dock"', HTML)
        self.assertIn('class="dock-wa"', HTML)
        self.assertIn('class="portfolio-disclosure" open', HTML)
        self.assertIn('<details class="support-panel">', HTML)
        self.assertIn('id="collaboration"', HTML)
        self.assertIn("ONLY NAKEBUSEN TRANSACTS commercially.", HTML)
        # Intentional negative fixtures: these legacy destinations must never appear in live HTML.
        for legacy in ("https://github.com/donfelohke/WARENA\"", "https://github.com/donfelohke/NAKEBUSEN\"", "https://github.com/donfelohke/Genje\"", "https://github.com/donfelohke/Ikai\"", "https://github.com/donfelohke/feloh-corpus\""):
            self.assertNotIn(legacy, HTML)
        self.assertIn("FELIX LWOVA", HTML)
        self.assertIn("3511456", HTML)
        self.assertNotIn("Buy Goods", HTML)
        self.assertIn("https://maps.app.goo.gl/iPBc4XQnNwXvuC2w8?g_st=ac", HTML)
        self.assertIn("Malel · Eldoret–Kapsabet / Kisumu Road (C39)", HTML)
        self.assertIn("Explore selected work", HTML)
        self.assertIn('id="feloh-orientation"', HTML)
        self.assertGreater(HTML.index('id="feloh-orientation"'), HTML.index('id="nakebusen"'))
        self.assertLess(HTML.index('id="feloh-orientation"'), HTML.index('id="visit"'))
        for phrase in ("One authorship. Five domains.", "Black-Afrika", "WARENA-Digital", "GENJE-Digital-Natives", "IKAI-Reflective-Computing", "NAKEBUSEN", "Research &amp; knowledge preservation", "Engineering &amp; technology", "Creative expression", "Research &amp; experimentation", "Commercial &amp; cultural expression", "Explore the practices", "Inspect selected work"):
            self.assertIn(phrase, HTML)
        self.assertIn("not loc-care client examples", HTML)
        self.assertIn("No device qualification or deployment is claimed", HTML)
        self.assertIn("Not a released product", HTML)
        practices = (ROOT / "practices.html").read_text(encoding="utf-8")
        work = (ROOT / "work.html").read_text(encoding="utf-8")
        for repo in ("WARENA-Digital", "GENJE-Digital-Natives", "Black-Afrika", "NAKEBUSEN-The-Black-Pearl", "IKAI-Reflective-Computing"):
            self.assertIn(repo, practices + work)

    def test_independent_work_is_non_financial(self):
        for name in ("index.html", "work.html"):
            page = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn("Independent-work correspondence is non-financial.", page)
            self.assertIn("does not solicit or accept donations, contributions or payments", page)
            self.assertIn("ONLY NAKEBUSEN TRANSACTS commercially.", page)
            self.assertNotIn("payment destination is still being verified", page)
            self.assertNotIn("Voluntary support for independent work", page)
            self.assertNotIn("Discuss independent-work support", page)
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn('data-sw="Mawasiliano kuhusu kazi huru si ya kifedha.', homepage)

    def test_language_and_accessibility(self):
        self.assertGreater(self.page.translations, 80)
        self.assertIn('class="language-toggle"', HTML)
        self.assertIn('aria-pressed="false"', HTML)
        self.assertIn('data-sw-aria-label=', HTML)
        self.assertIn('page.lang = language', HTML)
        css = (ROOT / "assets" / "css" / "site.css").read_text(encoding="utf-8")
        self.assertIn('focus-visible', css)
        self.assertIn('prefers-reduced-motion', css)
        self.assertIn('safe-area-inset-bottom', css)
        self.assertIn('.top .top-actions{display:flex;', css)
        self.assertIn('.action-dock>a.dock-wa .wa-mark', css)


    def test_eye_candy_copy_system(self):
        for phrase in ("Three clearly priced loc-care services in Eldoret", "Retouch & Styling", "Three distinct services.",
                       "Work. Evidence. Records.", "Systems with purpose.",
                       "Sound. Movement. Live code.", "Open the source.",
                       "Independent work. Non-financial collaboration.",
                       "BEAUTY × TECH × CREATIVE"):
            source = HTML + (ROOT / "docs" / "FELOH-EYE-CANDY-COPY-DOCTRINE-2026-12-23.md").read_text(encoding="utf-8")
            self.assertIn(phrase, source)
        self.assertIn("FELOH · NAKEBUSEN | Loc Care &amp; Independent Work", HTML)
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


    def test_top_and_dock_component_layer(self):
        css_path = ROOT / "assets" / "css" / "top-dock-2026-12-29.css"
        self.assertTrue(css_path.is_file())
        css = css_path.read_text(encoding="utf-8")
        for selector in (".top{", ".top .top-left-group", ".top .top-mid", ".top .top-right-group",
                         ".action-dock{", ".action-dock .dock-links a[aria-current=\"page\"]",
                         "env(safe-area-inset-top", "env(safe-area-inset-bottom",
                         "prefers-reduced-motion:reduce", "prefers-reduced-transparency:reduce",
                         "forced-colors:active"):
            self.assertIn(selector, css)
        for name in ("index.html", "about.html", "nakebusen.html", "practices.html",
                     "work.html", "research.html", "visit.html"):
            page = (ROOT / name).read_text(encoding="utf-8")
            self.assertIn('href="assets/css/top-dock-2026-12-29.css"', page)
            self.assertIn('class="top-left-group"', page)
            self.assertIn('class="top-mid"', page)
            self.assertIn('class="top-right-group"', page)
            self.assertIn('class="action-dock"', page)
            self.assertIn('aria-label="WhatsApp NAKEBUSEN"', page)
            self.assertIn('class="wa-mark" aria-hidden="true"', page)
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp assets/css/top-dock-2026-12-29.css _site/assets/css/top-dock-2026-12-29.css", workflow)
        staged_check = workflow.split("for stylesheet in", 1)[1].split("done", 1)[0]
        self.assertIn('test -s "_site/assets/css/$stylesheet"', workflow)
        self.assertIn("top-dock-2026-12-29.css", staged_check)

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
        self.assertIn("FELOH · NAKEBUSEN | Loc Care &amp; Independent Work", HTML)
        self.assertIn("RESEARCH · SYNTHESIS IN PROGRESS", HTML)
        self.assertIn("RESEARCH · ARCHITECTURE STUDY", HTML)
        self.assertIn("PROPOSED · VALIDATION PROTOCOL", HTML)
        self.assertIn("IKAI · RESEARCH PLAN · NOT RELEASED", HTML)
        self.assertIn("Discuss WARENA", HTML)
        self.assertIn("Discuss GENJE", HTML)


    def test_multi_page_experience(self):
        expected = {
            "about.html": ("One authorship. Distinct responsibilities.", "Authorship · Scope"),
            "nakebusen.html": ("Beautiful Roots.", "KES 700"),
            "practices.html": ("Five practices. Clear boundaries.", "WARENA"),
            "work.html": ("Work you can inspect.", "Four records. Four different stages."),
            "visit.html": ("Start with a conversation.", "Eldoret · Kisumu Road"),
            "research.html": ("Research is a practice of making claims answerable.", "Before Africa"),
        }
        for filename, phrases in expected.items():
            page = (ROOT / filename).read_text(encoding="utf-8")
            self.assertIn('<html lang="en-KE">', page, filename)
            self.assertIn('<main id="main"', page, filename)
            self.assertEqual(page.count("<h1"), 1, filename)
            self.assertIn('assets/css/multipage-2026-12-29.css', page, filename)
            self.assertNotIn('class="site-nav"', page, filename)
            self.assertIn('class="action-dock"', page, filename)
            self.assertIn('class="wa-mark" aria-hidden="true">☎</span><span>WhatsApp</span>', page, filename)
            self.assertNotIn('>WA<span>WhatsApp</span>', page, filename)
            for phrase in phrases:
                self.assertIn(phrase, page, filename)
        css = ROOT / "assets" / "css" / "multipage-2026-12-29.css"
        self.assertTrue(css.is_file())
        self.assertNotIn("@import", css.read_text(encoding="utf-8"))
        workflow = (ROOT / ".github" / "workflows" / "pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp *.html _site/", workflow)
        self.assertIn("cp assets/css/multipage-2026-12-29.css", workflow)
        for page in ("nakebusen.html", "work.html", "visit.html"):
            content = (ROOT / page).read_text(encoding="utf-8")
            self.assertIn('aria-current="page"', content, page)
        for page in ("about.html", "practices.html", "research.html"):
            content = (ROOT / page).read_text(encoding="utf-8")
            self.assertNotIn('aria-current="page"', content, page)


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
        self.assertIn("Five FELOH repositories with distinct responsibilities", practices)
        self.assertNotIn("Three practices across care, engineering and creative expression", practices)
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


    def test_site_wide_language_runtime_is_loaded_and_resources_staged(self):
        public_pages = (
            "index.html", "about.html", "nakebusen.html", "practices.html",
            "research.html", "visit.html", "work.html", "404.html",
        )
        for filename in public_pages:
            page = (ROOT / filename).read_text(encoding="utf-8")
            with self.subTest(page=filename):
                self.assertIn('class="language-toggle"', page)
                self.assertIn('assets/js/site-language.js', page)
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        self.assertIn("cp assets/js/site-language.js _site/assets/js/site-language.js", workflow)
        self.assertIn("cp -R translations/. _site/translations/", workflow)
        runtime = (ROOT / "assets/js/site-language.js").read_text(encoding="utf-8")
        self.assertIn('const LANGUAGE_KEY = "feloh-language-preview"', runtime)
        self.assertIn('dictionary._meta?.status !== "DRAFT"', runtime)
        self.assertIn("editorial review", runtime)

if __name__ == "__main__":
    unittest.main()
