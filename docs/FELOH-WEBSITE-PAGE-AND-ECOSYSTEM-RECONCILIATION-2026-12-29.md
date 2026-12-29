# FELOH Website Page and Ecosystem Reconciliation

**Updated:** 29 December 2026  
**Branch:** `integration/page-reconciliation-2026-12-29`  
**Status:** Source-level reconciliation tranche; pending review, CI and deployed browser acceptance.

## Seven-route page matrix

| Route | Primary job | Current status | Required acceptance |
|---|---|---|---|
| `index.html` | Convert Eldoret loc-care intent; introduce FELOH portfolio secondarily | Homepage has EN/SW content and toggle; current Pages workflow has passed | Confirm prices, location, primary call/WhatsApp action, navigation, mobile layout and live deployed SHA |
| `about.html` | Explain author, identity and shared principles | English content; shared multi-page shell | Verify canon, founder attribution, accessible hierarchy and cross-links |
| `nakebusen.html` | Explain NAKEBUSEN loc-care promise and offer | English content; shared shell | Reconcile all facts to NAKEBUSEN service catalogue and payment safeguards |
| `practices.html` | Explain distinct practice boundaries | English content; shared shell | Preserve Grace/NAKEBUSEN, Grit/WARENA, Glory/GENJE; IKAI is research; only NAKEBUSEN transacts |
| `work.html` | Make portfolio work inspectable | English content; shared shell | Every project claim links to source evidence and carries maturity/status boundaries |
| `research.html` | Present research questions, evidence, methods and limitations | Separate editorial shell; inline CSS extracted in this branch | Compare shell/navigation semantics; preserve source traceability and research maturity |
| `visit.html` | Enable safe Eldoret contact and arrival planning | English content; shared shell | No invented entrance/hours/availability; enquiry is not booking; validate call/WhatsApp/directions |

## Current shared contracts

- Static HTML/CSS; local dependencies only.
- No photos, raster images, SVG illustrations, decorative image assets, QR code, embedded media, remote fonts, CDN, analytics or tracking.
- Shared identity: GRACE · GRIT · GLORY; NAKEBUSEN / The Black Pearl; F3L0H / @donfelohke / #HisGenjeness.
- Commercial authority: **ONLY NAKEBUSEN TRANSACTS**.
- Commercial facts must be sourced from NAKEBUSEN's current service catalogue and payment safeguards.
- Specialist repositories remain authoritative for their own technical, research, creative and asset-governance claims.
- The website is the public front door; the GitHub profile is a secondary discovery surface.

## Integration acceptance checklist

- [ ] All seven routes have accurate titles, descriptions, canonical URLs, one clear H1 and working internal navigation.
- [ ] Every route has route-correct active navigation and consistent accessible landmarks.
- [ ] EN/SW translation is complete route-by-route and reviewed by a fluent human before claiming bilingual parity.
- [ ] Every specialist link resolves to the current canonical repository slug and relevant front door.
- [ ] Service names, prices, scope, locality, braiding status and payment wording match the NAKEBUSEN authority records.
- [ ] WARENA, IKAI, GENJE, Corpus and Gallery are not misrepresented as commercial checkout paths.
- [ ] Research and portfolio claims have source links and maturity labels.
- [ ] No unapproved or unused image asset remains in the public website tree.
- [ ] Sitemap and robots list only intended public routes.
- [ ] CI, Pages artifact and deployed SHA are recorded independently.
- [ ] Real-browser QA covers 320, 375, 768, 1024 and 1440 px, keyboard, focus, screen reader/TalkBack, contrast, 200% zoom, reduced motion and safe areas.

## Evidence and change control

Source-level changes are not browser acceptance. Preserve dated historical audit snapshots; add dated corrections and supersession notes rather than silently rewriting historical evidence. Do not rename repositories, rewrite history, merge unrelated work or claim tests not actually run.


## 29 December 2026 — public-page refinement addendum

This addendum records the subsequent refinement without erasing the earlier reconciliation snapshot.

- The seven public routes remain unchanged; the NAKEBUSEN-first homepage and customer conversion path are preserved.
- The About, Practices and Work pages now present the five canonical repository identities:
  - Black-Afrika — Research & Knowledge Preservation.
  - WARENA-Digital — Engineering & Technology.
  - GENJE-Digital-Natives — Creative Expression.
  - IKAI-Reflective-Computing — Research & Experimentation.
  - NAKEBUSEN-The-Black-Pearl — Commercial & Cultural Expression.
- GRACE = NAKEBUSEN · GRIT = WARENA · GLORY = GENJE remains a triadic expression, not the full repository map.
- FELOH Corpus is shared identity, doctrine and research governance; Gallery is asset provenance, rights, consent and publication governance.
- The homepage repository directory has been aligned with the canonical identities while retaining its bilingual customer-facing copy and established designcopy.
- Existing designcopy stylesheets remain intact. An additive page-refinement stylesheet improves page rhythm, responsive consistency, navigation, focus and reduced-transparency fallbacks.
- Research Atlas retains its source-linked research records and now receives its page-specific stylesheet in the Pages artifact.
- A root custom 404 page and cross-page source/deployment tests have been added.
- The shared architecture and README records now describe the canonical seven-route and five-repository model.

**Verification state:** source changes are in a draft pull request. CI and deployed browser acceptance must be checked against the latest PR head; this addendum does not claim successful release or deployment.
