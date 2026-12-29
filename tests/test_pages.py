#!/usr/bin/env python3
"""Cross-page contracts for the FELOH static public website."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ROUTES = {
    "index.html", "about.html", "nakebusen.html", "practices.html",
    "work.html", "research.html", "visit.html",
}

class AuditParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = {}
        self.ids = []
        self.hrefs = []
        self.current_pages = 0
        self.main_count = 0
        self.h1_count = 0
        self.images = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags[tag] = self.tags.get(tag, 0) + 1
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a" and attrs.get("href"):
            self.hrefs.append(attrs["href"])
        if attrs.get("aria-current") == "page":
            self.current_pages += 1
        if tag == "main":
            self.main_count += 1
        if tag == "h1":
            self.h1_count += 1
        if tag == "img":
            self.images += 1

class PublicPageContracts(unittest.TestCase):
    def test_all_routes_have_shared_page_contract(self):
        for route in sorted(ROUTES):
            source = (ROOT / route).read_text(encoding="utf-8")
            parser = AuditParser()
            parser.feed(source)
            with self.subTest(route=route):
                self.assertIn('<html lang="en-KE">', source)
                self.assertIn('<meta name="description"', source)
                self.assertIn('<link rel="canonical"', source)
                for stylesheet in (
                    "assets/css/site.css",
                    "assets/css/designcopy-2026-12-29.css",
                    "assets/css/multipage-2026-12-29.css",
                    "assets/css/page-refinement-2026-12-29.css",
                ):
                    self.assertIn(stylesheet, source)
                self.assertIn('class="skip" href="#main"', source)
                self.assertEqual(parser.main_count, 1)
                self.assertEqual(parser.h1_count, 1)
                self.assertEqual(parser.current_pages, 1)
                self.assertEqual(len(parser.ids), len(set(parser.ids)))
                self.assertEqual(parser.images, 0, "Public pages remain image-free.")
                for href in parser.hrefs:
                    if href.startswith("#"):
                        self.assertIn(href[1:], parser.ids, f"{route}: missing target {href}")

    def test_internal_page_links_resolve(self):
        for route in sorted(ROUTES):
            source = (ROOT / route).read_text(encoding="utf-8")
            parser = AuditParser()
            parser.feed(source)
            for href in parser.hrefs:
                if href.startswith(("https://", "http://", "mailto:", "tel:", "sms:", "data:")):
                    continue
                if href.startswith("#"):
                    continue
                path = href.split("#", 1)[0].split("?", 1)[0]
                if path:
                    with self.subTest(route=route, href=href):
                        self.assertTrue((ROOT / path).exists(), f"Broken local page or asset link: {href}")

    def test_five_canonical_repository_identities_are_explicit(self):
        sources = "".join((ROOT / p).read_text(encoding="utf-8")
                          for p in ("about.html", "practices.html", "work.html"))
        for name in (
            "Black-Afrika", "WARENA-Digital", "GENJE-Digital-Natives",
            "IKAI-Reflective-Computing", "NAKEBUSEN-The-Black-Pearl",
        ):
            self.assertIn(name, sources)
        self.assertIn("ONLY NAKEBUSEN TRANSACTS", sources)
        practices = (ROOT / "practices.html").read_text(encoding="utf-8")
        self.assertIn("GRACE", practices)
        self.assertIn("WARENA", practices)
        self.assertIn("GENJE", practices)

    def test_research_atlas_uses_shared_vertical_hero_layout(self):
        research = (ROOT / "research.html").read_text(encoding="utf-8")
        css = (ROOT / "assets/css/page-refinement-2026-12-29.css").read_text(encoding="utf-8")
        self.assertIn('<body class="research-page">', research)
        self.assertIn(".research-page .hero{", css)
        self.assertIn("display:block", css)
        self.assertIn(".research-page .triad", css)


    def test_primary_navigation_is_consistent_across_routes(self):
        expected = ["Home", "Services", "Visit", "Work", "Research"]
        for route in sorted(ROUTES):
            source = (ROOT / route).read_text(encoding="utf-8")
            self.assertNotIn('class="site-nav"', source, route)
            dock = re.search(r'<nav class="action-dock"[^>]*>([\s\S]*?)</nav>', source)
            self.assertIsNotNone(dock, route)
            links = re.findall(r'<a\b[^>]*href="([^"]+)"[^>]*><span(?:\s+data-sw="[^"]+")?>(Home|Services|Visit|Work|Research)</span></a>', dock.group(1))
            self.assertEqual([label for _, label in links], expected, route)
            self.assertEqual(source.count('aria-current="page"'), 1, route)
            self.assertIn('class="header-whatsapp"', source, route)


    def test_research_page_uses_the_shared_document_shell(self):
        source = (ROOT / "research.html").read_text(encoding="utf-8")
        self.assertRegex(source, r'</header>\s*<main id="main" class="page-shell">')
        self.assertIn('<nav class="atlas-jump"', source)
        self.assertIn('<footer class="page-shell page-footer">', source)
        self.assertNotIn('<div class="wrap">', source)
        self.assertNotIn('<footer class="footer">', source)


    def test_research_styles_are_component_scoped(self):
        css = (ROOT / "assets/css/research-atlas-2026-12-29.css").read_text(encoding="utf-8")
        for selector in (":root", "html{", "body{", ".top{", ".hero{", ".section{", ".footer{"):
            self.assertNotIn(selector, css)
        self.assertIn(".research-page .triad", css)
        self.assertIn(".research-page .method", css)

    def test_pages_workflow_stages_every_referenced_stylesheet(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        for route in sorted(ROUTES):
            source = (ROOT / route).read_text(encoding="utf-8")
            for stylesheet in re.findall(r'href="(assets/css/[^"]+\.css)"', source):
                self.assertIn(f"cp {stylesheet} _site/{stylesheet}", workflow)
        self.assertIn("test -s _site/assets/css/research-atlas-2026-12-29.css", workflow)
        self.assertTrue((ROOT / "404.html").exists())

    def test_primary_navigation_uses_one_five_destination_dock(self):
        css = (ROOT / "assets/css/page-refinement-2026-12-29.css").read_text(encoding="utf-8")
        self.assertIn(".action-dock{flex-wrap:nowrap;gap:.35rem}", css)
        self.assertIn("min-height:48px", css)
        self.assertIn("grid-template-columns:minmax(0,1fr) auto auto", css)
        for route in sorted(ROUTES):
            source = (ROOT / route).read_text(encoding="utf-8")
            self.assertNotIn('class="site-nav"', source)
            self.assertIn('class="action-dock"', source)


    def test_sitemap_lists_all_public_routes_not_404(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        for route in sorted(ROUTES - {"index.html"}):
            self.assertIn(f"https://donfelohke.github.io/{route}", sitemap)
        self.assertNotIn("/404.html", sitemap)


    def test_homepage_is_a_concise_nakebusen_front_door(self):
        source = (ROOT / "index.html").read_text(encoding="utf-8")
        self.assertIn("Beautiful Roots.", source)
        self.assertIn("Services, prices &amp; details", source)
        self.assertNotIn('id="work"', source)
        self.assertNotIn('id="visit"', source)
        self.assertNotIn('class="source-entry"', source)
        self.assertIn('class="language-toggle"', source)


    def test_custom_404_page_has_accessible_structure(self):
        source = (ROOT / "404.html").read_text(encoding="utf-8")
        parser = AuditParser()
        parser.feed(source)
        self.assertRegex(source, r'<meta name="robots" content="noindex(?:,\s*follow)?">')
        self.assertEqual(parser.main_count, 1)
        self.assertEqual(parser.h1_count, 1)
        self.assertGreaterEqual(len(parser.hrefs), 1)
        for href in parser.hrefs:
            if href.startswith(("https://", "http://", "mailto:", "tel:")) or href.startswith("#"):
                continue
            path = href.split("#", 1)[0].split("?", 1)[0].lstrip("/")
            if path:
                self.assertTrue((ROOT / path).exists(), f"Broken 404 link: {href}")

if __name__ == "__main__":
    unittest.main()
