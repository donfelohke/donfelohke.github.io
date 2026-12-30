# FELOH Public Website — Design System and Integration Record
**Date:** 29 December 2026  
**Status:** Design and implementation specification; visual QA and code consolidation remain outstanding.  
**Scope:** `donfelohke.github.io` static public platform.

## Design intent

The site has two jobs: convert relevant Eldoret loc-care intent into a clear NAKEBUSEN enquiry, and provide a credible source-linked route into the FELOH portfolio. It must do both without making the customer journey wait behind the founder narrative.

**Designcopy principle:** the interface is evidence. Show the actual service, price, scope, location, source record and next action.

## Visual language

- AMOLED / near-black canvas; warm ivory content; muted secondary text.
- Jade, gold and restrained clay accents used semantically, not as decoration everywhere.
- Editorial serif for major display moments; system sans for reading; monospace for technical metadata.
- Strong typographic hierarchy, asymmetric composition, generous spacing and clear section rhythm.
- Restrained glass-terminal surfaces only where they improve grouping or navigation.
- No photos, raster images, SVG illustrations, decorative image assets, fabricated gallery, QR code or embedded media on the public website.
- CSS-generated colour, gradients and layout are not a substitute for evidence; reduce or remove any effect that competes with content.
- No remote fonts, CDN, framework, analytics, tracking, autoplay, scroll hijack or heavy 3D.

## Information architecture

1. **Header:** Grace · Grit · Glory / NAKEBUSEN at left; Call and EN/SW controls in the centre with Powered By WARENA; F3L0H, @donfelohke and #HisGenjeness at right.
2. **Hero:** immediate service proposition, Eldoret context and primary enquiry route; secondary portfolio discovery.
3. **NAKEBUSEN services:** exact service names, fixed prices, inclusions and customer safeguards.
4. **Visit:** Eldoret operating base, arrival uncertainty and call/WhatsApp directions.
5. **Practices:** NAKEBUSEN, WARENA and GENJE, each with a distinct role and authoritative destination.
6. **Selected work / research:** source-linked artefacts with explicit maturity.
7. **IKAI and research:** clearly labelled research, not product marketing.
8. **Contact / independent work:** non-financial correspondence only; no payment path outside NAKEBUSEN.
9. **Footer:** complete navigation and institutional boundaries.

## Navigation contract

Five independent floating actions: **Home · Services · Visit · Work · WhatsApp**. Text labels remain visible for the first four; WhatsApp is icon-only with an accessible name. The dock must not obscure content, keyboard focus, anchor destinations or mobile browser controls.

## Customer copy contract

- Retouch & Styling — KES 700.
- Sisterlocs Retie — KES 1,500.
- Artificial Locs Installation — KES 3,500; mid-back length, required materials included.
- Eldoret Town, Uasin Gishu County is the current operating base.
- Lodwar/Kanamkemer is origin and heritage, not a current branch.
- Exact shop entrance is not independently verified.
- An enquiry is not a booking. Human confirmation is required.
- Additional work and cost require prior discussion and customer approval.
- Payment is manual after agreement; verify recipient and amount.
- **ONLY NAKEBUSEN TRANSACTS.**

## Technical and accessibility contract

Static HTML/CSS with only necessary local JavaScript. Semantic landmarks, descriptive links, keyboard access, visible focus, adequate contrast, reflow, 200% zoom, reduced-motion support, safe-area handling and touch targets. Do not claim WCAG conformance without a documented audit.

## Source-level audit findings

The current `index.html` contains a substantial inline stylesheet with successive overrides, including more than one definition of the header layout. The repository also contains several CSS files from earlier design iterations. Their active import/use relationships must be mapped before any deletion or consolidation. The source-level finding is not a claim that the rendered site is broken; it is a maintainability and regression risk requiring browser inspection.

## Validation matrix

| Viewport | Required review |
|---|---|
| 320 px | Header fit, dock fit, no horizontal overflow, legible service rows |
| 375 px | Common mobile layout, touch targets, safe-area clearance |
| 768 px | Tablet transition, readable columns and navigation |
| 1024 px | Desktop composition, header balance, service hierarchy |
| 1440 px | Maximum width, whitespace, hero and proof balance |

Also verify EN/SW completeness and meaning; all anchor destinations; call/WhatsApp actions; prices and payment safeguards; keyboard traversal; focus visibility; contrast; 200% zoom; reduced motion; print behaviour; and current Pages build/deploy plus fresh public-site response.

## Current implementation status

The homepage's inline stylesheet has been extracted without changing its rule order into `assets/css/site.css`. The Pages workflow now stages that local stylesheet, and the source regression suite checks the local reference and staging step. This is a structural extraction, not a visual redesign or CSS cascade consolidation: the stylesheet still contains historical successive overrides and requires a separately reviewed selector/cascade refactor.

This record does not claim a completed browser screenshot review, accessibility audit, production deployment or measured conversion improvement. Those must be evidenced before merge.


## Implementation update · 29 December 2026

The six subpages now use the same identity header, primary navigation, five-action floating dock and shared editorial CSS layer as the homepage. The implementation is source-committed on `main`.

The homepage alone currently carries the EN/SW toggle and translated strings. Do not present the six English-only subpages as bilingual or add a non-functional language switch. Complete route-by-route Kiswahili translation and human language review as a separate release workstream.

No rendered browser acceptance is claimed by this source update. The shared header, dock, route links, responsive fit, safe-area clearance, anchor positioning, keyboard focus and contrast still require browser verification on all seven routes.


## Ecosystem copy and design alignment addendum · 29 December 2026

The cross-repository editorial and technical authority is the [FELOH Ecosystem Copy, Design & Technical Alignment](https://github.com/donfelohke/Black-Afrika/blob/main/docs/FELOH-ECOSYSTEM-COPY-DESIGN-AND-TECHNICAL-ALIGNMENT-2026-12-29.md). This site-specific document remains authoritative for website implementation and validation; the Corpus standard governs shared identity, practice boundaries and copy production.

The seven routes have distinct jobs: Home (NAKEBUSEN enquiry and portfolio preview), About (founder and shared identity), NAKEBUSEN (services/prices/safeguards), Practices (domain boundaries), Work (source-linked portfolio), Research (programme and evidence navigation), Visit (Eldoret contact and arrival). Do not turn the homepage into an ecosystem-only landing page or let the customer path be obscured by founder narrative.

**Current implementation facts:** the EN/SW switch is implemented on the homepage only; six subpages remain English-only. The site remains text-first and image-free. Header and dock requirements are design targets, not evidence of complete subpage parity. CSS consolidation and rendered browser QA remain outstanding. Do not claim WCAG conformance or a fully bilingual seven-page release without evidence.


## 30 December 2026 — site integrity follow-up

The stylesheet artifact check and cross-route static integrity tests are being carried forward after PR #421. This does not certify rendered browser accessibility or production deployment.
