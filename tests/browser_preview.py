# SPDX-License-Identifier: GPL-3.0-only
"""Desktop and mobile Chromium acceptance for the isolated FELOH preview."""
import os
import socket
import subprocess
import sys
import time
import unittest
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PREVIEW = ROOT / "preview"
PUBLIC_ROUTES = ("index.html", "about.html", "nakebusen.html", "practices.html", "research.html", "visit.html", "work.html", "404.html")
ROUTES = (
    "index.html", "ecosystem.html", "about.html", "work.html",
    "research.html", "contact.html", "black-afrika.html", "warena.html",
    "genje.html", "ikai.html", "nakebusen.html", "practices.html", "visit.html",
)


class BrowserAcceptance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = subprocess.Popen(
            [sys.executable, "-m", "http.server", "8765", "--directory", str(ROOT)],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", 8765), timeout=0.2):
                    break
            except OSError:
                time.sleep(0.1)
        else:
            raise RuntimeError("Preview HTTP server did not start.")
        cls.playwright = sync_playwright().start()
        cls.browser = cls.playwright.chromium.launch()
        cls.errors = []

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.playwright.stop()
        cls.server.terminate()
        cls.server.wait(timeout=5)

    def test_all_routes_render_without_console_or_page_errors_desktop_and_mobile(self):
        for viewport in ({"width": 1365, "height": 900}, {"width": 390, "height": 844}):
            for route in ROUTES:
                with self.subTest(viewport=viewport, route=route):
                    page = self.browser.new_page(viewport=viewport)
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    response = page.goto(f"http://127.0.0.1:8765/preview/{route}", wait_until="networkidle")
                    self.assertIsNotNone(response)
                    self.assertEqual(response.status, 200)
                    self.assertTrue(page.title().strip())
                    self.assertEqual(page.locator("main h1").count(), 1)
                    self.assertFalse(errors, f"Browser errors: {errors}")
                    no_overflow = page.evaluate(
                        "() => document.documentElement.scrollWidth <= window.innerWidth"
                    )
                    self.assertTrue(no_overflow, "Horizontal overflow at tested viewport.")
                    page.close()

    def test_mobile_navigation_is_visible_scrollable_and_keyboard_reachable(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        page.goto("http://127.0.0.1:8765/preview/index.html", wait_until="networkidle")
        nav = page.get_by_role("navigation", name="Primary navigation")
        self.assertTrue(nav.is_visible())
        self.assertTrue(page.get_by_role("link", name="NAKEBUSEN", exact=True).is_visible())
        self.assertTrue(page.locator(".header-call").is_visible())
        self.assertIn("SW · DRAFT", page.locator(".language-status").inner_text())
        self.assertEqual(nav.evaluate("(el) => getComputedStyle(el).overflowX"), "auto")
        self.assertEqual(page.get_by_role("button", name="Menu").count(), 0)
        first_link = nav.locator("a").first
        self.assertTrue(first_link.evaluate("(el) => { el.focus(); return document.activeElement === el; }"))
        page.close()

    def test_kiswahili_draft_preview_switch_loads_and_returns_to_english(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        page.goto("http://127.0.0.1:8765/preview/index.html", wait_until="networkidle")
        page.evaluate("localStorage.setItem('feloh-language-preview', 'sw')")
        page.reload(wait_until="networkidle")
        self.assertEqual(page.locator("html").get_attribute("lang"), "sw-KE")
        self.assertTrue(page.get_by_role("status").filter(has_text="Kiswahili draft preview").is_visible())
        self.assertTrue(page.get_by_role("button", name="Switch to English").is_visible())
        self.assertEqual(page.title(), "F3L0H — Mizizi. Uhuru. Uwazi.")
        self.assertIn("Ninahifadhi maarifa ya Kiafrika", page.locator(".hero .lead").inner_text())
        page.get_by_role("button", name="Switch to English").click()
        page.wait_for_load_state("networkidle")
        self.assertEqual(page.locator("html").get_attribute("lang"), "en-KE")
        self.assertFalse(page.locator(".language-preview-note").count())
        page.close()

    def test_language_toggle_is_available_on_all_thirteen_routes(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        for route in ROUTES:
            with self.subTest(route=route):
                page.goto(f"http://127.0.0.1:8765/preview/{route}", wait_until="networkidle")
                switch = page.get_by_role("button", name="Switch to Kiswahili (draft preview)")
                self.assertTrue(switch.is_visible(), f"Missing Kiswahili toggle on {route}")
                page.evaluate("localStorage.setItem('feloh-language-preview', 'sw')")
                page.reload(wait_until="networkidle")
                self.assertEqual(page.locator("html").get_attribute("lang"), "sw-KE")
                self.assertTrue(page.get_by_role("button", name="Switch to English").is_visible())
                page.evaluate("localStorage.setItem('feloh-language-preview', 'en')")
                page.reload(wait_until="networkidle")
                self.assertEqual(page.locator("html").get_attribute("lang"), "en-KE")
        page.close()

    def test_public_site_language_switcher_works_on_every_page(self):
        for route in PUBLIC_ROUTES:
            with self.subTest(route=route):
                page = self.browser.new_page(viewport={"width": 390, "height": 844})
                response = page.goto(f"http://127.0.0.1:8765/{route}", wait_until="networkidle")
                self.assertIsNotNone(response)
                self.assertEqual(response.status, 200)
                switch = page.get_by_role("button", name="Switch page to Kiswahili (draft preview)")
                self.assertTrue(switch.is_visible(), f"Missing language switch on {route}")
                page.evaluate("localStorage.setItem('feloh-language-preview', 'sw')")
                page.reload(wait_until="networkidle")
                self.assertEqual(page.locator("html").get_attribute("lang"), "sw-KE")
                self.assertTrue(page.locator(".language-preview-note").is_visible())
                self.assertTrue(page.get_by_role("button", name="Switch page to English").is_visible())
                page.get_by_role("button", name="Switch page to English").click()
                page.wait_for_load_state("networkidle")
                self.assertEqual(page.locator("html").get_attribute("lang"), "en-KE")
                self.assertFalse(page.locator(".language-preview-note").count())
                page.close()

    def test_desktop_navigation_and_focus_indicator(self):
        page = self.browser.new_page(viewport={"width": 1365, "height": 900})
        page.goto("http://127.0.0.1:8765/preview/index.html", wait_until="networkidle")
        self.assertTrue(page.get_by_role("navigation", name="Primary navigation").is_visible())
        self.assertTrue(page.locator(".header-call").is_visible())
        self.assertTrue(page.locator(".powered").is_visible())
        self.assertTrue(page.locator(".identity").is_visible())
        self.assertEqual(page.get_by_role("button", name="Menu").count(), 0)
        page.keyboard.press("Tab")
        focused = page.evaluate("() => document.activeElement")
        self.assertIsNotNone(focused)
        page.close()

    def test_homepage_conversion_hierarchy_and_institutional_portfolio(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        page.goto("http://127.0.0.1:8765/preview/index.html", wait_until="networkidle")
        self.assertTrue(page.get_by_role("link", name="Explore FELOH work").is_visible())
        self.assertTrue(page.get_by_role("link", name="NAKEBUSEN · Services & prices").is_visible())
        quickpath = page.locator(".commercial-quickpath")
        self.assertTrue(quickpath.is_visible())
        for price in ("KES 700", "KES 1,500", "KES 3,500"):
            self.assertIn(price, quickpath.inner_text())
        self.assertTrue(page.get_by_role("heading", name="Claims are easy. Records matter.").is_visible())
        self.assertTrue(page.get_by_role("link", name="Black-Afrika").is_visible())
        page.close()

    def test_nakebusen_booking_path_is_readable_and_actionable(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        page.goto("http://127.0.0.1:8765/preview/nakebusen.html", wait_until="networkidle")
        self.assertTrue(page.get_by_role("heading", name="Services & published prices").is_visible())
        self.assertTrue(page.get_by_role("heading", name="Three steps. No assumed booking.").is_visible())
        self.assertGreaterEqual(page.get_by_role("link", name="Enquire about Retouch & Styling").count(), 1)
        self.assertIn("Payment alone does not confirm a booking.", page.locator("main").inner_text())
        page.close()

    def test_axe_wcag_accessibility_scan_all_routes(self):
        axe = ROOT / "node_modules" / "axe-core" / "axe.min.js"
        self.assertTrue(axe.is_file(), "Pinned axe-core test dependency was not installed.")
        for route in ROUTES:
            with self.subTest(route=route):
                page = self.browser.new_page(viewport={"width": 1365, "height": 900})
                page.goto(f"http://127.0.0.1:8765/preview/{route}", wait_until="networkidle")
                page.add_script_tag(path=str(axe))
                result = page.evaluate("""async () => {
                    const report = await axe.run(document, {
                        runOnly: { type: "tag", values: ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"] }
                    });
                    return report.violations.map(v => ({
                        id: v.id, impact: v.impact, help: v.help,
                        nodes: v.nodes.map(n => ({ target: n.target, summary: n.failureSummary }))
                    }));
                }""")
                self.assertEqual(result, [], f"axe-core violations: {result}")
                page.close()

    def test_homepage_screenshots(self):
        output = ROOT / "artifacts"
        output.mkdir(exist_ok=True)
        for name, viewport in (
            ("preview-desktop-home.png", {"width": 1365, "height": 900}),
            ("preview-mobile-home.png", {"width": 390, "height": 844}),
        ):
            page = self.browser.new_page(viewport=viewport, device_scale_factor=1)
            page.goto("http://127.0.0.1:8765/preview/index.html", wait_until="networkidle")
            page.screenshot(path=str(output / name), full_page=True)
            page.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
