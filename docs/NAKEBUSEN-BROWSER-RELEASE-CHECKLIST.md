# FELOH / NAKEBUSEN — Multi-page Browser and Release Verification

This checklist is the manual acceptance gate for the seven-page static website. It supersedes the historical one-page framing while preserving customer-journey checks.

## Source and automated validation
- [ ] `python -m unittest discover -s tests -v` passes.
- [ ] Seven root-level HTML routes and their canonical metadata are complete.
- [ ] No framework, Node dependencies, trackers or remote fonts; minimal local JavaScript is limited to approved progressive enhancement.
- [ ] Sitemap and canonical metadata match all seven published HTML routes.
- [ ] All seven routes use a coherent shared header, navigation and footer.
- [ ] EN/SW control is present only where the full page translation is implemented and reviewed; do not expose an inert toggle.
- [ ] The floating action dock is consistent, accessible and does not obscure content on every intended route.
- [ ] No inline SVG, image, CSS image, embedded media, graphic favicon or social image is present under the image-free website policy.

## Browser review
Review the deployed candidate at 320, 360, 390, 430, 768, 1024, 1280 and 1440 CSS pixels.
- [ ] Header and bottom dock fit and remain usable.
- [ ] No content is hidden behind the dock.
- [ ] Service cards stack correctly on mobile.
- [ ] Light and dark system themes are legible.
- [ ] Kiswahili disclosure opens and closes natively.
- [ ] Keyboard focus remains visible.
- [ ] Reduced motion and reduced transparency preferences are respected.
- [ ] WhatsApp, telephone and email links open the intended destinations.

## Commercial verification
- [ ] All three service labels and prices match the facts register.
- [ ] Location and enquiry-not-booking wording match approved copy.
- [ ] M-PESA Till and merchant name match the published record.
- [ ] PIN/OTP safety instructions are visible.
- [ ] Support Us is separate from service payments.

## Release evidence
Record commit SHA, test run, browser/version, device/viewport, procedure, expected and observed result, defects and retest. Record Pages artifact, separately authorized deployment and live URL inspection as distinct events.

A passing test suite is not proof of visual accessibility or production deployment.


## Known default-branch gaps · 29 December 2026

- The homepage has the EN/SW toggle; the six subpages do not yet have equivalent bilingual content.
- All seven routes now use the shared NAKEBUSEN / Call / Powered by WARENA / F3L0H identity header; verify rendered balance and accessibility.
- The five-action floating dock has now been applied to all seven routes; verify viewport fit, content clearance and focus.
- Real-browser acceptance is still open. These are release blockers until tested and corrected or explicitly accepted as scoped limitations.


## Source reconciliation update · 29 December 2026

The six subpages now share the homepage identity header, primary route navigation and five-action dock. The EN/SW translation control remains homepage-only because the other six routes have not yet been fully translated and reviewed. The source changes are committed; rendered browser acceptance remains pending.
