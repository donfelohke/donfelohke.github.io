# FELOH Homepage — Completion Record

**Date:** 19 December 2026  
**Repository:** `donfelohke/donfelohke.github.io`  
**Baseline:** `main` at `9da57d8240ffec42d77cc429ac8281b436a92f92`  
**Change branch:** `feat/complete-fe-loh-homepage-experience`  
**Status:** Source changes implemented; automated regression and static validation passed; manual device/accessibility review remains open.

## Objective

Complete the agreed homepage programme around two primary outcomes:

1. Conversion and communication: visitors should understand what FELOH is, find the relevant practice, and know how to make a meaningful next move.
2. Clarity and discovery: explain the relationship between NAKEBUSEN, WARENA and GENJE without collapsing their authority or commercial roles.

## Changes

- **Commercial discovery:** the hero's primary action now opens the full NAKEBUSEN loc-care module. The existing primary-navigation NAKEBUSEN link and footer also expose a direct route. The masthead retains its direct call action.
- **Digital positioning:** the hero and WARENA practice explain that WARENA powers FELOH's digital foundations—strengthening NAKEBUSEN experiences and enabling FELOH research and creative expression.
- **Audience participation:** the Connect section now includes a voluntary-support route for sharing, contributing, introductions or asking about support.
- **Payment integrity (superseded 21 December 2026):** the earlier email-only support design was replaced by an owner-confirmed, separately labelled M-PESA Buy Goods route for voluntary independent-works support. It is not the NAKEBUSEN service-payment or appointment channel.
- **Metadata:** page title, description and Open Graph copy align with the FELOH identity and public pathways.
- **Visual system:** retain the true-black AMOLED treatment, functional glass navigation, responsive dock and reduced-transparency / forced-colour fallbacks.

## Before / after

| Dimension | Before | After |
|---|---|---|
| Hero primary action | Explore Ideas & Work | Direct NAKEBUSEN loc-care route |
| Loc-care discovery | Persistent call action; practice link deeper in page | Call action plus hero, primary navigation, practice and footer routes |
| WARENA role | Engineering practice description | Explicit digital foundation role across NAKEBUSEN and FELOH |
| Voluntary support | No explicit public pathway | Distinct email enquiry, separate from service payments |
| Metadata | Generic Ideas / Systems / Expression title | FELOH master identity and clearer discoverability description |

## Preserved boundaries

- NAKEBUSEN remains the only transaction interface.
- WARENA remains engineering capability, not a separate checkout.
- GENJE remains creative expression.
- IKAI remains research / work in progress, not a released product.
- The NAKEBUSEN operating base remains Eldoret; Lodwar/Kanamkemer remains provenance.
- Published service names, prices, scope, contact details and manual M-PESA safeguards are unchanged.
- No automated booking, checkout, payment API, donation processor, analytics, trackers, remote fonts, CDN or new JavaScript is introduced.

## Validation

Automated regression assertions cover the new hero CTA, NAKEBUSEN navigation, WARENA digital role and voluntary-support/payment separation. GitHub Actions passed on head commit `51e6b8d2eca37ccb05e20fe5a3b01ea22d53976d`: Site checks run `50422147533`, Static site validation run `50422147542`, and GitHub Pages validation run `50422147608`. The Pages workflow's build and deploy jobs were skipped for the pull-request event; this does not publish the review branch.

Still required before production acceptance:
- Review the rendered page at 320px, 360px, tablet and desktop widths.
- Keyboard-only and screen-reader review, including focus and fixed-dock obstruction.
- Reduced-transparency and forced-colour review.
- Verify call, WhatsApp, email and map destinations.
- Confirm the GitHub Pages deployment after the reviewed change is merged.
- Reconcile the FELOH Corpus ecosystem map through its own governed change.

No claim of measured conversion lift or complete WCAG conformance is made by source changes alone.


## Superseding owner correction — 21 December 2026

The earlier email-only support route is superseded. The owner explicitly reconfirmed that the merchant, Till and payment instructions are true for **Payments & Support · Independent Works**:

- M-PESA: Lipa na M-PESA → Buy Goods and Services.
- Till: **3511456**.
- Merchant display name: **FELIX LWOVA**.
- Purpose: voluntary support for independent works, not a NAKEBUSEN service payment, appointment booking or guaranteed deliverable.

The public homepage now presents this as a separate, tap-to-reveal payment section. NAKEBUSEN service payment instructions remain a separate direct-confirmation process. See [the governing support record](INDEPENDENT-WORKS-PAYMENTS-AND-SUPPORT-2026-12-21.md).
