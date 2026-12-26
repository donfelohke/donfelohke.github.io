> **Current correction — 27 December 2026:** The 21 December independent-works payment route is withdrawn and superseded. **ONLY NAKEBUSEN TRANSACTS commercially.** Independent-work correspondence is non-financial; no donation or payment instructions are current. **NAKEBUSEN does not offer braiding; the earlier on-demand wording is superseded.** This dated snapshot remains historical implementation provenance, not current authority. See the redacted [supersession record](INDEPENDENT-WORKS-PAYMENTS-AND-SUPPORT-2026-12-21.md).
>
> **Historical correction — 21 December 2026:** This 19 December snapshot is retained as historical implementation provenance, not current portfolio authority. The verified @donfelohke portfolio contains **eight owned repositories**; the two Guile projects are external references under `engstrand-config`, not owned repositories. The directory and validation statements below describing ten owned repositories are superseded. The 21 December note described a separate independent-works payment route, now superseded and withdrawn. The historical 19 December statement that braiding was available on demand is superseded; NAKEBUSEN does not offer braiding. No shaving. Current facts are governed by the Corpus ownership audit and `INDEPENDENT-WORKS-PAYMENTS-AND-SUPPORT-2026-12-21.md`.

# FELOH Public Platform — Final-State Record

**Date:** 19 December 2026  
**Repository:** `donfelohke/donfelohke.github.io`  
**Target:** protected `main` via pull request  
**Implementation branch:** `feat/feloh-public-platform`  
**Initial implementation snapshot:** `2afafac9e36cb91846d5eb60f00e8980b54d3526`  
**Latest content/test snapshot:** `a3047a1654a158fec0d5d56fa36e1b63b035b6fa`  
**Status:** Implemented on feature branch; review, automated checks and human QA remain release gates.

## 1. Final purpose

The website is the primary public front door for FELOH. It introduces the author and worldview, presents the three distinct practices, connects ideas with research and projects, maps the supporting ecosystem, and creates contextual routes for clients, contributors, collaborators, researchers and partners.

It is an editorial–ecosystem hybrid. It is not a GitHub mirror, a generic corporate brochure, a marketplace, CRM, booking engine or universal checkout.

## 2. Implemented information architecture

The page now follows:

1. FELOH masthead and navigation.
2. Hero: **Beautiful Roots. Sovereign Systems.** / **Ideas. Systems. Expression.**
3. Founder and worldview: ROOTED · SOVEREIGN · OPEN.
4. Practices: GRACE / NAKEBUSEN; GRIT / WARENA; GLORY / GENJE.
5. Editorial model: ideas and perspectives; research and investigation; projects and experiments.
6. Curated ten-repository directory grouped by actual role.
7. Supporting ecosystem: FELOH Corpus, IKAI and Gallery.
8. Contextual participation routes for different interests.
9. Full NAKEBUSEN customer module.
10. Closing invitation and footer.

The narrative order is WHO → WHY → WHAT → HOW → JOIN / ENGAGE. The visitor is not forced into one conversion funnel.

## 3. Implemented public identity and boundaries

- FELOH is the human author and connecting identity, not a fourth practice.
- Founder role line: Founder · CTO · Loctician · Creative Technologist.
- NAKEBUSEN is GRACE / enterprise and the only transaction interface.
- WARENA is GRIT / systems engineering and infrastructure.
- GENJE is GLORY / creative and embodied expression.
- FELOH Corpus is shared identity, governance, evidence and provenance.
- IKAI is identified as research / work in progress, not a released product.
- Gallery is identified as asset rights, consent, provenance and publication governance, not an automatically published image portfolio.
- Supporting engineering repositories are grouped beneath WARENA.
- **ONLY NAKEBUSEN TRANSACTS.**

## 4. Implemented repository directory

The homepage identifies the ten-repository inventory:

- `donfelohke.github.io` — primary public platform.
- `donfelohke` — founder profile and secondary GitHub discovery.
- `NAKEBUSEN` — loc-care enterprise.
- `WARENA` — engineering and infrastructure.
- `Genje` — creative practice.
- `feloh-corpus` — shared governance and evidence.
- `Ikai` — reflective-computing research.
- `Gallery` — asset governance.
- `dwl-guile` — supporting WARENA engineering.
- `home-service-dwl-guile` — supporting WARENA engineering.

The directory describes repository roles, not release maturity. Each specialist repository remains authoritative for its own content.

## 5. NAKEBUSEN customer safeguards retained

