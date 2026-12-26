# Public Website — Quality, Content & Release Assurance

**Review date:** 2026-12-12  
**Scope:** public static website, customer journey, content, accessibility, navigation and deployment evidence.  
**Authority:** NAKEBUSEN owns commercial facts and customer-facing service terms; FELOH Corpus owns shared identity and cross-project terminology; this repository owns website implementation.

## Experience objective

The page is a NAKEBUSEN-first commercial entry, not a generic FELOH portal. A first-time visitor should quickly understand specialist loc care, the Eldoret operating base, three fixed prices, service-scope boundaries and the direct enquiry route. WARENA attribution is restrained. GENJE remains a distinct secondary creative destination. IKAI is research/WIP and absent from public copy.

## Content and copy controls

- Lead with **NAKEBUSEN · LOCS · ELDORET, KENYA** and **Beautiful Roots. Considered Loc Care.**
- Use **NAKEBUSEN · WARENA POWERED** as technical attribution; do not imply a second public service path.
- Keep the three fixed prices aligned with the NAKEBUSEN source catalogue: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500.
- Describe Artificial Locs Installation as mid-back length with required materials included.
- Do not imply wash, detox, repair, extra length/count, product, method or duration unless confirmed in the controlling catalogue.
- NAKEBUSEN does not offer braiding. Nail care is not a public headline offer or published price.
- State clearly that an enquiry is not a confirmed booking.
- Do not publish an unverified M-PESA identifier or imply automated booking/payment verification.
- Maintain English/Kiswahili parity; do not publish unreviewed machine translations.
- Keep Lodwar as provenance and Eldoret as the sole current operating base.

## Design and navigation acceptance

- Preserve lightweight static HTML/CSS; no framework, analytics, tracking, remote fonts or third-party runtime.
- Make the primary customer action obvious without competing project links.
- Use semantic landmarks, logical heading order, visible focus, keyboard-operable controls, sufficient contrast and reduced-motion support.
- Verify small-screen layouts, safe-area insets, text zoom, long translations and touch-target spacing.
- Every visible control must work. Remove decorative controls that imply unsupported functionality.
- Check image alternatives, metadata, canonical URL, sitemap and robots directives.
- Check links for correct destination, context and current ownership.

## Proof required before release

1. Run `python -m unittest discover -s tests -v`.
2. Validate HTML and internal anchors.
3. Run link checks against internal and external destinations, recording transient failures separately.
4. Test keyboard-only navigation and focus visibility.
5. Test screen-reader landmarks and control names.
6. Inspect current Android/mobile and desktop browser rendering.
7. Verify EN/SW content parity and price consistency against the enterprise source.
8. Verify the deployed Pages artifact independently after merge.

A passing source test is not browser QA. A successful build is not proof of deployment. Record commit SHA, workflow run, tested browsers/devices, findings and deployed URL.

## Current verification boundary

This PR changes source and documentation. It does not claim that a fresh real-device, screen-reader, human translation or post-deployment browser test has been completed.
