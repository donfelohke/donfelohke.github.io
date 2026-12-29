# FELOH multi-page public experience

**Date:** 29 December 2026  
**Status:** Implementation proposal on branch `experience/multipage-web-2026-12-29`; not merged or deployed.  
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
