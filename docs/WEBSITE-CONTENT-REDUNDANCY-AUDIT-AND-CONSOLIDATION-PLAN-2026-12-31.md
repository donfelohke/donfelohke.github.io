# Website-wide content redundancy audit and consolidation plan

**Audit date:** 2026-12-31  
**Baseline:** `main` at `08ad97ac3cf44f71d1427c799af253607da5a5ed`  
**Scope:** All public HTML routes: homepage, About, NAKEBUSEN Services, Practices, Research Atlas, Visit & Contact, Work, and 404.  
**Status:** Evidence-backed audit and proposed content ownership. This document is not evidence that the proposed page edits have been implemented.

**31 December execution update:** The shared EN/SW draft switch is now merged and browser-accepted across all seven public pages, 404 and 13 preview routes. The 988-unit inventory is dispositioned as 733 MAPPED_DRAFT, 255 LOCKED_TERM and 0 UNMAPPED. All Kiswahili dictionaries remain DRAFT pending fluent Kenyan editorial review and owner approval. This completes the language-runtime prerequisite for copy consolidation, but it does not authorise production bilingual claims.

## Executive finding

The site has useful page coverage, but several sections repeat the same propositions, descriptions, project summaries, conversion instructions and location details. The main issue is not repeated navigation or contextual calls to action; it is repeated *explanatory content* that makes pages compete with one another.

Consolidation should follow one rule:

> One authoritative page owns the full explanation. Other pages retain only the context needed to orient the visitor and a direct link to the authoritative page.

Do not remove necessary conversion or governance safeguards merely because similar wording appears elsewhere.

## Page responsibility map

| Page | Primary responsibility | Content it should own |
|---|---|---|
| Home | Fast orientation and conversion | Short NAKEBUSEN proposition, concise service teaser, location teaser, FELOH portfolio overview, strongest next actions |
| About | Authorship and governance | Founder identity, ROOTED · SOVEREIGN · OPEN, FELOH Corpus and Gallery governance, rights/provenance |
| NAKEBUSEN / Services | Commercial authority | Full service names, prices, inclusions/scope, suitability, enquiry, appointment and payment safeguards |
| Practices | Canonical ecosystem map | Five repository identities, domain definitions, Grace · Grit · Glory relationship, commercial boundary |
| Research Atlas | Research discovery and method | Research programmes, fields, source registers, lifecycle, evidence classes, contribution and research standards |
| Visit & Contact | Physical visit and contact | Full Eldoret destination/arrival caveats, map, call/WhatsApp, appointment sequence, separate collaboration route |
| Work | Selected portfolio | Selected project records, current maturity, concise summaries, limitations and authoritative source links |
| 404 | Recovery | Clear route back to the site and key destinations; avoid duplicating full footer explanations |

## Verified redundancy findings

### R1 — Homepage duplicates the full Services page
- Homepage `index.html#nakebusen` contains the complete three-service section.
- `nakebusen.html` repeats the same hero proposition and all three service descriptions/prices.
- Recommendation: keep the homepage service teaser conversion-oriented and concise; retain the authoritative full descriptions, prices, inclusions, exclusions and safeguards on `nakebusen.html`. Keep prices visible in the homepage teaser only if the current conversion design requires them; never create conflicting copies.
- Preserve Retouch & Styling KES 700; Sisterlocs Retie KES 1,500; Artificial Locs Installation KES 3,500 and all agreed-scope details.

### R2 — Location information is repeated across three routes
- Homepage `#visit`, `nakebusen.html` and `visit.html` repeat Malel, Eldoret–Kapsabet / Kisumu Road (C39), the map-pin qualification, unverified entrance, nearby orientation names and call-for-arrival guidance.
- Recommendation: `visit.html` owns the full address/destination, map-pin qualification, entrance uncertainty, orientation landmarks and arrival instructions. Homepage and Services page retain a short Eldoret location cue plus a link to Visit. Do not remove the unverified-entrance caveat or imply an independently confirmed shop entrance.

