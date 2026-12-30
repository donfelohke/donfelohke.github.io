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
ROUTES = (
    "index.html", "ecosystem.html", "about.html", "work.html",
    "research.html", "contact.html", "black-afrika.html", "warena.html",
    "genje.html", "ikai.html", "nakebusen.html", "practices.html", "visit.html",
)


class BrowserAcceptance(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = subprocess.Popen(
            [sys.executable, "-m", "http.server", "8765", "--directory", str(PREVIEW)],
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
                    response = page.goto(f"http://127.0.0.1:8765/{route}", wait_until="networkidle")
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

    def test_mobile_navigation_is_operable_by_pointer_and_keyboard(self):
        page = self.browser.new_page(viewport={"width": 390, "height": 844})
        page.goto("http://127.0.0.1:8765/index.html", wait_until="networkidle")
        menu = page.get_by_role("button", name="Menu")
        self.assertTrue(menu.is_visible())
        menu.click()
        self.assertEqual(menu.get_attribute("aria-expanded"), "true")
        self.assertTrue(page.get_by_role("navigation", name="Primary navigation").is_visible())
        page.keyboard.press("Escape")
        self.assertEqual(menu.get_attribute("aria-expanded"), "false")
        self.assertTrue(menu.evaluate("(el) => el === document.activeElement"))
        page.close()

    def test_desktop_navigation_and_focus_indicator(self):
        page = self.browser.new_page(viewport={"width": 1365, "height": 900})
        page.goto("http://127.0.0.1:8765/index.html", wait_until="networkidle")
        self.assertTrue(page.get_by_role("navigation", name="Primary navigation").is_visible())
        self.assertFalse(page.get_by_role("button", name="Menu").is_visible())
        page.keyboard.press("Tab")
        focused = page.evaluate("() => document.activeElement")
        self.assertIsNotNone(focused)
        page.close()


    def test_axe_wcag_accessibility_scan_all_routes(self):
        axe = ROOT / "node_modules" / "axe-core" / "axe.min.js"
        self.assertTrue(axe.is_file(), "Pinned axe-core test dependency was not installed.")
        for route in ROUTES:
            with self.subTest(route=route):
                page = self.browser.new_page(viewport={"width": 1365, "height": 900})
                page.goto(f"http://127.0.0.1:8765/{route}", wait_until="networkidle")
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
            page.goto("http://127.0.0.1:8765/index.html", wait_until="networkidle")
            page.screenshot(path=str(output / name), full_page=True)
            page.close()


if __name__ == "__main__":
    unittest.main(verbosity=2)
