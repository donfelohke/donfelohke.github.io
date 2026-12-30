# Website Audit & Discrepancy Register

**Updated:** 29 December 2026  
**Status:** Living source-level register; historical 12 December findings are retained below as provenance. Current reconciliation status is recorded in the 29 December addendum.  
**Scope:** Public static website, facts register, service catalogue, copy, navigation and payment-safety claims.

## 1. Resolved by the 12 December overhaul branch

| Discrepancy | Current disposition |
|---|---|
| LOCS/DIGITAL dual public service model | Removed from the current public page, service catalogue, navigation and brand canon. WARENA is distinct engineering/infrastructure capability. |
| “Your Beauty ° Your Way” / “Your Locs. Your Way.” headline | Superseded by **Beautiful Roots. Considered Loc Care.** |
| Older “Beautiful Roots. Sovereign Systems.” commercial headline | Retained only as wider ecosystem expression; not the NAKEBUSEN loc-care promise. |
| Unverified M-PESA till identifier in older public copy | Removed from current page and withheld from the public facts register. No verified till/paybill/merchant identifier is published. |
| Wash/crochet/styling inclusions not confirmed in the current enterprise catalogue | Removed from public service descriptions. The agreed scope must be confirmed before booking. |
| Three generic process steps | Replaced by the eight-stage customer journey. |
| Lodwar/Eldoret branch ambiguity | Clarified: Kanamkemer/Lodwar is cultural/business provenance; Eldoret is the sole current commercial operating base. |
| Historical price language and scope drift | Three fixed prices aligned: KES 700, KES 1,500, KES 3,500. |
| Old navigation and information architecture | Replaced with Services, How it works, Visit and Enquire. |
| Old DIGITAL CSS and responsive styles | Removed as unused code. |

## 2. Current public baseline

- Identity: **NAKEBUSEN · LOCS · ELDORET, KENYA**.
- Promise: **Beautiful Roots. Considered Loc Care.**
- Attribution: **NAKEBUSEN · WARENA POWERED**.
- Services: Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500.
- Artificial Locs Installation: finished mid-back length; required installation materials included.
- Braiding is not offered. Nail care is a private/on-demand enquiry, not a public service card or published price.
- Enquiry is not a booking; human confirmation required.
- No public IKAI feature or DIGITAL service path.
- No unverified M-PESA identifier.
- Static HTML/CSS, no tracking, no remote fonts/CDN and no unnecessary runtime.

## 3. Open verification gates

1. **Premises:** verify exact Eldoret entrance, arrival cue, operating hours and Google Business Profile pin. Current map link is orientation only.
2. **Service scope:** document approved inclusions/exclusions for wash, detox, repair, extra length/count, products, methods and duration for all three services.
3. **Linguistic review:** confirm the African Storybook sentence-level gloss, pronunciation/tone and morphology of nakebusen with attributed fluent speakers/translator; the exact written form is attested, but derivation remains open.
4. **Kiswahili review:** obtain human fluent-speaker review of the full bilingual page.
5. **Accessibility:** complete real keyboard, screen-reader, contrast, reduced-motion, zoom and mobile reflow review.
6. **Live deployment:** verify the deployed Pages artifact separately from source and record the workflow run/deployed SHA.
7. **Operations:** log 15–20 completed appointments with service duration, prep/cleanup, materials, travel and approved extras before changing prices.

## 4. Evidence and release boundary

This branch changes source and documentation only. It does not establish a verified shop entrance, live availability, customer outcomes, trademark clearance, payment identifier, manual accessibility pass or production deployment. CI validates source invariants; it does not replace real-device and human review.

## 5. Source precedence