### R3 — Appointment sequence is repeated
- Homepage service section includes enquiry/agreement/confirmation and payment verification steps.
- `visit.html` owns the explicit Enquire → Agree → Confirm appointment sequence.
- `nakebusen.html` owns service-specific scope and payment safeguards.
- Recommendation: keep the full appointment sequence on Visit; keep a concise reminder on Services where it prevents a false booking assumption. Payment confirmation must never be represented as appointment confirmation.

### R4 — FELOH five-domain introduction is repeated
- Homepage `#feloh-orientation`, About and Practices all explain the one-author/five-domain architecture.
- About says the repository map and triad are set out on Practices, but also repeats the five repository names and introduces the architecture again.
- Recommendation: Practices owns the canonical five-domain map and definitions. About explains authorship, governance and why specialist authority is distinct, linking to Practices instead of restating all five descriptions. Homepage retains a five-item visual/semantic orientation with one-line labels and a link.

### R5 — Work and Research Atlas overlap in project discovery
- Homepage `#work`, `work.html` and `research.html` all surface The Land Before Kenya and other research/engineering records.
- Work is the selected cross-domain portfolio; Research Atlas is the detailed research navigation and method surface.
- Recommendation: Work owns a small curated set of selected records across research, engineering and creative work, each with concise maturity and limitations. Research Atlas owns the research programme catalogue, research disciplines, methodology and contribution model. Work should link to the Atlas for research breadth rather than reproducing its catalogue. The Land Before Kenya can appear in both as a featured project and as a full research programme, but the two summaries must serve different jobs and point to the same controlling record.

### R6 — Project maturity and evidence explanation is repeated
- Work explains source-first review, maturity labels and limitations.
- Research Atlas explains lifecycle stages, evidence classes, minimum record quality and source traceability.
- Recommendation: Research Atlas owns the full research lifecycle and evidence methodology. Work retains a compact project-status legend and project-specific caveats; link to the Atlas for the complete method. Do not flatten proposal, research, experiment, prototype, tested capability and deployment into one status.

### R7 — Engineering and creative practice explanations are duplicated
- Homepage `#digital-creative` and `#work`, and Work's `#practice`, all describe WARENA engineering and GENJE creative practice.
- Recommendation: Practices owns canonical domain definitions; Work owns current selected projects and concrete evidence. Homepage retains a short positioning statement and two direct routes. Remove repeated generic service inventories from Work unless they are demonstrably current and separately useful.

### R8 — Repository/GitHub discovery is spread across multiple routes
- Homepage `#github`, About governance, Practices, Work and Research Atlas all offer broad GitHub/Corpus/repository discovery.
- Recommendation: Practices owns the canonical five-specialist-repository directory and boundaries; About owns FELOH Corpus/Gallery governance; Research Atlas links to Black-Afrika and specialist research sources; Work links to the actual project sources. Avoid multiple generic “Explore GitHub” sections that lead to the same root.

### R9 — Independent-work collaboration copy is duplicated
- Homepage `#collaboration`, homepage `#contact`, Work `#support` and Visit `#collaboration` repeat non-financial collaboration, contact and commercial separation language.
- Recommendation: Visit owns the full contact-routing explanation and collaboration pathway. Work may retain project-specific WARENA/GENJE collaboration links. Homepage retains one concise collaboration invitation. State the commercial boundary where a visitor might confuse the routes; do not copy the full paragraph everywhere.
- Preserve: independent-work correspondence is non-financial; no donations/contributions/payments are solicited or accepted through those routes; **ONLY NAKEBUSEN TRANSACTS** commercially.

