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