1. [NAKEBUSEN enterprise service catalogue](https://github.com/donfelohke/NAKEBUSEN-The-Black-Pearl/blob/main/docs/service-catalogue.md) — service names, fixed prices and scope.
2. [Public Facts Register](PUBLIC-FACTS-REGISTER.md) — public claims and evidence classes.
3. [WEBCOPY](WEBCOPY.md) — approved page language.
4. [Brand Canon](BRAND-CANON.md) and [Brand Manual](BRAND-MANUAL.md) — identity and design.
5. [FELOH Corpus name evidence](https://github.com/donfelohke/Black-Afrika/blob/main/docs/research-briefs/nakebusen-name-exploration-2026-11.md) — Turkana linguistic provenance.


## 2026-12-12 — Off-site service claim correction

- The earlier draft statement that loc-care home visits could be arranged across the wider Eldoret Town service area was not supported by a current explicit service approval.
- Removed the availability claim from public web copy, service catalogue and FAQ. The current boundary is recorded as PF-044 in the Public Facts Register.
- Home visits are not a published standard service. An off-site request is an enquiry only and requires separate explicit operator approval, case-by-case confirmation of location, suitability, practitioner readiness, availability and travel terms.
- No coverage radius, home-visit schedule or on-demand practitioner network is claimed.


## 6. 29 December 2026 — current-source reconciliation

This register has been refreshed against the current public website tree and the controlling NAKEBUSEN records. The 12 December section above is a historical snapshot and must not be read as the current payment or implementation state.

### Confirmed current authority
- [NAKEBUSEN service catalogue](https://github.com/donfelohke/NAKEBUSEN-The-Black-Pearl/blob/main/docs/service-catalogue.md) controls public service names, fixed prices, scope, braiding status and operating locality.
- [NAKEBUSEN payment safeguards](https://github.com/donfelohke/NAKEBUSEN-The-Black-Pearl/blob/main/docs/payments-and-support.md) controls the approved merchant/Till wording and payment sequence.
- Current approved public service prices remain Retouch & Styling — KES 700; Sisterlocs Retie — KES 1,500; Artificial Locs Installation — KES 3,500 (mid-back, materials included; out-of-scope work requires prior agreement).
- The current service catalogue states that **braiding is not offered**. Nail care is private/on-demand enquiry only, not a public headline offer.
- The current approved payment record identifies merchant **FELIX LWOVA** and Till **3511456**. The earlier 12 December statement that no verified Till identifier is published is historical and superseded.
- **ONLY NAKEBUSEN TRANSACTS.** The Till is for agreed NAKEBUSEN services only; it is not a contribution route for independent work or another FELOH practice.

### Website route inventory
The current website has seven HTML routes: `index.html`, `about.html`, `nakebusen.html`, `practices.html`, `work.html`, `research.html` and `visit.html`. Each route must be independently checked for page purpose, metadata, navigation state, internal links, responsive behaviour and accessibility.

### Current implementation findings
| Finding | Evidence / status | Required disposition |
|---|---|---|
| Research Atlas embeds a separate inline stylesheet | Confirmed in `research.html` on main at audit time | Extracted to a dedicated local stylesheet in the reconciliation branch; verify no visual regression before merge |
| Unused `assets/img/feloh-mark.svg` remains in the tree | No code reference found by repository code search | Remove unused image asset; keep public site text-first and image-free |
| EN/SW parity | Homepage contains bilingual strings and toggle; six secondary routes do not provide complete translated content or a functional language control | Do not imply whole-site bilingual parity; translate every route and obtain human Kiswahili review before advertising complete bilingual support |
| Shared header/navigation | Six subpages use shared header and multi-page CSS; Research Atlas retains its own editorial shell | Decide whether to unify Research Atlas after visual and semantic comparison; preserve research-specific hierarchy |
| Deployment acceptance | Pages workflow passes; issue #187 remains open | Verify deployed SHA and complete real-browser acceptance on all routes |

### Release boundary
A source commit, successful static checks or a successful Pages workflow is not proof of browser acceptance, accessibility conformance, translation quality or visitor-facing deployment. Record evidence separately in [website issue #187](https://github.com/donfelohke/donfelohke.github.io/issues/187).

### Cross-repository authority map
| Domain | Authoritative repository | Integration rule |
|---|---|---|
| Public entry and route navigation | `donfelohke.github.io` | Links to current specialist repositories; does not redefine their technical or research claims |
| Shared charter, governance and cross-domain standards | `Black-Afrika` | Owns shared doctrine and ecosystem reconciliation; does not replace specialist records |
| Commercial services, prices, payment and customer safeguards | `NAKEBUSEN-The-Black-Pearl` | Sole commercial/transaction authority |
| Engineering, infrastructure and reproducible systems | `WARENA-Digital` | Owns technical capability claims and implementation evidence |
| Reflective-computing research | `IKAI-Reflective-Computing` | Research status only unless a release is explicitly evidenced |
| Creative expression and GENJE identity | `GENJE-Digital-Natives` | Creative authorship; not a separate checkout |
| Asset provenance and publication governance | `Gallery` | No asset is public merely because it is stored |
| Founder identity and account discovery | `donfelohke` | Secondary discovery surface; links to the public site and specialist work |

This map is an integration contract, not proof that every link, workflow or document has already been reconciled. The eight-repository file-level evidence matrix remains tracked in [Black-Afrika issue #229](https://github.com/donfelohke/Black-Afrika/issues/229).


## 7. 30 December 2026 — competitive audit and live-source corrections

The current-source competitive audit is recorded in [FELOH Website Competitive Audit & Reconciliation](FELOH-WEBSITE-COMPETITIVE-AUDIT-AND-RECONCILIATION-2026-12-30.md).

### Confirmed source corrections on main before this branch
- `index.html` and `nakebusen.html` still stated that braiding was available on demand, contradicting the controlling NAKEBUSEN service catalogue.
- `index.html`, `nakebusen.html` and `visit.html` described the destination as “Beside King's Square”. The controlling catalogue identifies Malel as the public destination description, with the owner-supplied map pin behind the directions link and treats King's Square only as an orientation name, not a verified entrance.
- The homepage's three approved service prices already matched the canonical service catalogue; no price changes were required.

### Changes proposed in the competitive-audit branch
- Removed the unsupported braiding offer from `index.html` and `nakebusen.html`; aligned the homepage Kiswahili string and regression assertions.
- Replaced the King's Square destination claim on `index.html`, `nakebusen.html` and `visit.html` with Malel · Eldoret–Kapsabet / Kisumu Road (C39), using the owner-supplied map link as the destination anchor, with human-readable Kiswahili homepage copy.
- Kept the exact entrance and opening hours explicitly unverified; nearby landmarks are orientation references only.
- Added the competitive audit to this documentation index.

### Pull-request reconciliation
- PR #412 (sole header + floating dock navigation) and PR #420 (Research Atlas knowledge-freedom entry) are merged and form part of current main.
- PR #418 remains open and requires rebase/update against current main plus full diff review; do not merge based solely on its earlier CI evidence.
- PR #419 remains open as a learning-pathway specification; specialist learning materials must precede public implementation claims.
- PR #414 remains a draft stacked on the now-merged navigation work and requires retargeting/revalidation.
- PR #413 is explicitly superseded by #414; PR #404 is explicitly superseded by #412. Preserve both as historical review records.

**Validation update:** site checks, static site validation and the GitHub Pages PR build/artifact upload passed on PR #421 head `b0ed333bad6922e621b136ef370d8032176dc720`. The Pages deploy job was skipped for the pull-request event. Rendered browser acceptance and production deployment remain outstanding. This does not establish accessibility conformance, exact shop entrance, customer outcomes or measured conversion gains.
