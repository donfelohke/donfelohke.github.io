# FELOH Public Website — Competitive Audit & Reconciliation

**Date:** 30 December 2026  
**Base:** `main` at `0ff66c3b7a117a9ac99bb59e7552769990a54c18`  
**Branch:** `audit/competitive-website-reconciliation-2026-12-30`  
**Status:** Source corrections and controlling audit proposal; CI passed on PR head `b0ed333bad6922e621b136ef370d8032176dc720`. Human review, rendered browser acceptance and production deployment remain outstanding.

## 1. Purpose and decision

The public platform has two distinct jobs:

1. Convert relevant Eldoret loc-care interest into an accurate NAKEBUSEN enquiry.
2. Help visitors discover FELOH's maintained research, engineering, creative and experimental work.

The site should not be redesigned wholesale. Preserve the existing static, text-first, image-free implementation, seven-route architecture, editorial identity, five-action floating dock, customer safeguards and specialist-repository authority. Improve factual integrity, proof, customer education, discoverability and maintainability.

**Governing principle: SHOW DON'T TELL.** The interface should expose the real service, price, scope, evidence, source record and next action.

## 2. Evidence method and confidence

This audit separates:
- **Verified source facts:** checked against current `main` files and controlling specialist records.
- **Published competitor signals:** public-facing claims or presentation patterns; not independently verified business outcomes.
- **Recommendations:** proposed improvements, not claims that an implementation or result already exists.
- **Release evidence:** CI, browser testing and deployed behaviour are separate evidence classes.

Competitor benchmarking is a directional desk review, not a statistically representative market study. Do not repeat competitor prices, ratings, client counts, credentials, years of experience or conversion claims in FELOH copy unless independently rechecked against a dated primary source.

### Benchmark set and transferable questions

| Benchmark | Why it is relevant | What to study; what not to copy |
|---|---|---|
| Flo Sisterlocks, Eldoret | Direct specialist loc-care comparator | Specialist service explanation, consultation questions, maintenance education, proof and trust signals. Recheck current claims and prices before quoting them. |
| Eldoret's Finest Hair Salon | Local Afro-hair and salon presentation comparator | Service discoverability, stylist credibility, location clarity and customer-facing presentation. Do not compare unlike service scopes as equivalent. |
| KJ Salon Kenya | Broader professional beauty-service comparator | Professional positioning, expertise substantiation, appointment friction and service organisation. |
| Alif Locs Eldoret | Specialist discovery and social-led comparator | How customers discover specialist work outside conventional websites; distinguish directory/social claims from verified operating facts. |
| Aesop | International consultative-commerce case | Editorial restraint, product/service education and coherent physical/digital experience. |
| Glossier | International beauty-commerce case | Mobile discovery, customer language, friction reduction and feedback loops. |
| L'Oréal Paris | Large-scale beauty education case | Question-led education, suitability guidance and content architecture. |
| MUJI, Sony, Toyota; Naoto Fukasawa and Kenya Hara | Japanese industrial-design study set | Usefulness, restraint, material/interaction honesty and removal of unnecessary decisions. |
| Dieter Rams / Braun; Swiss International Typographic Style | Functional and editorial design study set | Hierarchy, consistency, grid, legibility and purposeful reduction. |

These are learning references, not visual templates. Preserve FELOH's own identity, constraints and context.

## 3. Current-source findings

### 3.1 Commercial facts

The NAKEBUSEN specialist service catalogue is authoritative:
- Retouch & Styling — KES 700.
- Sisterlocs Retie — KES 1,500.
- Artificial Locs Installation — KES 3,500; mid-back length, required materials included.
- Braiding is not offered.
- Nail care is private/on-demand enquiry only, not a public headline service or published price.
- Eldoret is the current operating locality; Kanamkemer/Lodwar is provenance.
- Home visits are case-by-case enquiries, not a standard or guaranteed service.
- An enquiry is not a booking; scope and additional work require prior agreement.

The homepage's three public prices match the catalogue. Do not change the prices or broaden service scope.

### 3.2 Confirmed live-source discrepancies on main

| Route | Observed source copy | Controlling authority | Required correction |
|---|---|---|---|
| `index.html` and `nakebusen.html` | Say braiding is available on demand | Service catalogue says braiding is not offered | Remove the offer; do not replace it with another unapproved service. |
| `index.html`, `nakebusen.html` and `visit.html` | Use “Beside King's Square” as the destination description | Service catalogue identifies F743+R35, Malel, as the owner-supplied destination anchor; King's Square is only an orientation name and is not confirmed as the exact pin | Lead with Malel · Eldoret–Kapsabet / Kisumu Road (C39); use the owner-supplied map link as the destination anchor and label the exact entrance unverified. Keep the plus code out of visible page copy. |
| `visit.html` | Uses “Beside King's Square” as the destination description | Same location authority | Use the owner-supplied destination anchor and distinguish orientation landmarks from the entrance. |
| `index.html` | Three approved services and fixed prices are present, but braiding and destination copy were stale | Service catalogue | Preserve the three prices; correct braiding and destination wording; update bilingual strings and regression tests. |

