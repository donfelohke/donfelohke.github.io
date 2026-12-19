# FELOH Public Platform — Before / After Comparison

**Date:** 19 December 2026  
**Before:** `main` at `ebde43e71531652140010a6aaf11c11b0c96f098`  
**After:** `feat/feloh-public-platform` code snapshot `2afafac9e36cb91846d5eb60f00e8980b54d3526`  
**Baseline record:** [Current-State Audit](FELOH-PUBLIC-PLATFORM-CURRENT-STATE-AUDIT-2026-12-19.md)  
**Final record:** [Final-State Record](FELOH-PUBLIC-PLATFORM-FINAL-STATE-2026-12-19.md)

## 1. Executive comparison

The before-state was a complete NAKEBUSEN-first loc-care website with secondary founder context. The after-state is a FELOH-first public editorial and ecosystem platform with a dedicated NAKEBUSEN customer module. This is a change in public information architecture and purpose, not only a visual refresh.

## 2. Side-by-side comparison

| Dimension | Before: audited main | After: implementation branch |
|---|---|---|
| Public identity | NAKEBUSEN | FELOH |
| Homepage purpose | Loc-care discovery and enquiry | Introduce FELOH, ideas, practices, projects and opportunities |
| Narrative | Service-first customer journey | WHO → WHY → WHAT → HOW → JOIN / ENGAGE |
| Founder | Secondary lower-page context | Early author and worldview introduction |
| Practices | Founder section after commercial path | Three distinct practices as core ecosystem |
| NAKEBUSEN | Main page organising identity | Dedicated commercial module with full customer journey |
| WARENA | Secondary attribution / founder context | Distinct engineering practice and repository path |
| GENJE | Secondary founder context | Distinct creative practice and repository path |
| Research | Not a primary public content route | Editorial investigation and evidence route |
| Projects | Limited repository context | Curated ten-repository role directory |
| FELOH Corpus | Shared governance context, secondary | Explicit shared source-of-record role |
| IKAI | Intentionally absent from NAKEBUSEN-only page | Clearly identified as research / work in progress |
| Gallery | Asset governance context | Explicitly explained as publication governance |
| Participation | Mainly NAKEBUSEN customer enquiry | Client, contributor, creative, research, institution and partner routes |
| Hero | “Beautiful Roots.” / “Considered Loc Care.” | “Beautiful Roots. Sovereign Systems.” / “Ideas. Systems. Expression.” |
| Visual language | Warm editorial, CSS orbit artwork | Typography-led editorial system, colour, functional glass |
| Language | Full EN/SW selector | English-led; no language switch |
| Media | CSS-generated orbit illustration | No decorative graphics or embedded media |
| Runtime | Static HTML/CSS | Static HTML/CSS; no scripts or external runtime |
| Commercial controls | Fixed prices, human confirmation, manual payment | Preserved inside NAKEBUSEN module |
| Contact hierarchy | WhatsApp-first | Call primary; WhatsApp alternative for NAKEBUSEN; email for broader introductions |
| Governance docs | NAKEBUSEN-first | FELOH-first with specialist authority preserved |

## 3. What was preserved

The redesign deliberately retains the customer and operational safeguards that should not be lost when the public narrative changes:

- Three fixed-price loc-care services and their approved scope.
- Eldoret as the sole operating base; Lodwar/Kanamkemer as provenance.
- Exact-entrance uncertainty.
- Call, WhatsApp and email contact details.
- Human appointment confirmation.
- Manual M-PESA Till and merchant verification.
- PIN/OTP protection.
- Payment does not confirm an appointment.
- No automated booking or checkout.
- NAKEBUSEN remains the only transaction interface.
- Static-first, privacy-respecting and accessible implementation constraints.
- GPL-3.0.

## 4. What changed

- Public entry identity moves from NAKEBUSEN to FELOH.
- Founder and worldview move to the opening narrative.
- Three practices become the principal organising model.
- Ideas, research and projects become connected editorial content.
- Ten repositories are mapped by role, with support repositories grouped correctly.
- FELOH Corpus, IKAI and Gallery are given clear supporting roles.
- Participation extends beyond customer conversion.
- The NAKEBUSEN customer experience is retained as a distinct, substantial module.
- The orbit illustration and sitewide language selector are removed.
- Typography, colour, layout and glassmorphism become the primary visual tools.

## 5. Contrast and potential regressions

The new architecture is materially broader. That creates risks that require explicit checking:

