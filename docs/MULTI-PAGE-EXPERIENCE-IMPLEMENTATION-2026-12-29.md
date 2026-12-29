# FELOH multi-page public experience

**Date:** 29 December 2026  
**Status:** IMPLEMENTED ON `main` · DEPLOYMENT EVIDENCE MUST BE RECHECKED · BROWSER ACCEPTANCE OPEN.

The seven root-level HTML routes (`index.html`, `about.html`, `nakebusen.html`, `practices.html`, `work.html`, `research.html`, `visit.html`) are present on the default branch. This document is now the implementation record, not an unmerged proposal.  
**Architecture:** Static multi-page HTML with shared local CSS. No framework, application runtime, analytics, remote fonts, CDN or image dependency.

## Why multiple pages

The previous two-page structure asked the homepage to carry customer conversion, founder identity, project portfolio and research discovery at once. The multi-page structure gives each visitor a direct route while retaining the existing homepage and Research Atlas as durable entry points.

## Sitemap and page responsibility

| Page | Primary job | Main action |
|---|---|---|
| `index.html` | Public front door; immediate NAKEBUSEN route and FELOH orientation | Enquire / explore |
| `about.html` | Explain F3L0H, the Grace · Grit · Glory relationship and working principles | Understand the author and system |
| `nakebusen.html` | Dedicated loc-care service, price, scope and payment-safeguard page | WhatsApp / call |
| `practices.html` | Explain NAKEBUSEN, WARENA, IKAI and GENJE as distinct practices | Visit the specialist source |
| `work.html` | Evidence-led portfolio with maturity and repository boundaries | Inspect source records |
| `research.html` | Research Atlas: programmes, records, disciplines, methods and maturity | Follow research sources |
| `visit.html` | NAKEBUSEN location, directions, enquiry and appointment boundaries | Call / WhatsApp / directions |

The homepage remains the default entry point. Existing section anchors remain available; new pages provide deeper journeys rather than deleting useful material.

## Navigation and visual system

- A shared primary navigation appears on each page, with the current page exposed through `aria-current="page"`.
- Shared page rhythm, responsive navigation, headings, grids, action links and footers live in `assets/css/multipage-2026-12-29.css`.
- Existing homepage styles remain in their current layers; this pass does not attempt a risky wholesale cascade rewrite.
- Research Atlas retains its specialist editorial layout while gaining the same site-wide route navigation.
- All pages remain semantic HTML with one primary H1, a skip link, keyboard-visible focus and responsive layout.

## Editorial and commercial controls

- **ONLY NAKEBUSEN TRANSACTS.**
- NAKEBUSEN public prices remain Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500 (mid-back, required materials included).
- Enquiry is not booking. Suitability, scope, availability and appointment details are confirmed directly.
- Payment is manual only after agreement; the merchant and amount must be verified before authorisation. No PIN or OTP is requested.
- Eldoret is the operating base. F743+R35 is an orientation pin; the exact entrance and opening hours are not claimed as verified.
- WARENA is engineering capability; IKAI is research and not a released product; GENJE is creative expression.
- FELOH Corpus and Gallery retain their shared governance and asset-provenance roles.
- No testimonials, customer outcomes, metrics, credentials or product maturity claims are invented.

## Publishing and search

- GitHub Pages stages every root-level HTML page using `cp *.html _site/`.
- The shared multi-page stylesheet is staged with the existing local CSS assets.
- `sitemap.xml` lists all seven canonical pages.
- Each new page has a page-specific title, description and canonical URL.

## Validation still required

1. GitHub Actions regression suite and Pages build.
2. Internal-link and canonical URL checks across all pages.
3. Browser QA at narrow mobile, tablet and desktop widths.
4. Keyboard traversal, visible focus, contrast, 200% zoom and reduced-motion checks.
5. Confirm the public Pages deployment and fetch every published page after merge.

A passing source test is not a human browser review; a merged change is not evidence of deployment; deployment is not evidence of improved conversion.


## Default-branch reconciliation · 29 December 2026

The multi-page structure is present on `main`. Do not describe this implementation as branch-only or undeployed. The current implementation is closer to the intended shared experience after the 29 December reconciliation, but remains incomplete in these areas:

- All seven pages now use the shared NAKEBUSEN / call / WARENA / F3L0H identity header and the same primary route navigation.
- The EN/SW toggle and translated content currently exist on the homepage only. The other six pages remain English-only; portfolio-wide bilingual parity is not complete.
- The five-action floating dock (Home, Services, Visit, Work, WhatsApp) is now implemented across all seven pages.
- The homepage's inline SVG artwork conflicted with the text-only asset policy. The inline SVGs and unused website mark asset have now been removed.
- Multiple historical CSS layers remain. Their active use and cascade must be mapped before consolidation; do not delete files solely because their names appear historical.
- A successful Pages artifact or static test does not replace real-browser testing at narrow mobile, tablet and desktop widths, keyboard/focus, zoom, reduced motion, translation, anchor offsets and CTA destinations.

These are explicit release gaps, not reasons to describe the seven-page implementation as absent. Track final acceptance in website issue #187 and the shared portfolio audit in FELOH Corpus issue #229.


### Shared shell implementation update · 29 December 2026

The shared identity header and five-action dock have now been applied to `about.html`, `nakebusen.html`, `practices.html`, `work.html`, `research.html` and `visit.html`. All six pages now load the shared editorial design layer in addition to the site and multi-page stylesheets. The homepage remains the reference implementation for the EN/SW control and translated content.

The shared shell change is source-committed. It is not yet a browser-verified result; check the fixed header, page navigation, dock clearance, focus states and anchor offsets on every route.