No claim is made here that the homepage still advertises braiding. The confirmed braiding discrepancy is on the dedicated NAKEBUSEN page.

### 3.3 Payment and commercial boundaries

The current NAKEBUSEN payment record identifies merchant **FELIX LWOVA** and Till **3511456** for agreed NAKEBUSEN service payments. Verify recipient and amount in M-PESA before authorising. Never request or share a PIN or one-time code. Payment does not confirm an appointment.

**ONLY NAKEBUSEN TRANSACTS.** Independent-work collaboration and correspondence are not another checkout or service-sales channel.

### 3.4 Platform and technical state

- Seven public routes: `index.html`, `about.html`, `nakebusen.html`, `practices.html`, `work.html`, `research.html`, `visit.html`.
- Static HTML/CSS and local assets; image-free public-site policy remains binding.
- Homepage has EN/SW toggle and bilingual strings; six secondary routes are not yet complete bilingual experiences. Do not claim whole-site bilingual parity.
- Shared header and five-action dock are the approved navigation system.
- Six stylesheet layers are linked on the homepage. The design-system record identifies accumulated overrides as a maintainability/regression risk; do not delete or consolidate CSS without selector mapping and rendered regression review.
- CI and Pages workflow success do not establish real-device accessibility, translation quality, conversion performance or current visitor-facing deployment.

## 4. Competitive gap analysis

| Capability | Current position | Competitive lesson | Recommended response |
|---|---|---|---|
| Service and price clarity | Strong | Specialist sites can make service differences easier to understand | Preserve fixed prices; add concise scope and suitability explanations grounded in operating records. |
| Specialist credibility | Under-evidenced publicly | Specialist competitors foreground expertise and customer reassurance | Publish only verifiable practitioner experience, process standards and consented customer feedback. No invented credentials, counts or testimonials. |
| Customer education | Partial | Strong beauty experiences answer questions before the enquiry | Build a factual FAQ and aftercare/maintenance guidance reviewed by the practitioner. |
| Local discovery | Inconsistent location wording | Local businesses reduce uncertainty around arrival | Correct destination anchor, keep entrance uncertainty explicit, and maintain consistent local business data. |
| Conversion | Direct call and WhatsApp routes exist | Remove decision friction and answer objections before contact | Add clear service selection prompts and enquiry preparation guidance; measure enquiries and confirmed appointments separately. |
| FELOH portfolio credibility | Source-linked architecture exists | Good portfolios make artefacts inspectable | Each featured item should link to a maintained source, state maturity and limitations, and show what was actually produced. |
| Education | Existing research and work pathways | Effective learning routes include practice and feedback, not just descriptions | Publish complete self-paced pathways with readings, tools, exercises, projects, assessment and review. |
| Visual design | Distinctive text-first editorial system | Industrial/editorial references reward clarity and purposeful reduction | Refine hierarchy and consistency; do not imitate competitor branding or add decorative imagery. |

## 5. Prioritised implementation

### P0 — Factual integrity
- [x] Remove the unsupported braiding offer from the homepage and dedicated NAKEBUSEN page.
- [x] Replace “Beside King's Square” as the destination claim on Home, NAKEBUSEN and Visit pages.
- [x] Publish the owner-supplied Malel destination anchor, with the technical plus code kept out of visible copy with entrance uncertainty stated.
- [ ] Run repository regression tests and inspect the rendered pages.
- [ ] Reconcile the public facts register with the canonical service and location records.

### P1 — Trust and customer education
- Create a practitioner-approved service FAQ: service differences, suitability, preparation, scope, additional work, timing and appointment confirmation.
- Define a service-quality checklist and aftercare guidance only where practitioner knowledge supports it.
- Invite customer feedback through a consent-aware process; publish only authentic, attributable feedback with explicit permission.
- Keep the site image-free unless the owner explicitly changes that standing requirement and all asset rights/consents are documented.

### P1 — Portfolio and learning quality
- Keep the seven-route page roles distinct.
- For each selected work item, link to the exact maintained source and label LIVE, PROTOTYPE, RESEARCH or PROPOSAL accurately.
- Build Sales & Commercial Development, Copywriting & Creative Communication, Japanese Industrial & Iconic Design, and Product & Market Research as complete learning pathways, not decorative Work-page cards.
- Each pathway needs learning outcomes, prerequisites, source bibliography, methods, exercises, a practical project, assessment rubric, review process and maintenance owner.
- Keep public discovery links gated on companion specialist materials being merged and maintained.

