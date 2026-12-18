# NAKEBUSEN — Web Design & Technical Standards
**Version:** 2.0 · 19 December 2026  
**Direction:** Contemporary Atelier × Modern Institution × Living Archive.

## Design intent
Expressive, tactile beauty storytelling; architectural information hierarchy; material richness and continuity. Avoid generic salon templates, luxury imitation and technology-demo aesthetics.

## Visual tokens
| Token | Value | Role |
|---|---|---|
| Carbon | #202421 | Primary dark field, footer, editorial contrast |
| Porcelain | #F0EBDD | Main canvas and light text |
| Oxide | #8F4D37 | Editorial accent and emphasis |
| Sage | #849181 | Payment/information surface |
| Raw Linen | #C9B99C | Quiet highlight and metadata |

Editorial serif with system fallbacks; neutral system sans for reading; system monospace for prices and metadata. No remote font delivery. Glassmorphism is restrained to the sticky navigation, with an opaque reduced-transparency fallback.

## Composition
- Asymmetric hero: large typographic promise and CSS-built editorial artwork.
- Service offer is a price-led list, not generic cards.
- Porcelain, carbon and sage sections create a deliberate rhythm.
- THE BLACK PEARL is an editorial signature, never a competing business identity.
- One dominant action: WhatsApp enquiry, repeated in the closing section.
- No stock photography or generated loc portraits represented as client work.

## Accessibility and engineering
- Static HTML/CSS; CSS-only EN/SW selector; no framework or runtime JS.
- Semantic landmarks, one H1, skip link, native details/summary.
- Visible focus; touch controls at least 44px class; reflow at 320px.
- WCAG 2.2 AA contrast target: 4.5:1 normal text and 3:1 large text/interface boundaries. Calculated key pairs: carbon on sage 4.75:1; body ink on sage 5.05:1; oxide on porcelain 5.37:1; porcelain on carbon 13.20:1. Verify the final rendered combinations before release.
- Reduced motion, reduced transparency and forced-colour fallbacks.
- No trackers, forms, remote fonts, CDN or third-party scripts.
- Avoid duplicate CSS overrides; maintain canonical component rules.

## Photography and consent
No gallery until authentic NAKEBUSEN work photography is available and publication permission is explicit and separately recorded. Enquiry photo sharing is not publication consent.

## Release
Validate HTML structure, duplicate IDs, fragment destinations, mobile overflow, focus, contrast, language parity, metadata and links. Source checks do not replace manual device/browser, screen-reader, human Kiswahili and deployed-page review.
