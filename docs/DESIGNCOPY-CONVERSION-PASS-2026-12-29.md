# Homepage Designcopy & Conversion Pass — 29 December 2026

**Repository:** `donfelohke/donfelohke.github.io`  
**Scope:** Homepage hero, first-screen conversion hierarchy, quick navigation, floating dock and search/social descriptions.  
**Status:** Source-level copy contract; the current homepage source contains the specified hero hierarchy. Rendered visual QA and fresh deployment verification remain separate release gates.

## Governing copy

The homepage hero now follows the approved NAKEBUSEN commercial hierarchy in `docs/WEBCOPY.md`:

- **Eyebrow:** NAKEBUSEN · LOCS · ELDORET, KENYA
- **H1:** Beautiful Roots.
- **Lead:** Considered loc care, rooted in skill, individuality and respect.
- **Proposition:** Specialist loc care in Eldoret, with the three named services, published prices, clear scope and no unapproved extras.
- **Primary action:** Enquire on WhatsApp.
- **Secondary action:** View services & prices.

The previous two-line H1 and three competing hero buttons are removed. Telephone remains available in the persistent header. Location and directions remain one tap away in the quick links and floating dock. The portfolio and research routes remain discoverable without competing with the customer enquiry action.

## Interaction and visual decisions

- Retain the static HTML/CSS architecture and existing site stylesheet.
- Add one narrowly scoped stylesheet rather than extending the accumulated override chain in `site.css`.
- Keep the page image-free; no stock, generated or placeholder photography is introduced.
- Keep the service offer as a price-led list, not generic cards.
- Separate the five dock actions into independent floating controls: Home, Services, Visit, Work and icon-only WhatsApp.
- Preserve EN/SW switching, semantic landmarks, keyboard focus, reduced-motion support and safe-area spacing.
- Update description metadata to describe the actual commercial offer rather than mixing the customer journey with the portfolio.

## Acceptance checks

- [ ] One primary H1: Beautiful Roots.
- [ ] Primary hero action is WhatsApp; secondary action is services and prices.
- [ ] Three service names and published prices remain unchanged.
- [ ] No new images, external fonts, frameworks, trackers or runtime dependencies.
- [ ] EN/SW hero copy remains aligned.
- [ ] Dock remains usable at 320 CSS px and on wider screens.
- [ ] HTML, fragment links, CSS, mobile overflow and existing Actions workflows pass.
- [ ] Review the rendered mobile and desktop page after deployment; automated source checks do not establish visual or WCAG conformance.

## Release boundary

This change does not alter service scope, payment instructions, business location, telephone, email, repository identities or the FELOH commercial boundary. Only NAKEBUSEN transacts. The PR must be reviewed and merged before the live page changes.


## Ecosystem alignment addendum · 29 December 2026

The current cross-project authority is the [FELOH Ecosystem Copy, Design & Technical Alignment](https://github.com/donfelohke/Black-Afrika/blob/main/docs/FELOH-ECOSYSTEM-COPY-DESIGN-AND-TECHNICAL-ALIGNMENT-2026-12-29.md). The homepage remains NAKEBUSEN-led because the first user task is a local loc-care enquiry; FELOH portfolio discovery is secondary, not absent.

Do not rewrite the hero into a generic founder slogan. Keep **Beautiful Roots.** as the H1; keep the service proposition, Eldoret location, exact prices and direct enquiry visible; keep the seven-page ecosystem discoverable through navigation and supporting sections. The website is text-first and image-free. The EN/SW toggle is homepage-only pending complete subpage translation. No rendered visual or accessibility conformance claim is made by this source-level update.
