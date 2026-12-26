> **Current correction — 27 December 2026:** This dated document is retained for provenance, not current publication authority. NAKEBUSEN does not offer braiding. Independent-work correspondence is non-financial; the former Support Us payment route is withdrawn. **ONLY NAKEBUSEN TRANSACTS commercially.**

# NAKEBUSEN — Page Design & Copy Implementation Note

**Date:** 15 December 2026  
**Status:** Merged to `main` in PR #254; GitHub Pages publication is awaiting deployment verification.

## Changes

1. Retained the static, NAKEBUSEN-first editorial service portal and existing visual system.
2. Preserved the hero proposition, three service names and prices, Eldoret operating base, WhatsApp enquiry route and human-confirmation boundary.
3. Replaced the eight-item public process display with four customer-facing stages: Discover, Enquire, Agree and Care. Operational controls remain in the service conversation; this is a presentation simplification, not removal of assessment, approval, confirmation or aftercare.
4. Corrected the Kiswahili home-visit FAQ and location copy to match English: home visits are not a published or standard service; any off-site request requires explicit operator approval and direct confirmation.
5. Updated the mobile dock to Services / Connect / Enquire; Connect targets the existing `#visit` section.
6. Corrected the brand-story side label to GRACE / GRIT / GLORY.
7. Updated approved website copy and navigation documentation; added README links.
8. Added a four-stage responsive process-card treatment using the existing palette, typography and CSS-only architecture.

## Commercial facts and safeguards retained

- Retouch & Styling — KES 700.
- Sisterlocs Retie — KES 1,500.
- Artificial Locs Installation — KES 3,500; finished mid-back length and required installation materials included.
- Additional work requires explanation and approval before it begins.
- Eldoret is the sole current commercial operating base; Lodwar is provenance, not a current branch.
- Home visits are not a published standard service.
- An enquiry is not a confirmed appointment.
- No M-PESA till, paybill, account number or merchant identifier is published.
- Payment and voluntary-support footer content is unchanged.
- No hours, testimonials, ratings, credentials, guarantees or unverified service inclusions have been added.

## Design rationale

The page is a service portal, not a salon portfolio or manifesto. The first screen answers what the business does, where it operates, what services cost and how to enquire. Four stages reduce scanning effort. The mobile dock prioritises customer tasks rather than duplicating the process section.

No new fonts, image dependencies, frameworks, JavaScript runtime, analytics, tracking, CDN or booking/payment integrations are introduced.

## Files changed

- `index.html` — process, Kiswahili home-visit copy, brand triad and mobile dock.
- `assets/css/site.css` — four-stage responsive process-card layout.
- `docs/WEBCOPY.md` — four-stage journey and canonical brand triad.
- `docs/NAV-STRUCTURE.md` — mobile dock and page hierarchy.
- `README.md` — current journey and documentation links.
- This implementation note.

## Verification required before release

- Review at 320, 360, 390, 430, 768, 1024 and 1440 CSS-pixel widths.
- Test EN/SW switching, keyboard focus, skip link, anchor navigation, 200%/400% zoom, Android TalkBack and forced-colors mode.
- Confirm the mobile dock does not obscure focused controls or content.
- Check WhatsApp, phone, email and map destinations on a mobile device.
- Have a competent Kiswahili speaker review service and home-visit language.
- Run HTML/CSS validation and Lighthouse; record actual results.
- Confirm the GitHub Pages build and deployment from `main`; verify the published page before treating release as complete.

## Out of scope

No changes to prices, service catalogue, payment/support content, public address claims, hours, availability, merchant instructions, booking automation, tracking, fonts, external assets, production branch or deployment settings.
