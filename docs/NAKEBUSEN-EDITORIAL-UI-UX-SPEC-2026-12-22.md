# NAKEBUSEN — Editorial UI/UX specification

**Date:** 2026-12-22  
**Scope:** Public static homepage, commercial loc-care journey and founder portfolio.  
**Status:** Coordinated responsive navigation and enquiry refinement.

## Design objective

Present NAKEBUSEN as a credible, distinctive loc-care practice. Make the offer, service scope, published prices, location and enquiry route easy to understand while retaining the wider FELOH portfolio as a separate discovery path.

The page is one coordinated system: identity establishes the brand, navigation orients, content explains and proves, the persistent mobile action converts, and the footer completes the journey. No element should compete with or obscure another.

## Brand and visual system

- **Grace — NAKEBUSEN:** the primary commercial practice.
- **Grit — WARENA:** engineering and systems practice.
- **Glory — GENJE:** creative expression.
- **IKAI:** research / work in progress.
- **Rule:** only NAKEBUSEN transacts commercially.

Use the established charcoal, warm-ivory, muted-jade, clay and ochre palette. Use local font stacks in this order: Cormorant Garamond / Iowan Old Style / Palatino / Georgia for editorial headings; Inter / Helvetica / Arial / system sans for reading; JetBrains Mono / SFMono / Consolas for prices and metadata. Do not fetch remote fonts.

The page remains text-first and text-only. No stock, generated, unapproved or embedded imagery; no decorative graphics, video, canvas or remote media. The separate Gallery repository governs asset provenance and approval, but its assets are not embedded on this website.

## Page and conversion hierarchy

1. **Top / identity:** NAKEBUSEN is the primary commercial identity. Keep the call and language controls together, with the unboxed WARENA attribution directly beneath; F3L0H remains the founder identity.
2. **Primary navigation:** four destinations only — Approach (`#locs`), Services (`#nakebusen`), Visit (`#visit`) and Work (`#work`). Each label must describe its actual destination. Do not duplicate destinations or place independent-work collaboration in the primary salon navigation; it is non-financial and belongs in the FELOH portfolio, not the NAKEBUSEN service journey.
3. **Hero:** one clear loc-care promise, a concise service index and a direct WhatsApp enquiry. The hero demonstrates the offer and human confirmation rather than relying on abstract values slogans.
4. **Loc-care position and services:** explain standards, then provide one authoritative source for published prices and service scope.
5. **Visit:** Eldoret location and directions after the visitor understands the offer.
6. **Founder practices and selected work:** WARENA, GENJE and IKAI remain distinct from NAKEBUSEN services; work records are source-linked and accurately labelled.
7. **Support and contact:** independent-work correspondence is non-financial and separate from service payment and appointment enquiries.
8. **Footer:** three grouped destinations — NAKEBUSEN, Work & practices, and Support & contact. It complements the primary navigation with a grouped secondary route structure.

An enquiry is not a booking. Availability and appointments require human confirmation. Do not invent opening hours, exact entrance details, service scope, testimonials or customer outcomes.

## Responsive navigation and persistent action

- Use one semantic primary-navigation element and one set of four destinations: Approach (`#locs`), Services (`#nakebusen`), Visit (`#visit`) and Work (`#work`).
- Keep one semantic primary-navigation element and one set of four destinations at every width.
- Above 60rem, display the four links inline; at and below 60rem, use the native `details/summary` disclosure. This is a content-fit breakpoint for the complete masthead, not a claim that all tablets are mobile devices.
- Keep the call and SW/EN controls visible in the masthead. Preserve the F3L0H founder identity at narrow widths by giving it a compact second row rather than removing it.
- At and below 60rem, retain one persistent **Enquire on WhatsApp** action on ordinary-height compact viewports. It is a conversion control, not section navigation; do not restore the five-link dock.
- On short landscape viewports (≤34rem high), move the enquiry action into normal document flow. Do not reserve overlay clearance or obscure reading space when the viewport is height-constrained.
- For fixed-action layouts, reserve bottom clearance and verify safe-area placement and keyboard focus. Footer groups stack progressively without changing semantic order.
- Footer groups stack progressively on narrow screens without changing their semantic order.
- Adapt composition, not content: the same proposition, prices, appointment boundaries, location, language control and portfolio remain available across viewport sizes.