1. **Commercial discoverability:** a visitor seeking loc care must still find NAKEBUSEN, prices, phone and WhatsApp quickly.
2. **Narrative overload:** the repository directory and ecosystem content must not overwhelm the opening story.
3. **Authority drift:** public summaries must not supersede specialist records.
4. **Status inflation:** repository presence must not be interpreted as product release or deployment.
5. **Contact ambiguity:** NAKEBUSEN contact channels must not be presented as separate WARENA/GENJE business desks.
6. **Mobile density:** ten repository rows and multiple participation paths need careful responsive review.
7. **Accessibility:** glass effects and palette transitions must retain contrast, keyboard visibility and reduced-transparency fallbacks.
8. **Governance mismatch:** FELOH Corpus still contains the former NAKEBUSEN-first website role and requires a separate governed update.

## 6. Remediation decisions

- Preserve NAKEBUSEN as a dedicated section with direct call and WhatsApp routes, fixed prices, FAQ, payment and location.
- Keep the repository directory grouped by role and explicitly label it a repository-role map, not a release catalogue.
- Keep IKAI and Gallery explanatory and bounded; do not imply a released product or public image portfolio.
- Use email for broader introductions and do not invent separate practice contact details.
- Keep search unimplemented until a reliable metadata registry and explicit runtime decision exist.
- Maintain the static, text-first and no-tracking constraints.
- Update the Corpus ecosystem map separately; do not edit another repository implicitly.

## 7. Post-comparison corrections

The comparison against the requested conversion hierarchy exposed one interaction mismatch: the persistent masthead action initially opened the NAKEBUSEN section instead of calling the business. That was corrected after the comparison:

- The masthead now exposes a direct `tel:+254719635415` action labelled **CALL NAKEBUSEN**.
- A separate NAKEBUSEN navigation link still opens the full customer module.
- WhatsApp remains the alternative enquiry route and the NAKEBUSEN contact list places the call first.
- A regression test now asserts the persistent call-first action.

A second identity review restored the precise public role line **Founder · CTO · Loctician · Creative Technologist** and the NAKEBUSEN module attribution **NAKEBUSEN · WARENA POWERED**. Regression assertions were added for both, avoiding a subtle loss of the established founder and business identity during the site-wide reframe.

The Python source suite and static site validation passed on the final code/test snapshot `a3047a1654a158fec0d5d56fa36e1b63b035b6fa` (Site checks run 50404848652; Static site validation run 50404848719). Later changes are documentation-only; the latest documentation snapshot's workflow run must be checked before merge.

Contrast calculations for the selected principal text pairs are above WCAG AA normal-text threshold: ink on paper 13.90:1; muted on paper 6.01:1; forest on paper 7.84:1; clay on paper 6.21:1; paper on ink 13.90:1; light text on dark editorial surfaces 10.26:1 or better. This is token-level calculation, not a substitute for testing every rendered state.

## 8. Final review outcome

The implementation has passed source-level structural inspection for unique IDs, valid in-page fragment targets, a single H1, no embedded media, no scripts/forms, no remote runtime dependencies, required repository entries, preserved commercial facts and a persistent call-first NAKEBUSEN action.

The updated Python regression suite and manual browser/accessibility checks remain to be confirmed. No merge or deployment is claimed. Any defects found by the Actions run or human review must be fixed on this feature branch, followed by an updated comparison and final-state record.


---

## 9. Subsequent quality pass — 19 December 2026

The later integration branch is reviewed against the merged #260–#263 sequence and open #264. The site now serves two journeys in parallel: a direct NAKEBUSEN customer path immediately after the hero, and a deeper FELOH discovery path through the author, practices, research, repositories and engagement routes.

The latest copy pass adds a concise hero thesis, explicit service-fit guidance, corrects the final customer-journey step from “Care” to “Confirm”, and replaces a generic closing contact action with distinct loc-care and research/project destinations.

Four directly verified specialist research records are now surfaced with maturity and non-completion caveats:
- The Land Before Kenya — working research framework.
- WARENA XR and Spatial Computing — architecture research update.
- GENJE Movement Notation and Interoperability — proposed validation protocol.
- IKAI Mirror M1 — proposed engineering validation plan.

The research cards are not a claim of finished work. The direct links preserve specialist repository authority. NAKEBUSEN hybrid-access research remains a proposal and does not alter the public service catalogue.

The visual language continues to differentiate FELOH editorial, NAKEBUSEN/Grace, WARENA/Grit, GENJE/Glory, IKAI research and Corpus/governance contexts. Token-level WCAG contrast calculations are recorded in FELOH-PUBLIC-PLATFORM-QUALITY-REVIEW-AND-REDESIGN-2026-12-19.md; these do not replace rendered-state testing.

External standards informing the pass: Google Search Central title-link and people-first content guidance; WCAG 2.2; Kenya ODPC data-subject rights and 2025 MSME guidance. No LocalBusiness address or hours schema was added because the precise entrance and operating hours remain unverified.

**Outstanding:** full-site Kiswahili review, browser/device visual QA, 320px reflow, zoom, keyboard/screen-reader testing, live contact/map verification, real consented work evidence and a fuller privacy notice if collection/retention expands. PR #264 remains open and unmerged.
