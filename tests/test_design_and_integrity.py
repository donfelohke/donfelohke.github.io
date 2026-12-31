#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Cross-surface design and deployment integrity checks for the FELOH website."""
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
ROUTES = (
    "index.html", "about.html", "nakebusen.html", "practices.html",
    "work.html", "research.html", "visit.html",
)
SHARED_STYLESHEETS = (
    "assets/css/site.css",
    "assets/css/designcopy-2026-12-29.css",
    "assets/css/multipage-2026-12-29.css",
    "assets/css/page-refinement-2026-12-29.css",
    "assets/css/pro-visual-finish-2026-12-29.css",
    "assets/css/top-dock-2026-12-29.css",
)
RESEARCH_STYLESHEET = "assets/css/research-atlas-2026-12-29.css"


class DesignAndIntegrityContracts(unittest.TestCase):
    def test_all_routes_use_the_same_ordered_shared_stylesheet_stack(self):
        for route in ROUTES:
            source = (ROOT / route).read_text(encoding="utf-8")
            linked = re.findall(r'<link rel="stylesheet" href="([^"]+\.css)"', source)
            with self.subTest(route=route):
                for stylesheet in SHARED_STYLESHEETS:
                    self.assertEqual(linked.count(stylesheet), 1, stylesheet)
                positions = [linked.index(stylesheet) for stylesheet in SHARED_STYLESHEETS]
                self.assertEqual(positions, sorted(positions))
                self.assertTrue(all((ROOT / stylesheet).is_file()
                                    for stylesheet in SHARED_STYLESHEETS))
                if route == "research.html":
                    self.assertEqual(linked.count(RESEARCH_STYLESHEET), 1)
                    self.assertLess(linked.index(RESEARCH_STYLESHEET),
                                    linked.index(SHARED_STYLESHEETS[0]))
                else:
                    self.assertNotIn(RESEARCH_STYLESHEET, linked)

    def test_pages_artifact_contains_every_published_stylesheet(self):
        workflow = (ROOT / ".github/workflows/pages.yml").read_text(encoding="utf-8")
        staged_check = workflow.split("for stylesheet in", 1)[1].split("done", 1)[0]
        self.assertIn('test -s "_site/assets/css/$stylesheet"', workflow)
        for stylesheet in (*SHARED_STYLESHEETS, RESEARCH_STYLESHEET):
            filename = Path(stylesheet).name
            with self.subTest(stylesheet=filename):
                self.assertIn(f"cp {stylesheet} _site/{stylesheet}", workflow)
                self.assertIn(filename, staged_check)

    def test_public_service_copy_follows_naakebusen_service_authority(self):
        homepage = (ROOT / "index.html").read_text(encoding="utf-8")
        services = (ROOT / "nakebusen.html").read_text(encoding="utf-8")
        self.assertIn("Braiding is not offered.", homepage)
        self.assertIn("NAKEBUSEN does not offer braiding.", services)
        self.assertNotIn("Braiding is available on demand", homepage + services)
        self.assertIn("ONLY NAKEBUSEN TRANSACTS commercially.", homepage)

    def test_public_routes_remain_static_and_image_free(self):
        for route in ROUTES:
            source = (ROOT / route).read_text(encoding="utf-8")
            with self.subTest(route=route):
                self.assertNotRegex(source, r'<script[^>]+src=')
                self.assertNotRegex(source, r'<(?:img|iframe|video|audio)\b')
                self.assertNotRegex(source, r'<link[^>]+href="https?://[^"]+\.css')
        for stylesheet in SHARED_STYLESHEETS:
            css = (ROOT / stylesheet).read_text(encoding="utf-8")
            with self.subTest(stylesheet=stylesheet):
                self.assertNotIn("@import", css)
                self.assertNotIn("fonts.googleapis.com", css)
                self.assertNotIn("cdn.", css.lower())

    def test_first_party_python_tests_declare_the_repository_license(self):
        for path in sorted((ROOT / "tests").glob("*.py")):
            with self.subTest(path=path.name):
                lines = path.read_text(encoding="utf-8").splitlines()[:3]
                self.assertIn("# SPDX-License-Identifier: GPL-3.0-only", lines)

    def test_sitemap_and_robots_match_the_seven_public_routes(self):
        sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
        for route in ROUTES:
            expected = "https://donfelohke.github.io/" if route == "index.html" else (
                "https://donfelohke.github.io/" + route
            )
            self.assertIn(f"<loc>{expected}</loc>", sitemap)
        self.assertEqual(sitemap.count("<url>"), len(ROUTES))
        robots = (ROOT / "robots.txt").read_text(encoding="utf-8")
        self.assertIn("Sitemap: https://donfelohke.github.io/sitemap.xml", robots)
        not_found = (ROOT / "404.html").read_text(encoding="utf-8")
        self.assertIn('<meta name="robots" content="noindex, follow">', not_found)


if __name__ == "__main__":
    unittest.main()
