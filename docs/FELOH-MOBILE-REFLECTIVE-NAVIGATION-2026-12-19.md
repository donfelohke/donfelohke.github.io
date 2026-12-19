# FELOH Public Platform — Mobile Reflective Navigation Research & Change Record

**Date:** 19 December 2026  
**Baseline branch:** `main`  
**Baseline commit:** `a59b3a896ef9ee3bb3fd5010e7a8822f28d29825`  
**Change branch:** `feat/mobile-glass-practice-dock`  
**Status:** Mobile navigation and AMOLED visual refinement implemented on the review branch; automated regression/static validation passed; manual visual/device QA and release gates pending.

## 1. Before-state record

The baseline is the FELOH-first public platform. It has:
- A sticky translucent topbar with horizontal primary navigation.
- A persistent direct-call action for NAKEBUSEN.
- Three practice entries: NAKEBUSEN, WARENA and GENJE.
- A full NAKEBUSEN commercial module with service prices, scope, FAQs, manual payment instructions, location and human-led contact.
- A static HTML/CSS implementation with no JavaScript, remote fonts, CDN, tracking or embedded media.
- Responsive horizontal navigation on narrow screens, but no persistent quick route to the three practices.

The baseline is source-inspected at commit `a59b3a896ef9ee3bb3fd5010e7a8822f28d29825`; this is not a screenshot or live-device certification.

## 2. Research findings applied

### Functional glass belongs to navigation

Apple's Human Interface Guidelines describe Liquid Glass as a functional layer for controls and navigation, distinct from the content layer. It specifically cautions against applying the material throughout content surfaces because this can add complexity and weaken hierarchy.

Source: https://developer.apple.com/design/human-interface-guidelines/materials

### Fixed controls must not obstruct reading or focus

WCAG 2.2 includes target-size minimum requirements and focus-visibility requirements. The new dock uses 48 CSS-pixel minimum control height, explicit accessible names and reserved bottom space. The destination anchors receive scroll offsets so fixed navigation is less likely to cover the target heading.

Source: https://www.w3.org/TR/WCAG22/

### Performance remains a release criterion

The new control is CSS-only and uses no images, scripts, remote assets or additional runtime dependencies. This is a design decision intended to limit implementation cost, not a measured performance result.

Core Web Vitals reference: https://developers.google.com/search/docs/appearance/core-web-vitals

## 3. Change implemented

A narrow-screen-only practice dock is added:
- LOCS → NAKEBUSEN commercial module.
- LINUX → WARENA practice entry.
- LIVE → GENJE practice entry.

The WARENA and GENJE practice entries now have stable fragment IDs. The dock:
- Uses a restrained translucent dark material with blur and saturation.
- Uses 48px-high links.
- Provides accessible names beyond the short visual labels.
- Respects safe-area insets.
- Reserves page-bottom space.
- Has reduced-transparency and forced-colour fallbacks.
- Is hidden on wider screens, where the existing full navigation remains.

The page's editorial and commercial reading surfaces remain opaque. No decorative imagery or new runtime was introduced.

## 4. Before / after comparison

| Area | Before | After |
|---|---|---|
| Mobile practice discovery | Horizontal primary navigation | Existing navigation plus persistent three-route dock |
| NAKEBUSEN access | Primary navigation and call action | Direct LOCS shortcut to full service module; call action retained |
| WARENA access | Primary navigation's Practices link, then find practice | Direct LINUX shortcut to WARENA entry |
| GENJE access | Primary navigation's Practices link, then find practice | Direct LIVE shortcut to GENJE entry |
| Visual material | Translucent sticky topbar | Topbar plus restrained floating glass dock on narrow screens |
| Touch sizing | Existing links and actions | Dock links explicitly 48px minimum height |
| Accessibility fallback | Existing focus, reduced-motion, reduced-transparency and forced-colour rules | Dock adds named links, focus treatment, reduced-transparency and forced-colour handling |
| Runtime | Static HTML/CSS | Still static HTML/CSS; no added JavaScript or assets |

## 5. Trade-offs and risks

- A persistent dock consumes viewport space; bottom padding and safe-area handling mitigate but do not replace real-device inspection.
- The three short labels are brand shorthand; accessible names provide the full destinations.
- A dock can compete with the top navigation. It is therefore restricted to narrow screens and only exposes the three principal practices.
- Browser support and visual contrast of backdrop filtering vary; opaque fallback is included.
- No claim of user-tested conversion improvement is made.

## 6. Validation

Source regression coverage checks:
- All three fragment destinations exist.
- The dock and each link have accessible labels.
- Dock link height is at least 48px.
- Reduced-transparency and forced-colour rules are present.
- Bottom scroll space is reserved.
- Existing static-page, brand, price, payment, privacy and link-integrity assertions remain active.

Still required:
1. Run the repository's Python regression suite and static HTML validation in GitHub Actions.
2. Inspect narrow mobile widths, including 320px and 360px, and a tablet/desktop width.
3. Test keyboard focus and ensure the dock does not obscure the focused element or destination heading.
4. Test reduced transparency and forced-colours.
5. Verify call, map, email and WhatsApp routes.
6. Review the pull request before merge; verify Pages deployment separately.

## 7. Release boundary

This change is committed only to `feat/mobile-glass-practice-dock`. It does not modify protected `main`, merge the pull request or claim production deployment. No payment, service, brand, location or contact facts have been changed.


## 8. AMOLED visual refinement — 19 December 2026

### Before
The live design system used a porcelain/light canvas, dark ink typography and forest/clay accents, with a dark hero and dark NAKEBUSEN section. The page did not meet the established true-black AMOLED direction.

### Change
The review branch now applies:
- True-black page canvas with near-black raised surfaces.
- High-contrast ivory typography and muted readable secondary text.
- Restrained forest/pearl highlights, with clay and ochre retained for practice differentiation.
- Subtle CSS-only ambient gradients and restrained hover feedback.
- Consistent dark treatment across all major content and commercial sections.
- Functional translucent navigation; content panels remain legible and largely opaque.
- Reduced-transparency and forced-colour fallbacks.

### Constraints preserved
- No decorative images, video, canvas, illustrations or external font loading.
- No JavaScript, tracking, CDN or runtime dependencies.
- No change to NAKEBUSEN service names, prices, payment instructions, location or contact facts.
- No change to the ONLY NAKEBUSEN TRANSACTS boundary.

### Validation and remaining work
Automated static publication regression tests and static site validation passed for the AMOLED refinement commit. The GitHub Pages build/deploy jobs were skipped for this pull-request event; this is not a production deployment. Manual inspection at 320px, 360px, tablet and desktop widths, keyboard/focus review, reduced-transparency and forced-colour checks remain release gates.
