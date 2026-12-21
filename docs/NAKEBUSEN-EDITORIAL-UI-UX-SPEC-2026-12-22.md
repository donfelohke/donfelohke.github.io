# NAKEBUSEN — Editorial UI/UX specification

**Date:** 2026-12-22  
**Scope:** Public static homepage, commercial loc-care journey and founder portfolio.

## Design objective

Present NAKEBUSEN as a credible, distinctive loc-care practice. The page must make the offer, service scope, published prices, location and enquiry route easy to understand while retaining the wider FELOH portfolio as a separate discovery path.

The design is editorial rather than template-driven: strong type hierarchy, disciplined spacing, quiet surfaces, clear content grouping and individual floating controls.

## Brand and visual system

- **Grace — NAKEBUSEN:** the primary commercial practice.
- **Grit — WARENA:** engineering and systems practice.
- **Glory — GENJE:** creative expression.
- **IKAI:** research / work in progress.
- **Rule:** only NAKEBUSEN transacts commercially.

Use the established charcoal, warm-ivory, muted-jade, clay and ochre palette. Use local font stacks in this order: Cormorant Garamond / Iowan Old Style / Palatino / Georgia for editorial headings; Inter / Helvetica / Arial / system sans for reading; JetBrains Mono / SFMono / Consolas for prices and metadata. Do not fetch remote fonts.

The page remains text-first and text-only. No stock, generated, unapproved or embedded imagery; no decorative graphics, video, canvas or remote media. The separate Gallery repository governs asset provenance and approval, but its assets are not embedded on this website.

## Page and conversion hierarchy

1. **Hero:** one clear loc-care promise, a concise three-service index and a direct WhatsApp enquiry.
2. **Loc-care position:** explain the practice and its standards without repeating the service menu.
3. **Services:** one authoritative price source, with service scope, price and enquiry action.
4. **Visit:** Eldoret location and directions after the visitor understands the offer.
5. **Founder practices:** WARENA, GENJE and IKAI remain separate from NAKEBUSEN services.
6. **Selected work:** source-linked projects with accurate maturity labels.
7. **GitHub and support:** developer discovery and voluntary independent-works support remain distinct from service payment.
8. **Contact and footer:** clear routes to the correct practice.

An enquiry is not a booking. Availability and appointments require human confirmation. Do not invent opening hours, exact entrance details, service scope, testimonials or customer outcomes.

## 2026 design trends: selective adoption

Trends are art-direction options, not standards. Adopt only those that improve clarity and brand distinction:

- Editorial typography and asymmetric composition: adopt.
- Modular / bento grouping: use only where content relationships justify it.
- Tactile, material-led presentation: express through copy and restrained surfaces, not unapproved media.
- Kinetic typography and scroll effects: avoid unless a demonstrated usability benefit exists.
- Glass effects: keep limited to individual floating controls; preserve opaque fallbacks.
- Generic AI imagery, excessive gradients, scroll-jacking and decorative card grids: reject.

## Interaction and responsive behaviour

- Keep identity, primary navigation, call action, founder identity and language control as separate floating elements.
- Provide an English / Kiswahili toggle for the customer-facing loc-care journey. Update the document language and control state; do not persist the choice or call remote services. Founder research / portfolio sections and independent-support payment instructions remain explicitly identified as English until translated and reviewed.
- Use the compact five-link dock on mobile and tablet widths below 60rem; keep navigation and control tap targets at least 44 CSS pixels.
- Preserve visible keyboard focus, skip navigation, semantic headings, native disclosure controls and reduced-motion behaviour. Add scroll clearance above and below fixed navigation so keyboard focus and anchor targets are not obscured.
- Keep the WARENA signature unboxed: no black pill or dark rectangle behind white lettering. Use the existing jade/ivory palette and text treatment.
- The hero should show evidence of the offer: published service scope and human appointment confirmation, not abstract values slogans. Keep actual prices authoritative in the service section only.
- Do not introduce a framework, tracking, analytics, remote dependencies, booking engine, payment automation or fake interactive controls.

## Quality baseline

- Target **WCAG 2.2 AA**: https://www.w3.org/TR/WCAG22/
- Core Web Vitals good thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile: https://web.dev/articles/vitals
- Use responsive layouts, semantic HTML, descriptive metadata, valid internal anchors and compressed local resources if approved assets are ever introduced.
- Static tests do not replace manual keyboard, screen-reader, narrow-viewport and live-browser checks.

## Implementation record

This specification accompanies the editorial refinement that removes duplicate hero pricing, gives the hero service index a navigational role, places the detailed service menu before the visit section, and establishes one canonical inline stylesheet for the text-only homepage. The obsolete, unused stylesheet is removed from the repository and Pages staging. The follow-up implementation adds a local English / Kiswahili toggle for the commercial loc-care journey, an unboxed WARENA signature, a proof-led hero footer and additional scroll clearance for fixed navigation. The language toggle is the only runtime JavaScript; the language choice is not stored and no network requests are made. The Eldoret visit section describes the location and directions without implying walk-in availability; customers are asked to contact NAKEBUSEN to confirm a suitable time, and appointments remain human-confirmed.

## Research references

- Figma, 2026 design trends: https://www.figma.com/resource-library/design-trends/
- W3C, Web Content Accessibility Guidelines 2.2: https://www.w3.org/TR/WCAG22/
- Google web.dev, Web Vitals: https://web.dev/articles/vitals
- MDN, Responsive web design: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design
