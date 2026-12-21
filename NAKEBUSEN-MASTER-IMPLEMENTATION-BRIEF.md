> **SUPERSEDED 12 DECEMBER 2026:** This brief records an earlier LOCS/DIGITAL architecture and is retained for provenance only. Do not use it as a current public service, copy, navigation or technical authority. Use [Current Brand Canon](docs/BRAND-CANON.md), [Service Catalogue](docs/SERVICE-CATALOG.md), [Website Copy](docs/WEBCOPY.md), [Site Architecture](docs/SITE-ARCHITECTURE.md) and [Research & Quality Overhaul](https://github.com/donfelohke/NAKEBUSEN/blob/main/docs/NAKEBUSEN-RESEARCH-AND-QUALITY-OVERHAUL-2026-12-12.md).

# NAKEBUSEN — Master Implementation Brief

**Document ID:** NB-MIB-01  
**Version:** M1 · 30 October 2026  
**Status:** Historical baseline · superseded for current website copy, service facts, navigation and visual tokens  
**Historical authority:** BRAND-CANON.md · BRAND-MANUAL.md · PUBLIC-FACTS-REGISTER.md

> **Supersession notice (10 November 2026):** This brief records the earlier 30 October direction. It is not the active source of truth for the homepage headline, current service labels/prices, palette, footer or navigation. Use [WEBCOPY.md](./docs/WEBCOPY.md), [SERVICE-CATALOG.md](./docs/SERVICE-CATALOG.md), [PUBLIC-FACTS-REGISTER.md](./docs/PUBLIC-FACTS-REGISTER.md), [NAV-STRUCTURE.md](./docs/NAV-STRUCTURE.md) and [WEB-DESIGN-STANDARDS.md](./docs/WEB-DESIGN-STANDARDS.md) for the current approved baseline. Historical copy and tokens below are retained for provenance, not implementation.

## 1. Master direction

**Beautiful Roots. Sovereign Systems.**

**Craft, technology and culture rooted in African ingenuity.**

NAKEBUSEN brings together professional loc care and practical technology services in Eldoret Town, Kenya. It is one enterprise with two clear customer-facing paths: LOCS · CROWN and DIGITAL · WARENA.

**ONLY NAKEBUSEN TRANSACTS.**

GENJE ZA WARENA is the governing identity expression, not a separate commercial division. WARENA Systems is the technical identity within NAKEBUSEN DIGITAL. IKAI Mirror remains research, not a released product.

## 2. Canonical identity

**Exact lockup:** NAKEBUSEN Locs ° Powered by WARENA  
**Supporting signature:** @donfelohke · #HisGenjeness

Preserve the degree sign `°`. Do not substitute a bullet or middle dot.

**Founder public treatment:** Felix Lwova — Don Feloh, provisional. Do not globally replace the founder name. Copyright rights-holder remains subject to confirmation.

## 3. Canonical homepage content

**H1:** Beautiful Roots. Sovereign Systems.

**Supporting statement:** Craft, technology and culture rooted in African ingenuity.

**Introduction:** NAKEBUSEN brings together professional loc care and practical technology services in Eldoret Town, Kenya.

**Philosophy:** We believe human capability, cultural heritage and technical ingenuity belong together.

**Identity expression:** GENJE ZA WARENA. GENJE's authored English interpretation is GREATNESS; WARENA's is THE POWERFUL. These are distinct brand interpretations, not a literal translation.

**Community:** Watu ndio mali. Heshima idumu.

## 4. LOCS services and prices

All prices are published prices in Kenyan shillings.

| Service | Published price |
|---|---:|
| Retouch & Styling | KES 700 fixed |
| Sisterlocs Retie | KES 1,500 fixed |
| Artificial Locs Installation | KES 3,500 fixed |

Final cost depends on service scope, loc condition and materials. Braiding is available on demand only and is not a standard front-page service. No shaving. Do not promise unverified home visits or appointment availability. An enquiry is not a confirmed booking.

Primary enquiry: WhatsApp. Secondary: telephone.

## 5. DIGITAL service areas

Practical computing and infrastructure, including:

- GNU/Linux installation, administration and troubleshooting.
- Computer diagnostics, recovery and maintenance.
- Wi-Fi, router configuration and LAN networking.
- Small-office infrastructure and servers.
- Learning-space systems.
- Local-first and offline-capable environments.
- Reproducible development environments.

These are capability areas, not a guarantee of immediate availability. Scope, feasibility, deliverables, pricing and support must be agreed per engagement.

## 6. Approved visual tokens

| Token | Hex |
|---|---|
| Ink | `#111111` |
| Ivory | `#F2EFEA` |
| Ochre | `#D4AF37` |
| Terracotta | `#E2725B` |
| Forest | `#033500` |
| Blue | `#3A6D8C` |

Typography:
- Cormorant Garamond / Georgia fallback for editorial headings.
- Inter / system sans-serif fallback for body and controls.
- JetBrains Mono / system monospace fallback for technical labels.

No external font CDN. Self-hosted fonts require verified licences.

## 7. Design and component rules

- Editorial, text-first composition.
- Functional interface icons are permitted.
- Decorative artwork, ornamental gradients, excessive blur and unnecessary visual effects are excluded.
- Genuine LOCS portfolio photography is permitted only with recorded client permission.
- Keep service information and prices prominent.
- Preserve the current static single-page architecture and existing anchors unless a separately approved route migration is prepared.
- Preserve working WhatsApp, telephone, email, theme, language and navigation controls.
- Keep the mobile quick-navigation usable without obscuring content or keyboard focus.
- No unnecessary tracking, advertising profiles or external dependencies.

## 8. Accessibility and performance

Target WCAG 2.2 AA.

- Semantic HTML and one primary H1.
- Skip link, logical headings and visible keyboard focus.
- Accessible control names and state.
- Escape closes open navigation panels and restores focus.
- Respect reduced-motion preferences.
- Test actual colour pairings in light and dark themes.
- Reflow at 320, 360, 390, 430, 760 and 1024 CSS px, plus desktop.
- Preserve progressive enhancement and avoid unnecessary scripts.

## 9. Verification and release

Acceptance requires:
- Approved copy and service prices match the governing documents.
- Canonical lockup and palette are exact.
- English and Kiswahili content are aligned and reviewed.
- Navigation, themes, language and contact destinations work.
- No horizontal overflow at the required viewports.
- Static HTML, inline JavaScript and browser UI checks pass.
- Manual keyboard and screen-reader review is recorded.
- Actual GitHub Pages deployment is checked separately after merge.

A successful pull-request workflow is not proof of live deployment or full WCAG conformance.

## 10. Change control

Use a feature branch and reviewed pull request for material changes. Record the exact commit and test evidence. Keep specification, implementation, testing, verification and deployment distinct.

**Governing principle:** Preserve what works. Reconcile what conflicts. Verify what changes.
