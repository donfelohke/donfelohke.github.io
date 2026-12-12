# NAKEBUSEN — Web Design & Technical Standards

**Version:** 1.1 · 12 December 2026  
**Status:** Current implementation standard  
**Primary identity:** NAKEBUSEN · LOCS · ELDORET, KENYA  
**Commercial promise:** Beautiful Roots. Considered Loc Care.

## 1. Design principles

- Commercial clarity before decoration.
- Specialist loc-care identity, not a general salon or luxury template.
- Cultural provenance is accurate and contextual; Lodwar is origin, Eldoret is operations.
- Customer journey is explicit: enquire, assess, agree, human confirmation.
- Mobile-first, fast, accessible, static and maintainable.
- No tracking, telemetry, cloud lock-in or unnecessary dependencies.

## 2. Visual tokens

| Token | Value direction | Purpose |
|---|---|---|
| Background | AMOLED black / charcoal | Main page and navigation |
| Anchor | Forest green | Brand accent and primary action |
| Primary text | Warm ivory | Main reading surface |
| Secondary | Clay | Secondary surfaces and emphasis |
| Highlight | Muted ochre | Small accents and metadata |

Typography: Cormorant Garamond for editorial headings, Inter for body and navigation, JetBrains Mono for prices and labels. Use local licensed font files or system fallbacks; do not load remote fonts.

## 3. Layout system

- One-page static HTML/CSS.
- Primary identity and promise in the first viewport.
- Three fixed-price service cards visible without unnecessary navigation.
- Eight-stage customer journey presented in a scannable grid.
- FAQ answers scope, booking, private extras, home visits and photo consent.
- Location and enquiry CTA remain prominent.
- Founder and GENJE context comes after the commercial journey.
- WARENA attribution is restrained; no WARENA public service cards.
- IKAI is absent from the public page.

## 4. Responsive and accessible requirements

- Mobile-first breakpoints and fluid type.
- No horizontal overflow at 320 CSS px.
- Semantic landmarks and one H1.
- Skip link and keyboard navigation.
- Visible focus indicators.
- Minimum 44px-class touch targets.
- WCAG 2.2 AA contrast target for text and controls.
- Reduced-motion support.
- EN/SW language switch preserves meaning and prices.
- Text zoom and reflow verified.
- Alt text for meaningful images; decorative images use empty alt.

## 5. Performance and dependency constraints

- No framework, package manager or build system unless separately approved.
- No analytics, trackers, third-party scripts or remote fonts.
- No external icon or UI runtime.
- Minimise CSS and images; use appropriate image dimensions and formats.
- Prefer local assets and native HTML.
- No client-side booking, checkout, customer database or payment integration.

## 6. Interaction and trust requirements

- WhatsApp enquiry is a direct human conversation, not a booking confirmation.
- No fake availability, auto-confirmation, fake success state or unimplemented button.
- No payment identifier is displayed unless verified and explicitly approved.
- No QR code or M-PESA STK push.
- Separate consent for service, photography, publication, research and follow-up.
- No beauty scoring, face analysis or health diagnosis.

## 7. Acceptance and evidence

A release record must identify commit, deployed version, browser/device, viewport, link checks, CTA checks, accessibility checks, language review and unresolved defects. Source review, CI and successful merge do not prove live deployment or manual browser QA.
