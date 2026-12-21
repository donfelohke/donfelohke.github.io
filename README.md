# FELOH — Public Platform

**Public address:** [donfelohke.github.io](https://donfelohke.github.io/)  
**Identity:** F3L0H 🇰🇪 · [@donfelohke](https://github.com/donfelohke) · #HisGenjeness  
**Public role:** Primary public front door for the FELOH ecosystem.

This repository contains the source for the public, editorial and ecosystem platform. It introduces the person and worldview behind FELOH, presents the distinct practices, connects ideas with research and projects, and provides context-sensitive routes for clients, collaborators, contributors, researchers and partners.

The site is a static, text-first public experience. It is not a GitHub mirror, generic corporate brochure, marketplace, CRM, booking engine or universal checkout. The homepage serves two journeys: a direct NAKEBUSEN loc-care path and a deeper FELOH discovery path.

## Identity and public hierarchy

**FELOH** is the human author and connecting identity—not a fourth practice.

| Expression | Domain | Public role |
|---|---|---|
| **GRACE · NAKEBUSEN** | Enterprise | Specialist loc-care business and the only commercial transaction interface |
| **GRIT · WARENA** | Engineering | Systems engineering, infrastructure and libre-first computing |
| **GLORY · GENJE** | Creative expression | Genge-rooted sound, movement, livecoding, choreography and performance |

Supporting ecosystem:
- **FELOH Corpus:** shared identity, terminology, governance, evidence, provenance and cross-project navigation.
- **IKAI:** reflective-computing research / work in progress; not a released product or commercial service.
- **Gallery:** asset rights, consent, provenance and publication governance; not an automatic public image library.

**ONLY NAKEBUSEN TRANSACTS.**

Digital capability across FELOH is powered by WARENA: it strengthens NAKEBUSEN experiences and enables the systems behind FELOH research and creative expression. Voluntary support for independent work is distinct from NAKEBUSEN service payments. The public platform does not imply a donation processor or repurpose a service-payment channel.

## Current release state

The research-led homepage and its documentation were merged into `main` through [PR #264](https://github.com/donfelohke/donfelohke.github.io/pull/264) at merge commit `cfdc517a40afb31a28e9f36da07d140f000193c2` on 19 December 2026. The main-branch source contains the revised hero, service-fit guide, four selected research records and the corrected customer journey. The page source omits the old Till number and merchant name pending owner verification.

**Repository merge is confirmed; live deployment is not updated yet.** A live check after the merge still returned the older page, including the former “Care” step and old Till / merchant instructions. The merged source omits those payment identifiers pending owner verification. Do not assume the public URL has adopted the new source until a fresh live check confirms it. See the [quality review](docs/FELOH-PUBLIC-PLATFORM-QUALITY-REVIEW-AND-REDESIGN-2026-12-19.md), [before/after comparison](docs/FELOH-PUBLIC-PLATFORM-COMPARE-AND-CONTRAST-2026-12-19.md) and [release reconciliation](docs/FELOH-PUBLIC-PLATFORM-RELEASE-RECONCILIATION-2026-12-19.md).

## Editorial model

The homepage serves two parallel journeys:

- **Customer journey:** discover → enquire → agree scope and price → direct human appointment confirmation.
- **Discovery journey:** FELOH and worldview → distinct practices → ideas and selected research records → repository directory → ecosystem → participation.

The NAKEBUSEN customer route remains immediately discoverable. The editorial path must not become a barrier to loc-care conversion.

Editorial principle: **Speak with conviction. Demonstrate with evidence. Build with purpose.**

Distinguish personal opinion, research findings, established practice positions, proposals, implementation evidence and unknowns. Do not present research as a released product or a repository as proof of deployment. Specialist repositories remain authoritative for their own work.

## Public repository directory

The verified @donfelohke portfolio contains eight repositories:

1. [`donfelohke.github.io`](https://github.com/donfelohke/donfelohke.github.io) — public platform.
2. [`NAKEBUSEN`](https://github.com/donfelohke/NAKEBUSEN) — loc-care enterprise.
3. [`WARENA`](https://github.com/donfelohke/WARENA) — engineering and infrastructure.
4. [`Genje`](https://github.com/donfelohke/Genje) — creative practice.
5. [`feloh-corpus`](https://github.com/donfelohke/feloh-corpus) — shared governance and evidence.
6. [`Ikai`](https://github.com/donfelohke/Ikai) — reflective-computing research.
7. [`Gallery`](https://github.com/donfelohke/Gallery) — asset governance.
8. [`donfelohke`](https://github.com/donfelohke/donfelohke) — founder profile.

Repository presence does not imply release maturity. See the [current repository ownership audit](https://github.com/donfelohke/feloh-corpus/blob/main/docs/REPOSITORY-OWNERSHIP-AND-DEPENDENCY-AUDIT-2026-12-21.md) for the verification basis.

## External engineering references

The following repositories are relevant technical references in WARENA research. They are **not owned by @donfelohke** and are not part of the eight-repository portfolio:

- [engstrand-config/dwl-guile](https://github.com/engstrand-config/dwl-guile) — an externally maintained fork of [djpohly/dwl](https://github.com/djpohly/dwl).
- [engstrand-config/home-service-dwl-guile](https://github.com/engstrand-config/home-service-dwl-guile) — an independently maintained Guix Home integration repository.

Do not describe either repository as a FELOH-owned fork, assign its commits or pull requests to @donfelohke, or count it as an owned portfolio repository.

## NAKEBUSEN customer information

**NAKEBUSEN · LOCS · ELDORET, KENYA**  
**Beautiful Roots. Considered Loc Care.**

- Retouch & Styling — **KES 700 fixed**.
- Sisterlocs Retie — **KES 1,500 fixed**.
- Artificial Locs Installation — **KES 3,500 fixed**; finished mid-back length with required materials included.
- Braiding is available on demand; it is not a headline public offer. Nails and other extras are not public headline offers or public prices.
- Eldoret Town, Uasin Gishu County, Kenya is the sole current operating base. Lodwar/Kanamkemer is provenance, not a second branch.
- Directional reference: Beside King's Square · Kisumu Road. The exact shop entrance is not independently verified.
- Call / WhatsApp: **+254 719 635 415**.
- Email: **mela9ine@proton.me**.
- An enquiry is not a booking. A person confirms suitability, scope, availability, timing and price.
- **Manual M-PESA service payment (owner-confirmed):** Lipa na M-PESA → Buy Goods and Services → Till **3511456**. Confirm the displayed merchant name is **FELIX LWOVA** and the amount exactly matches what NAKEBUSEN agreed with you. Pay only after service scope and total are agreed. If the merchant name or amount differs, stop and contact NAKEBUSEN directly. Never share your PIN or one-time code. Payment does not book or confirm an appointment.

The NAKEBUSEN service catalogue in the enterprise repository is the controlling source for service names, prices and scope.

## Design and technical constraints

- Static HTML, CSS and Markdown; no framework or application runtime.
- No decorative graphics, photos, illustrations or embedded media unless separately approved.
- Expressive typography, colour, editorial composition, CSS layout and functional glassmorphism.
- English-led copy today; a complete Kiswahili edition requires accurate translation and human review. Do not present incidental Sheng or brand language as a substitute for translation.
- Mobile-first, responsive, keyboard-operable, reduced-motion aware and tested against WCAG 2.2 requirements.
- No analytics, tracking, profiling, remote fonts, CDN dependency or unnecessary JavaScript.
- No fake forms, fake dashboards, placeholder controls or unimplemented search.
- No booking engine, checkout, QR code, M-PESA API, STK push or automated payment-success claim.
- Preserve GPL-3.0 and all existing customer safeguards.
- Do not invent testimonials, opening hours, availability, credentials, outcomes or exact entrance directions.
- Do not publish private research or unapproved creative/client assets.

## Source and governance

- [Public website source](index.html) · [Documentation index](docs/README.md).
- [Current site architecture](docs/SITE-ARCHITECTURE.md).
- [Navigation and content hierarchy](docs/NAV-STRUCTURE.md).
- [Content governance](docs/CONTENT-GOVERNANCE.md).
- [Current-state audit](docs/FELOH-PUBLIC-PLATFORM-CURRENT-STATE-AUDIT-2026-12-19.md).
- [Final-state record](docs/FELOH-PUBLIC-PLATFORM-FINAL-STATE-2026-12-19.md).
- [Current quality review](docs/FELOH-PUBLIC-PLATFORM-QUALITY-REVIEW-AND-REDESIGN-2026-12-19.md).
- [NAKEBUSEN enterprise](https://github.com/donfelohke/NAKEBUSEN).
- [WARENA](https://github.com/donfelohke/WARENA).
- [GENJE](https://github.com/donfelohke/Genje).
- [FELOH Corpus](https://github.com/donfelohke/feloh-corpus).
- [GitHub profile](https://github.com/donfelohke).

The website is the primary public front door. GitHub remains the source-code and developer-discovery environment. FELOH Corpus governs shared identity and cross-project relationships; specialist repositories retain authority over their own subject matter.

Substantive changes use a feature branch and pull request. Do not bypass protected `main`, force-push, merge or deploy without required checks and explicit authorisation.


## Portfolio operating guide

[Scope, evidence and review boundaries](docs/PORTFOLIO-OPERATING-GUIDE.md).
