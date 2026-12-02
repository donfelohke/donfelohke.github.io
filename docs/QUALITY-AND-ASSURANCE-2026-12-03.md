# Public website — quality, content and release assurance

**Review date:** 2026-12-03  
**Scope:** the public static website, customer journey, content, accessibility, navigation and deployment evidence.  
**Authority:** NAKEBUSEN owns commercial facts and customer-facing service terms; FELOH Corpus owns shared identity and cross-project terminology. This repository owns the implementation.

## Experience objective

The page is a NAKEBUSEN-first commercial entry, not a generic FELOH portal. A first-time visitor should quickly understand the loc-care offer, location, approved prices, enquiry route and what happens next. WARENA and GENJE remain distinct secondary destinations. IKAI remains research/WIP and must not be presented as a released product or customer service.

## Content and copy controls

- Lead with the approved lockup **NAKEBUSEN · WARENA POWERED** and the loc-care proposition.
- Use direct, concrete language: service, scope, price, location, enquiry and next step.
- Keep the three approved fixed service prices aligned with the NAKEBUSEN source catalogue: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500.
- State clearly that an enquiry is not a confirmed booking.
- Keep nails and braiding available only by private enquiry; do not elevate them into the main public offer.
- Do not imply automated booking, checkout, payment verification or payment success.
- Maintain authored English/Kiswahili parity; do not publish literal or unreviewed machine translations.
- Avoid repeated historical identity summaries in public copy. Link to canonical records instead.

## Design and navigation acceptance

- Preserve the lightweight, static HTML/CSS architecture; no framework, analytics, tracking, remote fonts or third-party runtime.
- Keep the primary customer action visually obvious without making secondary project links compete with it.
- Use semantic landmarks, logical heading order, visible focus, keyboard-operable controls, sufficient contrast and reduced-motion support.
- Verify small-screen layouts, safe-area insets, text zoom, long translations and touch target spacing.
- Every visible control must work. Remove decorative controls that imply unsupported functionality.
- Check image alternatives, metadata, canonical URL, sitemap and robots directives.
- Check links for correct destination, context and current ownership.

## Proof required before release

1. Run `python -m unittest discover -s tests -v`.
2. Validate HTML and internal anchors.
3. Run link checks against internal and external destinations, recording transient failures separately.
4. Test keyboard-only navigation and focus visibility.
5. Test screen-reader landmarks and form/control names.
6. Inspect current Android/mobile and desktop browser rendering.
7. Verify EN/SW content parity and price consistency against the source register.
8. Verify the deployed Pages artifact independently after merge.

A passing source test is not browser QA. A successful build is not proof of deployment. Record commit SHA, workflow run, tested browsers/devices, findings and the deployed URL.

## Current known verification boundary

Repository source and workflow configuration have been inspected. This document does not claim that a fresh real-device, screen-reader or post-deployment browser test has been completed. Track those results in the release evidence record.

## Related authorities

- [NAKEBUSEN service catalogue](https://github.com/donfelohke/NAKEBUSEN/blob/main/docs/service-catalogue.md)
- [NAKEBUSEN price decision](https://github.com/donfelohke/NAKEBUSEN/blob/main/docs/PRICE-DECISION-2026-12-02.md)
- [Portfolio-wide experience and assurance standard](https://github.com/donfelohke/feloh-corpus/blob/main/docs/FELOH-GITHUB-PORTFOLIO-QUALITY-AND-ASSURANCE-STANDARD-2026-12-02.md)
