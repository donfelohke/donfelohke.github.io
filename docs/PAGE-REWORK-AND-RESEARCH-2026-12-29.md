# FELOH public pages refinement and tandem research

**Date:** 29 December 2026  
**Branch:** `feat/feloh-public-pages-refinement-2026-12-29`  
**Baseline:** `a739b2ae2712d81c444596a773234d70a03b1925`

## Intent

Improve the existing seven-page public website without discarding the established designcopy, commercial pathways, editorial character or static-site constraints.

## Preserved

- NAKEBUSEN-first homepage and its working service, enquiry, payment-safeguard and visit journeys.
- Existing `site.css`, `designcopy-2026-12-29.css` and `multipage-2026-12-29.css` layers.
- Text-first, image-free presentation; no frameworks, remote fonts, analytics, tracking or third-party runtime.
- Existing public routes and canonical URLs.
- NAKEBUSEN service scope, published prices and transaction safeguards.
- Research Atlas source-linked records, evidence classes and maturity labels.

## Changes in this refinement

- Add an additive page-refinement stylesheet; existing designcopy remains in place.
- Rework About, Practices and Work around the five canonical repository identities.
- Separate the Grace–Grit–Glory triad from the five-repository map.
- Distinguish FELOH Corpus and Gallery as supporting governance/provenance rather than additional specialist practices.
- Add a custom `404.html` with useful routes and noindex metadata.
- Stage Research Atlas CSS and the new shared refinement stylesheet in the Pages workflow.
- Add cross-page tests for metadata, landmarks, navigation state, local links, repository identity, image-free policy, sitemap and deployment CSS.
- Reconcile the current architecture document with the implemented seven-route site.

## Research basis

- Google Search Central recommends useful, people-first content, clear page titles and headings, crawlable links, logical site organisation and avoiding unnecessary duplication. It also cautions that structural changes should be deliberate rather than disruptive.
- WCAG 2.2 provides the accessibility baseline for semantic structure, keyboard operation, visible focus, contrast, reflow, target size and predictable navigation.
- The additive refinement uses these principles while retaining the existing visual language and URLs.

## Verification still required

- Run the complete Python test suite.
- Inspect the staged Pages artifact and verify every linked CSS file is present.
- Browser-test all seven routes plus the custom 404 at desktop and narrow mobile widths.
- Keyboard and screen-reader checks; contrast measurement; reduced-motion and reduced-transparency checks.
- Inspect deployed pages after merge/deployment. A passing source test is not proof of deployment.

## Publication boundaries

**ONLY NAKEBUSEN TRANSACTS commercially.** No new commercial claims, prices, hours, credentials, testimonials, product releases or performance outcomes are introduced by this refinement.

## References

- [Google Search Essentials](https://developers.google.com/search/docs/essentials) — people-first content, prominent and descriptive titles/headings, crawlable internal links and search eligibility requirements.
- [Google Search Engine Optimization Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) — useful, readable and current content; logical information architecture; canonical URLs and caution against unnecessary structural changes.
- [W3C Web Content Accessibility Guidelines 2.2](https://www.w3.org/TR/WCAG22/) — semantic and perceivable content, keyboard operation, visible focus, reflow, target size and predictable navigation.


## Static acceptance review · 29 December 2026

Reviewed the PR head after the About-copy update and architecture restoration.

**Passed at source level**
- Seven routes each have one page title, one canonical URL, one description, one H1, one main landmark and exactly one active primary-navigation item.
- All seven routes declare `lang="en-KE"` and a responsive viewport.
- All seven routes load the existing site, designcopy and multipage stylesheets plus the additive refinement layer; Research Atlas also loads its dedicated stylesheet.
- No `img` elements or forms were introduced. The homepage remains image-free and its two new-tab links include `rel="noopener"`.
- The sitemap still contains seven public routes and excludes the custom 404 page.
- Pages workflow stages both the Research Atlas stylesheet and the new page-refinement stylesheet.
- All seven route titles are unique; the five canonical repository identities are explicit in the specialist pages.
- Both automated workflows passed on the prior PR head before the architecture-only documentation restoration. The updated head's checks must be re-read before merge.

**Manual acceptance still open**
- Render and inspect the PR head at 320, 360, 390, 768 and desktop CSS-pixel widths.
- Test browser zoom to 200% and reflow at 320 CSS pixels; check that the fixed header, page navigation and floating dock do not obscure content or focus.
- Test keyboard-only navigation, visible focus, native disclosure controls, call/WhatsApp destinations and the EN/SW toggle.
- Test Android TalkBack and at least one desktop screen reader; measure text and control contrast rather than inferring it from palette tokens.
- Test reduced motion, forced colours and reduced-transparency settings.
- Inspect the built Pages artifact and deployed site after merge.

**Limit:** the review artifact was built and its contents inspected, but this pass did not complete rendered-browser screenshots, real-device interaction or assistive-technology testing. No claim of mobile visual acceptance or deployed correctness is made until the manual checks above are completed.


## Rendered source-preview review · 29 December 2026

A headless Chromium render of the PR review artifact was inspected at 320, 390, 768 and 1440 CSS-pixel viewport widths. All seven routes were also rendered at 320 and 390 CSS pixels. The Research Atlas was rendered with its actual stylesheet order.

**Issues found and corrected**
- The fixed identity header obscured the first row of the seven-link primary navigation. The shared navigation now sits below the header; on narrow viewports it becomes a single-row horizontally scrollable navigation rail, with all seven links still present and keyboard reachable.
- The Research Atlas inherited the homepage's flex-based hero layout, causing the title, lead and programme cards to compete horizontally. The Research page now has an explicit page class and a scoped vertical hero/programme layout; its outer wrapper clips the navigation rail's scrollable overflow without removing the rail's own horizontal scrolling.
- Keyboard focus clearance is reserved below the page content for the floating dock.

**Observed source-preview results**
- No document-level horizontal overflow at 320 or 390 CSS pixels on any of the seven routes.
- No document-level horizontal overflow on the homepage or Research Atlas at 768 and 1440 CSS pixels.
- Research Atlas programme cards stack at mobile widths and use three columns at wider widths.
- The 16-step homepage keyboard traversal reaches the primary navigation and customer actions; primary navigation targets are no longer under the fixed identity header. The floating dock does not fully obscure focused links.
- A 200% root-font scaling stress test at 640, 780 and 1280 CSS-pixel viewports did not create document-level horizontal overflow.

**Limit:** these are headless Chromium source-preview checks using the built HTML/CSS, not tests on physical Android devices, TalkBack, external browser engines, or a deployed Pages URL. Colour contrast has not been measured with a formal contrast analyser. Final accessibility sign-off remains open.