### R10 — Persistent navigation and contextual CTAs
- Header, floating dock, footer and page-level CTAs repeat destination links and WhatsApp/call access.
- This is mostly intentional wayfinding and conversion affordance, not content redundancy.
- Recommendation: retain the persistent header, five-action dock (Home, Services, Visit, Work, WhatsApp) and concise footer. Keep contextual CTAs next to relevant content. Do not deduplicate these merely to reduce link counts. The shared EN/SW draft switch is now present across all public and preview routes; keep the draft state visible and do not claim approved parity until editorial sign-off.

## Canonical content ownership

| Information | Full authoritative explanation | Other pages |
|---|---|---|
| Service scope, prices, inclusions | NAKEBUSEN / Services | Homepage teaser only |
| Payment and booking safeguards | NAKEBUSEN / Services | Visit appointment reminder only |
| Destination, entrance caveat, arrival | Visit | Short location cue + link |
| Five domains and repo identities | Practices | Homepage one-line orientation; About governance context |
| Founder identity and authorship | About | Header identity only |
| FELOH Corpus and Gallery governance | About | Research Atlas authority pointer |
| Research programmes and methods | Research Atlas | Work selected research records |
| Selected cross-domain projects | Work | Homepage curated highlights |
| Project source and maturity | Originating specialist record; surfaced by Work | Atlas links for research method |
| Collaboration routing | Visit | Work project-specific links; homepage concise route |
| Commercial transaction boundary | Practices + NAKEBUSEN safeguards | Short reminder wherever confusion could arise |

## Non-negotiable preservation constraints

- Prices and exact service scope: KES 700, KES 1,500 and KES 3,500; preserve service-specific inclusions, materials, and approval-before-extra-work conditions.
- Payment safeguards: merchant name Felix Lwova, Till 3511456, exact-amount verification, never share PIN/OTP, and payment does not confirm an appointment.
- Appointment safeguards: enquiry is not booking; agree suitability, scope, timing and total; NAKEBUSEN confirms directly.
- Location: Eldoret, Kenya; preserve the owner-supplied map-pin destination qualification and explicitly unverified entrance caveat.
- Bilingual requirement: English/Kiswahili parity is mandatory. Every source-copy consolidation must be reflected in the source inventory, route dictionaries, metadata and accessible names. Draft translation must not be described as approved.
- Five FELOH domains and their distinct repository authorities must remain explicit.
- Preserve project evidence, maturity and limitations; do not turn proposals or research into claims of deployed products.
- Preserve **ONLY NAKEBUSEN TRANSACTS** and the non-financial independent-work boundary.
- Retain the five-action floating dock and contextual conversion actions.

## Execution sequence

1. Treat the merged site-wide language switch as the frozen baseline; keep the draft-preview state and run bilingual parity tests after every source-copy change.
2. Build a source-to-destination copy map for every proposed move, deletion, rewrite and retained occurrence.
3. Consolidate R1–R3 (commercial and visit content) as one bounded tranche.
4. Consolidate R4 and R8 (ecosystem map and repository discovery) as a second tranche.
5. Consolidate R5–R7 (portfolio, research and project maturity) as a third tranche.
6. Consolidate R9 (collaboration routing) as a fourth tranche.
7. Update the 988-unit source inventory and all route dictionaries after each source-copy tranche; rerun parity and accessibility tests.
8. Obtain fluent Kenyan Kiswahili editorial review and owner approval before production bilingual acceptance.
9. Run desktop/mobile browser acceptance, SEO/link validation, and conversion-path checks.

## Acceptance criteria

- Every page has one primary job and no competing full explanation.
- Every full explanation has one canonical page owner.
- Repeated appearances are intentional summaries, contextual CTAs or navigation—not cloned paragraphs.
- No essential commercial, appointment, payment, location, identity, research, rights, evidence or language content is lost.
- All internal links point to the authoritative destination.
- Source inventory and route dictionaries remain complete and revision-pinned after every text change.
- English/Kiswahili parity and human review gates remain visible and enforced.
- All existing regression tests pass; new tests assert canonical content ownership and prohibit duplicate full explanatory blocks.
