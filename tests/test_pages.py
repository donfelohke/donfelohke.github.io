#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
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
                self.assertLessEqual(parser.current_pages, 1)
                self.assertEqual(len(parser.ids), len(set(parser.ids)))
                self.assertEqual(parser.images, 0, "Public pages remain image-free.")
                self.assertNotIn("F743+R35", source, "Technical map identifiers stay out of visible page copy.")
                for href in parser.hrefs:
                    if href.startswith("#"):
                        self.assertIn(href[1:], parser.ids, f"{route}: missing target {href}")

    def test_nakebusen_public_service_and_location_truth(self):
        home = (ROOT / "index.html").read_text(encoding="utf-8")
        services = (ROOT / "nakebusen.html").read_text(encoding="utf-8")
        visit = (ROOT / "visit.html").read_text(encoding="utf-8")
        for route, source in (("index.html", home), ("nakebusen.html", services), ("visit.html", visit)):
            with self.subTest(route=route):
                self.assertNotIn("F743+R35", source, "Keep technical plus codes out of visible page copy.")
                self.assertNotIn("Beside King's Square", source, "Do not describe an orientation landmark as the entrance.")
        self.assertIn("Braiding is not offered.", home)
        self.assertIn("NAKEBUSEN does not offer braiding.", services)
        self.assertNotIn("Braiding is available on demand", home + services)
        self.assertIn("Malel · Eldoret–Kapsabet / Kisumu Road (C39)", home)
        self.assertIn("Destination: Malel · Eldoret–Kapsabet / Kisumu Road (C39)", services)
        self.assertIn("Destination: Malel · Eldoret–Kapsabet / Kisumu Road (C39)", visit)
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
        self.assertRegex(practices, r"GRACE</p><h3>NAKEBUSEN</h3>")
        self.assertRegex(practices, r"GRIT</p><h3>WARENA</h3>")
        self.assertRegex(practices, r"GLORY</p><h3>GENJE</h3>")
        self.assertIn("ONLY NAKEBUSEN TRANSACTS commercially.", practices)

    def test_research_atlas_uses_shared_vertical_hero_layout(self):
        research = (ROOT / "research.html").read_text(encoding="utf-8")
        css = (ROOT / "assets/css/page-refinement-2026-12-29.css").read_text(encoding="utf-8")
        self.assertIn('<body class="research-page">', research)
        self.assertIn(".research-page .hero{", css)
        self.assertIn("display:block", css)
        self.assertIn(".research-page .triad", css)


    def test_top_and_dock_are_the_only_primary_navigation(self):
        expected_actions = ["Home", "Services", "Visit", "Work", "WhatsApp"]
        for route in sorted(ROUTES):
            source = (ROOT / route).read_text(encoding="utf-8")
            dock = re.search(r'<nav class="action-dock"[^>]*>(.*?)</nav>', source, re.S)
            with self.subTest(route=route):
                self.assertNotIn("footer-nav", source)
                self.assertNotIn('<nav class="site-nav"', source)
                self.assertIsNotNone(dock)
                dock_labels = re.findall(r'<span[^>]*>(Home|Services|Visit|Work|WhatsApp)</span>', dock.group(1))
                self.assertEqual(dock_labels, expected_actions)
                self.assertLessEqual(source.count('aria-current="page"'), 1)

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
        staged_check = workflow.split("for stylesheet in", 1)[1].split("done", 1)[0]
        self.assertIn('test -s "_site/assets/css/$stylesheet"', workflow)
        self.assertIn("research-atlas-2026-12-29.css", staged_check)
        self.assertTrue((ROOT / "404.html").exists())

    def test_primary_navigation_has_fixed_header_clearance_and_mobile_grid(self):
        css = (ROOT / "assets/css/top-dock-2026-12-29.css").read_text(encoding="utf-8")
        self.assertIn("bottom:max(.55rem,env(safe-area-inset-bottom,0px))", css)
        self.assertIn("body{padding-bottom:6rem}", css)
        self.assertIn("scroll-padding-top:7rem;scroll-padding-bottom:6rem", css)
        self.assertIn("min-height:48px", css)
        self.assertIn("@media(max-width:40rem)", css)
        for route in ROUTES:
            source = (ROOT / route).read_text(encoding="utf-8")
            self.assertNotIn('<nav class="site-nav"', source, route)

    def test_sitemap_lists_all_public_routes_not_404(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        for route in sorted(ROUTES - {"index.html"}):
            self.assertIn(f"https://donfelohke.github.io/{route}", sitemap)
        self.assertNotIn("/404.html", sitemap)


    def test_homepage_route_sections_have_kiswahili_translations(self):
        source = (ROOT / "index.html").read_text(encoding="utf-8")
        github = re.search(r'<section class="section" id="github">([\s\S]*?)</section>', source)
        self.assertIsNotNone(github)
        self.assertIn('<h2 data-sw="', github.group(1))
        self.assertIn('<p data-sw="', github.group(1))
        route_links = re.findall(r'<a\b[^>]*data-sw="[^"]+"[^>]*>', github.group(1))
        self.assertEqual(len(route_links), 4)
        visit = re.search(r'<section class="section visit-section" id="visit"([\s\S]*?)</section>', source)
        self.assertIsNotNone(visit)
        self.assertIn('<h2 id="visit-title" data-sw="', visit.group(1))
        self.assertIn('<p data-sw="', visit.group(1))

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

    def test_kenya_africa_world_programme_is_source_linked(self):
        research = (ROOT / "research.html").read_text(encoding="utf-8")
        self.assertIn('id="kenya-africa-world"', research)
        self.assertIn("CoK 2010 Verbatim", research)
        self.assertIn("Bilateral and G2G Relations", research)
        self.assertIn("Africa with Itself", research)
        self.assertIn("KENYA-AFRICA-WORLD-RESEARCH-PROGRAMME-2026-12-30.md", research)
        self.assertIn("KENYA-AFRICA-WORLD-IMPLEMENTATION-ROADMAP-2026-12-30.md", research)


if __name__ == "__main__":
    unittest.main()