### P2 — Technical quality and measurement
- Test all seven routes at 320, 375, 390, 430, 768, 1024 and 1440 CSS px.
- Test keyboard operation, TalkBack, visible focus, contrast, 200% zoom, reflow, reduced motion/transparency, safe-area and dock obstruction.
- Measure Core Web Vitals using real field data where available; do not infer performance from source size alone.
- Check Search Console indexing, sitemap coverage, canonical URLs and local search query performance.
- Consolidate CSS only after selector/cascade mapping, visual comparison and regression tests.
- Track enquiry clicks, qualified enquiries and confirmed appointments as distinct measures. Do not add invasive analytics or tracking.

## 6. Existing pull-request disposition

Current open/merged state was checked against GitHub on 30 December 2026.

| PR | State and role | Disposition |
|---|---|---|
| #420 | Merged; Research Atlas GNU/digital-sovereignty entry | Retain; already in current main. |
| #412 | Merged; top header + floating dock as sole navigation | Retain as current navigation baseline. |
| #418 | Open; service truth, design system and Pages artifact checks; based on an earlier main SHA | Do not merge blindly. Rebase/update against current main, inspect full diff, retain useful tests and workflow checks, and confirm this audit's two live-source corrections are included. |
| #419 | Open; four learning-pathway specifications; based on an earlier main SHA | Keep as documentation input; update against current main and coordinate with specialist repository materials before public implementation. |
| #414 | Draft; page-role and selected-work changes stacked on merged #412 | Retarget to current main after verifying no duplicated/conflicting navigation changes; run full CI. |
| #413 | Draft explicitly superseded by #414 | Preserve as historical review record; do not merge. |
| #404 | Open but explicitly superseded by #412; contains conflicting navigation | Do not merge. Port only individually reviewed content not already represented elsewhere. |

Do not close, merge, or delete historical branches merely to make the open-PR count smaller. Record explicit supersession and preserve useful provenance.

## 7. Release acceptance

A release is acceptable only when all applicable checks are evidenced:

1. Canonical NAKEBUSEN service names, prices, scope, payment safeguards and location are exact.
2. No braiding offer or unapproved public nail-care service appears on any route.
3. The Malel destination anchor is used accurately; King's Square is not described as the exact entrance.
4. All seven routes have accurate metadata, one clear H1, working links and correct dock state.
5. No image, remote font, CDN, analytics, tracking or unnecessary runtime has been introduced.
6. Research and portfolio claims link to maintained sources and carry accurate maturity labels.
7. Mobile, keyboard, TalkBack, contrast, zoom, reduced-motion and safe-area checks are recorded.
8. Kiswahili is not advertised as complete until every public route is translated and human-reviewed.
9. CI, Pages artifact, deployed commit SHA and live browser checks are recorded separately.
10. No conversion, accessibility or performance improvement is claimed without measured evidence.

## 8. Governing references

- [NAKEBUSEN service catalogue](https://github.com/donfelohke/NAKEBUSEN-The-Black-Pearl/blob/main/docs/service-catalogue.md) — controlling services, prices, scope and locality.
- [NAKEBUSEN payments and support](https://github.com/donfelohke/NAKEBUSEN-The-Black-Pearl/blob/main/docs/payments-and-support.md) — service payment and verification rules.
- [FELOH website design system and integration record](FELOH-WEBSITE-DESIGN-SYSTEM-AND-INTEGRATION-2026-12-29.md).
- [FELOH website page and ecosystem reconciliation](FELOH-WEBSITE-PAGE-AND-ECOSYSTEM-RECONCILIATION-2026-12-29.md).
- [Website audit discrepancy register](WEBSITE-AUDIT-DISCREPANCY-REGISTER.md).
- [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/).
- [Google Core Web Vitals](https://web.dev/articles/vitals).
- [MDN Web Docs](https://developer.mozilla.org/).
- [Nielsen Norman Group](https://www.nngroup.com/).

**Validation update · 30 December 2026:** Site checks, static site validation and the GitHub Pages PR build/artifact upload passed on PR #421 head `b0ed333bad6922e621b136ef370d8032176dc720`. The Pages deployment job was skipped as expected for this pull-request event. No production deployment is claimed.

**Evidence boundary:** This document records a source audit and implementation decisions. It does not certify accessibility, live deployment, local entrance, competitor credentials, customer outcomes or measured conversion performance.