- Retouch & Styling — KES 700 fixed.
- Sisterlocs Retie — KES 1,500 fixed.
- Artificial Locs Installation — KES 3,500 fixed; mid-back length, required materials included.
- Braiding and nail care remain private/on-demand enquiries.
- Eldoret Town is the sole current operating base; Lodwar/Kanamkemer is provenance.
- Beside King's Square · Kisumu Road is a directional reference; exact entrance remains unverified.
- Call / WhatsApp: +254 719 635 415.
- Email: mela9ine@proton.me.
- Manual M-PESA Buy Goods Till 3511456; merchant display name FELIX LWOVA.
- Verify recipient and amount; never share PIN/OTP.
- An enquiry is not a booking. Payment does not confirm an appointment.
- No booking engine, checkout, STK push, payment API or automated payment-success claim.
- Persistent masthead action is **CALL NAKEBUSEN** via direct telephone link.
- NAKEBUSEN module retains the **NAKEBUSEN · WARENA POWERED** attribution.
- The NAKEBUSEN module lists Call first; WhatsApp remains the prominent alternative enquiry route.

## 6. Design and technical implementation

- Replaced the NAKEBUSEN-first masthead and global page identity with FELOH.
- Removed the orbit illustration and all embedded decorative media from the page.
- Replaced the full EN/SW selector with English-led content and no language-switch control.
- Added an editorial typography and colour system with CSS glassmorphism on the sticky masthead.
- Added responsive layouts for desktop, tablet and narrow mobile screens.
- Preserved reduced-motion, reduced-transparency, forced-colour and visible-focus support.
- Kept the site static: no scripts, framework, analytics, trackers, remote fonts, CDN or external runtime.
- Added a FELOH favicon.
- Retained GPL-3.0.

## 7. Documentation updated

- `README.md` — repository role, identity, architecture, customer facts and governance.
- `AGENTS.md` — contributor and coding-agent instructions aligned with new public role.
- `docs/ARCHITECTURE.md` — public platform architecture.
- `docs/SITE-ARCHITECTURE.md` — detailed page architecture and runtime boundaries.
- `docs/NAV-STRUCTURE.md` — navigation and contextual journeys.
- `docs/INFORMATION-DEPTH.md` — public layer versus specialist sources.
- `docs/ECOSYSTEM.md` — ten-repository role map.
- `docs/CONTENT-GOVERNANCE.md` — authority, evidence and publication rules.
- `docs/WEBCOPY.md` — scoped to the NAKEBUSEN commercial module, not global site identity.
- `docs/README.md` and `docs/DOCUMENTATION-TREE.md` — documentation routing.
- `CHANGELOG.md` — dated implementation record.
- `tests/test_site.py` — source regression tests for the new platform.

## 8. Validation status

Source-level structural inspection performed on the implementation branch confirms:

- One H1.
- Unique HTML IDs.
- No broken in-page fragment references.
- No script, form, image, picture, video or canvas elements.
- No remote font, CDN or tracking runtime dependency.
- No sitewide language selector.
- All ten repository entries and required commercial facts present.
- Responsive and reduced-motion CSS rules present.

The dependency-free Python regression suite and static site validation both passed in GitHub Actions on the latest code/test snapshot `a3047a1654a158fec0d5d56fa36e1b63b035b6fa` (Site checks run 50404848652; Static site validation run 50404848719). The later changes are documentation-only. The final docs snapshot has a separate validation run pending; check it before merge.

Still required before release:
- GitHub Actions results.
- Browser rendering at mobile and desktop widths.
- Keyboard and screen-reader review.
- Manual colour-contrast verification in actual component contexts.
- Live link and contact routing verification.
- Post-merge Pages deployment verification.
- FELOH Corpus ecosystem-map update to the new website role.

## 9. Cross-repository governance dependency

The FELOH Corpus ecosystem map currently describes this website as NAKEBUSEN-first. This repository now proposes and implements the FELOH-first public role. The Corpus map and any linked machine-readable inventory must be reconciled in the Corpus repository by its own governed change. No cross-repository mutation is included in this website change set.

## 10. Release boundary

This record documents the implemented feature-branch state. It is not proof of merge or deployment. The protected `main` branch must be updated through the repository's review process. Do not bypass protection, force-push, merge or deploy without the required review and explicit authorization.


## Repository ownership correction — 21 December 2026

A current authenticated GitHub inventory for @donfelohke returns **eight repositories**, not ten. The earlier ten-entry directory incorrectly attributed two external repositories to this account. Both names resolve under [engstrand-config](https://github.com/engstrand-config): [dwl-guile](https://github.com/engstrand-config/dwl-guile), a fork of djpohly/dwl, and [home-service-dwl-guile](https://github.com/engstrand-config/home-service-dwl-guile), an independently maintained repository. Neither is owned by @donfelohke. Treat the old ten-entry list as a historical research-scope inventory, not an authenticated ownership list. See the [repository ownership and dependency audit](https://github.com/donfelohke/feloh-corpus/blob/main/docs/REPOSITORY-OWNERSHIP-AND-DEPENDENCY-AUDIT-2026-12-21.md).