## Language behaviour

Provide an English / Kiswahili toggle. The current implementation changes the document language and accessible control labels, and persists the user's choice using the local `nakebusen-language` storage key. It makes no network requests. All customer-facing and portfolio/support text with reviewed translations may use `data-sw`; keep proper names, technical labels and brand signatures unchanged where translation would reduce clarity. Kiswahili wording still requires human editorial review.

## Visual and interaction principles

- Editorial typography, asymmetric composition, disciplined spacing and restrained material surfaces.
- Use bento / modular grouping only when it explains a real content relationship.
- Keep glass effects limited to individual controls and provide opaque fallbacks.
- Avoid kinetic typography, scroll-jacking, generic AI imagery, excessive gradients and decorative card grids.
- Avoid unnecessary borders and boxes; use hierarchy, spacing and type before adding containers.
- Do not add competing CTAs, redundant navigation, repeated copy or unapproved imagery.

## Accessibility and quality baseline

- Target **WCAG 2.2 AA**: https://www.w3.org/TR/WCAG22/ — a target, not a conformance claim.
- Preserve semantic landmarks, one primary heading, visible keyboard focus, skip navigation, native disclosure controls and reduced-motion behaviour.
- Verify text contrast (4.5:1 normal text; 3:1 large text), keyboard operation, zoom, narrow viewports, safe-area insets and fixed-action focus clearance.
- Core Web Vitals good thresholds: LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1 at the 75th percentile: https://web.dev/articles/vitals
- Static tests do not replace manual keyboard, screen-reader and live-browser checks.

## Non-goals and constraints

Do not introduce a framework, tracking, analytics, remote dependencies, booking engine, payment automation, fake availability or fake interactive controls. Do not imply walk-in availability or an exact entrance location. Service payment instructions are for agreed NAKEBUSEN services only. Independent-work correspondence is non-financial; no separate payment route exists.

## Implementation record

This specification records the coordinated navigation refinement: four unboxed desktop destinations; the same four destinations in one native disclosure on mobile and tablet; a single persistent WhatsApp enquiry action on compact viewports replacing the five-link section dock; grouped footer navigation; and responsive bottom clearance. The current local English / Kiswahili toggle persists the selected language using localStorage and makes no network requests. The WARENA attribution remains unboxed below the call and language controls. The hero, authoritative service menu, Eldoret visit information, founder practices, portfolio records and payment boundaries remain intact.

The repository regression tests validate shared navigation destinations, native compact-view disclosure, founder identity retention, ordinary-height fixed enquiry placement and short-landscape in-flow behaviour. Passing static tests does not establish manual browser, keyboard, screen-reader or WCAG conformance.

### Responsive QA matrix

Before release, inspect 320×568, 360×800, 390×844, 600×900, 768×1024, 1024×768, 1280×800, 1440×900 and 1920×1080 CSS-pixel viewports. Also test 200% / 400% zoom, short landscape viewports, keyboard-only navigation, touch input, EN/SW switching, reduced motion, forced colours and focus visibility around both fixed and in-flow enquiry action states. These are required manual checks; no result is claimed until performed.

## Research references

- Figma, design trends: https://www.figma.com/resource-library/design-trends/
- W3C, Web Content Accessibility Guidelines 2.2: https://www.w3.org/TR/WCAG22/
- Google web.dev, Web Vitals: https://web.dev/articles/vitals
- MDN, Responsive web design: https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/CSS_layout/Responsive_Design
